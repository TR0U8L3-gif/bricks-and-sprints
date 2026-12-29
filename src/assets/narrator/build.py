#!/usr/bin/env python3
# cspell:words Baloo cmap hhea hmtx linecap linejoin msedge tspan
"""Build narrator graphics (SVG and transparent PNG) from narrator.txt.

Standard library only. PNG export uses an installed Chrome, Edge, or Chromium.
Usage: python3 build.py [scene ...]     e.g. python3 build.py 04 09
"""
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from html import escape
from pathlib import Path

# --- Look and feel: change these and rebuild ---------------------------------
WIDTH, HEIGHT = 1920, 1080
COMIC = {"size": 50, "max_text": 1060, "x": 70, "y": 80, "fill": "#FFF3B8", "ink": "#1A1A1A", "accent": "#E3342F"}
SUBS = {"size": 52, "max_text": 1440, "bottom": 60, "fill": "#101418", "ink": "#FFFFFF", "accent": "#FFD23F"}
LABEL = "NARRATOR"
# -----------------------------------------------------------------------------

HERE = Path(__file__).resolve().parent
FONT_FILE = HERE / "fonts" / "Baloo2-SemiBold.ttf"
FONT_CSS = (
    "@font-face{font-family:'Baloo 2';font-weight:600;"
    "src:url('../../fonts/Baloo2-SemiBold.ttf')}"
    "text{font-family:'Baloo 2','Comic Sans MS',sans-serif;font-weight:600}"
)
BROWSERS = [
    "google-chrome", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/opt/pw-browsers/chromium",
]


def font_widths(path):
    """Return a function giving a character's width as a fraction of font size."""
    data = path.read_bytes()
    count = struct.unpack(">H", data[4:6])[0]
    tables = {}
    for i in range(count):
        tag, _, offset, _ = struct.unpack(">4sIII", data[12 + i * 16:28 + i * 16])
        tables[tag.decode()] = offset
    units = struct.unpack(">H", data[tables["head"] + 18:tables["head"] + 20])[0]
    metrics = struct.unpack(">H", data[tables["hhea"] + 34:tables["hhea"] + 36])[0]
    cmap, glyphs = tables["cmap"], {}
    for i in range(struct.unpack(">H", data[cmap + 2:cmap + 4])[0]):
        sub = cmap + struct.unpack(">I", data[cmap + 8 + i * 8:cmap + 12 + i * 8])[0]
        if struct.unpack(">H", data[sub:sub + 2])[0] != 4:
            continue
        seg = struct.unpack(">H", data[sub + 6:sub + 8])[0] // 2
        read = lambda at, fmt: struct.unpack(f">{seg}{fmt}", data[at:at + seg * 2])
        ends, starts = read(sub + 14, "H"), read(sub + 16 + seg * 2, "H")
        deltas, ranges_at = read(sub + 16 + seg * 4, "h"), sub + 16 + seg * 6
        ranges = read(ranges_at, "H")
        for s in range(seg):
            for code in range(starts[s], min(ends[s], 0xFFFE) + 1):
                if ranges[s]:
                    at = ranges_at + s * 2 + ranges[s] + (code - starts[s]) * 2
                    glyph = struct.unpack(">H", data[at:at + 2])[0]
                    glyph = (glyph + deltas[s]) & 0xFFFF if glyph else 0
                else:
                    glyph = (code + deltas[s]) & 0xFFFF
                glyphs[code] = glyph

    def width(char):
        at = tables["hmtx"] + min(glyphs.get(ord(char), 0), metrics - 1) * 4
        return struct.unpack(">H", data[at:at + 2])[0] / units

    return width


CHAR_WIDTH = font_widths(FONT_FILE)


def measure(text, size):
    return sum(map(CHAR_WIDTH, text)) * size


def wrap(text, size, limit):
    """Wrap into the fewest lines, then even out the line lengths."""
    # Keep one and two letter words with the next word (Polish typography).
    text = re.sub(r"(?<!\S)(\w{1,2}) ", "\\1\u00a0", text)

    def greedy(max_width):
        lines = [""]
        for word in text.split(" "):
            candidate = f"{lines[-1]} {word}".strip()
            if lines[-1] and measure(candidate, size) > max_width:
                lines.append(word)
            else:
                lines[-1] = candidate
        return lines

    best = greedy(limit)
    for narrower in range(int(limit), 200, -20):
        lines = greedy(narrower)
        if len(lines) > len(best) or max(measure(x, size) for x in lines) > narrower:
            break
        best = lines
    return best


def text_block(lines, x, first_baseline, size, step, fill, anchor="start"):
    spans = "".join(
        f'<tspan x="{x:.0f}" y="{first_baseline + i * step:.0f}">{escape(line)}</tspan>' for i, line in enumerate(lines)
    )
    return f'<text font-size="{size}" fill="{fill}" text-anchor="{anchor}">{spans}</text>'


