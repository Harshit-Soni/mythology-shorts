"""S02E04 props, all drawn for this episode.

yajna-horse  Yudhishthira's sacrificial horse, walking right: white, a gold-bordered red cloth on its back, a red plume and
             gold trappings (it wanders where it likes, guarded by Arjuna, 14.77.43-46)
naga-mani    the life-giving jewel of the Nagas (*saṁjīvana maṇi*, 14.81.2, 9): a jade-green gem with a soft light
Run from the repo root:  python3 episodes/S02E04-vasus-curse-arjuna/svg/make-props.py [out_dir]
"""
import os
import sys
import xml.etree.ElementTree as ET

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/props'
SVG = 'http://www.w3.org/2000/svg'
EP = 'S02E04-vasus-curse-arjuna'
INK, GOLD, GOLD_D = '#1E1420', '#E8B53A', '#B8862A'
WHITE, SHADE, DEEP = '#F7F3EA', '#DCD3C2', '#B9AE98'


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S02E04 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    os.makedirs(OUT, exist_ok=True)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def leg(x, top, knee_dx, hoof_dx, fill=WHITE):
    return (f'<path d="M{x - 16} {top} L{x + knee_dx - 14} 600 L{x + hoof_dx - 12} 690 L{x + hoof_dx + 14} 690 L{x + knee_dx + 14} 600 L{x + 18} {top}Z" '
            f'fill="{fill}" stroke="{INK}" stroke-width="5" />'
            f'<path d="M{x + hoof_dx - 16} 690 L{x + hoof_dx + 18} 690 L{x + hoof_dx + 16} 712 L{x + hoof_dx - 18} 712Z" fill="#5A4636" stroke="{INK}" stroke-width="4" />')


def yajna_horse():
    body = (
        '<ellipse cx="400" cy="716" rx="250" ry="18" fill="#000000" opacity="0.18" />'
        # far legs (shaded), then the body, then near legs
        + leg(250, 500, -10, 6, SHADE) + leg(520, 500, 16, 30, SHADE)
        + f'<path d="M190 430 Q200 350 300 340 L520 336 Q610 330 640 380 Q660 440 620 500 Q520 540 300 536 Q200 530 190 430Z" fill="{WHITE}" stroke="{INK}" stroke-width="6" />'
        # tail
        + f'<path d="M196 410 Q130 420 120 520 Q150 500 170 470 Q160 520 186 540 Q196 470 214 440Z" fill="{SHADE}" stroke="{INK}" stroke-width="5" />'
        # neck and head, looking forward and a little down
        + f'<path d="M500 370 Q560 250 636 180 L708 214 Q712 320 646 430Z" fill="{WHITE}" stroke="{INK}" stroke-width="6" />'
        + f'<path d="M640 180 Q700 150 750 220 Q770 250 752 270 Q730 276 700 250 Q676 236 660 230Z" fill="{WHITE}" stroke="{INK}" stroke-width="6" />'
        + f'<path d="M652 176 L660 140 L676 172Z" fill="{WHITE}" stroke="{INK}" stroke-width="5" />'
        + f'<circle cx="704" cy="200" r="7" fill="{INK}" /><circle cx="706" cy="198" r="2" fill="#FFFFFF" /><circle cx="752" cy="254" r="4" fill="{INK}" />'
        # mane
        + f'<path d="M636 180 Q570 230 540 300 Q520 340 506 366 Q560 340 586 290 Q614 236 660 196Z" fill="{DEEP}" stroke="{INK}" stroke-width="4" />'
        # trappings: bridle, gold collar, red plume
        + f'<path d="M676 176 Q700 230 744 262" stroke="#B5402E" stroke-width="6" /><path d="M676 176 Q700 230 744 262" stroke="{INK}" stroke-width="1.5" />'
        + f'<path d="M560 336 Q616 372 680 300" stroke="{GOLD}" stroke-width="14" /><path d="M560 336 Q616 372 680 300" stroke="{INK}" stroke-width="2" />'
        + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2" />' for x, y in ((584, 352), (614, 360), (646, 344)))
        + f'<path d="M664 150 Q650 100 676 70 Q690 110 680 150Z" fill="#C9463A" stroke="{INK}" stroke-width="4" />'
        # the sacrificial cloth: red with a gold border and tassels
        + f'<path d="M300 344 L540 340 Q556 420 540 500 L300 506 Q286 420 300 344Z" fill="#B5402E" stroke="{INK}" stroke-width="5" />'
        + f'<path d="M306 358 L534 354 M300 490 L540 486" stroke="{GOLD}" stroke-width="12" /><path d="M306 358 L534 354 M300 490 L540 486" stroke="{INK}" stroke-width="1.5" />'
        + f'<circle cx="420" cy="422" r="30" fill="{GOLD}" stroke="{INK}" stroke-width="4" /><circle cx="420" cy="422" r="14" fill="#B5402E" stroke="{INK}" stroke-width="3" />'
        + ''.join(f'<path d="M{x} 502 L{x} 530" stroke="{GOLD}" stroke-width="6" />' for x in range(312, 540, 32))
        + leg(300, 500, 20, 34) + leg(580, 480, -6, 14))
    write('yajna-horse', body, "a white sacrificial horse walking right, a red and gold cloth on its back, a red plume.")


def naga_mani():
    body = (
        '<circle cx="400" cy="400" r="330" fill="#9CF0C8" opacity="0.14" /><circle cx="400" cy="400" r="230" fill="#9CF0C8" opacity="0.22" />'
        '<circle cx="400" cy="400" r="150" fill="#7FE0B0" opacity="0.35" />'
        f'<path d="M400 250 L520 370 L400 560 L280 370Z" fill="#2FB27E" stroke="{INK}" stroke-width="8" />'
        '<path d="M400 250 L520 370 L400 370Z" fill="#B8FFE0" /><path d="M280 370 L400 370 L400 560Z" fill="#1E8A5E" />'
        f'<path d="M280 370 L520 370 M400 250 L400 560" stroke="{INK}" stroke-width="4" />'
        '<circle cx="360" cy="320" r="16" fill="#FFFFFF" opacity="0.9" />'
        + ''.join(f'<path d="M400 400 L{400 + int(300 * c)} {400 + int(300 * s)}" stroke="#E6FFF2" stroke-width="6" opacity="0.5" />'
                  for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, 0.7), (0.7, -0.7), (-0.7, -0.7))))
    write('naga-mani', body, 'the life-giving jewel of the Nagas: a jade-green gem with a soft light.')


if __name__ == '__main__':
    yajna_horse(); naga_mani()
