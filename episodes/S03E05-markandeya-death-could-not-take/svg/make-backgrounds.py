"""S03E05 backgrounds, drawn in code in the library's flat style (reuses the S01E02 / S03E02 / S03E03 helpers).

shiva-shrine   a small stone shrine at night: a carved doorway, oil lamps, a stone floor; the linga is a prop (so the noose
               and the light can act on it). Floor from 0.78; feet 0.84.
gopuram        a Dravidian temple tower (gopuram) at dusk, tiered with figures and a barrel-vault crown, a flagstaff,
               a courtyard; the frame for "the temple tradition of Tamil Nadu". Feet 0.86.
pralaya-ocean  the end of the world: one endless dark sea under a storm sky, no land anywhere. No ground; the water line ~0.60.
Run from the repo root:  python3 episodes/S03E05-markandeya-death-could-not-take/svg/make-backgrounds.py [out_dir]
"""
import importlib.util
import random
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('b33', 'episodes/S03E03-vibhishana-chose-dharma/svg/make-backgrounds.py')
Q3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Q3)
sys.argv = _argv
B = Q3.B
if len(sys.argv) > 1:
    B.OUT = sys.argv[1]
W, H, INK, fy, GOLD, GOLD_L, GOLD_D = Q3.W, Q3.H, Q3.INK, Q3.fy, Q3.GOLD, Q3.GOLD_L, Q3.GOLD_D
lamp = Q3.lamp
EP = 'S03E05-markandeya-death-could-not-take'


def finish(bid):
    p = f'{B.OUT}/{bid}.svg'
    s = open(p).read().replace(f'S01E02 | {bid}', f'S03E05 | {bid}').replace('episodes/S01E02-kindama-curses-pandu/svg/make-backgrounds.py', f'episodes/{EP}/svg/make-backgrounds.py')
    open(p, 'w').write(s)


STONE, STONE_D, STONE_L = '#6E6A72', '#4E4A54', '#8E8A92'


def shiva_shrine():
    random.seed(21)
    defs = B.vgrad('ss-wall', ((0, '#24202E'), (0.6, '#3A3440'), (1, '#4A4248')))
    far = f'<rect width="{W}" height="{H}" fill="url(#ss-wall)" />'
    # stone blocks on the back wall
    far += ''.join(f'<rect x="{x + (row % 2) * 60}" y="{fy(0.06) + row * 90:.0f}" width="118" height="84" fill="#3A3440" stroke="#2A2632" stroke-width="4" />'
                   for row in range(0, 9) for x in range(-60, W, 120))
    # the carved inner doorway behind where the linga stands, glowing warm from within
    mid = (f'<path d="M388 {fy(0.78):.0f} L388 {fy(0.30):.0f} Q648 {fy(0.12):.0f} 908 {fy(0.30):.0f} L908 {fy(0.78):.0f}Z" fill="#5A3A2A" stroke="{INK}" stroke-width="6" />'
           f'<path d="M430 {fy(0.78):.0f} L430 {fy(0.32):.0f} Q648 {fy(0.17):.0f} 866 {fy(0.32):.0f} L866 {fy(0.78):.0f}Z" fill="#7A4A2A" />'
           f'<ellipse cx="648" cy="{fy(0.58):.0f}" rx="230" ry="300" fill="#FFB25A" opacity="0.18" />'
           + ''.join(f'<path d="M{x} {fy(0.78):.0f} L{x} {fy(0.30):.0f}" stroke="{STONE_L}" stroke-width="44" /><path d="M{x} {fy(0.78):.0f} L{x} {fy(0.30):.0f}" stroke="{INK}" stroke-width="3" stroke-dasharray="3 90" />' for x in (388, 908))
           + f'<path d="M370 {fy(0.30):.0f} Q648 {fy(0.10):.0f} 926 {fy(0.30):.0f}" stroke="{STONE_L}" stroke-width="30" />'
           + ''.join(f'<circle cx="{648 + dx}" cy="{fy(0.20) + abs(dx) * 0.3:.0f}" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="2" />' for dx in range(-220, 240, 55))
           # two pillars at the sides, oil lamps on stands
           + ''.join(f'<rect x="{x - 60}" y="{fy(0.10):.0f}" width="120" height="{fy(0.78) - fy(0.10):.0f}" fill="{STONE}" stroke="{INK}" stroke-width="6" />'
                     f'<rect x="{x - 74}" y="{fy(0.10):.0f}" width="148" height="40" fill="{STONE_L}" stroke="{INK}" stroke-width="5" />'
                     + ''.join(f'<rect x="{x - 66}" y="{fy(0.18) + k * 260:.0f}" width="132" height="30" fill="{STONE_L}" stroke="{INK}" stroke-width="4" />' for k in range(0, 5))
                     for x in (110, 1186))
           + lamp(250, fy(0.62)) + lamp(1046, fy(0.62)))
    g = fy(0.78)
    ground = (f'<path d="M0 {g:.0f} L{W} {g:.0f} L{W} {H} L0 {H}Z" fill="#4A4248" />'
              + f'<path d="M0 {g:.0f} L{W} {g:.0f}" stroke="{STONE_L}" stroke-width="8" />'
              + ''.join(f'<path d="M{x} {g + 30:.0f} L{x + (x - 648) * .5:.0f} {H}" stroke="#3A343E" stroke-width="5" />' for x in range(-200, 1500, 150))
              + ''.join(f'<path d="M0 {g + d:.0f} L{W} {g + d:.0f}" stroke="#3A343E" stroke-width="4" />' for d in (80, 190, 330))
              + f'<ellipse cx="648" cy="{g + 90:.0f}" rx="320" ry="40" fill="#FFB25A" opacity="0.12" />')
    B.write('shiva-shrine', defs, far, mid, ground, 'A small stone Shiva shrine at night: a carved, warm-lit inner doorway, stone pillars, oil lamps; the linga is a prop. Floor from 0.78; feet 0.84.')
    finish('shiva-shrine')


