#!/usr/bin/env python3
"""Draw the icons of Nodalix OS and of its default apps («Porcelana»).

One white tile for the whole system; the colour and the volume live in the
object, lit from above:

  nodalix-logo  the folded N            Terminal    a screen and its prompt
  Archivador    a folder                Vista       a photo and a loupe
  Ajustes       a gear                  Calculator  a pocket calculator
  Monitor       a screen with a pulse   Editor      a page being written
  Store         a shopping bag          Screenshot  a camera
  Brujula       a compass               Calendar    a month with today marked
  Buzon         an envelope             Maps        a folded map and a pin
  Notes         a top-bound pad         Reminders   a ticked list
  Weather       sun and cloud           phone-link  a phone sending a card

Brujula and Buzon keep their portraits on other systems.

Every icon sits in a 224 px tile with continuous corners on a 256 px canvas.
The drawings are original work and pure vectors: paths, clip paths and linear
gradients, with no filters, patterns, fonts or embedded images, so every SVG
renderer draws them the same way. Soft shadows are a few translucent copies of
the shape, each a little wider than the last.

Usage: nodalix-system-icons.py [ICON-NAME ...]

Without arguments it writes all of them into src/apps/scalable/. Needs only
the Python standard library.
"""
import math
import sys
from pathlib import Path

ICONS = Path(__file__).resolve().parent.parent / 'src' / 'apps' / 'scalable'

X0, Y0, S, R = 16, 16, 224, 52


def squircle(x=X0, y=Y0, w=S, h=S, r=R):
    """Continuous-corner rounded square: the curvature eases into the straight sides."""
    x2, y2 = x + w, y + h
    e = 1.52866
    def p(px, py):
        return f'{px:.2f} {py:.2f}'
    # one corner, as distances from the two sides that meet there (along, across)
    k = [(e, 0), (1.08849, 0), (.86840, 0), (.66993, .06549), (.63149, .07491),
         (.37282, .16906), (.16906, .37282), (.07491, .63149), (.06549, .66993),
         (0, .86840), (0, 1.08849), (0, e)]
    corners = [
        lambda a, c: p(x2 - a * r, y + c * r),
        lambda a, c: p(x2 - c * r, y2 - a * r),
        lambda a, c: p(x + a * r, y2 - c * r),
        lambda a, c: p(x + c * r, y + a * r),
    ]
    d = ''
    for i, f in enumerate(corners):
        q = [f(a, c) for a, c in k]
        d += ('M' if i == 0 else 'L') + q[0]
        d += f'C{q[1]} {q[2]} {q[3]}L{q[4]}C{q[5]} {q[6]} {q[7]}L{q[8]}C{q[9]} {q[10]} {q[11]}'
    return d + 'Z'


TILE = squircle()


def rrect(x, y, w, h, r):
    return (f'M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}'
            f'H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z')


def circle(cx, cy, r):
    return f'M{cx-r} {cy}A{r} {r} 0 1 0 {cx+r} {cy}A{r} {r} 0 1 0 {cx-r} {cy}Z'


def gear(cx=128, cy=128, r_tip=74, r_root=58, n=8, hole=0, round_=7):
    """Gear with softly rounded teeth."""
    step = 2 * math.pi / n
    pts = []
    for i in range(n):
        a = i * step - math.pi / 2
        for da, r in ((-.30, r_root), (-.19, r_tip), (.19, r_tip), (.30, r_root)):
            t = a + da * step * 1.15
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    d = ''
    m = len(pts)
    for i in range(m):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % m]

        def toward(q):
            dx, dy = q[0] - p1[0], q[1] - p1[1]
            ln = math.hypot(dx, dy)
            f = min(round_, ln / 2) / ln
            return (p1[0] + dx * f, p1[1] + dy * f)
        s, e = toward(p0), toward(p2)
        d += ('M' if i == 0 else 'L') + f'{s[0]:.2f} {s[1]:.2f}Q{p1[0]:.2f} {p1[1]:.2f} {e[0]:.2f} {e[1]:.2f}'
    d += 'Z'
    if hole:
        d += circle(cx, cy, hole)
    return d


# ------------------------------------------------ the Nodalix N, traced from the logo
N_FRONT = ('M64 111.6V79C64 68 72.5 60 83.5 60C90.5 60 97 63 102.5 68.5L170 138C177 145 182 146.8 186 146.8'
           'C189 146.8 191.5 145.5 193 143.5V171C193 179.5 185.5 187 175 187C168.5 187 163 184.5 158.5 180'
           'L99 119.5C93 113 87.5 105.8 81.5 105.8C74 105.8 68 108 64 111.6Z')
