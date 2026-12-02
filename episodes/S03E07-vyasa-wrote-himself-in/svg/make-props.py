"""S03E07 props, drawn in code in the library's flat style. People are library poses, as silhouettes (fig()) or in colour (rig()).

veda-split         one great glowing palm-leaf book splitting into four (MBh CE 1.54.5, 1.57.73: "he divided the one Veda in four")
three-cradles      three cradles in a row with three swaddled babies: Dhritarashtra, Pandu, Vidura (1.100). Nothing else shown.
vyasa-family-tree  a folk-art family vine on parchment: Vyasa at the top; his three sons; the two branches below, the Kauravas
                   (maroon) and the Pandavas (blue), the colours of two-armies (1.54.2: "the Pandavas' grandfather")
fire-altar         the sacrifice's square brick altar (vedi) with its fire, for Janamejaya's sacrifice (1.54)
seven-sages-vyasa  the seven sages of the next age (Vishnu Purana 3.2.17) in a ring of starlight, Kripa among them; Vyasa,
                   front and centre, in colour and rim-lit in gold
Run from the repo root (after make-cast.py has filed the cast):  python3 episodes/S03E07-vyasa-wrote-himself-in/svg/make-props.py [out_dir]
"""
import importlib.util
import math
import random
import sys
import xml.etree.ElementTree as ET

_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('p36', 'episodes/S03E06-kripa-born-in-the-reeds/svg/make-props.py')
P6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P6)
sys.argv = _argv
SVG, INK, GOLD, GOLD_L, GOLD_D = P6.SVG, P6.INK, P6.GOLD, P6.GOLD_L, P6.GOLD_D
OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/props'
fig, glow = P6.fig, P6.glow
rig = fig.__globals__['rig']
EP = 'S03E07-vyasa-wrote-himself-in'
DARK = '#1E1420'
WOOD, WOOD_D = '#8A5A2E', '#5E3A1A'
LEAF, LEAF_D = '#E2C27A', '#B8965A'
MAROON, MAROON_D, BLUE, BLUE_D = '#8E2A3A', '#5E1A26', '#3E4C9A', '#28326A'
PARCH, PARCH_D = '#F3E6C8', '#D9C69E'


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S03E07 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def colour(path, x, base, s, flip=False):
    """A library pose in full colour, feet (rig base 1550) at (x, base)."""
    sx = -s if flip else s
    return rig(path, f'translate({x - 500 * sx:.1f} {base - 1550 * s:.1f}) scale({sx:.3f} {s:.3f})')


def book(cx, cy, w, h, n=4, c=LEAF, cd=LEAF_D, rot=0):
    """A palm-leaf book: a stack of n long leaves bound by two cords."""
    lh = h / n
    s = f'<g transform="translate({cx} {cy}) rotate({rot})">'
    s += ''.join(f'<rect x="{-w / 2:.0f}" y="{-h / 2 + i * lh:.0f}" width="{w:.0f}" height="{lh + 2:.0f}" rx="{lh / 2:.0f}" fill="{c}" stroke="{INK}" stroke-width="4" />'
                 f'<path d="M{-w / 2 + 20:.0f} {-h / 2 + i * lh + lh / 2:.0f} L{w / 2 - 20:.0f} {-h / 2 + i * lh + lh / 2:.0f}" stroke="{cd}" stroke-width="3" />' for i in range(n))
    s += f'<path d="M{-w * .28:.0f} {-h / 2 - 6:.0f} L{-w * .28:.0f} {h / 2 + 6:.0f} M{w * .28:.0f} {-h / 2 - 6:.0f} L{w * .28:.0f} {h / 2 + 6:.0f}" stroke="#8E3A2A" stroke-width="7" />'
    return s + '</g>'


def veda_split():
    body = glow(400, 400, 380, '#FFE6B0', o=.07)
    # the one Veda, above, cracked into light
    body += glow(400, 210, 170, GOLD, o=.12) + book(400, 210, 360, 110, 5)
    body += f'<path d="M400 150 L392 186 L408 214 L396 262" stroke="#FFF6DA" stroke-width="7" />'
    # four streams of light down to four books, each a little different in tone
    ends = ((120, 520, -14), (290, 660, -5), (510, 660, 5), (680, 520, 14))
    tones = ((LEAF, LEAF_D), ('#D9B26A', '#A8844A'), ('#E8CC8A', '#BC9E62'), ('#D2AC6E', '#A4824C'))
    for (x, y, a), (c, cd) in zip(ends, tones):
        body += f'<path d="M400 270 Q{(400 + x) / 2:.0f} {y - 200} {x} {y - 50}" stroke="#FFE6B0" stroke-width="16" opacity="0.5" />'
        body += glow(x, y, 90, GOLD, o=.1) + book(x, y, 180, 76, 4, c, cd, a)
    write('veda-split', body, 'One great palm-leaf book, cracked with light, splitting into four smaller books (MBh CE 1.54.5, 1.57.73: he divided the one Veda into four).')


