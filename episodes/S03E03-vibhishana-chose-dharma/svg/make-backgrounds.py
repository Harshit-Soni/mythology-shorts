"""S03E03 backgrounds, drawn in code in the library's flat style (reuses the S01E02/S03E01/S03E02 helpers).

Lanka is "golden" in Valmiki (Sundara Kanda); the towers are drawn as nagara shikharas (curved spires with an amalaka cap)
and gold walls: no onion domes (the architecture rule).

lanka-court   Ravana's hall: deep red and gold, fire-lit, carved pillars, golden spires seen through the arches,
              a dais with the throne seat in the middle (seated base 0.60); floor 0.78, feet 0.86-0.88.
lanka-city    Lanka on Trikuta hill above the sea, under an evening sky: gold walls and spires rising in tiers,
              the sea at the bottom. No ground for figures: used for rising / flying (graded to night in the scene).
Run from the repo root:  python3 episodes/S03E03-vibhishana-chose-dharma/svg/make-backgrounds.py [out_dir]
"""
import importlib.util
import random
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('b32', 'episodes/S03E02-bali-three-steps/svg/make-backgrounds.py')
Q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Q)
sys.argv = _argv
B = Q.B
if len(sys.argv) > 1:
    B.OUT = sys.argv[1]
W, H, INK, fy, GOLD, GOLD_L, GOLD_D = Q.W, Q.H, Q.INK, Q.fy, Q.GOLD, Q.GOLD_L, Q.GOLD_D
lamp = Q.lamp


def finish(bid):
    p = f'{B.OUT}/{bid}.svg'
    s = open(p).read().replace(f'S01E02 | {bid}', f'S03E03 | {bid}').replace('episodes/S01E02-kindama-curses-pandu/svg/make-backgrounds.py', 'episodes/S03E03-vibhishana-chose-dharma/svg/make-backgrounds.py')
    open(p, 'w').write(s)


def shikhara(x, base, h, w, fill=GOLD, shade=GOLD_D, line=INK, sw=5):
    """A nagara spire: a curved tower narrowing to a ribbed amalaka disc and a pot finial."""
    top = base - h
    body = (f'<path d="M{x - w} {base:.0f} Q{x - w * 0.95:.0f} {base - h * 0.6:.0f} {x - w * 0.32:.0f} {top + h * 0.08:.0f} L{x + w * 0.32:.0f} {top + h * 0.08:.0f} '
            f'Q{x + w * 0.95:.0f} {base - h * 0.6:.0f} {x + w} {base:.0f}Z" fill="{fill}" stroke="{line}" stroke-width="{sw}" />')
    ribs = ''.join(f'<path d="M{x - w * 0.95 + k * w * 0.38:.0f} {base:.0f} Q{x - w * 0.6 + k * w * 0.3:.0f} {base - h * 0.55:.0f} {x - w * 0.2 + k * w * 0.1:.0f} {top + h * 0.1:.0f}" stroke="{shade}" stroke-width="{max(2, sw - 2)}" />' for k in range(1, 5))
    bands = ''.join(f'<path d="M{x - w * (1 - f * 0.55):.0f} {base - h * f:.0f} L{x + w * (1 - f * 0.55):.0f} {base - h * f:.0f}" stroke="{shade}" stroke-width="{sw}" />' for f in (0.25, 0.5, 0.72))
    am = (f'<ellipse cx="{x}" cy="{top + h * 0.05:.0f}" rx="{w * 0.42:.0f}" ry="{max(8, h * 0.04):.0f}" fill="{fill}" stroke="{line}" stroke-width="{sw}" />'
          f'<path d="M{x - w * 0.12:.0f} {top:.0f} Q{x} {top - h * 0.1:.0f} {x + w * 0.12:.0f} {top:.0f}Z" fill="{fill}" stroke="{line}" stroke-width="{sw - 1}" />'
          f'<path d="M{x} {top - h * 0.08:.0f} L{x} {top - h * 0.16:.0f}" stroke="{line}" stroke-width="{sw}" />')
    return body + ribs + bands + am


def windows(x0, x1, y, n, c='#FFD27A'):
    step = (x1 - x0) / n
    return ''.join(f'<path d="M{x0 + step * (k + .3):.0f} {y + 40:.0f} L{x0 + step * (k + .3):.0f} {y + 12:.0f} Q{x0 + step * (k + .5):.0f} {y - 4:.0f} {x0 + step * (k + .7):.0f} {y + 12:.0f} L{x0 + step * (k + .7):.0f} {y + 40:.0f}Z" fill="{c}" stroke="{INK}" stroke-width="3" />' for k in range(n))