def tier(cx, base, w, h, fill, line=INK):
    """One storey of a gopuram: a band of niches with small figures and a cornice."""
    s = f'<path d="M{cx - w} {base:.0f} L{cx - w * 0.92:.0f} {base - h:.0f} L{cx + w * 0.92:.0f} {base - h:.0f} L{cx + w} {base:.0f}Z" fill="{fill}" stroke="{line}" stroke-width="5" />'
    s += f'<path d="M{cx - w * 0.96:.0f} {base - h:.0f} L{cx + w * 0.96:.0f} {base - h:.0f}" stroke="{line}" stroke-width="12" />'
    n = max(3, int(w / 60))
    for k in range(n):
        x = cx - w * 0.8 + k * (w * 1.6 / (n - 1))
        s += (f'<path d="M{x - 18:.0f} {base - 10:.0f} L{x - 18:.0f} {base - h * 0.62:.0f} Q{x:.0f} {base - h * 0.85:.0f} {x + 18:.0f} {base - h * 0.62:.0f} L{x + 18:.0f} {base - 10:.0f}Z" fill="#8A6A4A" stroke="{line}" stroke-width="3" />'
              f'<circle cx="{x:.0f}" cy="{base - h * 0.5:.0f}" r="7" fill="#E8C890" /><path d="M{x:.0f} {base - h * 0.44:.0f} L{x:.0f} {base - h * 0.2:.0f}" stroke="#E8C890" stroke-width="8" />')
    return s


def gopuram():
    random.seed(22)
    defs = B.vgrad('gp-sky', ((0, '#3A2E5E'), (0.45, '#B8587A'), (0.75, '#F2A05A'), (1, '#F6C47A')))
    far = f'<rect width="{W}" height="{H}" fill="url(#gp-sky)" />'
    far += ''.join(f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(30, fy(0.25)):.0f}" r="{random.choice((2, 3))}" fill="#FFF4D6" opacity="0.7" />' for _ in range(30))
    far += ''.join(f'<path d="M{x} {fy(0.70):.0f} Q{x + 40} {fy(0.60):.0f} {x + 80} {fy(0.70):.0f}Z" fill="#4A6A3A" />' for x in range(-40, W, 70))   # palm-scrub skyline
    # the tower: a stone base with a doorway, then tapering tiers, then the barrel-vault crown with kalasha finials
    cx, base = 648, fy(0.80)
    mid = f'<rect x="{cx - 330}" y="{fy(0.60):.0f}" width="660" height="{base - fy(0.60):.0f}" fill="#C89A6A" stroke="{INK}" stroke-width="6" />'
    mid += f'<path d="M{cx - 90} {base:.0f} L{cx - 90} {fy(0.66):.0f} Q{cx} {fy(0.62):.0f} {cx + 90} {fy(0.66):.0f} L{cx + 90} {base:.0f}Z" fill="#3A2420" stroke="{INK}" stroke-width="5" />'
    mid += ''.join(f'<rect x="{x}" y="{fy(0.62):.0f}" width="40" height="{base - fy(0.62):.0f}" fill="#B08458" stroke="{INK}" stroke-width="3" />' for x in (cx - 300, cx - 200, cx + 160, cx + 260))
    y, w = fy(0.60), 300
    for k, h in enumerate((110, 104, 98, 92, 86, 80, 74)):
        mid += tier(cx, y, w, h, ('#D8A870', '#CC9A64', '#D8A870', '#CC9A64', '#D8A870', '#CC9A64', '#D8A870')[k])
        y -= h; w *= 0.88
    mid += (f'<path d="M{cx - w - 20:.0f} {y:.0f} Q{cx - w - 20:.0f} {y - 120:.0f} {cx:.0f} {y - 130:.0f} Q{cx + w + 20:.0f} {y - 120:.0f} {cx + w + 20:.0f} {y:.0f}Z" fill="#C89A6A" stroke="{INK}" stroke-width="6" />'
            + ''.join(f'<path d="M{cx + dx:.0f} {y - 118 + abs(dx) * 0.15:.0f} L{cx + dx:.0f} {y - 170 + abs(dx) * 0.15:.0f}" stroke="{INK}" stroke-width="6" /><ellipse cx="{cx + dx:.0f}" cy="{y - 175 + abs(dx) * 0.15:.0f}" rx="14" ry="20" fill="{GOLD}" stroke="{INK}" stroke-width="4" />'
                      for dx in (-int(w * 0.7), -int(w * 0.35), 0, int(w * 0.35), int(w * 0.7))))
    # the flagstaff (dhvaja-stambha) in the courtyard
    mid += f'<rect x="1030" y="{fy(0.40):.0f}" width="22" height="{fy(0.84) - fy(0.40):.0f}" fill="{GOLD}" stroke="{INK}" stroke-width="4" />'
    mid += ''.join(f'<rect x="1018" y="{fy(0.40) + k * 70:.0f}" width="46" height="14" fill="{GOLD_D}" stroke="{INK}" stroke-width="3" />' for k in range(0, 4))
    g = fy(0.80)
    ground = (f'<path d="M0 {g:.0f} L{W} {g:.0f} L{W} {H} L0 {H}Z" fill="#C8A47A" />'
              + f'<path d="M0 {g:.0f} L{W} {g:.0f}" stroke="#8A6A4A" stroke-width="8" />'
              + ''.join(f'<path d="M{x} {g + 30:.0f} L{x + (x - 648) * .5:.0f} {H}" stroke="#B8946A" stroke-width="5" />' for x in range(-200, 1500, 160))
              + ''.join(f'<path d="M0 {g + d:.0f} L{W} {g + d:.0f}" stroke="#B8946A" stroke-width="4" />' for d in (90, 210, 360)))
    B.write('gopuram', defs, far, mid, ground, 'A Dravidian temple tower (gopuram) at dusk: a stone base with a doorway, seven tapering tiers of niches and figures, a barrel-vault crown with gold finials, a flagstaff; a paved courtyard. Feet 0.86.')
    finish('gopuram')