N_BACK_L = ('M64 111.6C68 108 74 105.8 81.5 105.8C87.5 105.8 93 113 99 119.5L103.6 124.2V178'
            'C103.6 184.5 97.5 187.5 91.5 185C88.5 183.8 85 181.5 82 179.3L71 171C66.5 167.6 64 162.4 64 156.8Z')
N_BACK_R = ('M153 120.5V73C153 66.8 159.5 64.6 165 67C167 68 168.5 69 170 70L183.5 80C189.5 84.5 193 91.5 193 99'
            'V143.5C191.5 145.5 189 146.8 186 146.8C182 146.8 177 145 170 138Z')


def stops(colors):
    n = len(colors) - 1
    out = ''
    for i, c in enumerate(colors):
        o = f' stop-opacity="{c[1]}"' if isinstance(c, tuple) else ''
        col = c[0] if isinstance(c, tuple) else c
        out += f'<stop offset="{i/max(n,1):.3f}" stop-color="{col}"{o}/>'
    return out


class Icon:
    def __init__(self):
        self.defs = []
        self.body = []
        self.n = 0

    def _id(self):
        self.n += 1
        return f'i{self.n}'

    def lin(self, colors, x1=0, y1=0, x2=0, y2=1, user=False):
        i = self._id()
        u = ' gradientUnits="userSpaceOnUse"' if user else ''
        self.defs.append(f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{stops(colors)}</linearGradient>')
        return f'url(#{i})'

    def clip(self, d, rule='nonzero'):
        i = self._id()
        self.defs.append(f'<clipPath id="{i}"><path d="{d}" clip-rule="{rule}"/></clipPath>')
        return f'url(#{i})'

    def add(self, s):
        self.body.append(s)

    def path(self, d, fill='none', stroke=None, sw=0, op=None, extra=''):
        a = f' fill="{fill}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
        if op is not None:
            a += f' opacity="{op}"'
        self.add(f'<path d="{d}"{a} {extra}/>')

    def shadow(self, d, color='#000', dy=6, sd=5, op=.25, sw=0):
        """A soft shadow without filters: translucent copies of the shape, each a little wider."""
        if not op:
            return
        layers = [-1.2 + .3 * k for k in range(11)]      # fine steps, so no rings show
        widths = {}
        for spread in layers:
            width = round(max(sw + spread * sd, 0) if sw else max(spread * sd, 0), 1)
            widths[width] = widths.get(width, 0) + 1
        for width, count in widths.items():
            fill = 'none' if sw else color
            stroke = (f' stroke="{color}" stroke-width="{width:.1f}" stroke-linecap="round" stroke-linejoin="round"'
                      if width else '')
            self.add(f'<g transform="translate(0 {dy})" opacity="{1 - (1 - op / len(layers) * 1.3) ** count:.3f}">'
                     f'<path d="{d}" fill="{fill}"{stroke}/></g>')

    def svg(self):
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'
                f'<defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>\n')


INK = '#1B2033'


def tile():
    i = Icon()
    i.add(f'<path d="{TILE}" transform="translate(0 4)" fill="{INK}" opacity=".13"/>')
    i.path(TILE, i.lin(['#FFFFFF', '#F4F5F8', '#E3E6ED']))
    return i


def rim(i):
    i.path(squircle(16.75, 16.75, 222.5, 222.5, 51.6), stroke=i.lin([('#fff', 1), (INK, .05), (INK, .12)]), sw=1.5)


def obj(i, d, top, bottom, depth=None, dy=6, shade=None, op=.30):
    """An object with thickness: soft coloured contact shadow, a darker side and a lit face."""
    shade = shade or depth or bottom
    i.shadow(d, shade, dy=dy + 6, sd=8, op=op)
    if depth:
        i.path(d, depth, extra=f'transform="translate(0 {dy})"')
    i.path(d, i.lin([top, bottom]))
    i.path(d, stroke=i.lin([('#fff', .55), ('#fff', 0), ('#fff', 0)]), sw=1.6)


def key(i, d, top, bottom, depth, dy=5):
    obj(i, d, top, bottom, depth, dy=dy, op=.24)


