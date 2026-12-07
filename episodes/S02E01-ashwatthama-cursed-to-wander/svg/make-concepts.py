"""S02E01 concept check: Ashwatthama, new to the library as a full character (until now only the `ashwatthama-silhouette`
prop). Made in code from the library rigs: the pandu rig, as for Kripa (his uncle, S03E06), with a brahmin's topknot (no crown),
armour, and the jewel he was born with on his brow (*sahaja mani*, MBh CE 10.11.20; 10.15.29). The chosen look becomes make-cast.py.

Kept dignified: a grieving son and a great warrior, not a monster. No forehead wound (the text has none; he gives the jewel, 10.16.19).

Run from the repo root:  python3 episodes/S02E01-ashwatthama-cursed-to-wander/svg/make-concepts.py <out_dir>
"""
import importlib.util
import os
import sys

OUT = sys.argv[1]
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s02e01-concepts']
spec = importlib.util.spec_from_file_location('k37', 'episodes/S03E07-vyasa-wrote-himself-in/svg/make-concepts.py')
K7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K7)
sys.argv = _argv
K6 = K7.K6
H, X, M, F, C, Wm, K, V, KC, Z = K7.H, K7.X, K7.M, K7.F, K7.C, K7.Wm, K7.K, K7.V, K7.KC, K7.Z
group, frag, recolor = C.group, C.frag, C.recolor
INK, GOLD, GOLD_D, NS = K7.INK, K7.GOLD, K7.GOLD_D, K7.NS
in_hand = K7.in_hand


def write(t, name):
    os.makedirs(OUT, exist_ok=True)
    t.write(f'{OUT}/{name}.svg', encoding='unicode')
    print('wrote', name)


JEWEL_C = ('#BFF4FF', '#5FC8E8', '#2A86A8')


def jewel(r, c=JEWEL_C, x=570, y=146):
    """The jewel he was born with, set in the middle of his brow, with a faint light."""
    a, b, d = c
    group(r, 'head').extend(frag(
        f'<circle cx="{x}" cy="{y}" r="22" fill="{a}" opacity="0.35" /><path d="M{x} {y - 15} L{x + 11} {y} L{x} {y + 15} L{x - 11} {y}Z" fill="{b}" stroke="{INK}" stroke-width="3" />'
        f'<path d="M{x} {y - 15} L{x + 11} {y} L{x} {y}Z" fill="{a}" /><path d="M{x} {y} L{x - 11} {y} L{x} {y + 15}Z" fill="{d}" />'))


def armour(r, plate, edge, strap):
    """A cuirass over the chest and belly, with a gold edge and shoulder straps (in front of the torso, behind the arms)."""
    ub = group(r, 'upper-body')
    at = list(ub).index(group(r, 'head'))
    bands = ''.join(f'<path d="M{430 + d} {y} Q520 {y + 18} {610 - d} {y}" stroke="{edge}" stroke-width="6" fill="none" /><path d="M{430 + d} {y} Q520 {y + 18} {610 - d} {y}" stroke="{INK}" stroke-width="1.5" fill="none" />'
                    for y, d in ((450, -6), (510, -2), (570, 8)))
    for k, e in enumerate(frag(
            f'<path d="M428 382 Q470 366 498 374 Q520 396 542 374 Q570 366 612 382 L622 470 Q614 560 592 632 Q520 656 448 632 Q426 560 418 470Z" fill="{plate}" stroke="{INK}" stroke-width="4" />'
            f'<path d="M440 392 Q472 380 498 388 Q520 408 542 388 Q568 380 600 392" stroke="{edge}" stroke-width="8" fill="none" />'
            + bands + f'<path d="M452 624 Q520 646 588 624" stroke="{edge}" stroke-width="8" fill="none" />'
            f'<circle cx="520" cy="420" r="13" fill="{edge}" stroke="{INK}" stroke-width="3" />'
            f'<path d="M430 384 L452 352 M610 384 L590 352" stroke="{strap}" stroke-width="14" /><path d="M430 384 L452 352 M610 384 L590 352" stroke="{INK}" stroke-width="2" fill="none" />')):
        ub.insert(at + k, e)


AS_SKIN = ('#D9A06E', '#C08454', '#94603A')
LOOKS = {
    'A': dict(name='maroon (the Kaurava side), gold armour, dark topknot', skin=AS_SKIN,
              dhoti={'#FFF8E9': '#A8323A', '#F3EEDF': '#8A2630', '#D6C7AF': '#6A1A22', '#B7A68F': '#4A1016'}, sash={'#F3EEDF': GOLD, '#D6C7AF': GOLD_D},
              armour=('#C99A3E', '#F0CC6A', '#6A1A22'), hair=K6.TOPKNOT_HAIR),
    'B': dict(name="slate blue (his father Drona's colour), bronze armour", skin=AS_SKIN,
              dhoti={'#FFF8E9': '#6C86A8', '#F3EEDF': '#4C6486', '#D6C7AF': '#344860', '#B7A68F': '#22324A'}, sash={'#F3EEDF': '#B07A3A', '#D6C7AF': '#7E5422'},
              armour=('#9A6A3A', '#D2A060', '#344860'), hair=K6.TOPKNOT_HAIR),
    'C': dict(name='charcoal and blood red, dark iron armour, darker skin', skin=('#B98256', '#A06A40', '#7A4A28'),
              dhoti={'#FFF8E9': '#3E3A40', '#F3EEDF': '#2E2A30', '#D6C7AF': '#1E1A20', '#B7A68F': '#141016'}, sash={'#F3EEDF': '#A8323A', '#D6C7AF': '#6A1A22'},
              armour=('#4E5560', '#8A929E', '#A8323A'), hair=K6.TOPKNOT_HAIR),
}


def base(k):
    L = LOOKS[k]
    t, r = F.pandu(L['skin'], L['dhoti'], L['sash'])
    K6.topknot(r, L['hair']); armour(r, *L['armour']); jewel(r)
    return t, r


if __name__ == '__main__':
    for k in 'ABC':
        t, r = base(k); Wm.arms(r, far=(-8, 8, 0), near=(10, -16, 0)); M.male_brows(r, 'angry')
        write(t, f'ashwatthama-{k}')