def pralaya_ocean():
    random.seed(23)
    defs = B.vgrad('po-sky', ((0, '#14182A'), (0.5, '#2A3048'), (1, '#4A5068')))
    defs += B.vgrad('po-sea', ((0, '#2A3A52'), (1, '#121C2C')))
    far = f'<rect width="{W}" height="{H}" fill="url(#po-sky)" />'
    far += ''.join(f'<path d="M{x} {y} q60 -40 130 -10 q70 -40 140 0 q50 -10 70 20 Z" fill="#3A4058" opacity="0.8" />' for x, y in ((random.uniform(-200, W), random.uniform(fy(0.05), fy(0.45))) for _ in range(14)))
    far += ''.join(f'<path d="M{x} {fy(0.08):.0f} l-30 120 l26 -10 l-40 140" stroke="#CFE3FF" stroke-width="5" opacity="0.5" />' for x in (300, 980))
    sea = fy(0.60)
    mid = f'<rect x="0" y="{sea:.0f}" width="{W}" height="{H - sea:.0f}" fill="url(#po-sea)" />'
    mid += f'<path d="M0 {sea:.0f} L{W} {sea:.0f}" stroke="#5A6A88" stroke-width="5" />'
    ground = ''.join(f'<path d="M{x} {y:.0f} q50 -24 100 0 q50 24 100 0" stroke="#5A7AA0" stroke-width="{w}" opacity="0.55" />'
                     for x, y, w in ((random.uniform(-60, W), random.uniform(sea + 30, H - 40), random.choice((4, 5, 6))) for _ in range(40)))
    B.write('pralaya-ocean', defs, far, mid, ground, 'The end of the world (pralaya): one endless dark sea under a storm sky with lightning, no land anywhere. No ground; water line 0.60. layer-front: the near water from 0.70, so a swimmer can be half under it (frontLayer: true).')
    finish('pralaya-ocean')
    # a near band of water drawn over the characters (frontLayer), so a figure adrift sits half in the sea
    front = (f'<g id="layer-front"><path d="M0 {fy(0.70):.0f} ' + ' '.join(f'Q{x + 40} {fy(0.70) - 18:.0f} {x + 80} {fy(0.70):.0f}' for x in range(0, W + 80, 80)) + f' L{W} {H} L0 {H}Z" fill="#1E2A40" />'
             + ''.join(f'<path d="M{x} {y:.0f} q50 -24 100 0 q50 24 100 0" stroke="#5A7AA0" stroke-width="5" opacity="0.6" />' for x, y in ((random.uniform(-60, W), random.uniform(fy(0.72), H - 40)) for _ in range(14)))
             + f'<path d="M0 {fy(0.70):.0f} ' + ' '.join(f'Q{x + 40} {fy(0.70) - 18:.0f} {x + 80} {fy(0.70):.0f}' for x in range(0, W + 80, 80)) + '" stroke="#7FA8D0" stroke-width="6" /></g>')
    p = f'{B.OUT}/pralaya-ocean.svg'
    svg = open(p).read()
    i = svg.rindex('</g></svg>')
    open(p, 'w').write(svg[:i] + front + svg[i:])


if __name__ == '__main__':
    shiva_shrine(); gopuram(); pralaya_ocean()
