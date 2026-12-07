"""S02E01 props and background, drawn in code in the library's flat style (props 800x800, centred; background 1296x2112).

fallen-elephant  the war elephant named Ashwatthama, fallen on its side, in silhouette with a rim of its red-and-gold
                 caparison; no wound shown (MBh CE 7.164.71-73)
banyan-crows     a banyan at night, its branches full of sleeping crows (10.1.34-35)
owl              a great owl swooping down, wings spread, talons forward, amber eyes (10.1.36-41)
five-lamps       five small clay lamps on the ground outside a tent, just blown out, smoke rising: Draupadi's five sons
                 (10.8.44-49), shown only as this
war-camp         BACKGROUND: the Pandava camp at night: rows of tents, banners, a dim fire; feet at frame 0.86
Run from the repo root:  python3 episodes/S02E01-ashwatthama-cursed-to-wander/svg/make-props.py [props_dir] [backgrounds_dir]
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
spec = importlib.util.spec_from_file_location('b07', 'episodes/S01E07-parikshit-seven-days/svg/make-backgrounds.py')
Q7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Q7)
sys.argv = _argv
SVG, INK, GOLD, GOLD_L, GOLD_D = P6.SVG, P6.INK, P6.GOLD, P6.GOLD_L, P6.GOLD_D
OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/props'
BG_OUT = sys.argv[2] if len(sys.argv) > 2 else 'assets/backgrounds'
glow = P6.glow
B, W, H, fy = Q7.B, Q7.W, Q7.H, Q7.fy
EP = 'S02E01-ashwatthama-cursed-to-wander'
DARK = '#1E1420'
NIGHT = '#23263E'


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S02E01 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def elephant():
    rim, cap, capd = '#E07A2E', '#8A2630', GOLD
    body = glow(400, 520, 330, '#E07A2E', o=.05)
    body += f'<path d="M60 640 Q400 610 740 640 L740 660 L60 660Z" fill="{DARK}" opacity=".6" />'
    # legs, stretched out toward the viewer (it lies on its side)
    for x, a in ((230, 18), (320, 8), (470, -6), (560, -16)):
        body += f'<path d="M{x} 560 L{x + 40 * math.sin(math.radians(a)) - 34:.0f} 650 L{x + 40 * math.sin(math.radians(a)) + 34:.0f} 650 L{x + 46} 560Z" fill="{DARK}" stroke="{rim}" stroke-width="3" />'
    # the body, the caparison over it
    body += f'<ellipse cx="380" cy="500" rx="250" ry="140" fill="{DARK}" stroke="{rim}" stroke-width="4" />'
    body += (f'<path d="M210 410 Q380 360 540 410 L560 520 Q380 560 200 520Z" fill="{cap}" opacity=".55" stroke="{INK}" stroke-width="3" />'
             f'<path d="M210 410 Q380 360 540 410 M200 520 Q380 560 560 520" stroke="{capd}" stroke-width="7" opacity=".8" />')
    # head, ear and trunk lying on the ground; tusk
    body += (f'<path d="M600 420 Q700 400 720 480 Q730 540 690 580 Q660 600 640 640 Q620 660 600 640 Q610 600 600 560 Q560 520 580 460Z" fill="{DARK}" stroke="{rim}" stroke-width="4" />'
             f'<path d="M640 630 Q660 660 720 652 Q760 646 770 620" stroke="{DARK}" stroke-width="34" /><path d="M640 630 Q660 660 720 652 Q760 646 770 620" stroke="{rim}" stroke-width="3" opacity=".6" />'
             f'<path d="M620 440 Q560 430 552 500 Q556 560 610 560 Q640 520 630 460Z" fill="#2E2030" stroke="{rim}" stroke-width="3" />'
             f'<path d="M690 560 Q740 590 770 570" stroke="#E8DCC0" stroke-width="12" /><path d="M690 560 Q740 590 770 570" stroke="{INK}" stroke-width="2" />'
             f'<circle cx="672" cy="470" r="5" fill="{rim}" />')
    # the tail, a fallen banner beside it
    body += (f'<path d="M132 500 Q100 530 104 580" stroke="{DARK}" stroke-width="10" />'
             f'<path d="M110 660 L250 300" stroke="{DARK}" stroke-width="10" /><path d="M250 300 L330 326 L262 360Z" fill="{cap}" stroke="{INK}" stroke-width="3" />')
    write('fallen-elephant', body, 'The war elephant named Ashwatthama, fallen on its side in silhouette, its red-and-gold caparison rim-lit by the dusk; a fallen banner beside it (MBh CE 7.164.71-73). No wound.')


def crow(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({sx} {s})"><ellipse cx="0" cy="0" rx="22" ry="15" fill="{DARK}" />'
            f'<circle cx="16" cy="-10" r="10" fill="{DARK}" /><path d="M24 -12 L36 -8 L24 -5Z" fill="#3A3440" />'
            f'<path d="M-20 2 L-36 10 L-20 9Z" fill="{DARK}" /><path d="M14 -12 Q18 -14 21 -11" stroke="#6A6478" stroke-width="2" /></g>')


def banyan():
    random.seed(3)
    body = f'<circle cx="400" cy="380" r="340" fill="#3A4A7A" opacity=".18" />'
    trunk = '#2A2236'
    body += (f'<path d="M340 800 Q350 620 330 520 Q300 460 230 430 M460 800 Q450 620 470 520 Q500 460 580 430 M400 800 L400 450" stroke="{INK}" stroke-width="70" />'
             f'<path d="M340 800 Q350 620 330 520 Q300 460 230 430 M460 800 Q450 620 470 520 Q500 460 580 430 M400 800 L400 450" stroke="{trunk}" stroke-width="62" />')
    for x in (150, 200, 610, 660, 270, 540):   # aerial roots
        body += f'<path d="M{x} 380 Q{x + random.uniform(-14, 14):.0f} 560 {x + random.uniform(-8, 8):.0f} 800" stroke="{trunk}" stroke-width="7" />'
    for cx, cy, r in ((400, 250, 220), (200, 320, 150), (600, 320, 150), (300, 170, 140), (510, 170, 140), (110, 380, 90), (690, 380, 90)):
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#26324E" stroke="{INK}" stroke-width="4" /><circle cx="{cx - r * .3:.0f}" cy="{cy - r * .3:.0f}" r="{r * .55:.0f}" fill="#2E3C5E" />'
    for (x1, y1, x2, y2) in ((150, 400, 650, 400), (200, 300, 600, 300), (260, 220, 540, 220)):   # branches with the sleeping crows
        body += f'<path d="M{x1} {y1} Q400 {y1 + 24} {x2} {y2}" stroke="{trunk}" stroke-width="16" /><path d="M{x1} {y1} Q400 {y1 + 24} {x2} {y2}" stroke="{INK}" stroke-width="2" />'
        n = int((x2 - x1) / 52)
        for k in range(n):
            x = x1 + 30 + k * (x2 - x1 - 60) / max(n - 1, 1)
            t = (x - x1) / (x2 - x1)
            y = (1 - t) ** 2 * y1 + 2 * (1 - t) * t * (y1 + 24) + t * t * y2
            body += crow(x, y - 20, .9 + random.uniform(-.1, .1), flip=random.random() < .4)
    write('banyan-crows', body, 'A banyan at night, its branches lined with sleeping crows (MBh CE 10.1.34-35).')


def owl():
    """Straight-edged wings with separate 'finger' primaries and a pale facial disc, so it never reads as a bat (LEARNINGS)."""
    BR, BRD, BRL, FACE = '#6E5236', '#4A3624', '#9C7A52', '#E8D6B4'
    body = glow(400, 380, 260, '#E8A33A', o=.05)

    def wing(s):
        x = lambda d: 400 + s * d
        out = f'<path d="M{x(40)} 360 L{x(150)} 250 L{x(300)} 220 L{x(300)} 330 L{x(160)} 420 L{x(50)} 440Z" fill="{BR}" stroke="{INK}" stroke-width="4" />'
        for k, (dx, dy) in enumerate(((300, 220), (300, 252), (300, 284), (296, 316))):   # finger primaries, straight
            out += f'<path d="M{x(dx - 6)} {dy + 6} L{x(dx + 70 - k * 8)} {dy - 18 + k * 10} L{x(dx + 66 - k * 8)} {dy + 4 + k * 10} L{x(dx - 6)} {dy + 28}Z" fill="{BRD}" stroke="{INK}" stroke-width="3" />'
        for k in range(4):   # covert bars
            out += f'<path d="M{x(90 + k * 50)} {330 - k * 22} L{x(130 + k * 50)} {380 - k * 26}" stroke="{BRL}" stroke-width="5" />'
        return out
    body += wing(1) + wing(-1)
    body += (f'<ellipse cx="400" cy="430" rx="70" ry="96" fill="{BR}" stroke="{INK}" stroke-width="4" />'
             + ''.join(f'<path d="M{380 + dx} {420 + dy} q6 8 12 0" stroke="{BRL}" stroke-width="3" />' for dx in (-20, 6, 30) for dy in (0, 30, 60))
             + f'<circle cx="400" cy="330" r="66" fill="{BR}" stroke="{INK}" stroke-width="4" />'
             f'<path d="M348 290 L336 248 L374 280 M452 290 L464 248 L426 280" fill="{BR}" stroke="{INK}" stroke-width="3" />'
             f'<path d="M400 300 Q350 290 344 330 Q350 372 400 372 Q450 372 456 330 Q450 290 400 300Z" fill="{FACE}" stroke="{INK}" stroke-width="3" />'
             + ''.join(f'<circle cx="{xx}" cy="328" r="17" fill="#F0B030" stroke="{INK}" stroke-width="3" /><circle cx="{xx}" cy="328" r="8" fill="{INK}" />' for xx in (376, 424))
             + f'<path d="M392 348 L400 368 L408 348Z" fill="#8A6A3A" stroke="{INK}" stroke-width="2" />'
             + ''.join(f'<path d="M{xx} 510 L{xx + d} 570 M{xx} 510 L{xx + d - 18} 562 M{xx} 510 L{xx + d + 18} 562" stroke="#C9A060" stroke-width="6" />' for xx, d in ((380, -6), (420, 6))))
    write('owl', body, 'A great owl swooping down out of the dark, wings spread with straight finger feathers, talons forward, amber eyes (MBh CE 10.1.36-41). No prey shown.')


def lamps():
    body = f'<path d="M40 560 Q400 530 760 560 L760 620 Q400 600 40 620Z" fill="#2A2436" />'
    for k in range(5):
        x = 140 + k * 130
        body += (f'<path d="M{x - 46} 540 Q{x} 580 {x + 46} 540 Q{x + 30} 520 {x} 522 Q{x - 30} 520 {x - 46} 540Z" fill="#A0603A" stroke="{INK}" stroke-width="4" />'
                 f'<path d="M{x - 30} 534 Q{x} 548 {x + 30} 534" stroke="#6A3A22" stroke-width="4" /><path d="M{x + 30} 528 L{x + 40} 518" stroke="{INK}" stroke-width="4" />'
                 f'<circle cx="{x + 40}" cy="516" r="3" fill="#7A2A1A" />'
                 f'<path d="M{x + 40} 510 Q{x + 24} 470 {x + 46} 430 Q{x + 66} 390 {x + 40} 350 Q{x + 22} 320 {x + 36} 290" stroke="#B8B4C4" stroke-width="5" opacity=".55" />')
    write('five-lamps', body, "Five small clay lamps on the ground, just blown out, thin smoke rising: Draupadi's five sons (MBh CE 10.8.44-49), shown only as this.")


def camp():
    random.seed(11)
    defs = B.vgrad('wc-sky', ((0, '#0E1024'), (0.45, '#1E2448'), (0.75, '#3A3458'), (1, '#4A3A50')))
    far = f'<rect width="{W}" height="{H}" fill="url(#wc-sky)" /><circle cx="980" cy="420" r="70" fill="#E8E2C8" /><circle cx="980" cy="420" r="140" fill="#E8E2C8" opacity=".08" />'
    for _ in range(60):
        far += f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(40, 1100):.0f}" r="{random.uniform(1.5, 3.5):.1f}" fill="#F2EEDC" opacity="{random.uniform(.4, .9):.2f}" />'
    far += f'<path d="M0 1400 Q320 1350 660 1390 Q980 1420 {W} 1370 L{W} 1640 L0 1640Z" fill="#2A2640" />'
    mid = ''
    def tent(x, base, w, h, c, cd):
        return (f'<path d="M{x - w / 2:.0f} {base} L{x} {base - h} L{x + w / 2:.0f} {base}Z" fill="{c}" stroke="{INK}" stroke-width="4" />'
                f'<path d="M{x} {base - h} L{x - w * .12:.0f} {base} L{x + w * .12:.0f} {base}Z" fill="{cd}" stroke="{INK}" stroke-width="3" />'
                f'<path d="M{x} {base - h} L{x} {base - h - 40}" stroke="{INK}" stroke-width="6" /><path d="M{x} {base - h - 40} l36 10 l-36 12Z" fill="#7A9AC8" stroke="{INK}" stroke-width="2" />')
    for x in range(40, W, 150):       # far row of tents
        mid += tent(x + random.uniform(-20, 20), 1480, 150, 150, '#4A4660', '#2A2640')
    for x, w in ((120, 300), (480, 260), (820, 320), (1180, 280)):   # near row
        mid += tent(x, 1680, w, 300, '#6A6478', '#3A3448')
    mid += f'<circle cx="640" cy="1650" r="120" fill="#E07A2E" opacity=".12" /><path d="M600 1680 L640 1610 L680 1680Z" fill="#E07A2E" opacity=".5" />'
    ground = f'<path d="M0 1660 Q500 1630 {W} 1660 L{W} {H} L0 {H}Z" fill="#2E2A3A" stroke="{INK}" stroke-width="4" />'
    for _ in range(20):
        x, y = random.uniform(0, W), random.uniform(1760, 2080)
        ground += f'<path d="M{x:.0f} {y:.0f} q-10 -26 -16 -40 M{x:.0f} {y:.0f} q2 -30 4 -44" stroke="#4A4458" stroke-width="4" />'
    B.OUT = BG_OUT
    B.write('war-camp', defs, far, mid, ground, 'the Pandava camp at night: rows of tents with blue pennants, a dim fire, a moon; feet at frame 0.86.')
    p = f'{BG_OUT}/war-camp.svg'
    s = open(p).read().replace('S01E02 | war-camp', 'S02E01 | war-camp').replace('episodes/S01E02-kindama-curses-pandu/svg/make-backgrounds.py', f'episodes/{EP}/svg/make-props.py')
    open(p, 'w').write(s)


if __name__ == '__main__':
    elephant(); banyan(); owl(); lamps(); camp()
