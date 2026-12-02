"""S03E06 props, drawn in code in the library's flat style. People are library poses as silhouettes (fig()).

twins-in-reeds    the twins, swaddled, on a bed of flattened reeds, a bow, arrows and a black deerskin beside them (MBh CE 1.120.15)
three-survivors   the three left alive on the Kaurava side (9.1.33-34): three warrior silhouettes at dusk, the middle one (Kripa)
                  rim-lit; the other two left faceless (Ashwatthama and Kritavarma are not named on screen)
seven-sages       the seven sages of the next age (Vishnu Purana 3.2.17) in a ring of starlight; Kripa, white-haired, rim-lit in gold
vyasa-silhouette  next episode: a seated sage-poet with a palm-leaf book, in silhouette
Run from the repo root (after make-cast.py has filed the cast):  python3 episodes/S03E06-kripa-born-in-the-reeds/svg/make-props.py [out_dir]
"""
import importlib.util
import math
import random
import sys
import xml.etree.ElementTree as ET

_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('p35', 'episodes/S03E05-markandeya-death-could-not-take/svg/make-props.py')
P5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P5)
sys.argv = _argv
SVG, INK, GOLD, GOLD_L, GOLD_D = P5.SVG, P5.INK, P5.GOLD, P5.GOLD_L, P5.GOLD_D
OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/props'
fig, glow = P5.fig, P5.glow
EP = 'S03E06-kripa-born-in-the-reeds'
DARK = '#1E1420'
WOOD = '#8A5A2E'
BABY = ('#E8B48A', '#D49C70', '#B07850')


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S03E06 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def baby(cx, cy, s=1.0, rot=-12):
    """A swaddled baby (the library's Wm.baby drawing), face at the right end."""
    return (f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="86" ry="50" fill="#FFF8E9" stroke="{INK}" stroke-width="3.5" />'
            f'<path d="M-70 -10 Q-10 10 50 -30 M-60 22 Q0 34 60 6" stroke="#D6C7AF" stroke-width="4" />'
            f'<path d="M30 -46 Q86 -60 98 -6 Q92 36 52 40 Z" fill="#F3EEDF" stroke="{INK}" stroke-width="3" />'
            f'<circle cx="66" cy="-6" r="27" fill="{BABY[0]}" stroke="{INK}" stroke-width="3" />'
            f'<path d="M58 -10 Q62 -6 66 -10 M74 -10 Q78 -6 82 -10" stroke="{INK}" stroke-width="2.5" />'
            f'<path d="M66 6 Q71 10 76 6" stroke="#B5534A" stroke-width="2.5" />'
            f'<circle cx="60" cy="2" r="5" fill="#E8A090" opacity="0.6" /></g>')


def twins():
    random.seed(61)
    body = f'<ellipse cx="400" cy="640" rx="330" ry="40" fill="#000" opacity="0.18" />'
    # a black deerskin spread under them (krishnajina), then a bed of flattened reeds
    body += (f'<path d="M120 600 Q90 540 150 520 Q260 480 400 488 Q560 480 660 520 Q720 546 690 600 Q720 650 640 662 Q400 690 170 662 Q100 650 120 600Z" fill="#2A2224" stroke="{INK}" stroke-width="5" />'
             f'<path d="M150 520 l-40 -24 M650 520 l40 -26 M170 660 l-46 22 M640 662 l44 24" stroke="#2A2224" stroke-width="16" />')
    body += ''.join(f'<path d="M{random.uniform(160, 620):.0f} {random.uniform(520, 640):.0f} l{random.uniform(80, 160):.0f} {random.uniform(-14, 14):.0f}" stroke="{c}" stroke-width="7" />'
                    for c in ('#B8C77E', '#8EA65A') for _ in range(14))
    # the bow and three arrows lying beside them
    body += (f'<g transform="translate(400 420) rotate(-90)"><path d="M10 -330 Q-110 0 10 330" stroke="{INK}" stroke-width="22" /><path d="M10 -330 Q-110 0 10 330" stroke="{WOOD}" stroke-width="12" />'
             f'<path d="M10 -330 L10 330" stroke="#E8DCC0" stroke-width="4" /></g>'
             + ''.join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0 L0 260" stroke="{INK}" stroke-width="8" /><path d="M0 0 L0 260" stroke="#C9A06A" stroke-width="4" />'
                       f'<path d="M0 260 l-12 -8 l12 40 l12 -40Z" fill="#E8DCC0" stroke="{INK}" stroke-width="3" /><path d="M0 0 l-10 -30 M0 0 l10 -30" stroke="#C9463A" stroke-width="6" /></g>'
                       for x, y, a in ((150, 410, -84), (160, 432, -90), (170, 454, -96))))
    body += glow(400, 560, 300, '#FFE6B0', o=.07)
    body += baby(250, 590, 1.1, -6) + baby(520, 586, 1.1, -10)
    write('twins-in-reeds', body, 'The twins Kripa and Kripi, swaddled, on a bed of flattened reeds over a black deerskin, a bow and arrows beside them, softly glowing (MBh CE 1.120.13-15).')


