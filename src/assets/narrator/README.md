# Narrator graphics

Narrator captions for the film, as transparent 1920x1080 PNG files ready to drop on a DaVinci Resolve track. They follow the two styles from [issue #46](https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/46):

- `comic`: a comic caption box in the top left corner.
- `subtitles`: a film style caption at the bottom of the frame.

Files are named `<scene>-<card>`, so `04-2.png` is the second card of scene 4. Scene 10 has no narrator, and scene 14 is the outro.

## Change the text

1. Edit [`narrator.txt`](narrator.txt). A blank line starts a new card.
2. Run the build from the repository root:

```bash
python3 src/assets/narrator/build.py
```

Add scene numbers to rebuild only those scenes, for example `build.py 04 09`. Line breaks and box sizes adjust automatically. Colors, sizes, and position are constants at the top of [`build.py`](build.py).

The script needs Python 3.9+ and an installed Chrome, Edge, or Chromium. If the browser is not found, set `BROWSER_PATH` to its executable.

## Edit a single graphic by hand

Files in `svg/` contain live text and open in Inkscape or Figma. Install the font from `fonts/` first. A rebuild overwrites manual edits, so put text changes in `narrator.txt` as well.

## Font

The bundled font is licensed under the [SIL Open Font License](fonts/OFL.txt).
