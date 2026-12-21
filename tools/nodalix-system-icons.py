#!/usr/bin/env python3
"""Draw the icons of the Nodalix system apps.

The Nodalia apps carry the black and white portrait of a historical figure on
the app's colour. The system apps belong to the same family and carry an
object instead of a person, drawn like an engraving (ink outline, paper fill,
hatched shade) and rising from the bottom edge of the tile like the busts do:

  Archivador  a filing cabinet         Terminal    a telegraph key
  Ajustes     a centrifugal governor   Vista       a magnifying glass on a print
  Monitor     a pressure gauge         Calculator  an abacus
  Tienda      a shop scale             Editor      a quill in its inkwell
  Brújula     a ship's compass         Screenshot  a folding camera
  Buzón       a pillar box          Calendar    a tear-off calendar
  Maps        a desk globe          Notes       a notebook and pencil
  Reminders   a list on its board   Weather     a weathercock

Brújula and Buzón keep their portraits on other systems.

Every icon sits in the Colloid application grid (a 224 px tile in a 256 px
canvas, 51.5 px corner radius, a one-piece shadow strip below). The drawings
are original work and pure vectors: paths, clip paths and two gradient stops,
with no filters, patterns, fonts or embedded images, so every SVG renderer
draws them the same way.

Usage: nodalix-system-icons.py [ICON-NAME ...]

Without arguments it writes all of them into src/apps/scalable/. Needs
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


def telegraph(a):
    """Terminal: a telegraph key, the first way of typing an order into a wire."""
    # the wooden block and its brass plate
    a.hatch('M34 214 58 196H222L204 214z', (34, 196, 222, 214), gap=7)
    a.hatch('M204 214 222 196V250L204 268z', (204, 196, 222, 268), gap=4.4, width=2)
    a.shape(rect(34, 214, 170, 52))
    a.line('M44 232H194M44 246H160', 1.6, opacity=.5)
    # the two posts of the pivot and the contact under the knob
    a.shape(rect(120, 162, 18, 40, 3), width=4.2)
    a.shape(rect(62, 184, 24, 18, 3), width=4.2)
    a.shape(rect(176, 184, 20, 18, 3), width=4.2)
    # the lever, seen from the side, and its spring
    a.hatch('M44 158 206 146 210 166 48 178z', (44, 146, 210, 178), gap=5.2, width=2)
    a.line('M168 170l12 4-12 5 12 4', 3)
    a.shape(circle(129, 163, 11), width=4.2)
    a.shape(circle(129, 163, 3.5), fill=INK, width=2)
    # the knob the finger presses
    a.shape(rect(65, 134, 16, 30), width=4.2)
    a.shape('M44 134c0-22 13-30 29-30s29 8 29 30c-19 7-39 7-58 0z', fill=INK, width=OUTLINE)
    a.line('M56 122c3-7 9-10 17-10', 3.4, PAPER)
    # the screw that sets the travel
    a.shape(rect(180, 122, 12, 30), width=3.8)
    a.shape(rect(172, 112, 28, 12, 4), width=3.8)


def loupe(a):
    """Vista: a magnifying glass held over a print of a landscape."""
    a.shape(rect(46, 56, 138, 168, 4))
    a.shape(rect(58, 68, 114, 112), width=3.4)
    a.shape(circle(139, 98, 12), width=3.4)
    a.hatch('M58 180 98 118 124 156 140 136 172 180z', (58, 118, 172, 180), gap=5.2, width_outline=3.4)
    a.line('M62 196h80M62 208h54', 2.8)
    # the handle, under the rim so that it reads as joined to it
    a.hatch('M180 196 198 178 250 230 232 248z', (180, 178, 250, 248), gap=4.4, width=2, rising=False)
    a.shape('M170 180 182 168 200 186 188 198z', fill=INK, width=4.2)
    a.hatch(circle(143, 143, 53), (90, 90, 196, 196), gap=4.4, width=2)
    a.shape(circle(143, 143, 39), width=4.2)
    # what the glass shows, larger: the two hills
    a.hatch('M108 161 134 122 148 143 157 132 178 160a39 39 0 0 1-70 1z', (108, 122, 178, 184), gap=6,
            width_outline=3.4)
    a.line('M117 127a32 32 0 0 1 22-15', 4.4)


def abacus(a):
    """Calculator: an abacus."""
    a.hatch('M46 60 60 48H222L208 60z', (46, 48, 222, 60), gap=6)
    a.hatch('M208 60 222 48V252L208 264z', (208, 48, 222, 264), gap=4.4, width=2)
    a.shape(rect(46, 60, 162, 204, 4))
    a.shape(rect(62, 76, 130, 190), width=3.8)
    for y in (100, 140, 170, 200, 230):
        a.line(f'M62 {y}H192', 3)
    a.shape(rect(62, 114, 130, 11), width=3.8)
    # the beads: one kind for counting on (ink), one for the rest (paper)
    rows = {100: ((74, 1), (158, 0), (180, 0)),
            140: ((74, 0), (96, 0), (118, 0), (180, 1)),
            170: ((74, 0), (96, 0), (158, 1), (180, 1)),
            200: ((74, 0), (136, 1), (158, 1), (180, 1)),
            230: ((74, 0), (96, 0), (118, 0), (140, 0))}
    for y, beads in rows.items():
        for x, dark in beads:
            a.shape(f'M{x - 10} {y}q2-13 10-13t10 13q-2 13-10 13t-10-13z', fill=INK if dark else PAPER,
                    width=3)


def inkwell(a):
    """Editor: a quill standing in its inkwell."""
    # the feather
    feather = ('M122 176C118 118 140 62 214 36C212 56 204 66 192 72L206 74C198 92 184 100 170 104'
               'L184 108C170 130 150 142 134 146z')
    a.hatch(feather, (118, 36, 214, 176), gap=6.4, width=1.8, rising=False)
    a.line('M118 196C122 140 150 82 208 42', 5)
    a.line('M118 196C122 140 150 82 208 42', 1.8, PAPER)
    # the neck and the body of the glass
    a.shape(rect(92, 172, 52, 22, 4))
    a.shape(rect(100, 190, 36, 14), width=4.2)
    a.hatch('M70 214c0-10 8-14 20-14h56c12 0 20 4 20 14l8 52H62z', (62, 200, 174, 266), gap=4.4, width=2,
            light='M80 214c2-5 6-6 12-6h14l-4 58H74z')
    a.shape(rect(96, 222, 50, 26, 3), width=3.4)
    a.line('M104 231h34M104 239h24', 2.8)


def camera(a):
    """Screenshot: a folding camera with its bellows."""
    # the stand
    a.shape(rect(117, 208, 22, 58), width=4.2)
    a.shape(rect(62, 196, 140, 14, 3))
    # the back frame, the bellows and the lens board
    a.hatch(rect(178, 70, 24, 128, 3), (178, 70, 202, 198), gap=4.4, width=2)
    a.shape('M108 90 178 78V194L108 184z', width=4.2)
    for i, x in enumerate((122, 136, 150, 164)):
        top, bottom = 90 - (x - 108) * 12 / 70, 184 + (x - 108) * 10 / 70
        a.line(f'M{x} {n(top)}L{x - 6} {n((top + bottom) / 2)}L{x} {n(bottom)}', 3)
    a.hatch('M122 87.6 136 85.2 130 138 136 188 122 186 116 138z', (116, 85, 136, 188), gap=5, width=1.8,
            width_outline=0)
    a.hatch('M150 82.8 164 80.4 158 138 164 192 150 190 144 138z', (144, 80, 164, 192), gap=5, width=1.8,
            width_outline=0)
    a.shape(rect(60, 80, 48, 116, 4))
    a.hatch(circle(84, 132, 34), (50, 98, 118, 166), gap=4.4, width=2)
    a.shape(circle(84, 132, 23), width=3.8)
    a.shape(circle(84, 132, 13), fill=INK, width=2.6)
    a.shape(circle(79, 127, 4), width=0)
    # the shutter release
    a.shape(rect(186, 56, 14, 14, 3), fill=INK, width=3)


def compass(a):
    """Brújula: a ship's compass, hung in its yoke so that it stays level."""
    cx, cy = 128, 118
    # the pedestal and the yoke that holds the case by two pivots
    a.shape(rect(115, 208, 26, 58), width=4.2)
    a.shape(rect(92, 232, 72, 34, 4))
    a.hatch(f'M30 {cy}a98 98 0 0 0 196 0h-13a85 85 0 0 1-170 0z', (30, cy, 226, cy + 98), gap=4.4, width=2)
    for x in (37, 219):
        a.shape(circle(x, cy, 10), fill=INK, width=3)
    # the case and its card
    a.hatch(circle(cx, cy, 78), (cx - 78, cy - 78, cx + 78, cy + 78), gap=4.4, width=2)
    a.shape(circle(cx, cy, 64), width=3.8)

    def at(radius, degrees):
        t = math.radians(degrees)
        return f'{n(cx + radius * math.sin(t))} {n(cy - radius * math.cos(t))}'

    for i in range(16):
        if i % 4:
            a.line(f'M{at(56, i * 22.5)}L{at(63, i * 22.5)}', 2.8)
    # the rose: each point lit on one side and in ink on the other
    for bearings, length, waist in (((45, 135, 225, 315), 40, 13), ((0, 90, 180, 270), 58, 16)):
        for b in bearings:
            a.shape(f'M{cx} {cy}L{at(waist, b - 45)}L{at(length, b)}z', width=2.6)
            a.shape(f'M{cx} {cy}L{at(length, b)}L{at(waist, b + 45)}z', fill=INK, width=2.6)
    a.shape(circle(cx, cy, 6), width=3.4)


