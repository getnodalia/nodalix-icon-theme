"""Draw the Nodalix cursors: writes src/svg, src/config, src/aliases from the shapes below.

Each cursor is a list of pieces on a 24 x 24 grid. A piece is painted three times: as a soft shadow,
as a white edge that keeps it readable on any background, and in its own colour. The body is ink and
the piece that says what the cursor does is in Nodalix's accent, the grammar of the Nodalia icons.

    python3 cursors/nodalix/draw.py
"""
from math import cos, pi, radians, sin
from pathlib import Path
import shutil

INK = '#1b1e28'
EDGE = '#ffffff'
CYAN = '#2fc3d6'
GREEN = '#2fbf71'
RED = '#f0454f'
AMBER = '#f5ad2e'
WIDTH = 1.15  # of the white edge
FRAMES, DELAY = 30, 33  # one turn of the waiting ring, about a second

SOURCE = Path(__file__).resolve().parent / 'src'


def n(value):
    return f'{value:.3f}'.rstrip('0').rstrip('.') or '0'


def poly(points, close=True):
    return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in points) + ('z' if close else '')


def disc(x, y, r):
    return f'M{n(x - r)} {n(y)}a{n(r)} {n(r)} 0 1 0 {n(2 * r)} 0a{n(r)} {n(r)} 0 1 0 {n(-2 * r)} 0z'


class Piece:
    """A path filled in `color` and stroked `soft` wide in the same colour, which rounds it."""

    def __init__(self, d, color=INK, soft=0.0, fill=True, edge=WIDTH):
        self.d, self.color, self.soft, self.fill, self.edge = d, color, soft, fill, edge

    def paint(self, color, grow=0.0):
        width = self.soft + 2 * grow
        fill = color if self.fill else 'none'
        stroke = (f' stroke="{color}" stroke-width="{n(width)}" stroke-linejoin="round" '
                  'stroke-linecap="round"') if width else ''
        return f'<path d="{self.d}" fill="{fill}"{stroke}/>'


def line(d, width, color=INK, edge=WIDTH):
    return Piece(d, color, width, fill=False, edge=edge)


class Mark(Piece):
    """A detail on top of the others, with no edge of its own."""


def svg(*layers, turn=None):
    """Layers from back to front. Each is a list of pieces that share one edge."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">',
           '<filter id="s" x="-30%" y="-30%" width="160%" height="170%" '
           'color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation=".7"/></filter>']
    solid = [p for layer in layers for p in layer if not isinstance(p, Mark)]
    if turn:
        out.append(f'<g transform="rotate({turn} 12 12)">')
    out.append('<g filter="url(#s)" opacity=".28" transform="translate(0 .7)">'
               + ''.join(p.paint('#000', p.edge) for p in solid) + '</g>')
    for layer in layers:
        out += [p.paint(EDGE, p.edge) for p in layer if not isinstance(p, Mark)]
        out += [p.paint(p.color) for p in layer]
    if turn:
        out.append('</g>')
    return '\n'.join(out + ['</svg>']) + '\n'


# The arrow: two equal sides, a deep notch and no tail.
TIP = [(4.6, 3.0), (4.6, 16.7), (8.35, 13.15), (14.2, 12.55)]


def arrow(points=TIP, color=INK):
    return [Piece(poly(points), color, 1.3)]


def badge(x, y, r, color, *marks):
    return [Piece(disc(x, y, r), color, edge=1.0), *(Mark(d, '#fff', w, fill=False) for d, w in marks)]


def at(cx, cy, *shapes):
    """Polylines given around a badge's centre."""
    return ''.join(poly([(cx + x, cy + y) for x, y in s], close=False) for s in shapes)


B = (17.4, 17.4)
PLUS = at(*B, [(-2.1, 0), (2.1, 0)], [(0, -2.1), (0, 2.1)])
SLASH = at(*B, [(-1.75, 1.75), (1.75, -1.75)])


def head(tip, angle, size=3.0):
    """An arrow head whose point is at `tip`, looking towards `angle` degrees (0 is right)."""
    a = radians(angle)
    back = (tip[0] - size * cos(a), tip[1] - size * sin(a))
    side = size * 1.02
    return [tip, (back[0] - side * sin(a), back[1] + side * cos(a)),
            (back[0] + side * sin(a), back[1] - side * cos(a))]