def comic(text):
    c, size = COMIC, COMIC["size"]
    lines, step = wrap(text, size, c["max_text"]), size * 1.2
    x, y, avatar = c["x"], c["y"], 170
    label_w = measure(LABEL, 34) + 48
    text_x = x + avatar + 30
    w = avatar + 30 + max(max(measure(t, size) for t in lines), label_w) + 50
    h = max(len(lines) * step + 76, avatar + 40)
    first = y + (h - len(lines) * step) / 2 + size * 0.92 + 6
    fx, fy, ink = x + 30, y + (h - 140) / 2, c["ink"]
    figure = f"""<g id="narrator-figure" transform="translate({fx:.0f} {fy:.0f})" stroke="{ink}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
    <rect x="44" y="0" width="52" height="24" rx="6" fill="#FFD23F"/>
    <rect x="16" y="20" width="108" height="112" rx="26" fill="#FFD23F"/>
    <path d="M10 76V62a60 56 0 0 1 120 0v14" fill="none" stroke-width="10"/>
    <rect x="-4" y="60" width="26" height="44" rx="11" fill="{c['accent']}"/>
    <rect x="118" y="60" width="26" height="44" rx="11" fill="{c['accent']}"/>
    <circle cx="50" cy="66" r="4" fill="{ink}"/><circle cx="90" cy="66" r="4" fill="{ink}"/>
    <path d="M48 90q22 22 44 0" fill="none"/>
    <path d="M131 104q0 22-32 18" fill="none"/><circle cx="96" cy="121" r="5" fill="{ink}"/>
  </g>"""
    return f"""  <rect x="{x + 12}" y="{y + 12}" width="{w:.0f}" height="{h:.0f}" rx="22" fill="#000" opacity=".35"/>
  <rect id="box" x="{x}" y="{y}" width="{w:.0f}" height="{h:.0f}" rx="22" fill="{c['fill']}" stroke="{ink}" stroke-width="8"/>
  {figure}
  <g id="label"><rect x="{text_x}" y="{y - 30}" width="{label_w:.0f}" height="54" rx="12" fill="{c['accent']}" stroke="{ink}" stroke-width="6"/>
  <text x="{text_x + label_w / 2:.0f}" y="{y + 9}" font-size="34" fill="#fff" text-anchor="middle">{LABEL}</text></g>
  {text_block(lines, text_x, first, size, step, ink)}"""


def subtitles(text):
    c, size = SUBS, SUBS["size"]
    lines, step = wrap(text, size, c["max_text"]), size * 1.2
    label_w = measure(LABEL, 34) + 44
    w = max(max(measure(t, size) for t in lines) + 110, label_w + 110)
    h = len(lines) * step + 66
    x, y = (WIDTH - w) / 2, HEIGHT - c["bottom"] - h
    first = y + 38 + size * 0.92
    return f"""  <rect id="box" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="18" fill="{c['fill']}" fill-opacity=".82"/>
  <g id="label"><rect x="{(WIDTH - label_w) / 2:.0f}" y="{y - 27:.0f}" width="{label_w:.0f}" height="52" rx="12" fill="{c['accent']}"/>
  <text x="{WIDTH // 2}" y="{y + 11:.0f}" font-size="34" fill="{c['fill']}" text-anchor="middle">{LABEL}</text></g>
  {text_block(lines, WIDTH // 2, first, size, step, c['ink'], "middle")}"""


def load_scenes():
    scenes = []
    for block in (HERE / "narrator.txt").read_text(encoding="utf-8-sig").split("\n#"):
        header, _, body = block.lstrip("#").strip().partition("\n")
        number, title, seconds = (part.strip() for part in header.split("|"))
        cards = [" ".join(card.split()) for card in body.split("\n\n") if card.strip()]
        scenes.append((number, title, int(seconds), cards))
    return scenes


def export_png(browser, svg, png):
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run(
            [browser, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
             "--allow-file-access-from-files", f"--user-data-dir={profile}",
             "--force-device-scale-factor=1", "--default-background-color=00000000",
             f"--window-size={WIDTH},{HEIGHT}", f"--screenshot={png}", svg.as_uri()],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60,
        )


def main():
    only = set(sys.argv[1:])
    scenes = [s for s in load_scenes() if not only or s[0] in only]
    if not scenes:
        sys.exit("No matching scene in narrator.txt")
    browser = next((b for b in map(shutil.which, [os.environ.get("BROWSER_PATH", ""), *BROWSERS]) if b), None)
    exports = []
    for style, draw in (("comic", comic), ("subtitles", subtitles)):
        for kind in ("svg", "png"):
            folder = HERE / kind / style
            folder.mkdir(parents=True, exist_ok=True)
            for old in folder.glob(f"*.{kind}"):
                if not only or old.name.split("-")[0] in only:
                    old.unlink()
        for number, title, _, cards in scenes:
            for i, text in enumerate(cards, 1):
                svg = HERE / "svg" / style / f"{number}-{i}.svg"
                svg.write_text(
                    f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
                    f'viewBox="0 0 {WIDTH} {HEIGHT}">\n  <title>{escape(number)}-{i} {escape(title)}</title>\n'
                    f"  <style>{FONT_CSS}</style>\n{draw(text)}\n</svg>\n", encoding="utf-8")
                exports.append((svg, HERE / "png" / style / f"{number}-{i}.png"))
    if browser:
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(lambda pair: export_png(browser, *pair), exports))
    print(f"Built {len(exports)} graphics." if browser else
          f"Built {len(exports)} SVG files. No Chrome, Edge, or Chromium found, so PNG export was skipped (set BROWSER_PATH).")


if __name__ == "__main__":
    main()
