"""S03E02 background, drawn in code in the library's flat style (reuses the S01E02/E08/S03E01 helpers).

sutala   Bali's own realm below the earth, made by Vishwakarma and protected by Vishnu (Bhag. 8.22.32-35): a jewelled hall
         lit by lamps, deep blue and gold, a dais with a throne seat in the middle (seated base 0.62), floor 0.78, feet 0.86,
         and Vishnu's discus glowing high on the back wall as the sign of his protection.
Run from the repo root:  python3 episodes/S03E02-bali-three-steps/svg/make-backgrounds.py [out_dir]
"""
import importlib.util
import random
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('b31', 'episodes/S03E01-hanuman-never-died/svg/make-backgrounds.py')
Q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Q)
sys.argv = _argv
B = Q.B
if len(sys.argv) > 1:
    B.OUT = sys.argv[1]
W, H, INK, fy, GOLD = Q.W, Q.H, Q.INK, Q.fy, Q.GOLD
GOLD_L, GOLD_D = '#F2D27A', '#B8862E'


def finish(bid):
    p = f'{B.OUT}/{bid}.svg'
    s = open(p).read().replace(f'S01E02 | {bid}', f'S03E02 | {bid}').replace('episodes/S01E02-kindama-curses-pandu/svg/make-backgrounds.py', 'episodes/S03E02-bali-three-steps/svg/make-backgrounds.py')
    open(p, 'w').write(s)


def lamp(x, y, s=1.0):
    return (''.join(f'<circle cx="{x}" cy="{y - 40 * s:.0f}" r="{r * s:.0f}" fill="#FFD27A" opacity="{o}" />' for r, o in ((90, .10), (55, .16), (30, .25)))
            + f'<path d="M{x - 40 * s:.0f} {y:.0f} Q{x} {y + 30 * s:.0f} {x + 40 * s:.0f} {y:.0f}Z" fill="{GOLD}" stroke="{INK}" stroke-width="4" />'
            + f'<path d="M{x} {y - 6 * s:.0f} Q{x - 14 * s:.0f} {y - 34 * s:.0f} {x} {y - 62 * s:.0f} Q{x + 14 * s:.0f} {y - 34 * s:.0f} {x} {y - 6 * s:.0f}Z" fill="#F7A23A" stroke="{INK}" stroke-width="3" />'
            + f'<path d="M{x} {y + 14 * s:.0f} L{x} {y + 120 * s:.0f}" stroke="{GOLD_D}" stroke-width="8" />')


def chakra(cx, cy, r):
    return (''.join(f'<circle cx="{cx}" cy="{cy}" r="{r + d}" fill="#FFE6B0" opacity="{o}" />' for d, o in ((120, .06), (60, .12)))
            + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GOLD_L}" stroke="{INK}" stroke-width="6" /><circle cx="{cx}" cy="{cy}" r="{r * .7:.0f}" fill="none" stroke="{GOLD_D}" stroke-width="5" />'
            + ''.join(f'<path d="M{cx} {cy - r} L{cx + 12} {cy - r - 26} L{cx - 12} {cy - r - 26}Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" transform="rotate({a} {cx} {cy})" />' for a in range(0, 360, 30))
            + ''.join(f'<path d="M{cx} {cy} L{cx} {cy - r * .7:.0f}" stroke="{GOLD_D}" stroke-width="4" transform="rotate({a} {cx} {cy})" />' for a in range(0, 360, 45))
            + f'<circle cx="{cx}" cy="{cy}" r="{r * .16:.0f}" fill="{GOLD_D}" stroke="{INK}" stroke-width="3" />')


