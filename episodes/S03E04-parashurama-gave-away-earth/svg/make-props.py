"""S03E04 props, drawn in code in the library's flat style. People are library poses as silhouettes (fig()).

calf-led-away          the calf pulled away on a rope to the right (3.116.21)
arms-falling           symbolic: gold-bangled arm shapes breaking apart and falling, dark, no blood (3.116.24)
princes-silhouette     three armed men, dark, at the hermitage (3.116.25)
fallen-water-pot       the old sage's tipped water-pot and his rosary on the ground
crowns-falling         gold crowns tumbling (21 rounds against the kings, 3.117.9)
ancestors-spirits      pale, glowing forefathers, palms raised: "Forgive. Stop." (1.2.6)
earth-orb              the whole earth as an orb: seas, lands, mountains, a gold rim (the gift to Kashyapa)
axe-and-bow            his axe and bow crossed: all he kept (1.121.20)
markandeya-silhouette  next episode: a boy clinging to a Shiva linga
Run from the repo root (after make-cast.py):  python3 episodes/S03E04-parashurama-gave-away-earth/svg/make-props.py [out_dir]
"""
import importlib.util
import math
import random
import sys
import xml.etree.ElementTree as ET

_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('p31', 'episodes/S03E01-hanuman-never-died/svg/make-props.py')
PR = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PR)
spec = importlib.util.spec_from_file_location('c44', 'episodes/S01E04-amba-vow-bhishma/svg/make-cast.py')
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)
sys.argv = _argv
SVG, INK, GOLD, GOLD_L, GOLD_D = PR.SVG, PR.INK, PR.GOLD, PR.GOLD_L, PR.GOLD_D
OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/props'
fig, glow = PR.fig, PR.glow
EP = 'S03E04-parashurama-gave-away-earth'
DARK = '#1E1420'
SILVER = '#C9CED6'


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S03E04 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def calf():
    c, c2, c3 = '#E8DCC8', '#CDBFA6', '#A8987C'
    legs = ''.join(f'<path d="M{x} 520 Q{x + dx} 600 {x + dx * 1.6:.0f} 660" stroke="{INK}" stroke-width="30" /><path d="M{x} 520 Q{x + dx} 600 {x + dx * 1.6:.0f} 660" stroke="{f}" stroke-width="22" />'
                   f'<path d="M{x + dx * 1.6 - 14:.0f} 660 L{x + dx * 1.6 + 14:.0f} 660" stroke="{INK}" stroke-width="12" />'
                   for x, dx, f in ((300, -20, c2), (340, 16, c), (470, -14, c2), (510, 22, c)))
    body = (f'<ellipse cx="400" cy="680" rx="210" ry="18" fill="#000" opacity="0.14" />{legs}'
            f'<path d="M260 470 Q270 400 360 392 L500 392 Q560 396 570 460 Q570 530 500 540 L330 540 Q262 534 260 470Z" fill="{c}" stroke="{INK}" stroke-width="6" />'
            f'<path d="M300 520 Q400 540 520 516" stroke="{c3}" stroke-width="6" /><path d="M262 450 Q236 470 240 520" stroke="{INK}" stroke-width="10" /><path d="M262 450 Q236 470 240 520" stroke="{c2}" stroke-width="5" />'
            # head, turned back toward its mother (left), mouth open, crying
            f'<path d="M540 420 Q560 340 610 330 Q660 324 676 360 Q690 402 664 426 Q630 446 586 446 Z" fill="{c}" stroke="{INK}" stroke-width="6" />'
            f'<path d="M600 336 Q590 300 566 296 Q580 322 588 340Z" fill="{c2}" stroke="{INK}" stroke-width="4" /><path d="M650 334 Q676 304 700 306 Q690 330 664 344Z" fill="{c2}" stroke="{INK}" stroke-width="4" />'
            f'<circle cx="636" cy="372" r="8" fill="{INK}" /><path d="M664 412 Q680 424 672 436" stroke="{INK}" stroke-width="5" />'
            # the rope from its neck, pulled taut off to the right
            f'<path d="M566 420 Q600 440 640 444" stroke="#8A5A30" stroke-width="12" /><path d="M640 444 Q720 432 800 400" stroke="{INK}" stroke-width="12" /><path d="M640 444 Q720 432 800 400" stroke="#B07A42" stroke-width="7" />')
    write('calf-led-away', body, 'The calf, looking back and crying, pulled away to the right on a taut rope (Vana 3.116.21).')


