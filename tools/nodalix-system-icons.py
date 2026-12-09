#!/usr/bin/env python3
"""Draw the icons of the Nodalix system apps: Archivador, Ajustes, Monitor and Tienda.

The Nodalia apps carry the black and white portrait of a historical figure on
the app's colour. The system apps belong to the same family and carry an
object instead of a person: a filing cabinet, a centrifugal governor, a
pressure gauge and a shop scale, drawn like an engraving (ink outline, paper
fill, hatched shade) and rising from the bottom edge of the tile like the
busts do.

Every icon sits in the Colloid application grid (a 224 px tile in a 256 px
canvas, 51.5 px corner radius, a one-piece shadow strip below). The drawings
are original work and pure vectors: paths, clip paths and two gradient stops,
with no filters, patterns, fonts or embedded images, so every SVG renderer
draws them the same way.

Usage: nodalix-system-icons.py [ICON-NAME ...]

Without arguments it writes the four icons into src/apps/scalable/. Needs
only the Python standard library.
"""
import math
import sys
from pathlib import Path

ICONS = Path(__file__).resolve().parent.parent / 'src' / 'apps' / 'scalable'

INK = '#16181D'
PAPER = '#FBFAF6'
OUTLINE = 5
ROUND = 'stroke-linejoin="round" stroke-linecap="round"'


def n(value):
    """A coordinate with at most two decimals and no trailing zeros."""
    return f'{value:.2f}'.rstrip('0').rstrip('.')


def rect(x, y, w, h, r=0):
    if not r:
        return f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z'
    return (f'M{n(x + r)} {n(y)}h{n(w - 2 * r)}a{r} {r} 0 0 1 {r} {r}v{n(h - 2 * r)}a{r} {r} 0 0 1 {-r} {r}'
            f'h{n(2 * r - w)}a{r} {r} 0 0 1 {-r} {-r}v{n(2 * r - h)}a{r} {r} 0 0 1 {r} {-r}z')


def circle(cx, cy, r):
    return f'M{n(cx - r)} {n(cy)}a{n(r)} {n(r)} 0 1 0 {n(2 * r)} 0a{n(r)} {n(r)} 0 1 0 {n(-2 * r)} 0z'


class Art:
    """Collects the shapes of one object.

    The object is drawn twice: once in black as its own soft shadow (`mono`)
    and once in ink and paper on top.
    """

    def __init__(self, mono=False):
        self.mono = mono
        self.defs = []
        self.out = []

    def shape(self, d, fill=PAPER, width=OUTLINE):
        """A closed shape with an ink outline."""
        if self.mono:
            fill = '#000'
        stroke = f' stroke="{"#000" if self.mono else INK}" stroke-width="{n(width)}" {ROUND}' if width else ''
        self.out.append(f'<path d="{d}" fill="{fill}"{stroke}/>')

    def line(self, d, width, colour=INK, opacity=1):
        """An open ink line. Thin detail lines are left out of the shadow."""
        if self.mono:
            if width < 3:
                return
            colour, opacity = '#000', 1
        alpha = f' stroke-opacity="{n(opacity)}"' if opacity != 1 else ''
        self.out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{n(width)}"{alpha} {ROUND}/>')

    def hatch(self, d, box, gap=6.4, width=1.8, rising=True, width_outline=OUTLINE, light=None):
        """A paper shape shaded with parallel ink lines at 45 degrees.

        `box` is (x0, y0, x1, y1) around the shape. `light` is a second path,
        inside the shape, that stays clear of lines: the lit part of a ball.
        """
        if self.mono:
            self.shape(d, width=width_outline)
            return
        clip = f'k{len(self.defs)}'
        self.defs.append(f'<clipPath id="{clip}"><path d="{d}"/></clipPath>')
        x0, y0, x1, y1 = box
        step = gap * math.sqrt(2)
        lines = []
        if rising:
            c = x0 + y0
            while c < x1 + y1:
                lines.append(f'M{n(c - y1)} {n(y1)}L{n(c - y0)} {n(y0)}')
                c += step
        else:
            c = x0 - y1
            while c < x1 - y0:
                lines.append(f'M{n(c + y0)} {n(y0)}L{n(c + y1)} {n(y1)}')
                c += step
        cover = f'<path d="{light}" fill="{PAPER}"/>' if light else ''
        self.out.append(
            f'<path d="{d}" fill="{PAPER}"/>'
            f'<g clip-path="url(#{clip})"><path d="{"".join(lines)}" fill="none" stroke="{INK}" stroke-width="{n(width)}"/>{cover}</g>')
        if width_outline:
            self.out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{n(width_outline)}" {ROUND}/>')

    def rod(self, d, width=9):
        """A round bar: an ink line with a paper core."""
        self.line(d, width)
        if not self.mono:
            self.line(d, width * .36, PAPER)