def cradle(cx, base):
    """A low wooden cradle on rockers, a swaddled baby in it."""
    return (f'<path d="M{cx - 120} {base - 20} Q{cx} {base + 26} {cx + 120} {base - 20}" stroke="{INK}" stroke-width="18" /><path d="M{cx - 120} {base - 20} Q{cx} {base + 26} {cx + 120} {base - 20}" stroke="{WOOD_D}" stroke-width="10" />'
            f'<path d="M{cx - 100} {base - 110} L{cx + 100} {base - 110} L{cx + 86} {base - 20} L{cx - 86} {base - 20}Z" fill="{WOOD}" stroke="{INK}" stroke-width="5" />'
            f'<path d="M{cx - 90} {base - 84} L{cx + 90} {base - 84}" stroke="{GOLD_D}" stroke-width="6" />'
            + P6.baby(cx - 10, base - 120, 0.95, -4)
            + f'<path d="M{cx - 104} {base - 112} L{cx + 104} {base - 112}" stroke="{INK}" stroke-width="12" /><path d="M{cx - 104} {base - 112} L{cx + 104} {base - 112}" stroke="{WOOD}" stroke-width="6" />')


def three_cradles():
    body = f'<ellipse cx="400" cy="560" rx="380" ry="34" fill="#000" opacity="0.16" />' + glow(400, 450, 340, '#FFE6B0', o=.06)
    body += cradle(140, 560) + cradle(400, 560) + cradle(660, 560)
    write('three-cradles', body, 'Three wooden cradles in a row, a swaddled baby in each: Dhritarashtra, Pandu and Vidura (MBh CE 1.100). Nothing else shown.')


def medal(cx, cy, r, inner, ring=GOLD, fill=PARCH):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r + 8}" fill="{ring}" stroke="{INK}" stroke-width="4" />'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="3" />'
            f'<clipPath id="m{cx}{cy}"><circle cx="{cx}" cy="{cy}" r="{r - 2}" /></clipPath><g clip-path="url(#m{cx}{cy})">{inner}</g>')


def family_tree():
    body = f'<rect x="20" y="20" width="760" height="760" rx="30" fill="{PARCH}" stroke="{PARCH_D}" stroke-width="10" />'
    vine = lambda d: f'<path d="{d}" stroke="#4A6B3A" stroke-width="14" /><path d="{d}" stroke="#7FA05C" stroke-width="6" />'
    body += vine('M400 210 L400 300 M400 300 L170 330 L170 390 M400 300 L400 390 M400 300 L630 330 L630 390')
    body += vine('M170 470 L170 560 L210 600 M400 470 L400 520 L560 560 L590 600')
    body += ''.join(f'<path d="M{x} {y} q{s * 30} -24 {s * 56} 0 q{-s * 24} 20 {-s * 56} 0Z" fill="#7FA05C" stroke="{INK}" stroke-width="2.5" />'
                    for x, y, s in ((400, 250, 1), (400, 260, -1), (280, 312, 1), (520, 312, -1), (170, 520, 1), (480, 540, -1)))
    # Vyasa at the top, in colour, a gold ring
    body += glow(400, 140, 120, GOLD, o=.12)
    body += medal(400, 140, 84, colour('vyasa/appearing.svg', 380, 300, 0.2))
    # his three sons: Dhritarashtra (a king), Pandu, Vidura
    body += medal(170, 430, 48, fig('king/folded-hands.svg', 170, 520, 0.1, '#5E3A4A'), ring=GOLD_D)
    body += medal(400, 430, 48, fig('pandu/reaching.svg', 404, 520, 0.1, '#3A4060'), ring=GOLD_D)
    body += medal(630, 430, 48, fig('vidura/standing-hands-clasped.svg', 630, 520, 0.1, '#4A4A3A'), ring=GOLD_D)
    # the two branches: the Kauravas (maroon) and the Pandavas (blue)
    kaur = ''.join(fig('duryodhana/refusing.svg', x, 720, s, MAROON) for x, s in ((150, .11), (200, .12), (250, .11), (300, .1)))
    pand = ''.join(fig('arjuna/standing-bow.svg', x, 720, s, BLUE) for x, s in ((500, .1), (550, .11), (600, .12), (650, .11), (700, .1)))
    body += (f'<rect x="100" y="600" width="250" height="140" rx="24" fill="{PARCH}" stroke="{MAROON}" stroke-width="8" />{kaur}'
             f'<rect x="450" y="600" width="300" height="140" rx="24" fill="{PARCH}" stroke="{BLUE}" stroke-width="8" />{pand}')
    write('vyasa-family-tree', body, "A folk-art family vine on parchment: Vyasa at the top; his three sons Dhritarashtra, Pandu and Vidura; below, the Kauravas (maroon) and the Pandavas (blue), all his grandsons (MBh CE 1.54.2, 1.100).")


