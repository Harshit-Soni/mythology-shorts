"""S03E02 props, drawn in code in the library's flat style. People are library poses as silhouettes (fig()).

trivikrama           the giant form, concept B: a giant shaped of the deep-blue night sky, full of stars (Bhag. 8.20.21-24)
trivikrama-step      one great foot of that sky, striding across the stars (8.20.34)
alms-line            people waiting at Bali's door, hands out (Valmiki 1.28.6: he gave whatever anyone asked)
vibhishana-leaving   next episode: a figure walking away from a dark palace with spires, toward a light
Run from the repo root (after make-cast.py):  python3 episodes/S03E02-bali-three-steps/svg/make-props.py
"""
import importlib.util
import random
import sys
import xml.etree.ElementTree as ET

_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('p31', 'episodes/S03E01-hanuman-never-died/svg/make-props.py')
PR = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PR)
sys.argv = _argv
SVG, INK, GOLD, GOLD_L, GOLD_D = PR.SVG, PR.INK, PR.GOLD, PR.GOLD_L, PR.GOLD_D
OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/props'
fig, glow = PR.fig, PR.glow
EP = 'S03E02-bali-three-steps'
SKY, SKY_RIM = '#1E2C5E', '#9CB8F0'


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S03E02 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def stars_in(x0, x1, y0, y1, n, seed):
    random.seed(seed)
    return ''.join(f'<circle cx="{random.uniform(x0, x1):.0f}" cy="{random.uniform(y0, y1):.0f}" r="{random.choice((2, 3, 3, 4, 5))}" fill="#FFF4D6" />' for _ in range(n))


def trivikrama():
    W, H = 1000, 1300
    b = glow(500, 600, 620, SKY_RIM, 3, .12)
    b += fig('vishnu/blessing.svg', 500, 1290, 0.8, SKY, rim=SKY_RIM)
    b += stars_in(300, 700, 60, 1260, 110, 3)
    b += f'<g opacity="0.85">{stars_in(380, 620, 160, 420, 18, 5)}</g>'
    write('trivikrama', b, 'Trivikrama, the giant form: a four-armed figure shaped of the deep-blue night sky, rimmed in pale light and full of stars.', W, H)


def trivikrama_step():
    W, H = 1100, 800
    b = glow(560, 420, 520, SKY_RIM, 3, .12)
    foot = 'M180 520 Q170 400 300 360 Q520 300 760 330 Q900 350 960 420 Q990 480 930 520 Q760 560 520 560 Q300 570 180 520Z'
    leg = 'M300 380 Q330 160 380 0 L560 0 Q520 180 520 330Z'
    b += f'<path d="{leg}" fill="{SKY}" stroke="{SKY_RIM}" stroke-width="10" /><path d="{foot}" fill="{SKY}" stroke="{SKY_RIM}" stroke-width="10" />'
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8:.0f}" fill="{SKY}" stroke="{SKY_RIM}" stroke-width="7" />' for x, y, r in ((930, 450, 34), (880, 400, 28), (830, 380, 24), (780, 370, 22), (735, 368, 20)))
    b += stars_in(200, 940, 330, 550, 60, 8) + stars_in(320, 540, 10, 360, 30, 9)
    write('trivikrama-step', b, 'One giant foot made of the night sky, rimmed in pale light, full of stars, striding across the heavens.', W, H)


def alms_line():
    W, H = 1000, 800
    b = ''
    people = [('old-brahmin/offering-gold.svg', 0.30), ('kunti/folded-hands.svg', 0.29), ('homa-brahmin/standing-grief.svg', 0.31), ('shamika/gentle.svg', 0.30), ('kunti/standing-sad.svg', 0.28)]
    x = 120
    for k, (p, s) in enumerate(people):
        b += fig(p, x, 760 - (k % 2) * 20, s, '#5E3E2A', rim='#F6C890')
        x += 170
    write('alms-line', b, 'A line of people at the king\'s door, in warm silhouette, facing right toward the giver.', W, H)


def vibhishana_leaving():
    W, H = 1000, 800
    b = ''
    # the dark palace with spires on the left (Lanka), a light on the right
    b += ''.join(f'<path d="M{x - w} 620 L{x - w} {620 - h * .4:.0f} Q{x - w * .8:.0f} {620 - h * .85:.0f} {x} {620 - h} Q{x + w * .8:.0f} {620 - h * .85:.0f} {x + w} {620 - h * .4:.0f} L{x + w} 620Z" fill="#2A1C2E" stroke="{INK}" stroke-width="5" />'
                 for x, h, w in ((90, 360, 60), (200, 480, 80), (320, 400, 64)))
    b += f'<rect x="20" y="600" width="400" height="40" fill="#2A1C2E" stroke="{INK}" stroke-width="5" />'
    b += glow(860, 380, 300, '#FFE6B0', 4, .16)
    b += fig('king/folded-hands.svg', 620, 700, 0.42, '#3A2A3E', rim='#F6C890')
    b += f'<path d="M440 700 L960 700" stroke="#C9A86A" stroke-width="6" opacity="0.6" />'
    write('vibhishana-leaving', b, 'Next episode: a figure walking away from a dark palace with spires, toward a warm light.', W, H)


if __name__ == '__main__':
    trivikrama(); trivikrama_step(); alms_line(); vibhishana_leaving()
