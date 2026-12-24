# Nodalix cursors

Original artwork of Nodalia, under this repository's licence (GPL-3.0, see `LICENSE` at the root).
They replace Capitaine Cursors, which Nodalix OS used until version 0.5 of the package. Nothing of
that theme is kept: `draw.py` draws every cursor from its own shapes.

The body is ink with a white edge, so it reads on any background, and the piece that says what the
cursor does is in the accent of Nodalix, the same grammar as the Nodalia icons. The two waiting
cursors turn once a second in 30 frames.

- `draw.py` writes `src/svg` (24 x 24 drawings) and `src/config` (hotspot, and frames and delay in
  milliseconds for the animated ones). Change the drawing there, never the SVG.
- `src/cursor-aliases` maps the X11, CSS and legacy names to those cursors.
- `build.py` makes GNOME's scalable format and Xcursor, with an exact 30 px rendition. It needs
  Python, librsvg and xcursorgen, and the output directory must be new.

```sh
python3 cursors/nodalix/draw.py
python3 cursors/nodalix/build.py cursors/nodalix/src /tmp/Nodalix
```