def fire_altar():
    random.seed(71)
    body = f'<ellipse cx="400" cy="700" rx="300" ry="30" fill="#000" opacity="0.2" />' + glow(400, 420, 300, '#E07A2E', o=.08)
    # the square brick vedi, three steps
    for i, (w, y0, y1) in enumerate(((520, 620, 700), (440, 560, 620), (360, 510, 560))):
        body += f'<rect x="{400 - w / 2}" y="{y0}" width="{w}" height="{y1 - y0}" fill="{["#A0583A", "#B4663E", "#C47448"][i]}" stroke="{INK}" stroke-width="5" />'
        body += ''.join(f'<path d="M{400 - w / 2 + x} {y0} L{400 - w / 2 + x} {y1}" stroke="#7A3E26" stroke-width="3" />' for x in range(60, int(w), 70))
        body += f'<path d="M{400 - w / 2} {(y0 + y1) / 2} L{400 + w / 2} {(y0 + y1) / 2}" stroke="#7A3E26" stroke-width="3" />'
    # logs and the fire
    body += ''.join(f'<path d="M{x} 505 L{x + d} 460" stroke="{INK}" stroke-width="22" /><path d="M{x} 505 L{x + d} 460" stroke="{WOOD}" stroke-width="14" />' for x, d in ((320, 60), (480, -60), (360, 30), (440, -30)))
    for c, s in (('#E07A2E', 1.0), ('#F2A541', .72), ('#FFE6B0', .42)):
        body += (f'<path d="M{400 - 120 * s:.0f} 500 Q{400 - 140 * s:.0f} {420 - 60 * s:.0f} {400 - 60 * s:.0f} {380 - 120 * s:.0f} Q{400 - 50 * s:.0f} {440 - 120 * s:.0f} '
                 f'{400:.0f} {260 - 120 * s:.0f} Q{400 + 50 * s:.0f} {440 - 120 * s:.0f} {400 + 60 * s:.0f} {380 - 120 * s:.0f} Q{400 + 140 * s:.0f} {420 - 60 * s:.0f} {400 + 120 * s:.0f} 500Z" fill="{c}" />')
    body += ''.join(f'<circle cx="{random.uniform(300, 500):.0f}" cy="{random.uniform(120, 320):.0f}" r="{random.uniform(3, 7):.1f}" fill="#FFE6B0" opacity="0.8" />' for _ in range(14))
    write('fire-altar', body, "The square brick altar (vedi) of a great sacrifice, its fire burning: Janamejaya's sacrifice, where the Mahabharata was first recited (MBh CE 1.54).")


def seven():
    body = glow(400, 400, 390, '#9CC8FF', o=.06)
    random.seed(77)
    body += ''.join(f'<circle cx="{random.uniform(20, 780):.0f}" cy="{random.uniform(20, 780):.0f}" r="{random.uniform(2, 5):.1f}" fill="#FFF6DA" opacity="{random.uniform(.5, 1):.2f}" />' for _ in range(70))
    body += f'<ellipse cx="400" cy="470" rx="330" ry="250" stroke="#CFE3FF" stroke-width="5" opacity="0.6" /><ellipse cx="400" cy="470" rx="300" ry="226" stroke="#FFE6B0" stroke-width="2" opacity="0.6" />'
    sages = ('kashyapa-rishi/receiving.svg', 'jamadagni/seated-calm.svg', 'kripa/old-teaching.svg', 'mrikandu/praying.svg', 'markandeya/sage-speaking.svg', 'parashurama/teaching.svg')
    ring = [(400 + 300 * math.cos(math.radians(a)), 470 + 210 * math.sin(math.radians(a))) for a in (200, 240, 300, 340, 20, 160)]
    for (x, y), p in sorted(zip(ring, sages), key=lambda v: v[0][1]):
        body += fig(p, x, y + 70, .16, '#2A3050', flip=x > 400, rim='#CFE3FF')
    body += glow(400, 520, 160, GOLD, o=.12)
    body += fig('vyasa/appearing.svg', 400, 720, .22, GOLD, rim=GOLD_L) + colour('vyasa/appearing.svg', 402, 718, .215)
    write('seven-sages-vyasa', body, 'The seven sages of the next age (Vishnu Purana 3.2.17) in a ring of starlight, Kripa among them; Vyasa, front and centre, in colour and rim-lit in gold.')


if __name__ == '__main__':
    veda_split(); three_cradles(); family_tree(); fire_altar(); seven()
