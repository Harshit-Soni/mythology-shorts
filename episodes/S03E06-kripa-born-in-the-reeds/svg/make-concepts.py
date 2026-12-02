"""S03E06 concept check: Kripa (young and old), Shantanu and Sharadvan, all new to the library, made in code from the
library rigs (the pandu rig for Kripa and Shantanu, the sage rig for Sharadvan). The chosen looks become make-cast.py.

Kripa is a brahmin warrior-teacher: no crown, a topknot, a bow (the pandu rig's own draw). Old Kripa: white hair and beard.
Shantanu: a crowned Kuru king with a moustache. Sharadvan: an archer-sage, "born with arrows" (MBh CE 1.120.2), bow and quiver.

Run from the repo root:  python3 episodes/S03E06-kripa-born-in-the-reeds/svg/make-concepts.py <out_dir>
"""
import importlib.util
import os
import sys

OUT = sys.argv[1]
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e06-concepts']
spec = importlib.util.spec_from_file_location('k35', 'episodes/S03E05-markandeya-death-could-not-take/svg/make-concepts.py')
K5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K5)
sys.argv = _argv
H, X, M, F, C, Wm, K, V, KC, Z = K5.H, K5.X, K5.M, K5.F, K5.C, K5.Wm, K5.K, K5.V, K5.KC, K5.Z
group, frag, recolor = C.group, C.frag, C.recolor
INK, GOLD, GOLD_D, NS = K5.INK, K5.GOLD, K5.GOLD_D, K5.NS
in_hand = K5.in_hand
WOOD, WOOD_D = '#8A5A2E', '#5E3A1A'


def write(t, name):
    os.makedirs(OUT, exist_ok=True)
    t.write(f'{OUT}/{name}.svg', encoding='unicode')
    print('wrote', name)


# ---------- held objects (hand frame: the hand hangs along +y from the wrist) ----------
BOW_HELD = (f'<g transform="translate(0 70)"><path d="M14 -400 Q-150 40 14 470" stroke="{INK}" stroke-width="26" fill="none" />'
            f'<path d="M14 -400 Q-150 40 14 470" stroke="{WOOD}" stroke-width="15" fill="none" />'
            f'<path d="M14 -400 L14 470" stroke="#E8DCC0" stroke-width="4" /><rect x="-58" y="-20" width="34" height="80" rx="8" fill="{GOLD_D}" stroke="{INK}" stroke-width="4" /></g>')
QUIVER = (f'<g id="quiver"><path d="M612 300 L700 330 L640 640 L560 610Z" fill="{WOOD_D}" stroke="{INK}" stroke-width="5" />'
          + ''.join(f'<path d="M{x} {y} L{x + 30} {y - 150}" stroke="{INK}" stroke-width="7" /><path d="M{x + 30} {y - 150} l-16 -10 l26 -26 l6 34Z" fill="#E8DCC0" stroke="{INK}" stroke-width="3" />'
                    for x, y in ((620, 320), (648, 330), (676, 338)))
          + f'<path d="M600 330 L690 360" stroke="{GOLD}" stroke-width="8" /></g>')
TOPKNOT_HAIR = ('#2C2326', '#574648')


def topknot(r, hair=TOPKNOT_HAIR):
    """The exile rig's dark cap of hair and topknot, added where the crown was (a brahmin, no crown)."""
    for g in ('upper-body', 'upper-arm-far', 'upper-arm-near', 'forearm-far', 'forearm-near', 'hand-far', 'hand-near', 'torso'):
        C.strip_gold(group(r, g))
    head = group(r, 'head')
    head.remove(group(r, 'crown')); M.hide(r, 'earrings')
    h, l = hair
    head.extend(frag(
        f'<path d="M452 214 Q438 150 462 112 Q498 66 556 80 Q600 92 602 138 Q570 118 534 122 Q498 128 486 168 Q480 200 470 226Z" fill="{h}" stroke="{INK}" stroke-width="3" />'
        f'<path d="M474 96 Q462 58 492 38 Q526 24 544 50 Q556 78 530 92 Q500 104 474 96Z" fill="{h}" stroke="{INK}" stroke-width="3" />'
        f'<path d="M482 90 Q508 100 534 84" stroke="#B9855A" stroke-width="8" /><path d="M470 130 Q500 96 552 98 M492 54 Q512 40 532 54" stroke="{l}" stroke-width="3" />'))


def white_hair(r):
    """Old Kripa: the topknot and hair turned white, with F.old's long white beard."""
    recolor(group(r, 'head'), {'#2C2326': '#EEE8DE', '#574648': '#C9C2B8'})
    F.old(r)
    group(r, 'mouth-closed').attrib.pop('style', None)   # F.old hides it (Bhishma speaks); old Kripa rests with his mouth closed


def sacred_thread(r, c='#F3EEDF'):
    ub = group(r, 'upper-body')
    ub.insert(list(ub).index(group(r, 'head')), frag(f'<path d="M600 360 Q520 520 404 660" stroke="{INK}" stroke-width="9" /><path d="M600 360 Q520 520 404 660" stroke="{c}" stroke-width="5" />')[0])