def three():
    body = glow(400, 420, 380, '#E07A2E', o=.05)
    body += f'<path d="M0 760 Q400 730 800 760 L800 800 L0 800Z" fill="{DARK}" />'
    body += fig('karna/watching.svg', 170, 770, .40, DARK)
    body += fig('arjuna/standing-bow.svg', 630, 770, .40, DARK, flip=True)
    body += glow(400, 420, 200, GOLD, o=.08)
    body += fig('kripa/drawing-bow.svg', 400, 770, .44, DARK, rim=GOLD)
    write('three-survivors', body, 'The three left alive on the Kaurava side (MBh CE 9.1.33-34): three warrior silhouettes at dusk on an empty field, the middle one, Kripa, rim-lit in gold.')


def seven():
    body = glow(400, 400, 390, '#9CC8FF', o=.06)
    random.seed(67)
    body += ''.join(f'<circle cx="{random.uniform(20, 780):.0f}" cy="{random.uniform(20, 780):.0f}" r="{random.uniform(2, 5):.1f}" fill="#FFF6DA" opacity="{random.uniform(.5, 1):.2f}" />' for _ in range(70))
    body += f'<ellipse cx="400" cy="470" rx="330" ry="250" stroke="#CFE3FF" stroke-width="5" opacity="0.6" /><ellipse cx="400" cy="470" rx="300" ry="226" stroke="#FFE6B0" stroke-width="2" opacity="0.6" />'
    sages = ('kashyapa-rishi/receiving.svg', 'jamadagni/seated-calm.svg', 'drona/asking.svg', 'mrikandu/praying.svg', 'markandeya/sage-speaking.svg', 'parashurama/teaching.svg')
    ring = [(400 + 300 * math.cos(math.radians(a)), 470 + 210 * math.sin(math.radians(a))) for a in (200, 240, 300, 340, 20, 160)]
    for (x, y), p in sorted(zip(ring, sages), key=lambda v: v[0][1]):
        body += fig(p, x, y + 70, .16, '#2A3050', flip=x > 400, rim='#CFE3FF')
    body += glow(400, 520, 140, GOLD, o=.1)
    body += fig('kripa/old-teaching.svg', 400, 720, .22, '#2A2030', rim=GOLD)
    write('seven-sages', body, 'The seven sages of the next age (Vishnu Purana 3.2.17) in a ring of starlight; Kripa, front and centre, rim-lit in gold.')


def vyasa():
    body = glow(400, 420, 360, '#E07A2E', o=.05)
    body += fig('jamadagni/seated-calm.svg', 380, 760, .46, DARK)
    body += (f'<g transform="translate(400 640) rotate(-4)"><rect x="-90" y="-26" width="180" height="52" rx="10" fill="{DARK}" />'
             + ''.join(f'<path d="M-80 {y} L80 {y}" stroke="#E07A2E" stroke-width="2" opacity="0.5" />' for y in (-12, 0, 12)) + '</g>')
    write('vyasa-silhouette', body, 'Next episode: Vyasa, a seated sage-poet with a palm-leaf book, in silhouette.')


if __name__ == '__main__':
    twins(); three(); seven(); vyasa()