def arm_shape(x, y, rot, s=1.0):
    """A dark arm with a gold armlet and bangles and an open hand: a symbol, no blood."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-26 -150 Q-34 0 -22 120 L22 120 Q32 0 24 -150Z" fill="{DARK}" />'
            f'<path d="M-22 120 Q-40 150 -36 190 L-18 196 L-14 170 L-6 206 L8 206 L8 172 L18 200 L32 194 L26 160 Q40 140 22 120Z" fill="{DARK}" />'
            f'<path d="M-30 -110 L30 -110" stroke="{GOLD}" stroke-width="14" /><path d="M-24 92 L24 92 M-24 106 L24 106" stroke="{GOLD}" stroke-width="8" />'
            f'</g>')


def arms_falling():
    random.seed(4)
    # a loose cascade, every arm apart and tumbling at its own angle: never a radial pinwheel (a ring of arms can read as a symbol)
    spots = [(150, 190, -24, .62), (420, 140, 34, .66), (660, 210, -12, .58), (270, 420, 16, .62), (560, 450, -38, .64), (140, 640, 44, .56), (420, 660, -8, .56), (680, 620, 26, .52)]
    chips = ''.join(f'<path d="M{x} {y} l{random.choice((-10, 10))} -18 l14 8 Z" fill="{GOLD}" />' for x, y in ((random.randint(80, 720), random.randint(80, 720)) for _ in range(14)))
    write('arms-falling', glow(400, 400, 360, '#E07A2E', o=.06) + ''.join(arm_shape(*p) for p in spots) + chips,
          'Symbolic: a fan of dark arm shapes with gold armlets and bangles, broken apart and falling. No blood (3.116.24; 12.49.41).')


def princes():
    body = ''
    for x, s, pose, fl in ((250, .32, 'guard/pointing.svg', False), (420, .36, 'karna/watching.svg', True), (580, .32, 'guard/pointing.svg', False)):
        body += fig(pose, x, 760, s, DARK, flip=fl)
    # spears held upright
    body += ''.join(f'<path d="M{x} 760 L{x} {y}" stroke="{DARK}" stroke-width="10" /><path d="M{x - 12} {y + 30} L{x} {y - 10} L{x + 12} {y + 30}Z" fill="{DARK}" />' for x, y in ((190, 210), (360, 160), (520, 210)))
    write('princes-silhouette', body, "Kartavirya's sons: three armed men in dark silhouette, spears raised, facing left (3.116.25).")


def water_pot():
    pot = (f'<g transform="translate(420 520) rotate(100)"><path d="M-70 0 Q-90 120 0 144 Q90 120 70 0 Q46 -20 0 -20 Q-46 -20 -70 0Z" fill="#B4643A" stroke="{INK}" stroke-width="7" />'
           f'<path d="M70 30 Q130 10 144 -44" stroke="{INK}" stroke-width="13" /><path d="M70 30 Q130 10 144 -44" stroke="#B4643A" stroke-width="7" />'
           f'<path d="M-46 -20 Q0 -90 46 -20" stroke="{INK}" stroke-width="7" /><path d="M-60 30 Q0 50 60 30" stroke="#8A4A26" stroke-width="6" /></g>')
    water = f'<path d="M300 540 Q240 560 170 600 Q120 630 200 640 Q300 650 380 610 Q400 590 360 560Z" fill="#7FB4D8" opacity="0.85" /><path d="M200 620 Q260 610 320 590" stroke="#CFE6F4" stroke-width="6" />'
    rosary = ''.join(f'<circle cx="{560 + 70 * math.cos(a):.0f}" cy="{620 + 26 * math.sin(a):.0f}" r="11" fill="#7A3A22" stroke="{INK}" stroke-width="3" />' for a in [i * 2 * math.pi / 22 for i in range(22)])
    write('fallen-water-pot', f'<ellipse cx="400" cy="640" rx="300" ry="26" fill="#000" opacity="0.14" />{water}{pot}{rosary}',
          "The old sage's water-pot tipped over, water spilling, and his rudraksha rosary on the ground: the empty seat after his death.")


def crown(x, y, rot, s):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-80 40 L-90 -40 L-50 -10 L-30 -70 L0 -20 L30 -70 L50 -10 L90 -40 L80 40Z" fill="{GOLD}" stroke="{INK}" stroke-width="7" />'
            f'<path d="M-80 40 L80 40 L80 70 L-80 70Z" fill="{GOLD_D}" stroke="{INK}" stroke-width="7" />'
            f'<circle cx="0" cy="54" r="12" fill="#C9463A" stroke="{INK}" stroke-width="4" /><circle cx="-46" cy="54" r="8" fill="#2E6A5A" stroke="{INK}" stroke-width="3" /><circle cx="46" cy="54" r="8" fill="#2E6A5A" stroke="{INK}" stroke-width="3" />'
            f'<path d="M-60 0 L-50 30 M60 0 L50 30" stroke="{GOLD_L}" stroke-width="6" /></g>')


def crowns_falling():
    spots = [(200, 170, -30, .8), (430, 110, 18, .9), (620, 230, 50, .75), (300, 380, 120, .85), (520, 420, -60, .95), (160, 560, 160, .7), (640, 600, -150, .7), (400, 640, 200, .65)]
    write('crowns-falling', ''.join(crown(*p) for p in spots), 'Gold crowns tumbling in the air: the twenty-one rounds against the warrior kings (3.117.9), told without bodies.')


def ancestors():
    body = glow(400, 420, 380, '#CFE3FF', n=5, o=.08)
    for x, s, f in ((210, .34, 'parashurama/teaching.svg'), (400, .4, 'drona/refusing.svg'), (590, .34, 'parashurama/teaching.svg')):
        body += f'<g opacity="0.78">' + fig(f, x, 760, s, '#E8F1FF', flip=True, rim='#9CB8F0') + '</g>'
    write('ancestors-spirits', body, 'His forefathers (Richika and the others) as pale glowing figures, palms raised to stop him: "Forgive" (1.2.6; 3.117.10). They face left, toward him.')


def earth_orb():
    lands = ('<path d="M250 300 Q300 230 380 250 Q420 300 380 340 Q320 360 300 420 Q250 400 240 350Z" fill="#7FA35A" stroke="#4E6A36" stroke-width="5" />'
             '<path d="M430 420 Q500 380 560 430 Q590 500 540 560 Q480 600 440 540 Q410 480 430 420Z" fill="#9AB46A" stroke="#4E6A36" stroke-width="5" />'
             '<path d="M300 500 Q350 480 380 520 Q370 570 320 580 Q280 560 300 500Z" fill="#C9A26A" stroke="#8A6A3A" stroke-width="5" />'
             '<path d="M460 250 Q520 230 560 270 Q540 310 480 300Z" fill="#7FA35A" stroke="#4E6A36" stroke-width="5" />')
    peaks = ''.join(f'<path d="M{x - 22} {y} L{x} {y - 34} L{x + 22} {y}Z" fill="#8A7E72" stroke="{INK}" stroke-width="3" /><path d="M{x - 8} {y - 22} L{x} {y - 34} L{x + 8} {y - 22}Z" fill="#FFFFFF" />'
                    for x, y in ((300, 320), (330, 330), (500, 470), (530, 480), (500, 290)))
    body = (glow(400, 400, 360, GOLD_L, n=5, o=.1) + f'<circle cx="400" cy="400" r="250" fill="#3E7AB0" stroke="{INK}" stroke-width="8" />'
            f'<clipPath id="eo"><circle cx="400" cy="400" r="246" /></clipPath><g clip-path="url(#eo)">{lands}{peaks}'
            f'<path d="M150 400 Q400 470 650 400 L650 700 L150 700Z" fill="#000" opacity="0.12" /><circle cx="320" cy="300" r="140" fill="#FFFFFF" opacity="0.08" /></g>'
            f'<circle cx="400" cy="400" r="272" stroke="{GOLD}" stroke-width="10" /><circle cx="400" cy="400" r="272" stroke="{INK}" stroke-width="2" />')
    write('earth-orb', body, 'The whole earth as an orb, seas, lands and snowy mountains, in a gold ring: the gift to Kashyapa (12.49.56).')


def axe_and_bow():
    axe = f'<g transform="translate(330 140) rotate(-28) scale(1.4)">{F.AXE}</g>'
    bow = (f'<g transform="translate(420 400) rotate(24)"><path d="M0 -300 Q140 0 0 300" stroke="{INK}" stroke-width="26" /><path d="M0 -300 Q140 0 0 300" stroke="#8A5A30" stroke-width="16" />'
           f'<path d="M0 -300 L0 300" stroke="#E8DCC0" stroke-width="4" /><path d="M58 -30 L58 30" stroke="{GOLD}" stroke-width="22" /></g>')
    write('axe-and-bow', glow(400, 400, 340, GOLD_L, o=.06) + bow + axe, 'His axe (parashu) and bow, crossed: "only my body is left, and my weapons" (1.121.20).')


def markandeya():
    linga = (f'<path d="M470 690 L470 470 Q470 380 540 380 Q610 380 610 470 L610 690Z" fill="#3A3A44" stroke="{INK}" stroke-width="6" />'
             f'<path d="M380 690 Q540 650 720 690 L720 740 L380 740Z" fill="#4A4A56" stroke="{INK}" stroke-width="6" /><path d="M720 700 L780 712 L770 730 L720 728Z" fill="#4A4A56" stroke="{INK}" stroke-width="6" />'
             f'<path d="M490 440 L590 440 M490 456 L590 456 M490 472 L590 472" stroke="#E8E4DA" stroke-width="6" />')
    boy = fig('shringi/grief.svg', 360, 740, .42, DARK)
    write('markandeya-silhouette', glow(540, 460, 300, '#CFE3FF', o=.06) + linga + boy,
          'Next episode: a boy kneeling close against a Shiva linga, in silhouette (S03E05, Markandeya; to be checked in its research).')


if __name__ == '__main__':
    calf(); arms_falling(); princes(); water_pot(); crowns_falling(); ancestors(); earth_orb(); axe_and_bow(); markandeya()