# ---------- Kripa: the brahmin warrior-teacher ----------
LOOKS_KR = {
    'A': dict(name='white dhoti, saffron sash, wheat skin: the teacher in plain white', skin=('#D9A576', '#C28C5C', '#9C663A'),
              dhoti={'#FFF8E9': '#FBF4E4', '#F3EEDF': '#EDE2C8', '#D6C7AF': '#CDBE9C', '#B7A68F': '#A89676'}, sash={'#F3EEDF': '#E39A3E', '#D6C7AF': '#B87420'}),
    'B': dict(name='ochre dhoti, maroon sash, wheat skin', skin=('#D9A576', '#C28C5C', '#9C663A'),
              dhoti={'#FFF8E9': '#DDA852', '#F3EEDF': '#C99038', '#D6C7AF': '#A06C22', '#B7A68F': '#744C14'}, sash={'#F3EEDF': '#8E2A2E', '#D6C7AF': '#661A1E'}),
    'C': dict(name='cream dhoti, deep green sash, brown skin', skin=('#B98256', '#A06C42', '#7C4E2C'),
              dhoti={'#FFF8E9': '#F4EAD0', '#F3EEDF': '#E4D6B4', '#D6C7AF': '#C4B48E', '#B7A68F': '#9E8E6A'}, sash={'#F3EEDF': '#2E6A4A', '#D6C7AF': '#1E4A32'}),
}


def kripa_base(k, bow=None, old=False):
    L = LOOKS_KR[k]
    t, r = F.pandu(L['skin'], L['dhoti'], L['sash'], bow=bow)
    topknot(r); sacred_thread(r)
    if old:
        white_hair(r)
    return t, r


def kripa(k):
    t, r = kripa_base(k, 'drawn'); M.male_brows(r, 'angry')
    write(t, f'kripa-{k}-young')
    sk = LOOKS_KR[k]['skin']
    t, r = kripa_base(k, old=True); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); Wm.palm(r, 'hand-far', sk); M.male_brows(r, 'calm')
    write(t, f'kripa-{k}-old')


# ---------- Shantanu: the Kuru king ----------
LOOKS_SN = {
    'A': dict(name='indigo and gold, a tall crown, moustache', skin=('#E2B288', '#CC9A6E', '#A87448'),
              dhoti={'#FFF8E9': '#3E4C9A', '#F3EEDF': '#2E3A80', '#D6C7AF': '#222C62', '#B7A68F': '#161E46'}),
    'B': dict(name='saffron and gold, a tall crown, moustache', skin=('#E2B288', '#CC9A6E', '#A87448'),
              dhoti={'#FFF8E9': '#E88A2E', '#F3EEDF': '#CC7220', '#D6C7AF': '#A05616', '#B7A68F': '#723C0C'}),
    'C': dict(name='forest green and gold (dressed for the hunt), a tall crown, moustache', skin=('#D49A64', '#BC824E', '#94602F'),
              dhoti={'#FFF8E9': '#3E7A4E', '#F3EEDF': '#2E623C', '#D6C7AF': '#22492C', '#B7A68F': '#16321E'}),
}
SN_SASH = {'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}


def shantanu_base(k, bow=None):
    L = LOOKS_SN[k]
    t, r = F.pandu(L['skin'], L['dhoti'], SN_SASH, bow=bow)
    KC.tall_crown(r, '#2E8A6A'); KC.moustache(r)
    return t, r


def shantanu(k):
    t, r = shantanu_base(k, 'held'); Wm.arms(r, far=(-12, -14, 45), near=(10, -40, 0)); M.male_brows(r, 'calm')
    write(t, f'shantanu-{k}')


# ---------- Sharadvan: the archer-sage ----------
LOOKS_SH = {
    'A': dict(name='black hair, bark-brown cloth: a young sage', hair=('#241E25', '#3C3031', '#695450', '#A8A39A', '#CBC4B4'),
              cloth=('#A87A4E', '#8E6238', '#6E4824', '#4E3014')),
    'B': dict(name='black hair, deep saffron cloth', hair=('#241E25', '#3C3031', '#695450', '#A8A39A', '#CBC4B4'),
              cloth=('#E88A2E', '#CC7220', '#A05616', '#723C0C')),
    'C': dict(name='dark grey hair, deerskin-tan cloth', hair=('#4A4548', '#6E686A', '#8E8788', '#B2ACA8', '#D2CDC4'),
              cloth=('#D2B48A', '#B8986C', '#957650', '#6E5434')),
}
SH_SKIN = ('#D9A372', '#C08758', '#996238')


def sharadvan_base(k, mood=None):
    L = LOOKS_SH[k]
    t, r = K.sage(mood or K.CALM, L['cloth'], L['hair'], SH_SKIN)
    ub = group(r, 'upper-body'); ub.insert(0, frag(QUIVER)[0])
    return t, r


def sharadvan(k):
    t, r = sharadvan_base(k); F.m_arms(r, far=(-8, 6, 0), near=(10, -20, 0)); in_hand(r, 'hand-near', BOW_HELD); V.soft_brows(r)
    write(t, f'sharadvan-{k}')


if __name__ == '__main__':
    for k in 'ABC':
        kripa(k); shantanu(k); sharadvan(k)
