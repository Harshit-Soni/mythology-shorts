"""S03E03 concept check: Ravana (ten heads), Vibhishana, Brahma (four faces), made in code from the library rigs.
The chosen looks become make-cast.py.

Run from the repo root:  python3 episodes/S03E03-vibhishana-chose-dharma/svg/make-concepts.py <out_dir>
"""
import copy
import importlib.util
import os
import sys
import xml.etree.ElementTree as ET

OUT = sys.argv[1]
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e03-concepts']
spec = importlib.util.spec_from_file_location('k32', 'episodes/S03E02-bali-three-steps/svg/make-concepts.py')
KC = importlib.util.module_from_spec(spec)
spec.loader.exec_module(KC)
sys.argv = _argv
H, X, M, F, C, Wm = KC.H, KC.X, KC.M, KC.F, KC.C, KC.Wm
K = X.K
group, frag, recolor = C.group, C.frag, C.recolor
INK, GOLD, GOLD_D, NS = KC.INK, KC.GOLD, KC.GOLD_D, KC.NS


def write(t, name):
    os.makedirs(OUT, exist_ok=True)
    t.write(f'{OUT}/{name}.svg', encoding='unicode')
    print('wrote', name)


def extra_heads(r, spots, opacity=1.0, scale=0.62, crowns=False):
    """Copies of the head (ids stripped) set behind the main one: spots = [(dx, dy), ...] in rig units."""
    head = group(r, 'head')
    ub = group(r, 'upper-body')
    kids = list(ub)
    i = kids.index(head)
    for dx, dy in spots:
        h = copy.deepcopy(head)
        if not crowns:                         # the extra heads go bare-headed, so their faces read
            for e in list(h):
                if e.get('id') == 'crown' or (e.tag == NS + 'circle' and e.get('r') == '10'):   # the crown, and the crown's top gem
                    h.remove(e)
        for e in h.iter():
            e.attrib.pop('id', None)
        # drop hidden eye/mouth swaps from the copies so they show one face
        for e in list(h):
            if 'display:none' in (e.get('style') or ''):
                h.remove(e)
        g = ET.Element(NS + 'g', {'transform': f'translate({510 + dx} {230 + dy}) scale({scale}) translate(-510 -230)', 'opacity': str(opacity)})
        g.append(h)
        ub.insert(i, g)                       # behind the main head


# ---------- Ravana: "like a heap of collyrium", dark (Valmiki CE 6.98.6) ----------
RV_SKIN = ('#3E4258', '#30334A', '#20223A')
RV_DHOTI = {'#FFF8E9': '#8E1E2A', '#F3EEDF': '#741822', '#D6C7AF': '#561018', '#B7A68F': '#3A0A10'}
RV_SASH = {'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}
FAN = [(-150, 10), (-95, -10), (-45, -26), (60, -26), (115, -10), (170, 10), (220, 36), (-200, 36), (265, 68)]
TIERS = [(-120, 20), (-60, 30), (70, 30), (130, 20), (-90, -110), (-30, -130), (40, -130), (100, -110), (10, -230)]


def ravana_base():
    t, r = F.pandu(RV_SKIN, RV_DHOTI, RV_SASH)
    KC.tall_crown(r); KC.moustache(r); M.male_brows(r, 'angry')
    Wm.arms(r, far=(-8, 8, 0), near=(10, -16, 0))
    return t, r


def ravana(k):
    t, r = ravana_base()
    if k == 'A':
        extra_heads(r, FAN, scale=0.62)            # a fan of nine smaller heads behind the main one
    elif k == 'B':
        extra_heads(r, TIERS, scale=0.56)          # two tiers above the shoulders
    else:
        extra_heads(r, FAN, opacity=0.45, scale=0.62)   # nine faint heads, like an aura: one face speaks
    write(t, f'ravana-{k}')


# ---------- Vibhishana ----------
LOOKS_VB = {
    'A': dict(name='dark slate skin, white and silver: a rakshasa prince who chose dharma', skin=('#4E5670', '#3E4560', '#2A2F46'),
              dhoti={'#FFF8E9': '#F4F2EA', '#F3EEDF': '#E2DED2', '#D6C7AF': '#C4BEB0', '#B7A68F': '#9A9486'}, sash={'#F3EEDF': '#9AB8D8', '#D6C7AF': '#6E90B4'}),
    'B': dict(name='deep green-grey skin, saffron: an ascetic prince', skin=('#5E7466', '#4A5E52', '#34443A'),
              dhoti={'#FFF8E9': '#E8A64A', '#F3EEDF': '#D08A2E', '#D6C7AF': '#A86A1E', '#B7A68F': '#7E4E12'}, sash={'#F3EEDF': '#F4F2EA', '#D6C7AF': '#C4BEB0'}),
}


def vibhishana(k):
    L = LOOKS_VB[k]
    t, r = F.pandu(L['skin'], L['dhoti'], L['sash'])
    M.male_brows(r, 'calm'); X.k_smile(r); M.folded_hands(r, L['skin'])
    group(r, 'crown').set('transform', 'translate(510 115) scale(0.85 0.8) translate(-510 -115)')   # a smaller crown than his brother's
    write(t, f'vibhishana-{k}')


# ---------- Brahma: four faces (three seen), a white beard, the Vedas, a water-pot ----------
LOOKS_BR = {
    'A': dict(name='golden skin, red and gold, white beard', skin=('#E8B46E', '#D09A52', '#A87434'), cloth=('#C9463A', '#A93528', '#86261C', '#5E1810')),
    'B': dict(name='rose-gold skin, white cloth, white beard', skin=('#EAAE96', '#D29378', '#AC6E56'), cloth=('#F6F2E8', '#E4DECE', '#C8C0AC', '#A09886')),
}
BR_HAIR = ('#C9C2B6', '#DCD6CA', '#EEEAE0', '#F8F6F0', '#FFFFFF')


def brahma(k):
    L = LOOKS_BR[k]
    t, r = K.sage(K.CALM, L['cloth'], BR_HAIR, L['skin'])
    F.m_arms(r, far=(-34, -70, -10), near=(16, -10, 0)); Wm.palm(r, 'hand-far', L['skin'])
    group(r, 'head').extend(frag(f'<path d="M462 112 Q520 60 590 110 L578 80 L556 92 L532 54 L508 92 L486 74 L474 100Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" />'))
    extra_heads(r, [(-86, 6), (78, 4)], scale=0.86, crowns=True)
    M.halo(r, rad=190); group(r, 'halo').set('opacity', '0.6')
    write(t, f'brahma-{k}')


if __name__ == '__main__':
    for k in 'ABC':
        ravana(k)
    for k in 'AB':
        vibhishana(k); brahma(k)