def lanka_court():
    random.seed(11)
    defs = B.vgrad('lc-wall', ((0, '#3A0E14'), (0.5, '#5A1A1E'), (1, '#6E2A1A')))
    far = f'<rect width="{W}" height="{H}" fill="url(#lc-wall)" />'
    # golden spires seen through the high arches, glowing against the dusk-red sky behind the hall
    far += f'<rect x="220" y="{fy(0.10):.0f}" width="856" height="{fy(0.40) - fy(0.10):.0f}" fill="#E8834A" />'
    far += f'<rect x="220" y="{fy(0.26):.0f}" width="856" height="{fy(0.40) - fy(0.26):.0f}" fill="#F2A65A" />'
    far += ''.join(shikhara(x, fy(0.40), h, w, sw=4) for x, h, w in ((320, 300, 60), (470, 420, 80), (648, 520, 96), (826, 420, 80), (976, 300, 60)))
    # the hall: an arched opening, carved pillars with gold bands, hanging lamps
    mid = (f'<path d="M0 0 L{W} 0 L{W} {fy(0.80):.0f} L1076 {fy(0.80):.0f} L1076 {fy(0.24):.0f} Q648 {fy(0.02):.0f} 220 {fy(0.24):.0f} L220 {fy(0.80):.0f} L0 {fy(0.80):.0f}Z" fill="#4A1218" stroke="{INK}" stroke-width="6" />'
           f'<path d="M220 {fy(0.80):.0f} L220 {fy(0.24):.0f} Q648 {fy(0.02):.0f} 1076 {fy(0.24):.0f} L1076 {fy(0.80):.0f}" stroke="{GOLD}" stroke-width="28" />'
           f'<path d="M220 {fy(0.80):.0f} L220 {fy(0.24):.0f} Q648 {fy(0.02):.0f} 1076 {fy(0.24):.0f} L1076 {fy(0.80):.0f}" stroke="{GOLD_D}" stroke-width="6" stroke-dasharray="4 24" />')
    # the wall inside the arch, below the sky window
    mid += f'<rect x="234" y="{fy(0.40):.0f}" width="828" height="{fy(0.80) - fy(0.40):.0f}" fill="#6A1E22" stroke="{INK}" stroke-width="5" />'
    mid += f'<path d="M234 {fy(0.40):.0f} L1062 {fy(0.40):.0f}" stroke="{GOLD}" stroke-width="16" />'
    mid += ''.join(f'<path d="M{x} {fy(0.46):.0f} L{x} {fy(0.74):.0f}" stroke="#7E2A2A" stroke-width="40" />' for x in range(300, 1062, 120))
    for x in (110, 1186):
        mid += (f'<rect x="{x - 52}" y="{fy(0.14):.0f}" width="104" height="{fy(0.80) - fy(0.14):.0f}" fill="#7A2420" stroke="{INK}" stroke-width="6" />'
                f'<rect x="{x - 66}" y="{fy(0.12):.0f}" width="132" height="44" fill="{GOLD}" stroke="{INK}" stroke-width="5" />'
                + ''.join(f'<rect x="{x - 56}" y="{fy(0.14) + k * 210:.0f}" width="112" height="26" fill="{GOLD}" stroke="{INK}" stroke-width="4" />' for k in range(1, 7))
                + ''.join(f'<circle cx="{x}" cy="{fy(0.14) + k * 210 + 105:.0f}" r="14" fill="#E8453A" stroke="{INK}" stroke-width="3" />' for k in range(0, 6)))
    mid += lamp(250, fy(0.50)) + lamp(1046, fy(0.50))
    # the dais and throne (seated base 0.60)
    seat = fy(0.60)
    mid += (f'<path d="M420 {seat - 400:.0f} Q648 {seat - 520:.0f} 876 {seat - 400:.0f} L876 {seat:.0f} L420 {seat:.0f}Z" fill="{GOLD}" stroke="{INK}" stroke-width="6" />'
            f'<path d="M450 {seat - 380:.0f} Q648 {seat - 490:.0f} 846 {seat - 380:.0f} L846 {seat:.0f} L450 {seat:.0f}Z" fill="#8E1E2A" stroke="{INK}" stroke-width="4" />'
            + shikhara(648, seat - 470, 150, 60, sw=4)
            + f'<rect x="370" y="{seat - 10:.0f}" width="556" height="60" rx="16" fill="#B8862E" stroke="{INK}" stroke-width="6" />'
            f'<rect x="330" y="{seat + 50:.0f}" width="636" height="{fy(0.78) - seat - 50:.0f}" fill="{GOLD}" stroke="{INK}" stroke-width="6" />'
            + ''.join(f'<rect x="{x}" y="{seat + 80:.0f}" width="60" height="60" fill="#8E1E2A" stroke="{INK}" stroke-width="4" />' for x in range(372, 920, 110))
            + ''.join(f'<path d="M{330 - k * 40} {fy(0.78) + k * 18:.0f} L{966 + k * 40} {fy(0.78) + k * 18:.0f}" stroke="{GOLD_D}" stroke-width="18" />' for k in range(1, 4)))
    g = fy(0.78)
    ground = (f'<path d="M0 {g:.0f} L{W} {g:.0f} L{W} {H} L0 {H}Z" fill="#5A1A1A" />'
              + f'<path d="M0 {g:.0f} L{W} {g:.0f}" stroke="{GOLD}" stroke-width="10" />'
              + ''.join(f'<path d="M{x} {g + 40:.0f} L{x + (x - 648) * .6:.0f} {H}" stroke="#6E2424" stroke-width="5" />' for x in range(-200, 1500, 140))
              + ''.join(f'<ellipse cx="{x}" cy="{g + 120:.0f}" rx="90" ry="20" fill="#FFD27A" opacity="0.12" />' for x in (250, 1046)))
    B.write('lanka-court', defs, far, mid, ground, "Ravana's court in golden Lanka: red and gold, fire-lit, carved pillars, nagara spires through the arch, a dais and throne seat in the middle (seated base 0.60); floor 0.78, feet 0.86-0.88.")
    finish('lanka-court')