def sutala():
    random.seed(7)
    defs = B.vgrad('su-wall', ((0, '#141A3A'), (0.5, '#1E2A5A'), (1, '#2A2E5E')))
    far = f'<rect width="{W}" height="{H}" fill="url(#su-wall)" />'
    # jewels set in the dark walls, glinting
    far += ''.join(f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(80, fy(0.7)):.0f}" r="{random.choice((4, 6, 8))}" fill="{random.choice(("#7FD3E6", "#E86A8A", "#9CE0A0", "#FFE6A0"))}" opacity="0.8" />' for _ in range(70))
    far += chakra(W // 2, fy(0.22), 110)
    # a carved arch over the dais, and pillars
    mid = (f'<path d="M260 {fy(0.80):.0f} L260 {fy(0.40):.0f} Q648 {fy(0.12):.0f} 1036 {fy(0.40):.0f} L1036 {fy(0.80):.0f}" stroke="{INK}" stroke-width="46" />'
           f'<path d="M260 {fy(0.80):.0f} L260 {fy(0.40):.0f} Q648 {fy(0.12):.0f} 1036 {fy(0.40):.0f} L1036 {fy(0.80):.0f}" stroke="{GOLD}" stroke-width="36" />'
           f'<path d="M260 {fy(0.80):.0f} L260 {fy(0.40):.0f} Q648 {fy(0.12):.0f} 1036 {fy(0.40):.0f} L1036 {fy(0.80):.0f}" stroke="{GOLD_D}" stroke-width="6" stroke-dasharray="4 26" />')
    for x in (70, 1226):
        mid += (f'<rect x="{x - 46}" y="{fy(0.18):.0f}" width="92" height="{fy(0.80) - fy(0.18):.0f}" fill="#3A3E78" stroke="{INK}" stroke-width="6" />'
                f'<rect x="{x - 60}" y="{fy(0.16):.0f}" width="120" height="40" fill="{GOLD}" stroke="{INK}" stroke-width="5" />'
                + ''.join(f'<circle cx="{x}" cy="{fy(0.18) + k * 160:.0f}" r="12" fill="#7FD3E6" stroke="{INK}" stroke-width="3" />' for k in range(1, 9)))
    mid += lamp(200, fy(0.56)) + lamp(1096, fy(0.56))
    # the dais and throne seat (seated figure base at 0.62)
    seat = fy(0.62)
    mid += (f'<path d="M430 {seat - 360:.0f} Q648 {seat - 470:.0f} 866 {seat - 360:.0f} L866 {seat:.0f} L430 {seat:.0f}Z" fill="#5A2E6E" stroke="{INK}" stroke-width="6" />'
            f'<path d="M450 {seat - 350:.0f} Q648 {seat - 450:.0f} 846 {seat - 350:.0f}" stroke="{GOLD}" stroke-width="12" />'
            f'<rect x="380" y="{seat - 10:.0f}" width="536" height="60" rx="16" fill="#8E3A5E" stroke="{INK}" stroke-width="6" />'
            f'<rect x="340" y="{seat + 50:.0f}" width="616" height="{fy(0.78) - seat - 50:.0f}" fill="{GOLD}" stroke="{INK}" stroke-width="6" />'
            + ''.join(f'<rect x="{x}" y="{seat + 80:.0f}" width="60" height="60" fill="#C9463A" stroke="{INK}" stroke-width="4" />' for x in range(380, 900, 110))
            + ''.join(f'<path d="M{340 - k * 40} {fy(0.78) + k * 18:.0f} L{956 + k * 40} {fy(0.78) + k * 18:.0f}" stroke="{GOLD_D}" stroke-width="18" />' for k in range(1, 4)))
    g = fy(0.78)
    ground = (f'<path d="M0 {g:.0f} L{W} {g:.0f} L{W} {H} L0 {H}Z" fill="#2E2A5A" />'
              + f'<path d="M0 {g:.0f} L{W} {g:.0f}" stroke="{GOLD}" stroke-width="10" />'
              + ''.join(f'<path d="M{x} {g + 40:.0f} L{x + (x - 648) * .6:.0f} {H}" stroke="#3E3A72" stroke-width="5" />' for x in range(-200, 1500, 140))
              + ''.join(f'<ellipse cx="{x}" cy="{g + 120:.0f}" rx="90" ry="20" fill="#FFD27A" opacity="0.10" />' for x in (200, 1096)))
    B.write('sutala', defs, far, mid, ground, "Sutala, Bali's own realm below the earth: a jewelled hall lit by lamps, a dais and throne seat in the middle (seated base 0.62), Vishnu's discus glowing on the back wall; floor 0.78, feet 0.86.")
    finish('sutala')


if __name__ == '__main__':
    sutala()