def postbox(a):
    """Buzón: a pillar box with a letter going into it."""
    # the plinth
    a.shape(rect(64, 230, 128, 36, 3))
    a.line('M74 242h108', 1.6, opacity=.5)
    # the body, lit from the left
    a.hatch(rect(76, 90, 104, 142), (76, 90, 180, 232), gap=4.4, width=2, light=rect(89, 90, 46, 142))
    # the cap: a finial, the dome and its rim
    a.shape(circle(128, 37, 9), width=4.2)
    a.shape(rect(122, 44, 12, 10), width=3.4)
    a.hatch('M70 80C70 38 186 38 186 80z', (70, 48, 186, 80), gap=4.4, width=2,
            light='M84 76c5-14 19-21 38-22-12 5-20 12-21 22z')
    a.shape(rect(64, 78, 128, 18, 4))
    # the slot, and the letter half way in
    a.shape(rect(88, 134, 80, 12, 4), fill=INK, width=3)
    a.shape('M100 139 92 107 150 99 156 139z', width=4.2)
    a.line('M92 107 125 124 150 99', 3.4)
    a.line('M100 139h56', OUTLINE)
    # the plate with the collection times
    a.shape(rect(100, 158, 56, 46, 4), width=3.8)
    a.line('M110 171h36M110 181h36M110 191h22', 3)
    a.shape(circle(128, 218, 6), fill=INK, width=2)