# ---------------------------------------------------------------- the objects

def cabinet(a):
    """Archivador: a three-drawer filing cabinet, seen a little from its right."""
    a.hatch('M60 72 86 50H198L172 72z', (60, 50, 198, 72), gap=7, rising=True)
    a.hatch('M172 72 198 50V262H172z', (172, 50, 198, 262), gap=4.4, width=2, rising=True)
    a.shape(rect(60, 72, 112, 192))
    for y in (84, 142, 200):
        a.shape(rect(70, y, 92, 48, 3), width=3.4)
        # the shade inside the drawer front
        a.line(f'M75.5 {y + 42.5}H156.5V{y + 6}', 1.6, opacity=.5)
        a.shape(rect(100, y + 9, 32, 12, 1.5), width=2.6)
        a.line(f'M106.5 {y + 15}h19', 1.6)
        a.shape(f'M103 {y + 29}h26a13 9.5 0 0 1-26 0z', fill=INK, width=2.6)


def governor(a):
    """Ajustes: a centrifugal governor, the device that keeps a machine at its setting."""
    a.hatch('M92 262 100 216H156L164 262z', (92, 216, 164, 262), gap=6.4)
    a.shape(rect(88, 203, 80, 14, 3))
    a.shape(rect(121, 66, 14, 138), width=4.2)
    a.line('M130.5 72V198', 1.6, opacity=.55)
    for side in (-1, 1):
        a.rod(f'M{128 + side * 38} 122 {128 + side * 12} 168', 8)
    a.hatch(rect(110, 160, 36, 18, 3), (110, 160, 146, 178), gap=5.2, width_outline=4.2)
    for side in (-1, 1):
        bx, by = 128 + side * 60, 150
        a.rod(f'M128 78 {bx} {by}')
        a.hatch(circle(bx, by, 27), (bx - 27, by - 27, bx + 27, by + 27), gap=4.4, width=2,
                light=circle(bx - 6, by - 7, 19))
        a.shape(circle(128 + side * 38, 122, 5), width=3)
    a.shape(circle(128, 78, 8), width=4.2)
    a.hatch(circle(128, 56, 10.5), (117, 45, 139, 67), gap=4.4, width=2, width_outline=4.2,
            light=circle(125.5, 53.5, 5.5))