def lanka_city():
    random.seed(12)
    defs = B.vgrad('ln-sky', ((0, '#1A1E4A'), (0.45, '#4A3A6E'), (0.75, '#C9785A'), (1, '#E8A86A')))
    defs += B.vgrad('ln-sea', ((0, '#2A4A6E'), (1, '#142A44')))
    far = f'<rect width="{W}" height="{H}" fill="url(#ln-sky)" />'
    far += ''.join(f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(30, fy(0.35)):.0f}" r="{random.choice((2, 3, 4))}" fill="#FFF4D6" opacity="0.8" />' for _ in range(50))
    # Trikuta hill
    far += f'<path d="M-50 {fy(0.80):.0f} Q200 {fy(0.50):.0f} 520 {fy(0.44):.0f} Q760 {fy(0.40):.0f} 1000 {fy(0.50):.0f} Q1240 {fy(0.58):.0f} 1350 {fy(0.80):.0f}Z" fill="#3A2A3E" stroke="{INK}" stroke-width="6" />'
    # back tier of spires, then the gold walls with lit windows, then the front tier
    mid = ''.join(shikhara(x, fy(0.52), h, w, '#C9963A', '#8A6420', sw=4) for x, h, w in ((260, 300, 56), (420, 420, 70), (600, 560, 90), (790, 440, 72), (960, 320, 58)))
    mid += f'<rect x="120" y="{fy(0.52):.0f}" width="1056" height="{fy(0.62) - fy(0.52):.0f}" fill="{GOLD}" stroke="{INK}" stroke-width="6" />'
    mid += ''.join(f'<rect x="{x}" y="{fy(0.52) - 40:.0f}" width="44" height="44" fill="{GOLD}" stroke="{INK}" stroke-width="4" />' for x in range(130, 1170, 88))
    mid += windows(150, 1150, fy(0.55), 14)
    mid += ''.join(shikhara(x, fy(0.70), h, w, sw=5) for x, h, w in ((160, 280, 64), (380, 360, 78), (920, 360, 78), (1140, 280, 64)))
    mid += f'<rect x="40" y="{fy(0.66):.0f}" width="1216" height="{fy(0.74) - fy(0.66):.0f}" fill="#E0A832" stroke="{INK}" stroke-width="6" />'
    mid += windows(80, 1220, fy(0.68), 16)
    sea = fy(0.74)
    ground = (f'<rect x="0" y="{sea:.0f}" width="{W}" height="{H - sea:.0f}" fill="url(#ln-sea)" />'
              + ''.join(f'<path d="M{x} {y:.0f} q40 -14 80 0 q40 14 80 0" stroke="#7FA8D0" stroke-width="5" opacity="0.6" />'
                        for x, y in ((random.uniform(-40, W), random.uniform(sea + 40, H - 40)) for _ in range(26)))
              + ''.join(f'<path d="M{x} {sea + 20:.0f} L{x} {sea + 160:.0f}" stroke="#FFD27A" stroke-width="8" opacity="0.25" />' for x in range(150, 1150, 70)))
    B.write('lanka-city', defs, far, mid, ground, 'Golden Lanka on Trikuta hill above the sea, under an evening sky: gold walls with lit windows and nagara spires in tiers; the sea below from 0.74. No ground for figures: for rising and flying.')
    finish('lanka-city')


if __name__ == '__main__':
    lanka_court(); lanka_city()