def make(name):
    i = tile()
    if name == 'nodalix-logo':
        i.add('<g transform="translate(128 126) scale(1.14) translate(-128.5 -123.5)">')
        all_ = N_FRONT + N_BACK_L + N_BACK_R
        i.shadow(all_, '#0B4BC0', dy=11, sd=9, op=.36)
        for d in (N_BACK_L, N_BACK_R, N_FRONT):
            i.path(d, '#08368F', extra='transform="translate(0 4.5)"')
        i.path(N_BACK_L, i.lin(['#0A4FD6', '#1C86E8']))
        i.path(N_BACK_R, i.lin(['#14B9D6', '#0B72D8']))
        i.path(N_FRONT, i.lin(['#3BA4FF', '#0B5CEB', '#1AC8D6'], 64, 60, 193, 187, user=True))
        i.path(N_FRONT, stroke=i.lin([('#fff', .60), ('#fff', 0), ('#fff', 0)]), sw=2)
        i.add('</g>')
    elif name == 'os.nodalix.Archivador':
        back = 'M46 80C46 71 53 64 62 64H100C105 64 110 66 113.5 69.5L120 76C123 79 127 80 131 80H194C203 80 210 87 210 96V176C210 185 203 192 194 192H62C53 192 46 185 46 176Z'
        obj(i, back, '#2E8FEA', '#1667C9', '#0E4C9C', dy=5)
        i.path(rrect(62, 90, 132, 80, 9), i.lin(['#FFFFFF', '#E6EDF7']))
        front = rrect(46, 108, 164, 84, 17)
        i.shadow(front, '#06306B', dy=-3, sd=5, op=.30)
        obj(i, front, '#6CC4FF', '#2F93F0', None, dy=0, op=0)
    elif name == 'os.nodalix.Settings':
        d = gear(128, 124, 80, 64, 10, 0, 6)
        obj(i, d, '#B9C0CE', '#6E778C', '#484F62', dy=7)
        i.path(circle(128, 124, 50), i.lin(['#565E72', '#8D96AA']))
        i.path(circle(128, 126, 44), i.lin(['#F4F6FA', '#B9C0CE']))
        for k in range(3):
            i.add(f'<path d="M128 126V86" stroke="#6E778C" stroke-width="10" transform="rotate({k*120} 128 126)"/>')
        obj(i, circle(128, 126, 17), '#FFFFFF', '#C4CAD7', '#565E72', dy=3, op=.25)
        i.path(circle(128, 126, 6), '#565E72')
    elif name == 'os.nodalix.Monitor':
        body = rrect(40, 58, 176, 130, 22)
        obj(i, body, '#E9ECF2', '#BCC3D1', '#8C94A8', dy=7)
        scr = rrect(52, 70, 152, 106, 12)
        i.path(scr, i.lin(['#06141A', '#0C2B2C']))
        c = i.clip(scr)
        grid = ''.join(f'M{x} 70V176' for x in range(77, 200, 25)) + ''.join(f'M52 {y}H204' for y in (96, 123, 150))
        wave = 'M52 126H88L102 100L124 156L146 86L162 126H204'
        area = wave + 'V176H52Z'
        i.add(f'<g clip-path="{c}"><path d="{grid}" stroke="#7CFFD0" stroke-width="1" opacity=".13"/>'
              f'<path d="{area}" fill="{i.lin([("#2EE6A0", .35), ("#2EE6A0", 0)])}"/></g>')
        i.path(wave, stroke='#45F0B0', sw=7)
        i.path(circle(146, 86, 7), '#EFFFF8')
        i.add(f'<g clip-path="{c}"><path d="M52 70H204V100C150 112 100 118 52 124Z" fill="#fff" opacity=".07"/></g>')
    elif name == 'os.nodalix.Store':
        handle = 'M99 104V86C99 70 112 57 128 57C144 57 157 70 157 86V104'
        i.path(handle, stroke='#4A2BBA', sw=12)
        bag = 'M70 86H186C191.500 86 196 90 196.5 95.5L204 176C205 188 196 197 184 197H72C60 197 51 188 52 176L59.5 95.5C60 90 64.5 86 70 86Z'
        obj(i, bag, '#A483FF', '#6A3DF0', '#4A24C4', dy=6)
        for x in (99, 157):
            i.path(circle(x, 106, 7), '#3D1EA8')
        i.path('M99 106V90M157 106V90', stroke=i.lin(['#FFFFFF', '#D6C8FF'], 0, 86, 0, 108, user=True), sw=11)
    elif name == 'dev.danielmiguelt.Brujula':
        obj(i, circle(128, 124, 82), '#FFB44A', '#EE6410', '#B9450A', dy=7)
        i.path(circle(128, 124, 67), i.lin(['#C9500A', '#F48B2C']))
        i.path(circle(128, 126, 63), i.lin(['#FFFFFF', '#EEF0F5']))
        for k in range(12):
            w = 4.5 if k % 3 == 0 else 2
            i.add(f'<path d="M128 70V{80 if k % 3 == 0 else 76}" stroke="#8B93A7" stroke-width="{w}" stroke-linecap="round" transform="rotate({k*30} 128 126)"/>')
        i.add('<g transform="rotate(45 128 126)">')
        i.shadow('M128 74L146 126L128 178L110 126Z', INK, dy=5, sd=4, op=.28)
        i.path('M128 74V126H110Z', '#FF6A55')
        i.path('M128 74L146 126H128Z', '#D92D25')
        i.path('M128 178V126H110Z', '#CDD2DE')
        i.path('M128 178L146 126H128Z', '#A6ADBF')
        i.add('</g>')
        obj(i, circle(128, 126, 9), '#FFFFFF', '#C4CAD7', None, dy=0, op=0)
        i.path(circle(128, 126, 3.5), INK)
    elif name == 'dev.danielmiguelt.Buzon':
        body = rrect(42, 68, 172, 120, 20)
        obj(i, body, '#F2463A', '#C81C1C', '#941010', dy=7)
        i.path('M48 182L108 130M208 182L148 130', stroke='#A31212', sw=3.5, op=.7)
        flap = 'M44 76C48 71 54 68 62 68H194C202 68 208 71 212 76L140 135C133 141 123 141 116 135Z'
        i.shadow(flap, '#5C0505', dy=6, sd=5, op=.38)
        i.path(flap, i.lin(['#FF7A66', '#E52E26']))
        i.path(flap, stroke=i.lin([('#fff', .5), ('#fff', 0)]), sw=1.6)
    elif name == 'os.nodalix.Notes':
        sheet = rrect(58, 46, 140, 162, 18)
        obj(i, sheet, '#FFFFFF', '#F6F7FA', '#C9CEDA', dy=6, shade=INK, op=.22)
        i.add(f'<g clip-path="{i.clip(sheet)}"><path d="M58 46H198V86H58Z" fill="{i.lin(["#FFD23F", "#FFB200"])}"/>'
              '<path d="M58 86H198" stroke="#D99300" stroke-width="2"/></g>')
        for y, x2 in ((112, 176), (134, 176), (156, 176), (178, 134)):
            i.path(f'M80 {y}H{x2}', stroke='#C3C9D6', sw=6)
        for x in (84, 114, 142, 172):
            i.path(rrect(x - 5, 36, 10, 26, 5), i.lin(['#8A92A6', '#4A5164']))
    elif name == 'os.nodalix.Calculator':
        body = rrect(58, 40, 140, 176, 26)
        obj(i, body, '#4A5164', '#252A39', '#12151F', dy=6, shade=INK)
        lcd = rrect(72, 54, 112, 40, 10)
        i.path(lcd, i.lin(['#A9C3B8', '#D3E5DC']))
        i.path('M140 74H170', stroke='#1F3B30', sw=6)
        for r, y in enumerate((106, 140, 174)):
            for c, x in enumerate((72, 111, 150)):
                d = rrect(x, y, 34, 28, 9)
                if r == 2 and c == 2:
                    key(i, d, '#FFB845', '#F08208', '#A95600', 3)
                else:
                    key(i, d, '#FFFFFF' if c < 2 else '#8D96AA', '#DDE1EA' if c < 2 else '#687084', '#9097A8' if c < 2 else '#3D4354', 3)
    elif name == 'os.nodalix.Terminal':
        body = rrect(40, 56, 176, 136, 24)
        obj(i, body, '#3A4053', '#141824', '#05070C', dy=7, shade=INK, op=.34)
        i.path(rrect(50, 66, 156, 116, 15), i.lin(['#10131D', '#1A2030']))
        i.path('M70 96L96 118L70 140', stroke=i.lin(['#6CF7E0', '#1AA8FF'], 0, 90, 0, 148, user=True), sw=13)
        i.path('M112 150H158', stroke='#fff', sw=13)
    elif name == 'os.nodalix.Vista':
        ph = rrect(46, 56, 134, 136, 14)
        i.add('<g transform="rotate(-6 113 124)">')
        obj(i, ph, '#FFFFFF', '#F4F6FA', '#C9CEDA', dy=4, shade=INK, op=.22)
        pic = rrect(58, 68, 110, 96, 7)
        i.path(pic, i.lin(['#4DB2FF', '#CBEBFF']))
        c = i.clip(pic)
        i.add(f'<g clip-path="{c}"><circle cx="138" cy="94" r="12" fill="#FFD23F"/>'
              '<path d="M54 164L92 110L118 146L132 128L174 164Z" fill="#1B9C68"/></g>')
        i.add('</g>')
        i.shadow('M186 184L212 210', INK, dy=6, sd=5, op=.30, sw=19)
        i.path('M184 182L208 206', stroke='#3D4354', sw=19)
        lens = circle(162, 160, 40)
        i.shadow(lens, INK, dy=7, sd=7, op=.22)
        i.add(f'<g clip-path="{i.clip(lens)}"><path d="{lens}" fill="#BFE4FF"/>'
              '<path d="M80 200L130 126L166 176L184 154L220 200Z" fill="#22B57A"/>'
              '<path d="M122 140C130 122 148 118 160 120" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>')
        i.path(lens, stroke=i.lin(['#A6ADBF', '#565E72']), sw=11)
    elif name == 'os.nodalix.Editor':
        sheet = 'M70 40H148L198 90V196C198 205 191 212 182 212H70C61 212 54 205 54 196V56C54 47 61 40 70 40Z'
        obj(i, sheet, '#FFFFFF', '#F3F4F8', '#C9CEDA', dy=4, shade=INK, op=.20)
        i.path('M148 40L198 90H162C154 90 148 84 148 76Z', i.lin(['#D3D8E3', '#EEF0F5']))
        for y, x, x2, col in ((88, 76, 118, '#C2338B'), (112, 90, 170, '#C3C9D6'), (136, 90, 150, '#3F8CFF'),
                              (160, 90, 176, '#C3C9D6'), (184, 76, 112, '#C2338B')):
            i.path(f'M{x} {y}H{x2}', stroke=col, sw=8)
        i.shadow('M164 122V150', INK, dy=4, sd=3, op=.3, sw=6)
        i.path('M164 124V148', stroke=INK, sw=5)
    elif name == 'os.nodalix.Screenshot':
        body = rrect(40, 76, 176, 116, 26)
        i.path(rrect(92, 58, 72, 34, 12), i.lin(['#6C7389', '#3D4354']))
        obj(i, body, '#5A6279', '#2B3041', '#171A27', dy=6, shade=INK)
        obj(i, circle(128, 134, 47), '#E9ECF2', '#9CA4B8', None, dy=0, op=0)
        i.path(circle(128, 134, 38), '#1B2033')
        i.path(circle(128, 134, 27), i.lin(['#7FA2FF', '#2A2F9E', '#10133F'], 0, 0, 1, 1))
        i.path(circle(117, 123, 8), '#fff', op=.85)
        i.path(circle(188, 96, 8), '#FF5A4F')
    elif name == 'os.nodalix.Calendar':
        sheet = rrect(46, 52, 164, 152, 22)
        obj(i, sheet, '#FFFFFF', '#F6F7FA', '#C9CEDA', dy=6, shade=INK, op=.22)
        i.add(f'<g clip-path="{i.clip(sheet)}"><path d="M46 52H210V98H46Z" fill="{i.lin(["#FF6257", "#E0342C"])}"/></g>')
        for x in (92, 164):
            i.path(rrect(x - 7, 40, 14, 30, 7), i.lin(['#E9ECF2', '#8D96AA']))
        for r, y in enumerate((112, 140, 168)):
            for c, x in enumerate((62, 89, 116, 143, 170)):
                if (r, c) == (1, 3):
                    continue
                i.path(rrect(x, y, 22, 20, 6), '#C9CEDA' if not (r == 2 and c > 2) else '#E3E6ED')
        d = rrect(139, 134, 32, 30, 10)
        obj(i, d, '#FF6257', '#D92D25', '#A01810', dy=3)
    elif name == 'os.nodalix.Maps':
        l = 'M42 76L99 56V180L42 200Z'
        m = 'M99 56L157 76V200L99 180Z'
        r = 'M157 76L214 56V180L157 200Z'
        whole = 'M42 76L99 56L157 76L214 56V180L157 200L99 180L42 200Z'
        obj(i, whole, '#FFFFFF', '#F2F4F8', '#BCC3D1', dy=6, shade=INK, op=.24)
        i.add(f'<g clip-path="{i.clip(whole)}"><path d="{whole}" fill="#DDF2D2"/>'
              '<path d="M30 160C74 138 98 180 138 150S186 112 230 132" fill="none" stroke="#86C8F5" stroke-width="17"/>'
              '<path d="M62 40L132 220M30 116L220 92M156 76L196 200" fill="none" stroke="#fff" stroke-width="9"/>'
              '<path d="M62 40L132 220" fill="none" stroke="#FFC845" stroke-width="5"/>'
              f'<path d="{m}" fill="{INK}" opacity=".10"/></g>')
        pin = 'M158 50C180 50 196 66 196 87C196 110 173 130 158 150C143 130 120 110 120 87C120 66 136 50 158 50Z'
        i.path('M148 152A10 4 0 1 0 168 152A10 4 0 1 0 148 152Z', INK, op=.28)
        obj(i, pin, '#FF6A55', '#D92018', None, dy=0, shade=INK, op=.25)
        i.path(circle(158, 87, 14), '#fff')
    elif name == 'os.nodalix.Reminders':
        card = rrect(52, 46, 152, 164, 22)
        obj(i, card, '#FFFFFF', '#F6F7FA', '#C9CEDA', dy=6, shade=INK, op=.22)
        for k, (y, a, b, d) in enumerate(((84, '#FF7A95', '#E5305C', '#B41C45'), (128, '#FFC04D', '#F58A07', '#B86200'),
                                          (172, '#6FB0FF', '#2674F0', '#1754B8'))):
            obj(i, circle(82, y, 14), a, b, d, dy=3, op=.25)
            if k < 2:
                i.path(f'M75.5 {y}L80.500 {y+5}L89.500 {y-5}', stroke='#fff', sw=4.5)
            else:
                i.path(circle(82, y, 6.5), '#fff')
            i.path(f'M110 {y}H{[180, 164, 172][k]}', stroke='#C3C9D6', sw=8)
    elif name == 'os.nodalix.Weather':
        sun = circle(152, 94, 46)
        obj(i, sun, '#FFD84A', '#FF9A0A', '#D97700', dy=4, op=.30)
        cloud = 'M80 192C59 192 43 177 43 158C43 140 57 126 75 125C80 101 100 85 124 85C150 85 171 103 175 128C194 128 209 142 209 160C209 178 194 192 176 192Z'
        obj(i, cloud, '#8FD0FF', '#3D93EC', '#2169BE', dy=6, op=.30)
    elif name == 'nodalix-phone-link':
        phone = rrect(56, 38, 94, 180, 24)
        obj(i, phone, '#4A5164', '#1F2433', '#0C0F18', dy=5, shade=INK)
        i.path(rrect(64, 46, 78, 164, 17), i.lin(['#35D6A8', '#067A66']))
        i.path(rrect(88, 54, 30, 9, 4.5), '#12151F')
        card = rrect(104, 100, 108, 74, 20)
        obj(i, card, '#FFFFFF', '#EEF1F6', '#B4BCCB', dy=5, shade=INK, op=.30)
        i.path('M134 137H180M165 121L182 137L165 153', stroke=i.lin(['#10B48C', '#057A66'], 0, 120, 0, 154, user=True), sw=11)
    rim(i)
    return i.svg()


NAMES = (
    'nodalix-logo',
    'os.nodalix.Archivador',
    'os.nodalix.Settings',
    'os.nodalix.Monitor',
    'os.nodalix.Store',
    'dev.danielmiguelt.Brujula',
    'dev.danielmiguelt.Buzon',
    'os.nodalix.Notes',
    'os.nodalix.Calculator',
    'os.nodalix.Terminal',
    'os.nodalix.Vista',
    'os.nodalix.Editor',
    'os.nodalix.Screenshot',
    'os.nodalix.Calendar',
    'os.nodalix.Maps',
    'os.nodalix.Reminders',
    'os.nodalix.Weather',
    'nodalix-phone-link',
)


def main(argv):
    unknown = [name for name in argv if name not in NAMES]
    if unknown:
        sys.exit(f'unknown icon: {", ".join(unknown)}\nknown: {", ".join(NAMES)}')
    for name in argv or NAMES:
        path = ICONS / f'{name}.svg'
        if path.is_symlink():   # never draw through a link into a Colloid icon
            path.unlink()
        path.write_text(make(name), encoding='utf-8')
        print(path.relative_to(ICONS.parents[2]))


if __name__ == '__main__':
    main(sys.argv[1:])
