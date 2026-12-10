"""S02E03 props, all drawn for this episode.

river-lamp     a small clay lamp on a leaf, afloat, its light on the water (a son given to the river; never a baby)
seven-and-one  seven bright lights in an arc, one small dim light below: seven Vasus freed, the thief left on earth
arrow-wall     a fence of arrows standing across the river: the young Bhishma's skill
flower-rain    flowers falling from the sky (the gods name him Bhishma)
Run from the repo root:  python3 episodes/S02E03-vasus-cursed-to-be-born/svg/make-props.py [out_dir]
"""
import math
import os
import random
import sys
import xml.etree.ElementTree as ET

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/props'
SVG = 'http://www.w3.org/2000/svg'
EP = 'S02E03-vasus-cursed-to-be-born'
INK, GOLD = '#1E1420', '#E8B53A'


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S02E03 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    os.makedirs(OUT, exist_ok=True)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def light(x, y, r, c='#FFE9A8', core='#FFFFFF', o=0.30):
    return (f'<circle cx="{x}" cy="{y}" r="{r * 2.4:.0f}" fill="{c}" opacity="{o * 0.6:.2f}" /><circle cx="{x}" cy="{y}" r="{r * 1.5:.0f}" fill="{c}" opacity="{o:.2f}" />'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" /><circle cx="{x}" cy="{y}" r="{r * 0.5:.0f}" fill="{core}" />')


def river_lamp():
    body = (
        ''.join(f'<ellipse cx="400" cy="{560 + k * 40}" rx="{150 - k * 25}" ry="10" fill="#FFD98A" opacity="{0.32 - k * 0.07:.2f}" />' for k in range(4))
        + '<circle cx="400" cy="430" r="190" fill="#FFCF7A" opacity="0.16" /><circle cx="400" cy="430" r="110" fill="#FFD98A" opacity="0.22" />'
        + f'<path d="M230 520 Q400 600 570 520 Q520 560 400 566 Q280 560 230 520Z" fill="#3E6A3A" stroke="{INK}" stroke-width="5" /><path d="M250 526 Q400 560 550 526" stroke="#5E8A4A" stroke-width="4" fill="none" />'
        + f'<path d="M310 480 Q400 545 490 480 L474 506 Q400 552 326 506Z" fill="#B4683A" stroke="{INK}" stroke-width="5" /><ellipse cx="400" cy="480" rx="92" ry="20" fill="#8A4A26" stroke="{INK}" stroke-width="5" />'
        + f'<path d="M400 476 Q362 430 400 360 Q440 428 400 476Z" fill="#F29A3A" stroke="{INK}" stroke-width="3" /><path d="M400 470 Q382 438 400 396 Q420 438 400 470Z" fill="#FFE6A0" />')
    write('river-lamp', body, 'a small clay lamp on a leaf, afloat on a dark river.')


def seven_and_one():
    body = '<circle cx="400" cy="400" r="360" fill="#FFE9A8" opacity="0.08" />'
    for k in range(7):
        a = math.pi * (1.0 + k / 6)          # an arc across the top
        body += light(400 + 290 * math.cos(a), 400 + 250 * math.sin(a), 30, o=0.34)
    body += light(400, 520, 34, c='#E0843A', core='#FFD9A0', o=0.22)      # the thief: lower, redder, left behind
    write('seven-and-one', body, 'seven bright lights in an arc above one small dim light.')


def arrow_wall():
    random.seed(4)
    body = ''
    for k in range(15):
        x = 70 + k * 46 + random.randint(-6, 6); top = 180 + random.randint(-40, 40); lean = random.randint(-14, 14)
        body += (f'<path d="M{x} 660 L{x + lean} {top}" stroke="{INK}" stroke-width="13" /><path d="M{x} 660 L{x + lean} {top}" stroke="#A87A48" stroke-width="7" />'
                 f'<path d="M{x + lean - 10} {top - 6} L{x + lean - 18} {top + 46} L{x + lean} {top + 22} L{x + lean + 18} {top + 46} L{x + lean + 10} {top - 6}Z" fill="#E8E2D0" stroke="{INK}" stroke-width="3" />')
    body += ''.join(f'<ellipse cx="{70 + k * 46}" cy="660" rx="26" ry="6" stroke="#D6ECF4" stroke-width="3" fill="none" opacity="0.8" />' for k in range(15))   # ripples where they stand in the water
    write('arrow-wall', body, 'a fence of arrows standing across a calm river.')


def flower_rain():
    random.seed(9)
    cols = (('#F2A541', '#DD8A2A'), ('#FFF4E0', '#E8D6B4'), ('#F27A8A', '#D4566A'))
    body = ''
    for k in range(26):
        x, y, s, rot = random.randint(30, 770), random.randint(20, 780), random.uniform(14, 26), random.randint(0, 90)
        c, d = random.choice(cols)
        body += (f'<g transform="translate({x} {y}) rotate({rot})">'
                 + ''.join(f'<ellipse cx="0" cy="{-s * 0.7:.0f}" rx="{s * 0.42:.0f}" ry="{s * 0.62:.0f}" fill="{c}" stroke="{INK}" stroke-width="2" transform="rotate({p * 72})" />' for p in range(5))
                 + f'<circle cx="0" cy="0" r="{s * 0.32:.0f}" fill="{d}" stroke="{INK}" stroke-width="2" /></g>')
    write('flower-rain', body, 'marigolds and white and pink flowers falling from the sky.')


if __name__ == '__main__':
    river_lamp(); seven_and_one(); arrow_wall(); flower_rain()