def calendar(a):
    """Calendario: a tear-off calendar standing on its wooden block."""
    # the block that holds the pad
    a.hatch('M38 218 54 204H220L204 218z', (38, 204, 220, 218), gap=7)
    a.hatch('M204 218 220 204V252L204 268z', (204, 204, 220, 268), gap=4.4, width=2)
    a.shape(rect(38, 218, 166, 48))
    a.line('M48 236H194M48 250H160', 1.6, opacity=.5)
    # the thickness of the pad, one leaf under another
    a.hatch('M184 68 198 76V214L184 218z', (184, 68, 198, 218), gap=4.4, width=2)
    # the leaf of the day, its corner already lifting
    a.shape('M58 68H184V188L154 218H58z')
    a.shape('M154 218c4-14 3-22 0-30 9 4 18 3 30 0z', width=3.8)
    a.hatch(rect(58, 68, 126, 28), (58, 68, 184, 96), gap=4.4, width=2)
    for x in (86, 156):
        a.shape(circle(x, 82, 5), fill=INK, width=3)
        a.rod(f'M{x} 82V60a9 9 0 0 0-18 0', width=8)
    # the date
    a.line('M88 126 103 114V180', 14)
    a.line('M121 116H158L135 180', 14)
    a.line('M76 200H136', 3)


