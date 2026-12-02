"""S03E05 props, drawn in code in the library's flat style. People are library poses as silhouettes (fig()).

shiva-linga        a stone Shiva linga on its pitha (base, spout to the right), ash lines and a bilva-leaf offering: shown with respect
choice-paths       two paths of light: a long, dim one, and a short, bright one (Mrikandu's choice, in the temple tradition)
yamaduta-shadows   Death's messengers: three dark, faceless figures, held back
yama-buffalo       Yama's buffalo mount, dark, with a bell (faces right)
noose-loop         the gold noose, a loop thrown around the boy and the linga
banyan-on-water    the great banyan alone on the endless water (MBh 3.186.81), its wide branch empty (the child is a character)
world-within       the whole world seen inside the child: rivers, cities, mountains in a glowing circle (3.186.92-93)
kripa-silhouette   next episode: an old warrior-teacher with a bow, in silhouette
Run from the repo root (after make-cast.py):  python3 episodes/S03E05-markandeya-death-could-not-take/svg/make-props.py [out_dir]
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
EP = 'S03E05-markandeya-death-could-not-take'
DARK = '#1E1420'


def write(pid, body, desc, w=800, h=800):
    svg = (f'<svg xmlns="{SVG}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<desc>S03E05 | {pid} | {desc} Made by episodes/{EP}/svg/make-props.py.</desc>{body}</svg>')
    ET.fromstring(svg)
    open(f'{OUT}/{pid}.svg', 'w').write(svg)
    print('wrote', f'{OUT}/{pid}.svg')


def linga():
    body = (f'<ellipse cx="400" cy="690" rx="290" ry="26" fill="#000" opacity="0.16" />'
            f'<path d="M150 600 Q400 560 650 600 L650 660 Q400 700 150 660Z" fill="#5E5A66" stroke="{INK}" stroke-width="7" />'      # the pitha base
            f'<path d="M650 610 L760 628 Q776 640 760 652 L650 650Z" fill="#5E5A66" stroke="{INK}" stroke-width="7" />'            # the spout
            f'<path d="M190 560 Q400 520 610 560 L610 610 Q400 650 190 610Z" fill="#6E6A76" stroke="{INK}" stroke-width="7" />'
            f'<path d="M300 570 L300 330 Q300 220 400 220 Q500 220 500 330 L500 570Z" fill="#4A4652" stroke="{INK}" stroke-width="8" />'   # the linga
            f'<path d="M318 330 Q330 250 400 240" stroke="#6E6A76" stroke-width="10" />'
            + ''.join(f'<path d="M322 {y} L478 {y}" stroke="#E8E4DA" stroke-width="9" />' for y in (330, 352, 374))                    # three ash lines
            + f'<circle cx="400" cy="400" r="12" fill="#C9463A" stroke="{INK}" stroke-width="3" />'
            + ''.join(f'<path d="M{x} 228 q-26 -40 0 -66 q26 26 0 66Z" fill="#4E8A3E" stroke="{INK}" stroke-width="3" transform="rotate({a} 400 230)" />' for x, a in ((400, -30), (400, 0), (400, 30))))   # a bilva leaf
    write('shiva-linga', body, 'A stone Shiva linga on its pitha base (spout to the right), with three ash lines and a bilva-leaf offering. Shown with respect.')


def choice_paths():
    body = (glow(400, 400, 360, GOLD_L, o=.05)
            + f'<path d="M260 760 Q220 520 300 300 Q360 140 300 20" stroke="#7A7E8E" stroke-width="44" opacity="0.5" />'
            + f'<path d="M260 760 Q220 520 300 300 Q360 140 300 20" stroke="#A8ACBA" stroke-width="12" opacity="0.5" stroke-dasharray="2 30" />'
            + f'<path d="M520 760 Q560 640 540 540" stroke="{GOLD}" stroke-width="54" />'
            + f'<path d="M520 760 Q560 640 540 540" stroke="#FFF4D6" stroke-width="16" />'
            + glow(540, 520, 120, GOLD_L, n=5, o=.15) + f'<circle cx="540" cy="520" r="30" fill="#FFF4D6" stroke="{GOLD}" stroke-width="6" />')
    write('choice-paths', body, 'Two paths of light: a long, dim, grey one (a long life without virtue) and a short, bright gold one (a good son with sixteen years).')


def yamadutas():
    body = glow(400, 420, 330, '#3A2A4A', o=.1)
    for x, s in ((230, .34), (410, .38), (590, .34)):
        body += f'<g opacity="0.85">' + fig('guard/pointing.svg', x, 760, s, '#241A2E') + '</g>'
    write('yamaduta-shadows', body, "Death's messengers (yamadutas): three dark, faceless figures with spears, facing left, held back. No glowing eyes: messengers, not demons.")


def buffalo():
    c, c2 = '#2E2A30', '#3E3A40'
    legs = ''.join(f'<path d="M{x} 520 L{x + dx} 680" stroke="{INK}" stroke-width="44" /><path d="M{x} 520 L{x + dx} 680" stroke="{c2}" stroke-width="34" />' for x, dx in ((230, -6), (290, 6), (470, -4), (530, 8)))
    body = (f'<ellipse cx="400" cy="690" rx="290" ry="22" fill="#000" opacity="0.16" />{legs}'
            f'<path d="M170 470 Q180 360 320 340 L520 340 Q610 350 620 440 Q620 540 520 550 L250 550 Q170 540 170 470Z" fill="{c}" stroke="{INK}" stroke-width="7" />'
            f'<path d="M560 380 Q620 330 690 360 Q720 400 700 450 Q660 480 600 470 Z" fill="{c2}" stroke="{INK}" stroke-width="6" />'
            f'<path d="M600 360 Q540 290 560 250 Q600 300 640 340Z M680 356 Q740 290 720 250 Q700 300 666 340Z" fill="#E8DCC0" stroke="{INK}" stroke-width="5" />'   # horns
            f'<circle cx="676" cy="400" r="7" fill="#C9463A" /><path d="M690 440 Q700 452 690 462" stroke="{INK}" stroke-width="4" />'
            f'<path d="M560 470 Q580 520 560 540" stroke="{GOLD}" stroke-width="8" /><circle cx="560" cy="552" r="16" fill="{GOLD}" stroke="{INK}" stroke-width="4" />'   # the bell
            f'<path d="M260 360 Q400 330 520 360 L520 420 Q400 400 260 420Z" fill="#8E1E2A" stroke="{INK}" stroke-width="4" /><path d="M262 412 L518 412" stroke="{GOLD}" stroke-width="6" />'
            f'<path d="M170 460 Q130 480 140 540" stroke="{INK}" stroke-width="12" />')
    write('yama-buffalo', body, "Yama's buffalo mount: dark, with curved horns, a red-and-gold saddle cloth and a bell. Faces right (props can't flip).")


def noose():
    body = (f'<ellipse cx="400" cy="420" rx="300" ry="220" stroke="{INK}" stroke-width="26" /><ellipse cx="400" cy="420" rx="300" ry="220" stroke="#C9A24A" stroke-width="16" />'
            f'<ellipse cx="400" cy="420" rx="300" ry="220" stroke="#F2D27A" stroke-width="4" stroke-dasharray="20 18" />'
            f'<path d="M680 330 Q760 220 790 60" stroke="{INK}" stroke-width="26" /><path d="M680 330 Q760 220 790 60" stroke="#C9A24A" stroke-width="16" />'
            f'<path d="M660 300 L700 280 L700 340 L660 360Z" fill="{GOLD}" stroke="{INK}" stroke-width="5" />')
    write('noose-loop', body, "Yama's gold noose (pasha), a loop thrown wide enough to circle the boy and the linga together, its rope running up to the right.")


def banyan():
    random.seed(31)
    trunk = '#5A4030'
    roots = ''.join(f'<path d="M{x} 360 Q{x + random.randint(-20, 20)} 520 {x + random.randint(-10, 10)} 640" stroke="{trunk}" stroke-width="{random.choice((8, 10, 12))}" />' for x in range(160, 660, 46))
    canopy = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="5" />'
                     for x, y, rx, ry, f in ((400, 170, 300, 120, '#2E5A3A'), (220, 220, 170, 90, '#3A6A44'), (580, 220, 170, 90, '#3A6A44'), (400, 110, 200, 80, '#4A7A50')))
    body = (glow(400, 400, 380, '#9CC8FF', o=.05) + canopy
            + f'<path d="M340 640 Q350 470 380 300 L420 300 Q450 470 460 640Z" fill="{trunk}" stroke="{INK}" stroke-width="6" />'
            + f'<path d="M90 320 Q400 290 720 320 L720 350 Q400 330 90 350Z" fill="{trunk}" stroke="{INK}" stroke-width="5" />'      # the wide branch
            + roots
            + ''.join(f'<path d="M{x} 640 q40 -16 80 0 q40 16 80 0" stroke="#5A7AA0" stroke-width="6" />' for x in range(60, 740, 160)))
    write('banyan-on-water', body, 'The great banyan (nyagrodha) standing alone on the endless water at the end of the world, its wide branch level (MBh CE 3.186.81-82). The child is a separate character.')


def world_within():
    random.seed(32)
    body = glow(400, 400, 380, GOLD_L, n=5, o=.1) + f'<circle cx="400" cy="400" r="300" fill="#2A3A5E" stroke="{GOLD}" stroke-width="10" />'
    inner = (f'<path d="M100 520 Q300 460 420 520 Q560 590 700 540 L700 700 L100 700Z" fill="#6E9A4E" />'
             f'<path d="M100 420 Q260 380 400 430 Q560 480 700 420 L700 540 Q560 590 420 520 Q300 460 100 520Z" fill="#8AB060" />'
             + ''.join(f'<path d="M{x - 40} {y} L{x} {y - 70} L{x + 40} {y}Z" fill="#8A7E72" stroke="{INK}" stroke-width="3" /><path d="M{x - 14} {y - 46} L{x} {y - 70} L{x + 14} {y - 46}Z" fill="#FFFFFF" />' for x, y in ((240, 420), (300, 410), (520, 440), (580, 430)))
             + f'<path d="M180 600 Q300 560 400 600 Q500 640 640 590" stroke="#7FB4D8" stroke-width="16" /><path d="M260 700 Q330 640 420 660" stroke="#7FB4D8" stroke-width="10" />'   # rivers
             + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#E8DCC0" stroke="{INK}" stroke-width="2" /><path d="M{x - 3} {y} L{x + w / 2:.0f} {y - 12} L{x + w + 3} {y}Z" fill="#C9463A" />'
                       for x, y, w, h in ((300, 520, 30, 26), (336, 514, 22, 32), (480, 560, 28, 24), (512, 552, 22, 30), (220, 640, 26, 22)))
             + ''.join(f'<circle cx="{random.uniform(130, 670):.0f}" cy="{random.uniform(130, 360):.0f}" r="{random.choice((2, 3, 4))}" fill="#FFF4D6" />' for _ in range(40))
             + f'<circle cx="560" cy="220" r="40" fill="#FFE6B0" /><circle cx="250" cy="200" r="26" fill="#E8E4DA" />')                  # sun and moon
    body += f'<clipPath id="ww"><circle cx="400" cy="400" r="294" /></clipPath><g clip-path="url(#ww)">{inner}</g>'
    write('world-within', body, 'The whole world inside the child: mountains, rivers, towns, sun, moon and stars in a gold-rimmed circle (MBh CE 3.186.92-93).')


def kripa():
    body = fig('drona/refusing.svg', 400, 760, .44, DARK)
    body += (f'<path d="M560 160 Q690 380 560 620" stroke="{DARK}" stroke-width="16" /><path d="M560 160 L560 620" stroke="{DARK}" stroke-width="3" />'
             + glow(400, 400, 360, '#E07A2E', o=.05))
    write('kripa-silhouette', body, 'Next episode: Kripa, the old warrior-teacher, in silhouette with a bow.')


if __name__ == '__main__':
    linga(); choice_paths(); yamadutas(); buffalo(); noose(); banyan(); world_within(); kripa()
