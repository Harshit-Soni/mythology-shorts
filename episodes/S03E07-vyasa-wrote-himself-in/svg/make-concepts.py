"""S03E07 concept check: Vyasa (old and young), Satyavati (young and queen), Parashara and Vaishampayana, all new to the
library, made in code from the library rigs (the sage rig for the old sages; the pandu rig for the young men; the women's
rig for Satyavati). The chosen looks become make-cast.py.

Vyasa, as the text paints him: dark (Krishna, "for his dark colour", MBh CE 1.99.14), tawny matted hair, a brown beard and
blazing eyes (1.100.5). Kept dignified: a sage, never a frightening figure. Satyavati: a fisherman's daughter on the Yamuna,
later the Kuru queen mother (a crown, grey in the hair).

Run from the repo root:  python3 episodes/S03E07-vyasa-wrote-himself-in/svg/make-concepts.py <out_dir>
"""
import importlib.util
import os
import sys

OUT = sys.argv[1]
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e07-concepts']
spec = importlib.util.spec_from_file_location('k36', 'episodes/S03E06-kripa-born-in-the-reeds/svg/make-concepts.py')
K6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K6)
sys.argv = _argv
H, X, M, F, C, Wm, K, V, KC, Z = K6.H, K6.X, K6.M, K6.F, K6.C, K6.Wm, K6.K, K6.V, K6.KC, K6.Z
group, frag, recolor = C.group, C.frag, C.recolor
INK, GOLD, GOLD_D, NS = K6.INK, K6.GOLD, K6.GOLD_D, K6.NS
in_hand = K6.in_hand


def write(t, name):
    os.makedirs(OUT, exist_ok=True)
    t.write(f'{OUT}/{name}.svg', encoding='unicode')
    print('wrote', name)


# ---------- held objects ----------
LEAF, LEAF_D = '#E2C27A', '#B8965A'
# a palm-leaf book held in the hand (hand frame: the hand hangs along +y from the wrist)
BOOK_HELD = (f'<g transform="translate(10 120) rotate(-70)">'
             + ''.join(f'<rect x="-120" y="{y}" width="240" height="22" rx="10" fill="{LEAF}" stroke="{INK}" stroke-width="3.5" />' for y in (-30, -10, 10))
             + f'<path d="M-60 -34 L-60 36 M60 -34 L60 36" stroke="#8E3A2A" stroke-width="5" /><path d="M-96 -18 L90 -18 M-96 2 L90 2 M-96 22 L90 22" stroke="{LEAF_D}" stroke-width="2.5" /></g>')
STYLUS = f'<g transform="translate(0 110) rotate(20)"><path d="M0 -60 L0 70" stroke="{INK}" stroke-width="9" /><path d="M0 -60 L0 70" stroke="#C9C2B8" stroke-width="5" /></g>'


