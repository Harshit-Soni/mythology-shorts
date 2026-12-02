"""S03E06 background, drawn in code in the library's flat style (reuses the S01E02 / S03E03 / S03E05 helpers).

reed-marsh   a tall clump of reeds (shara, the "arrow-reed") on the bank of a forest stream, trees behind; the twins are a prop
             laid in front of the clump. Bank from 0.76; feet 0.86. layer-front: reeds at the two edges and low tufts in the
             middle, so the bundle (and a kneeling figure's knees) sit among the reeds (frontLayer: true).
Run from the repo root:  python3 episodes/S03E06-kripa-born-in-the-reeds/svg/make-backgrounds.py [out_dir]
"""
import importlib.util
import random
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('b35', 'episodes/S03E05-markandeya-death-could-not-take/svg/make-backgrounds.py')
Q5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Q5)
sys.argv = _argv
B = Q5.B
if len(sys.argv) > 1:
    B.OUT = sys.argv[1]
W, H, INK, fy, GOLD = Q5.W, Q5.H, Q5.INK, Q5.fy, Q5.GOLD
EP = 'S03E06-kripa-born-in-the-reeds'
REED, REED_D, REED_L, TOP = '#8EA65A', '#647E3A', '#B8C77E', '#7A5232'


def finish(bid):
    p = f'{B.OUT}/{bid}.svg'
    s = open(p).read().replace(f'S01E02 | {bid}', f'S03E06 | {bid}').replace('episodes/S01E02-kindama-curses-pandu/svg/make-backgrounds.py', f'episodes/{EP}/svg/make-backgrounds.py')
    open(p, 'w').write(s)


def reed(x, base, h, lean, w=9, c=REED, top=True):
    """One reed: a tall tapering stem bending a little, a cattail-like plume at the top."""
    tx, ty = x + lean, base - h
    s = (f'<path d="M{x - w / 2:.0f} {base:.0f} Q{x + lean * 0.3:.0f} {base - h * 0.5:.0f} {tx:.0f} {ty:.0f} Q{x + lean * 0.3 + w:.0f} {base - h * 0.5:.0f} {x + w / 2:.0f} {base:.0f}Z" fill="{c}" stroke="{INK}" stroke-width="2" />')
    if top:
        s += f'<ellipse cx="{tx:.0f}" cy="{ty + 34:.0f}" rx="10" ry="34" transform="rotate({lean * 0.12:.0f} {tx:.0f} {ty + 34:.0f})" fill="{TOP}" stroke="{INK}" stroke-width="2" />'
    return s


def blade(x, base, h, lean, c=REED_L):
    return f'<path d="M{x - 5} {base:.0f} Q{x + lean * 0.4:.0f} {base - h * 0.6:.0f} {x + lean} {base - h:.0f} Q{x + lean * 0.4 + 4:.0f} {base - h * 0.6:.0f} {x + 5} {base:.0f}Z" fill="{c}" stroke="{INK}" stroke-width="1.5" />'