def globe(a):
    """Mapas: a desk globe turning on its brass meridian."""
    cx, cy = 122, 122
    # the turned foot
    a.shape(rect(114, 196, 22, 36), width=4.2)
    a.hatch('M82 266c0-26 18-40 43-40s43 14 43 40z', (82, 226, 168, 266), gap=4.4, width=2)
    a.shape(rect(108, 222, 34, 10, 4), width=3.8)
    # the meridian: a half ring from pole to pole
    a.rod('M150 40A86 86 0 0 1 126 207', width=11)
    a.shape(circle(cx, cy, 74))
    ball = circle(cx, cy, 74)
    if not a.mono:
        a.defs.append(f'<clipPath id="sphere"><path d="{ball}"/></clipPath>')
        a.out.append('<g clip-path="url(#sphere)">')
    # parallels and meridians
    for y, bow in ((86, 10), (122, 14), (158, 10)):
        a.line(f'M46 {y - bow}q76 {2 * bow} 152 0', 2)
    a.line(f'M{cx} 48V196', 2)
    for half in (38, 62):
        a.line(f'M{cx} 48C{cx - half * 1.35:.0f} 76 {cx - half * 1.35:.0f} 168 {cx} 196', 2)
        a.line(f'M{cx} 48C{cx + half * 1.35:.0f} 76 {cx + half * 1.35:.0f} 168 {cx} 196', 2)
    # the continents
    for land, box in (
            ('M66 80c14-18 37-27 52-20 9 5-4 12 2 20 7 9 22 4 22 16 0 10-17 6-24 15-6 8 5 17-6 22-10 4-13-9-23-11'
             '-12-3-28-2-31-14-2-10 4-21 8-28z', (58, 60, 142, 135)),
            ('M118 140c13-6 30 1 41-5 9-5 19-2 17 8-3 13-19 14-22 27-2 10-11 24-21 20-9-4-3-17-9-26-5-8-16-19-6-24z',
             (108, 133, 178, 192))):
        a.hatch(land, box, gap=4.4, width=2, rising=False, width_outline=3.8)
    if not a.mono:
        a.out.append('</g>')
    a.line(ball, OUTLINE)
    for x, y in ((150, 40), (126, 207)):
        a.shape(circle(x, y, 9), fill=INK, width=3)


def notebook(a):
    """Notas: a bound notebook with its ribbon, and the pencil laid across it."""
    a.hatch('M184 58 198 68V262H184z', (184, 58, 198, 262), gap=4.4, width=2)
    a.shape(rect(56, 46, 128, 220, 8))
    a.hatch('M64 46H82V262H64a8 8 0 0 1-8-8V54a8 8 0 0 1 8-8z', (56, 46, 82, 262), gap=4.4, width=2)
    # the label
    a.shape(rect(98, 68, 68, 50, 4), width=3.8)
    a.line('M108 82h48M108 93h48M108 104h30', 3)
    # the ribbon that keeps the place
    a.shape('M152 46h16v98l-8-10-8 10z', fill=INK, width=3)
    # the pencil, sharpened at the lower left
    a.hatch('M84 196 190 138 204 164 98 222z', (84, 138, 204, 222), gap=5.2, width=2)
    a.line('M91 209 197 151', 3)
    a.shape('M84 196 98 222 56 232z', width=4.2)
    a.shape('M70 214 75 227 56 232z', fill=INK, width=2.6)
    a.shape('M190 138 204 130 218 156 204 164z', fill=INK, width=4.2)


def clipboard(a):
    """Recordatorios: the list on its board, with what is done ticked off."""
    a.hatch(rect(46, 52, 164, 214, 10), (46, 52, 210, 266), gap=7)
    a.shape(rect(60, 68, 136, 200, 3))
    # the clip
    a.shape(circle(128, 46, 12), width=4.2)
    a.shape(circle(128, 46, 4), fill=INK, width=2)
    a.hatch('M90 80V64c0-8 6-12 14-12h48c8 0 14 4 14 12v16z', (90, 52, 166, 80), gap=4.4, width=2)
    a.shape(rect(84, 76, 88, 12, 4), width=4.2)
    for y in (108, 150, 192):
        a.shape(rect(76, y, 26, 26, 4), width=4.2)
        a.line(f'M116 {y + 8}H178M116 {y + 20}H158', 3.4)
    for y in (108, 150):
        a.line(f'M80 {y + 12} 90 {y + 22} 112 {y - 4}', 9)