def ray(angle, reach=9.3, start=3.9, size=2.9):
    """An arrow from the centre outwards: a short stem and its head."""
    a = radians(angle)
    tip = (12 + reach * cos(a), 12 + reach * sin(a))
    root = (12 + start * cos(a), 12 + start * sin(a))
    stem = (12 + (reach - size) * cos(a), 12 + (reach - size) * sin(a))
    return [line(poly([root, stem], close=False), 2.1), Piece(poly(head(tip, angle, size)), INK, 1.1)]


NODE = [Piece(disc(12, 12, 1.75), CYAN)]


def resize(*angles):
    """Arrows around a node that marks the exact point."""
    return svg([p for a in angles for p in ray(a)], NODE)


def split(*angles, bar):
    return svg([p for a in angles for p in ray(a, start=4.6)], [line(bar, 2.0, CYAN)])


def edge(angle, bar, tip):
    """A window edge: an arrow that runs into the bar it moves."""
    a = radians(angle)
    root = (tip[0] - 11.0 * cos(a), tip[1] - 11.0 * sin(a))
    stem = (tip[0] - 3.2 * cos(a), tip[1] - 3.2 * sin(a))
    return svg([line(poly([root, stem], close=False), 2.1), Piece(poly(head(tip, angle, 3.2)), INK, 1.1)],
               [line(bar, 2.0, CYAN)])


def lone(angle):
    a = radians(angle)
    tip = (12 + 8 * cos(a), 12 + 8 * sin(a))
    root = (12 - 7.5 * cos(a), 12 - 7.5 * sin(a))
    stem = (12 + 4.4 * cos(a), 12 + 4.4 * sin(a))
    return svg([line(poly([root, stem], close=False), 2.4), Piece(poly(head(tip, angle, 4.0)), INK, 1.2)])


def finger(x, top, bottom, width=2.7):
    return line(f'M{n(x)} {n(top)}V{n(bottom)}', width)


def gaps(*lines):
    """The lines between the fingers."""
    return [Mark(f'M{n(x)} {n(a)}V{n(b)}', '#fff', 0.55, fill=False) for x, a, b in lines]


PALM = 'M7.35 13.2h10.6v3.3a4.6 4.6 0 0 1-4.6 4.6h-1.5a4.6 4.6 0 0 1-3.7-1.9z'


def pointer():
    hand = [finger(9.3, 4.6, 14.5), finger(12.05, 10.2, 15), finger(14.75, 10.9, 15), finger(17.3, 12.0, 16.4, 2.5),
            line('M8.6 17.6L5.35 13.9', 2.7), Piece(PALM, INK, 1.0)]
    return svg(hand + gaps((10.7, 11.2, 14.2), (13.4, 11.4, 14.2), (16.05, 12.2, 14.6)))


def open_hand(*extra):
    hand = [finger(8.2, 6.4, 14), finger(10.95, 4.5, 14), finger(13.7, 5.1, 14), finger(16.45, 7.3, 15, 2.6),
            line('M8 17.4L4.6 13.4', 2.7), Piece(PALM, INK, 1.0)]
    return svg(hand + gaps((9.58, 7.6, 12.6), (12.33, 6.6, 12.6), (15.08, 7.8, 12.8)), *extra)


def closed_hand(*extra):
    hand = [finger(8.2, 9.6, 14), finger(10.95, 8.8, 14), finger(13.7, 9.0, 14), finger(16.45, 10.0, 15, 2.6),
            line('M8 16.8L5.7 13.6', 2.7), Piece(PALM, INK, 1.0)]
    return svg(hand + gaps((9.58, 9.6, 12.2), (12.33, 9.2, 12.2), (15.08, 9.8, 12.4)), *extra)


def ring(cx, cy, radius, width, step):
    """One frame of the waiting ring: a node that runs round its track with a tail that stretches and
    gathers. The turn and the tail both close on themselves, so the loop has no seam."""
    t = step / FRAMES
    lead = 360 * t + 38 * sin(2 * pi * t) - 90
    tail = 120 + 70 * cos(2 * pi * t)

    def point(angle):
        return cx + radius * cos(radians(angle)), cy + radius * sin(radians(angle))

    (x0, y0), (x1, y1) = point(lead - tail), point(lead)
    arc = f'M{n(x0)} {n(y0)}A{n(radius)} {n(radius)} 0 {int(tail > 180)} 1 {n(x1)} {n(y1)}'
    return [Mark(disc(cx, cy, radius), '#474d60', width, fill=False), Mark(arc, CYAN, width, fill=False),
            Mark(disc(x1, y1, width * 0.72), '#fff')]


def wait(step):
    return svg([Piece(disc(12, 12, 8.6), INK), *ring(12, 12, 5.3, 2.5, step)])