def lap_book(x, y, s=1.0):
    """An open palm-leaf manuscript across the lap, with a small pile of written leaves beside it."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + ''.join(f'<rect x="{-160 + i * 6}" y="{-14 - i * 16}" width="320" height="26" rx="12" fill="{LEAF}" stroke="{INK}" stroke-width="4" />'
                      f'<path d="M{-140 + i * 6} {-1 - i * 16} L{140 + i * 6} {-1 - i * 16}" stroke="{LEAF_D}" stroke-width="3" />' for i in range(3))
            + f'<path d="M-80 -50 L-80 14 M80 -50 L80 14" stroke="#8E3A2A" stroke-width="6" />'
            + ''.join(f'<rect x="{200 + i * 4}" y="{10 - i * 14}" width="160" height="20" rx="9" fill="{LEAF}" stroke="{INK}" stroke-width="3" />' for i in range(5))
            + '</g>')


# ---------- Vyasa ----------
VY_SKIN = ('#7A5236', '#654229', '#4A2E1B')
LOOKS_VY = {
    'A': dict(name='dark skin, tawny matted hair and brown beard, bark-brown cloth (as the text paints him)',
              hair=('#7A4A22', '#94602E', '#B07A3E', '#C99A5E', '#DDB98A'), cloth=('#A87A4E', '#8E6238', '#6E4824', '#4E3014')),
    'B': dict(name='dark skin, tawny hair, white cloth', hair=('#7A4A22', '#94602E', '#B07A3E', '#C99A5E', '#DDB98A'),
              cloth=('#F4EAD0', '#E4D6B4', '#C4B48E', '#9E8E6A')),
    'C': dict(name='dark skin, grey-tawny hair (older), deep saffron cloth', hair=('#6E5E4E', '#8E7C68', '#AE9C86', '#CFC2AE', '#E6DCCB'),
              cloth=('#E88A2E', '#CC7220', '#A05616', '#723C0C')),
}
VY_YOUNG = {'A': ('#7A4A22', '#B07A3E'), 'B': ('#7A4A22', '#B07A3E'), 'C': ('#6E5E4E', '#AE9C86')}
BARK = {'#FFF8E9': '#A87A4E', '#F3EEDF': '#8E6238', '#D6C7AF': '#6E4824', '#B7A68F': '#4E3014'}
BARK_SASH = {'#F3EEDF': '#6E4824', '#D6C7AF': '#4E3014'}


def vyasa_base(k, mood=None):
    L = LOOKS_VY[k]
    t, r = K.sage(mood or K.CALM, L['cloth'], L['hair'], VY_SKIN)
    return t, r


def vyasa_young(k):
    """Grown at once (1.54.3): a young ascetic, no crown, a tawny topknot, bark cloth, a sacred thread."""
    t, r = F.pandu(VY_SKIN, BARK, BARK_SASH)
    K6.topknot(r, VY_YOUNG[k]); K6.sacred_thread(r)
    return t, r


def vyasa(k):
    t, r = vyasa_base(k); F.m_arms(r, far=(-24, -118, 20), near=(10, -20, 0)); Wm.palm(r, 'hand-far', VY_SKIN); V.soft_brows(r)
    write(t, f'vyasa-{k}-old')
    t, r = vyasa_young(k); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); Wm.palm(r, 'hand-far', VY_SKIN); M.male_brows(r, 'calm')
    write(t, f'vyasa-{k}-young')


# ---------- Satyavati ----------
SV_LOOKS = {
    'A': dict(name='dusky skin, river-blue sari with a gold border, a braid', skin=('#C68E5E', '#AE7748', '#86542E'), border='#C9A23A', border_l='#E3C062',
              utt=('#2E6A8A', '#225470', '#4A8AAA'), hair='braid', robe={'#F3EEDF': '#3E7A9A', '#E6DCC6': '#30647E', '#B7A68F': '#1E4458', '#D6C7AF': '#5A94B2'}),
    'B': dict(name='dusky skin, saffron sari, a braid', skin=('#C68E5E', '#AE7748', '#86542E'), border='#8E2A20', border_l='#B5402E',
              utt=('#E07A2E', '#B8601F', '#F2A04E'), hair='braid', robe={'#F3EEDF': '#E8A23E', '#E6DCC6': '#CC862A', '#B7A68F': '#94581A', '#D6C7AF': '#F2BA5E'}),
    'C': dict(name='wheat skin, deep green sari, hair in a knot', skin=('#DDAA7C', '#C69062', '#A06A40'), border='#C9A23A', border_l='#E3C062',
              utt=('#2E6A4A', '#1E4A32', '#4A8A66'), hair='knot', robe={'#F3EEDF': '#3E7A56', '#E6DCC6': '#30643F', '#B7A68F': '#1E4428', '#D6C7AF': '#5A9472'}),
}
QUEEN_CROWN = (f'<path d="M462 108 Q520 88 592 112 L584 94 L566 102 L550 78 L530 98 L512 74 L494 98 L476 84 L470 104Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" />'
               f'<circle cx="530" cy="102" r="7" fill="#2E8A6A" stroke="{INK}" stroke-width="2" />')


def satyavati_base(k, queen=False):
    L = SV_LOOKS[k]
    C.WOMEN['satyavati'] = {x: L[x] for x in ('skin', 'border', 'border_l', 'utt', 'hair')}
    t = C.build('satyavati', drape_style='sash', eye_scale=1.14, warmth=1)
    r = t.getroot()
    recolor(group(r, 'dhoti'), L['robe'])
    recolor(group(r, 'kanchuka'), {'#F3EEDF': L['robe']['#F3EEDF']})
    if queen:
        recolor(r, {'#3C3031': '#5E5658', '#695450': '#9A9294'})     # grey in the hair: years later
        group(r, 'head').extend(frag(QUEEN_CROWN))
        M.bangles(r, 'hand-far', 2); M.bangles(r, 'hand-near', 2)
    return t, r


def satyavati(k):
    sk = SV_LOOKS[k]['skin']
    t, r = satyavati_base(k); Wm.arms(r, far=(8, 82, 20), near=(-5, -99, -20)); Wm.add_front(r, Wm.baby(515, 470, VY_SKIN)); Wm.brows(r, 'up'); Wm.mouth(r, smile=True)
    write(t, f'satyavati-{k}-young')
    t, r = satyavati_base(k, queen=True); Wm.arms(r, far=(10, 117, 53), near=(-15, -116, -49))
    Wm.palm(r, 'hand-far', sk, narrow=True); Wm.palm(r, 'hand-near', sk, thread=True, narrow=True); Wm.brows(r, 'sad')
    write(t, f'satyavati-{k}-queen')


# ---------- Parashara and Vaishampayana (one look each; they're on screen briefly) ----------
PA_HAIR = ('#4A4548', '#6E686A', '#8E8788', '#B2ACA8', '#D2CDC4')
PA_CLOTH = ('#E88A2E', '#CC7220', '#A05616', '#723C0C')
PA_SKIN = ('#C99262', '#B07A4C', '#8A5630')


def parashara_base():
    return K.sage(K.CALM, PA_CLOTH, PA_HAIR, PA_SKIN)


VA_SKIN = ('#D9A576', '#C28C5C', '#9C663A')
VA_DHOTI = {'#FFF8E9': '#FBF4E4', '#F3EEDF': '#EDE2C8', '#D6C7AF': '#CDBE9C', '#B7A68F': '#A89676'}
VA_SASH = {'#F3EEDF': '#C9A06A', '#D6C7AF': '#A07A44'}


def vaishampayana_base():
    t, r = F.pandu(VA_SKIN, VA_DHOTI, VA_SASH)
    K6.topknot(r); K6.sacred_thread(r)
    return t, r


def others():
    t, r = parashara_base(); F.m_arms(r, far=(-8, 6, 0), near=(10, -20, 0)); V.soft_brows(r)
    write(t, 'parashara')
    t, r = vaishampayana_base(); Wm.arms(r, far=(-28, -112, -6), near=(-30, -70, 0)); Wm.palm(r, 'hand-far', VA_SKIN); in_hand(r, 'hand-near', BOOK_HELD, back=False); M.male_brows(r, 'calm')
    write(t, 'vaishampayana')


if __name__ == '__main__':
    for k in 'ABC':
        vyasa(k); satyavati(k)
    others()