def weathercock(a):
    """Tiempo: the cock on the roof, which turns to say where the wind comes from."""
    # the ridge of the roof and its finial
    a.hatch('M52 266 128 214 204 266z', (52, 214, 204, 266), gap=5.2, width=2)
    a.shape(circle(128, 210, 13), width=4.2)
    a.rod('M128 204V112', width=10)
    # the four winds
    a.rod('M68 180H188', width=8)
    for x in (62, 194):
        a.shape(circle(x, 180, 9), fill=INK, width=3)
    a.shape(circle(128, 162, 9), width=4.2)
    # the arrow that the wind pushes round
    a.rod('M54 130H196', width=9)
    a.shape('M30 130 62 112 56 130 62 148z', fill=INK, width=4.2)
    a.hatch('M186 130 200 110H226L212 130 226 150H200z', (186, 110, 226, 150), gap=4.4, width=2)
    # the cock: tail, body, head, comb, wattle and beak
    a.hatch('M140 82c6-30 28-52 58-48-14 4-20 10-20 16 12-6 24-2 26 6-14-2-22 4-24 10 10 0 18 6 18 14'
            '-16-6-30 6-52 14z', (140, 34, 204, 96), gap=4.4, width=2, width_outline=4.2)
    a.shape('M80 58c12-4 22 4 24 16 2 8 8 12 22 10 14-2 24-10 32-4 4 24-16 40-40 40-28 0-42-18-40-38'
            ' 0-6-2-10-6-12z')
    a.shape('M76 60c-2-10 4-14 10-10-1-10 12-12 13-2 7-4 12 4 4 12z', fill=INK, width=3)
    a.shape('M74 62 58 70 76 74z', fill=INK, width=3)
    a.shape('M80 76c-2 10 2 16 7 14 4-3 2-10-1-14z', fill=INK, width=2.6)
    a.shape(circle(86, 65, 2.6), fill=INK, width=2)
    a.line('M108 96c10 12 26 12 36 2M114 90c8 6 18 6 26 0', 3)
    a.line('M118 120v10M134 120v10', 5)


# name: (colour at the top, colour at the bottom, object)
ICONS_DEF = {
    'os.nodalix.Archivador': ('#1FAED2', '#0A7C9B', cabinet),
    'os.nodalix.Settings': ('#8468F2', '#5636CC', governor),
    'os.nodalix.Monitor': ('#16B598', '#0A826C', gauge),
    'os.nodalix.Store': ('#F7A224', '#D97400', scale),
    'os.nodalix.Terminal': ('#5A6478', '#2A3040', telegraph),
    'os.nodalix.Vista': ('#3D8CF5', '#1A5CC4', loupe),
    'os.nodalix.Calculator': ('#F0655C', '#C43530', abacus),
    'os.nodalix.Editor': ('#DF5A9C', '#AC2C6E', inkwell),
    'os.nodalix.Screenshot': ('#93A344', '#616F24', camera),
    'os.nodalix.Calendar': ('#EE7C4B', '#B9461C', calendar),
    'os.nodalix.Maps': ('#CBA063', '#936A2E', globe),
    'os.nodalix.Notes': ('#F5C73A', '#C99500', notebook),
    'os.nodalix.Reminders': ('#6472EA', '#3540B2', clipboard),
    'os.nodalix.Weather': ('#66C1F2', '#2886C6', weathercock),
    # Brújula and Buzón are system apps on Nodalix; their portraits are for other systems.
    'dev.danielmiguelt.Brujula': ('#55DA96', '#19A662', compass),
    'dev.danielmiguelt.Buzon': ('#F76558', '#C9271D', postbox),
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
        target = ICONS / f'{name}.svg'
        # A name that was an alias of a generic Colloid icon gets its own file; writing through
        # the link would repaint the generic one.
        if target.is_symlink():
            target.unlink()
        target.write_text(svg(top, bottom, draw), encoding='utf-8')
        print(f'wrote {name}.svg')


if __name__ == '__main__':
    main()