def progress(step):
    return svg(arrow(), [Piece(disc(17.2, 17.2, 5.1), INK, edge=1.0), *ring(17.2, 17.2, 3.0, 1.7, step)])


BEAM = 'M9.2 4.4c1.6 0 2.8.7 2.8 2v11.2c0 1.3-1.2 2-2.8 2M14.8 4.4c-1.6 0-2.8.7-2.8 2v11.2c0 1.3 1.2 2 2.8 2'


def lens(marks):
    return svg([line('M15.2 15.2L20 20', 3.0), Piece(disc(10, 10, 6.3), INK), Mark(disc(10, 10, 4.3), '#fff'),
                Mark(marks, '#0a93a6', 1.7, fill=False)])


def pen(*marks):
    """A tool held from the lower left, its point on the hotspot."""
    return svg(list(marks))


STATIC = {
    # name: (hotspot, drawing)
    'default': ((4, 2), svg(arrow())),
    'right_ptr': ((20, 2), svg(arrow([(24 - x, y) for x, y in TIP]))),
    'center_ptr': ((12, 3), svg(arrow([(12, 3.9), (6.4, 17.6), (12, 14.9), (17.6, 17.6)]))),
    'context-menu': ((4, 2), svg(arrow(), [Piece('M14 12.9h6.4a1.6 1.6 0 0 1 1.6 1.6v5.9a1.6 1.6 0 0 1-1.6 1.6H14a1.6 1.6 0 0 1-1.6-1.6v-5.9a1.6 1.6 0 0 1 1.6-1.6z', INK, edge=1.0),
                                           Mark('M14.6 15.6h5.2', CYAN, 1.3, fill=False), Mark('M14.6 19.2h3.4', '#fff', 1.3, fill=False)])),
    'help': ((4, 2), svg(arrow(), badge(*B, 4.7, CYAN, ('M15.9 16.1a1.55 1.55 0 1 1 2.3 1.35c-.5.3-.8.55-.8 1.1', 1.25), ('M17.4 20.1v.01', 1.35)))),
    'copy': ((4, 2), svg(arrow(), badge(*B, 4.6, GREEN, (PLUS, 1.5)))),
    'alias': ((4, 2), svg(arrow(), badge(*B, 4.7, CYAN, ('M15.5 19.4v-1.2a1.9 1.9 0 0 1 1.9-1.9h1.7M17.7 14.6l1.75 1.7-1.75 1.7', 1.3)))),
    'no-drop': ((4, 2), svg(arrow(), badge(*B, 4.6, RED, (SLASH, 1.5)))),
    'not-allowed': ((12, 12), svg([Piece(disc(12, 12, 8.2), RED), Mark(disc(12, 12, 5.4), '#fff', 0.01), Mark('M8.6 15.4l6.8-6.8', RED, 2.6, fill=False)])),
    'pointer': ((9, 4), pointer()),
    'openhand': ((12, 12), open_hand()),
    'dnd-move': ((12, 12), closed_hand()),
    'dnd-no-drop': ((12, 12), closed_hand(badge(18, 18.2, 4.3, RED, (at(18, 18.2, [(-1.6, 1.6), (1.6, -1.6)]), 1.4)))),
    'text': ((12, 12), svg([line(BEAM, 1.5)])),
    'vertical-text': ((12, 12), svg([line(BEAM, 1.5)], turn=90)),
    'crosshair': ((12, 12), svg([line('M12 3.2v5.4M12 15.4v5.4M3.2 12h5.4M15.4 12h5.4', 1.5)], [Piece(disc(12, 12, 1.0), CYAN, edge=0.8)])),
    'cell': ((12, 12), svg([line('M12 5.2v13.6M5.2 12h13.6', 3.8)], [Mark(disc(12, 12, 1.1), CYAN)])),
    'size_hor': ((12, 12), resize(0, 180)),
    'size_ver': ((12, 12), resize(90, 270)),
    'size_fdiag': ((12, 12), resize(45, 225)),
    'size_bdiag': ((12, 12), resize(135, 315)),
    'fleur': ((12, 12), resize(0, 90, 180, 270)),
    'all-scroll': ((12, 12), svg([Piece(poly(head((12 + 8.8 * cos(radians(a)), 12 + 8.8 * sin(radians(a))), a, 2.7)), INK, 1.1) for a in (0, 90, 180, 270)],
                                 [Piece(disc(12, 12, 2.4), CYAN)])),
    'col-resize': ((12, 12), split(0, 180, bar='M12 4.2v15.6')),
    'row-resize': ((12, 12), split(90, 270, bar='M4.2 12h15.6')),
    'left_side': ((4, 12), edge(180, 'M3.6 5v14', (6.7, 12))),
    'right_side': ((20, 12), edge(0, 'M20.4 5v14', (17.3, 12))),
    'top_side': ((12, 4), edge(270, 'M5 3.6h14', (12, 6.7))),
    'bottom_side': ((12, 20), edge(90, 'M5 20.4h14', (12, 17.3))),
    'top_left_corner': ((4, 4), edge(225, 'M3.8 11V5.6a1.8 1.8 0 0 1 1.8-1.8H11', (7.6, 7.6))),
    'top_right_corner': ((20, 4), edge(315, 'M20.2 11V5.6a1.8 1.8 0 0 0-1.8-1.8H13', (16.4, 7.6))),
    'bottom_left_corner': ((4, 20), edge(135, 'M3.8 13v5.4a1.8 1.8 0 0 0 1.8 1.8H11', (7.6, 16.4))),
    'bottom_right_corner': ((20, 20), edge(45, 'M20.2 13v5.4a1.8 1.8 0 0 1-1.8 1.8H13', (16.4, 16.4))),
    'left-arrow': ((4, 12), lone(180)),
    'right-arrow': ((20, 12), lone(0)),
    'up-arrow': ((12, 4), lone(270)),
    'down-arrow': ((12, 20), lone(90)),
    'zoom-in': ((10, 10), lens('M10 7.6v4.8M7.6 10h4.8')),
    'zoom-out': ((10, 10), lens('M7.6 10h4.8')),
    'pencil': ((4, 20), pen(Piece('M4.3 19.7l1.2-4.6L15.6 5l3.4 3.4L8.9 18.5z', INK, 0.9), Mark('M15.6 5l1-1a2.1 2.1 0 0 1 3 0l.4.4a2.1 2.1 0 0 1 0 3l-1 1z', CYAN, 0.9), Mark('M14 6.9l3.1 3.1', '#fff', 0.8, fill=False))),
    'draft': ((4, 20), pen(Piece('M4.3 19.7l2-8.2 6.2-3.3 3.3 3.3-3.3 6.2z', INK, 0.9), Piece('M13.6 7.1l2.4-2.4 3.3 3.3-2.4 2.4z', CYAN, 0.9), Mark('M4.6 19.4l4.7-4.7', '#fff', 0.7, fill=False), Mark(disc(10, 14, 1.15), '#fff'))),
    'color-picker': ((4, 20), pen(Piece('M4.4 19.6l.5-2.7 7.6-7.6 2.2 2.2-7.6 7.6z', CYAN, 0.9), Piece('M10.9 7.7l5.4 5.4M13.2 8.6l2.9-2.9a2.1 2.1 0 0 1 3 0 2.1 2.1 0 0 1 0 3l-2.9 2.9z', INK, 2.0))),
    'x-cursor': ((12, 12), svg([line('M6 6l12 12M18 6L6 18', 3.4)], [Mark(disc(12, 12, 1.1), CYAN)])),
    'pirate': ((12, 12), svg([Piece('M12 3.6a7.3 7.3 0 0 0-7.3 7.3c0 2.6 1.3 4.6 3.2 5.8v2a1.6 1.6 0 0 0 1.6 1.6h5a1.6 1.6 0 0 0 1.6-1.6v-2c1.9-1.2 3.2-3.2 3.2-5.8A7.3 7.3 0 0 0 12 3.6z', INK),
                              Mark(disc(9.1, 11.4, 1.9) + disc(14.9, 11.4, 1.9), RED), Mark('M12 14.4v.7M10.7 18v2M13.3 18v2', '#fff', 0.9, fill=False)])),
}
ANIMATED = {'wait': ((12, 12), wait), 'progress': ((4, 2), progress)}


def main():
    art, config = SOURCE / 'svg', SOURCE / 'config'
    for folder in (art, config):
        shutil.rmtree(folder, ignore_errors=True)
        folder.mkdir(parents=True)
    for name, ((x, y), drawing) in STATIC.items():
        (art / f'{name}.svg').write_text(drawing)
        (config / f'{name}.spec').write_text(f'{x} {y}\n')
    for name, ((x, y), frame) in ANIMATED.items():
        for step in range(FRAMES):
            (art / f'{name}-{step:02d}.svg').write_text(frame(step))
        (config / f'{name}.spec').write_text(f'{x} {y} {FRAMES} {DELAY}\n')


if __name__ == '__main__':
    main()
