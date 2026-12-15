"""S02E05 props, all drawn for this episode.

three-lamps        three small clay lamps burning on the ground at night: Sharmishtha's three sons (1.78.10), shown only as this
three-brothers     three princes in dark silhouette, seen from behind, walking away: the sons who refused (1.79.8-23)
two-families-tree  a folk-art family vine on parchment: a crowned medallion at the root (Yayati) splitting into two branches,
                   one ending in a peacock-feather medallion (Yadu's line, the Yadavas, Krishna's), one in a crown-and-bow
                   medallion (Puru's line, the Kurus) (1.80.26-27). No lettering.
Run from the repo root:  python3 episodes/S02E05-yayati-cursed-with-old-age/svg/make-props.py [out_dir]
"""
import os
import sys
import xml.etree.ElementTree as ET

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/props'
SVG = 'http://www.w3.org/2000/svg'
EP = 'S02E05-yayati-cursed-with-old-age'
INK, GOLD, GOLD_D = '#1E1420', '#E8B53A', '#B8862A'


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S02E05 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    os.makedirs(OUT, exist_ok=True)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def lamp(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<circle cx="0" cy="-60" r="120" fill="#FFCF7A" opacity="0.18" /><circle cx="0" cy="-60" r="70" fill="#FFD98A" opacity="0.28" />'
            f'<path d="M-90 0 Q0 60 90 0 L74 26 Q0 70 -74 26Z" fill="#B4683A" stroke="{INK}" stroke-width="5" /><ellipse cx="0" cy="0" rx="90" ry="20" fill="#8A4A26" stroke="{INK}" stroke-width="5" />'
            f'<path d="M0 -4 Q-38 -50 0 -120 Q40 -52 0 -4Z" fill="#F29A3A" stroke="{INK}" stroke-width="3" /><path d="M0 -10 Q-18 -42 0 -84 Q20 -42 0 -10Z" fill="#FFE6A0" /></g>')


def three_lamps():
    body = '<ellipse cx="400" cy="560" rx="330" ry="40" fill="#FFD98A" opacity="0.12" />' + lamp(210, 540, 0.85) + lamp(400, 520, 1.0) + lamp(590, 540, 0.85)
    write('three-lamps', body, 'three small clay lamps burning on the ground at night.')


def walker(x, s):
    """A prince seen from behind, walking away: crown, shoulders, a dhoti, one foot lifted."""
    return (f'<g transform="translate({x} 720) scale({s})" fill="#2A1E2A" stroke="#3E2E3E" stroke-width="3">'
            '<path d="M-26 -560 L-20 -600 L-8 -580 L0 -612 L8 -580 L20 -600 L26 -560Z" />'
            '<ellipse cx="0" cy="-530" rx="40" ry="46" />'
            '<path d="M-90 -470 Q0 -500 90 -470 L80 -300 Q0 -280 -80 -300Z" />'
            '<path d="M-100 -460 Q-120 -380 -110 -300 L-90 -300 Q-96 -380 -76 -450Z" /><path d="M100 -460 Q120 -380 110 -300 L90 -300 Q96 -380 76 -450Z" />'
            '<path d="M-84 -300 Q0 -286 84 -300 L96 -120 Q40 -100 10 -120 L0 -150 L-10 -120 Q-40 -100 -96 -120Z" />'
            '<path d="M-70 -120 L-60 0 L-30 0 L-30 -120Z" /><path d="M30 -120 L46 -30 L74 -36 L60 -120Z" /></g>')


def three_brothers():
    body = ('<ellipse cx="400" cy="724" rx="330" ry="22" fill="#000000" opacity="0.2" />'
            + walker(170, 0.92) + walker(410, 1.0) + walker(640, 0.88))
    write('three-brothers', body, 'three princes in dark silhouette, from behind, walking away.')


def medallion(x, y, r, inner):
    return (f'<circle cx="{x}" cy="{y}" r="{r + 10}" fill="{GOLD}" stroke="{INK}" stroke-width="4" />'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F6ECD4" stroke="{INK}" stroke-width="3" />'
            f'<g transform="translate({x} {y})">{inner}</g>')


CROWN_IN = (f'<path d="M-40 20 L-36 -20 L-18 -4 L0 -34 L18 -4 L36 -20 L40 20Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" />'
            f'<circle cx="0" cy="2" r="6" fill="#C9463A" />')
PEACOCK = (f'<path d="M0 46 Q-6 0 0 -40" stroke="#2E6B4F" stroke-width="5" fill="none" />'
           '<ellipse cx="0" cy="-30" rx="26" ry="34" fill="#2F7A9A" stroke="#1E1420" stroke-width="3" />'
           '<ellipse cx="0" cy="-26" rx="15" ry="20" fill="#3FA06A" /><ellipse cx="0" cy="-22" rx="8" ry="11" fill="#1E3A8A" />'
           '<circle cx="0" cy="-20" r="4" fill="#E8B53A" />')
CROWN_BOW = (f'<path d="M-44 40 Q-60 -10 -34 -50" stroke="#7A4A2A" stroke-width="6" fill="none" /><path d="M-44 40 L-34 -50" stroke="{INK}" stroke-width="1.5" />'
             f'<path d="M-24 22 L-20 -10 L-6 2 L6 -24 L18 2 L32 -10 L36 22Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" />'
             f'<circle cx="6" cy="6" r="5" fill="#C9463A" />')


def leaf(x, y, rot, c='#4E8A4A'):
    return f'<path d="M{x} {y} q14 -26 30 -8 q-14 22 -30 8Z" fill="{c}" stroke="{INK}" stroke-width="2" transform="rotate({rot} {x} {y})" />'


def two_families_tree():
    vine = ('<path d="M400 700 Q400 560 400 470 Q380 360 230 260 Q170 210 170 150" stroke="#6A4A2A" stroke-width="16" fill="none" />'
            '<path d="M400 470 Q420 360 570 260 Q630 210 630 150" stroke="#6A4A2A" stroke-width="16" fill="none" />'
            '<path d="M400 700 Q400 560 400 470 Q380 360 230 260 Q170 210 170 150" stroke="#8A6A3A" stroke-width="6" fill="none" />'
            '<path d="M400 470 Q420 360 570 260 Q630 210 630 150" stroke="#8A6A3A" stroke-width="6" fill="none" />')
    leaves = ''.join(leaf(x, y, r) for x, y, r in ((392, 620, -40), (408, 560, 140), (330, 390, -20), (280, 320, 160), (205, 230, -60),
                                                   (470, 390, 200), (520, 320, 20), (600, 230, 240), (360, 430, 120), (440, 430, 60)))
    body = ('<rect x="40" y="30" width="720" height="740" rx="24" fill="#F2E4C4" stroke="#B8862A" stroke-width="6" />'
            '<rect x="62" y="52" width="676" height="696" rx="16" fill="none" stroke="#D8C49A" stroke-width="3" stroke-dasharray="10 8" />'
            + vine + leaves
            + medallion(400, 680, 56, CROWN_IN)
            + medallion(170, 130, 70, PEACOCK)
            + medallion(630, 130, 70, CROWN_BOW))
    write('two-families-tree', body, "a folk-art family vine on parchment: a crowned medallion at the root splitting into two branches, a peacock-feather medallion (Yadu's line) and a crown-and-bow medallion (Puru's line).")


if __name__ == '__main__':
    three_lamps(); three_brothers(); two_families_tree()
