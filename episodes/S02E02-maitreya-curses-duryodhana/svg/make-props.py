"""S02E02 props (reuse before create: the silhouette figure from S01E02's make-props).

pandavas-exile  the five Pandava brothers as grown men walking into the forest (silhouettes, a warm dusk rim), for s02c;
                the library's young-pandavas-group reads as boys.
Run from the repo root:  python3 episodes/S02E02-maitreya-curses-duryodhana/svg/make-props.py [out_dir]
"""
import importlib.util
import os
import sys
import xml.etree.ElementTree as ET

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/props'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s02e02-props']
spec = importlib.util.spec_from_file_location('p12', 'episodes/S01E02-kindama-curses-pandu/svg/make-props.py')
P2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P2)
sys.argv = _argv
SVG = 'http://www.w3.org/2000/svg'
EP = 'S02E02-maitreya-curses-duryodhana'


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S02E02 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    os.makedirs(OUT, exist_ok=True)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def pandavas_exile():
    # grown men: Yudhishthira, Bhima (tallest), Arjuna, the twins; walking left, a little apart
    heights = (440, 470, 445, 420, 420)
    xs = (130, 270, 410, 545, 670)
    body = ''.join(P2.person(x, 740, h, rim='#E07A2E', robe=False, hair='knot', arms='down', stride=-16) for x, h in zip(xs, heights))
    body += f'<ellipse cx="400" cy="746" rx="340" ry="12" fill="{P2.SIL}" opacity="0.25" />'
    write('pandavas-exile', body, 'the five Pandava brothers, grown, walking into exile as silhouettes with a warm rim.')


if __name__ == '__main__':
    pandavas_exile()