def reed_marsh():
    random.seed(36)
    defs = B.vgrad('rm-sky', ((0, '#F3D9A4'), (0.45, '#E8E2B8'), (1, '#C9D8A8')))
    defs += B.vgrad('rm-water', ((0, '#8EB8B0'), (1, '#5E8E88')))
    far = f'<rect width="{W}" height="{H}" fill="url(#rm-sky)" />'
    far += f'<circle cx="980" cy="{fy(0.26):.0f}" r="110" fill="#FFF1C8" opacity="0.8" />'
    # the far tree line, two layers of rounded crowns
    for row, (c, y0) in enumerate((('#9AB27A', 0.42), ('#6E8E58', 0.50))):
        far += ''.join(f'<circle cx="{x:.0f}" cy="{fy(y0) + random.uniform(-40, 30):.0f}" r="{random.uniform(90, 150):.0f}" fill="{c}" />' for x in range(-60, W + 120, 140))
        far += f'<rect x="0" y="{fy(y0):.0f}" width="{W}" height="{fy(0.66) - fy(y0):.0f}" fill="{c}" />'
    far += ''.join(f'<rect x="{x}" y="{fy(0.52):.0f}" width="22" height="{fy(0.66) - fy(0.52):.0f}" fill="#4E3A2A" />' for x in (140, 420, 760, 1080))
    # the stream across the middle
    s0, s1 = fy(0.64), fy(0.76)
    mid = (f'<path d="M0 {s0:.0f} Q{W / 2} {s0 - 30:.0f} {W} {s0:.0f} L{W} {s1:.0f} L0 {s1:.0f}Z" fill="url(#rm-water)" />'
           + ''.join(f'<path d="M{x:.0f} {y:.0f} q40 -12 80 0" stroke="#D8ECE4" stroke-width="4" opacity="0.7" />' for x, y in ((random.uniform(0, W - 80), random.uniform(s0 + 20, s1 - 20)) for _ in range(16))))
    # the great reed clump, centre-back (the twins are laid in front of it)
    g = fy(0.80)
    clump = ''.join(reed(random.uniform(380, 920), g + random.uniform(-6, 6), random.uniform(560, 900), random.uniform(-90, 90),
                         w=random.uniform(8, 13), c=random.choice((REED, REED_D, REED))) for _ in range(46))
    clump += ''.join(blade(random.uniform(400, 900), g, random.uniform(160, 320), random.uniform(-80, 80), random.choice((REED_L, REED))) for _ in range(30))
    mid += f'<ellipse cx="650" cy="{g + 10:.0f}" rx="320" ry="40" fill="#5E6A3A" />' + clump
    # side reeds further back on the far bank
    mid += ''.join(reed(x, s0 + 10, random.uniform(200, 340), random.uniform(-40, 40), w=7, c=REED_D) for x in list(range(20, 330, 34)) + list(range(980, 1290, 34)))
    # the near bank: mud and grass, feet 0.86
    ground = (f'<path d="M0 {fy(0.76):.0f} Q{W / 2} {fy(0.74):.0f} {W} {fy(0.76):.0f} L{W} {H} L0 {H}Z" fill="#8E7A52" />'
              f'<path d="M0 {fy(0.76):.0f} Q{W / 2} {fy(0.74):.0f} {W} {fy(0.76):.0f}" stroke="#6E5A3A" stroke-width="6" />'
              + ''.join(f'<ellipse cx="{random.uniform(0, W):.0f}" cy="{random.uniform(fy(0.80), H - 30):.0f}" rx="{random.uniform(30, 80):.0f}" ry="8" fill="#7A6644" />' for _ in range(16))
              + ''.join(blade(random.uniform(0, W), random.uniform(fy(0.84), H - 20), random.uniform(40, 90), random.uniform(-20, 20), random.choice((REED, REED_L, REED_D))) for _ in range(60)))
    B.write('reed-marsh', defs, far, mid, ground, 'A tall clump of reeds on the bank of a forest stream at dawn, trees behind; the twins are a prop in front of the clump. Bank from 0.76; feet 0.86. layer-front: edge reeds and low tufts (frontLayer: true).')
    finish('reed-marsh')
    # layer-front: tall reeds at both edges, and low tufts across the middle near 0.82-0.84
    front = ('<g id="layer-front">'
             + ''.join(reed(x, H + 10, random.uniform(700, 1100), random.uniform(-60, 60), w=12, c=random.choice((REED, REED_D))) for x in list(range(-10, 170, 26)) + list(range(1130, 1320, 26)))
             + ''.join(blade(random.uniform(330, 970), fy(0.845) + random.uniform(-6, 10), random.uniform(60, 120), random.uniform(-30, 30), random.choice((REED, REED_L))) for _ in range(40))
             + '</g>')
    p = f'{B.OUT}/reed-marsh.svg'
    svg = open(p).read()
    i = svg.rindex('</g></svg>')
    open(p, 'w').write(svg[:i] + front + svg[i:])


if __name__ == '__main__':
    reed_marsh()