def gauge(a):
    """Monitor: a pressure gauge on its pipe."""
    cx, cy = 128, 122
    a.hatch(rect(112, 190, 32, 76), (112, 190, 144, 266), gap=6.4)
    a.shape(rect(101, 196, 54, 14, 3))
    a.hatch(circle(cx, cy, 76), (cx - 76, cy - 76, cx + 76, cy + 76), gap=4.4, width=2)
    a.shape(circle(cx, cy, 61), width=3.8)

    def at(radius, degrees):
        t = math.radians(degrees)
        return f'{n(cx + radius * math.cos(t))} {n(cy - radius * math.sin(t))}'

    # the scale: an arc of 270 degrees with a mark every 27
    a.line(f'M{at(52, 225)}A52 52 0 1 1 {at(52, -45)}', 1.8)
    for i in range(11):
        major = i % 5 == 0
        a.line(f'M{at(38 if major else 44, 225 - i * 27)}L{at(52, 225 - i * 27)}', 4.4 if major else 2.8)
    needle = 58
    t = math.radians(needle)
    px, py = 5.5 * math.sin(t), 5.5 * math.cos(t)
    a.shape(f'M{at(45, needle)}L{n(cx + px)} {n(cy + py)}L{at(-15, needle)}L{n(cx - px)} {n(cy - py)}z', fill=INK, width=2)
    a.shape(circle(cx, cy, 7), width=3.8)


def scale(a):
    """Tienda: a shop scale, goods on one pan and a weight on the other."""
    a.hatch('M88 262 98 228H158L168 262z', (88, 228, 168, 262), gap=6.4)
    a.shape(rect(90, 215, 76, 14, 3))
    a.shape(rect(121, 84, 14, 132), width=4.2)
    a.line('M130.5 96V210', 1.6, opacity=.55)
    for hook in (62, 194):
        a.line(f'M{hook - 27} 156 {hook} 88 {hook + 27} 156', 2.8)
    a.shape('M56 84q72-14 144 0v8q-72-12-144 0z', width=4.2)
    a.hatch(circle(128, 76, 11.5), (116, 64, 140, 88), gap=4.4, width=2, width_outline=4.2,
            light=circle(125.5, 73.5, 6))
    for x, y in ((50, 146), (74, 146), (62, 129)):
        a.shape(circle(x, y, 11.5), width=3.4)
    a.shape('M181 156 185.5 136H202.5L207 156z', fill=INK, width=3.4)
    a.line(circle(194, 130, 5), 3.4)
    for pan in (62, 194):
        a.hatch(f'M{pan - 33} 156H{pan + 33}a33 25 0 0 1-66 0z', (pan - 33, 156, pan + 33, 181), gap=5.2,
                light=f'M{pan - 33} 156H{pan + 14}a27 15 0 0 1-40 5z')


# name: (colour at the top, colour at the bottom, object)
ICONS_DEF = {
    'os.nodalix.Archivador': ('#1FAED2', '#0A7C9B', cabinet),
    'os.nodalix.Settings': ('#8468F2', '#5636CC', governor),
    'os.nodalix.Monitor': ('#16B598', '#0A826C', gauge),
    'os.nodalix.Store': ('#F7A224', '#D97400', scale),
}


def svg(top, bottom, draw):
    art, shadow = Art(), Art(mono=True)
    draw(art)
    draw(shadow)
    below = ''.join(shadow.out)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'
        '<defs>'
        f'<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>'
        '<clipPath id="t"><rect x="16" y="16" width="224" height="224" rx="51.5"/></clipPath>'
        f'{"".join(art.defs)}'
        '</defs>'
        '<rect x="16" y="20" width="224" height="224" rx="51.5" opacity=".1"/>'
        '<rect x="16" y="16" width="224" height="224" rx="51.5" fill="url(#f)"/>'
        '<g clip-path="url(#t)">'
        # the object's shadow, in two steps so that it reads soft without a blur filter
        f'<g transform="translate(0 9)" opacity=".1">{below}</g>'
        f'<g transform="translate(0 5)" opacity=".2">{below}</g>'
        f'{"".join(art.out)}'
        '</g>'
        '</svg>\n'
    )


def main():
    wanted = sys.argv[1:] or list(ICONS_DEF)
    for name in wanted:
        if name not in ICONS_DEF:
            sys.exit(f'{name}: not defined in this script')
        top, bottom, draw = ICONS_DEF[name]
        (ICONS / f'{name}.svg').write_text(svg(top, bottom, draw), encoding='utf-8')
        print(f'wrote {name}.svg')


if __name__ == '__main__':
    main()
