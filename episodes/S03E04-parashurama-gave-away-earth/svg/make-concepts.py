"""S03E04 concept check: Kartavirya (thousand-armed), Jamadagni, and the sage Kashyapa who receives the earth, made in code
from the library rigs. The chosen looks become make-cast.py.

Note: the library `kashyapa` is a different Kashyapa (the healer in S01E07, Mahabharata 1.38-39). The one here receives the earth
(MBh 12.49.56-60; Valmiki 1.74.25, 1.75.13), so he gets his own id, `kashyapa-rishi`, and his own look.

Run from the repo root:  python3 episodes/S03E04-parashurama-gave-away-earth/svg/make-concepts.py <out_dir>
"""
import copy
import importlib.util
import os
import sys
import xml.etree.ElementTree as ET

OUT = sys.argv[1]
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e04-concepts']
spec = importlib.util.spec_from_file_location('k33', 'episodes/S03E03-vibhishana-chose-dharma/svg/make-concepts.py')
K3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K3)
sys.argv = _argv
KC = K3.KC
H, X, M, F, C, Wm = KC.H, KC.X, KC.M, KC.F, KC.C, KC.Wm
K, V = X.K, X.V
group, frag, recolor = C.group, C.frag, C.recolor
INK, GOLD, GOLD_D, NS = KC.INK, KC.GOLD, KC.GOLD_D, KC.NS
SILVER = '#C9CED6'


def write(t, name):
    os.makedirs(OUT, exist_ok=True)
    t.write(f'{OUT}/{name}.svg', encoding='unicode')
    print('wrote', name)


# ---------- Kartavirya Arjuna, king of the Haihayas: "thousand-armed" (MBh 12.49.32; 3.116.24) ----------
KV_SKIN = ('#D49A64', '#BC824E', '#94602F')
KV_DHOTI = {'#FFF8E9': '#2E6A5A', '#F3EEDF': '#245648', '#D6C7AF': '#1A4036', '#B7A68F': '#102A24'}   # deep teal and gold (a design choice)
KV_SASH = {'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}

WEAPONS = {
    'sword': f'<path d="M0 50 L0 300" stroke="{INK}" stroke-width="22" /><path d="M0 50 L0 300" stroke="{SILVER}" stroke-width="14" /><path d="M-30 60 L30 60" stroke="{GOLD}" stroke-width="12" />',
    'mace': f'<path d="M0 40 L0 230" stroke="{INK}" stroke-width="16" /><path d="M0 40 L0 230" stroke="#6E4228" stroke-width="9" /><circle cx="0" cy="260" r="44" fill="{GOLD}" stroke="{INK}" stroke-width="6" />',
    'disc': f'<circle cx="0" cy="110" r="52" fill="{SILVER}" stroke="{INK}" stroke-width="6" /><circle cx="0" cy="110" r="20" fill="{GOLD}" stroke="{INK}" stroke-width="4" />',
    'shield': f'<circle cx="0" cy="110" r="66" fill="#8E1E2A" stroke="{INK}" stroke-width="6" /><circle cx="0" cy="110" r="16" fill="{GOLD}" stroke="{INK}" stroke-width="4" />',
}


def extra_arms(r, angles, opacity=1.0, weapons=None):
    """Copies of the posed far arm (ids stripped), behind the torso, swung out to `angles` (upper-arm degrees; 0 = hanging,
    negative = toward the face side). Each copy keeps the far arm's open palm and gets a gold armlet."""
    src = group(r, 'upper-arm-far')
    ub = group(r, 'upper-body')
    for i, a in enumerate(angles):
        arm = copy.deepcopy(src)
        for e in arm.iter():
            e.attrib.pop('id', None)
        sx, sy = (635, 390) if a < 0 else (335, 397)
        arm.set('transform', f'translate({sx} {sy}) rotate({a})')
        fore = arm[[k for k, e in enumerate(arm) if e.tag == NS + 'g'][-1]]
        fore.set('transform', f'translate(0 127.769) rotate({-14 if a < 0 else 14})')
        hand = fore[[k for k, e in enumerate(fore) if e.tag == NS + 'g'][-1]]
        hand.set('transform', 'translate(0 116.297) rotate(0)')
        fore.insert(0, frag(f'<path d="M-30 20 L30 20" stroke="{INK}" stroke-width="16" /><path d="M-28 20 L28 20" stroke="{GOLD}" stroke-width="10" />')[0])
        if weapons:
            hand.extend(frag(WEAPONS[weapons[i % len(weapons)]]))
        g = ET.Element(NS + 'g', {'opacity': str(opacity)})
        g.append(arm)
        ub.insert(0, g)


def kartavirya_base(mood='proud'):
    t, r = F.pandu(KV_SKIN, KV_DHOTI, KV_SASH)
    KC.tall_crown(r, '#2E6A5A'); KC.moustache(r)
    M.male_brows(r, 'angry')
    if mood == 'proud':
        X.k_smile(r)
    Wm.arms(r, far=(-60, -30, 0), near=(14, -20, 0)); Wm.palm(r, 'hand-far', KV_SKIN)
    return t, r


FAN_A = [-160, -138, -116, -94, -72, -50, 50, 72, 94, 116, 138, 160]
FAN_C = [-170, -154, -138, -122, -106, -90, -74, -58, -42, 42, 58, 74, 90, 106, 122, 138, 154, 170]


def kartavirya(k):
    t, r = kartavirya_base()
    if k == 'A':
        extra_arms(r, FAN_A)                                   # twelve open hands fanned out behind him, like a peacock's tail
    elif k == 'B':
        extra_arms(r, [-150, -118, -86, -54, 54, 86, 118, 150], weapons=['sword', 'mace', 'disc', 'shield'])   # eight more, all armed
    else:
        extra_arms(r, FAN_C, opacity=0.5)                       # a faint ring of many arms, like an aura
    write(t, f'kartavirya-{k}')


# ---------- Jamadagni: an old ascetic of the Bhrigus, seated ----------
LOOKS_JM = {
    'A': dict(name='white hair and beard, saffron bark cloth', cloth=('#E39A3E', '#C97E28', '#9E5C1A', '#6E3E10'), hair=('#B9B2A6', '#D2CCC0', '#E8E4DA', '#F6F3EC', '#FFFFFF'), skin=('#D9A372', '#C08758', '#996238')),
    'B': dict(name='white hair, pale bark cloth, darker weathered skin', cloth=('#D8C6A0', '#BFAB82', '#998862', '#6E6044'), hair=('#B9B2A6', '#D2CCC0', '#E8E4DA', '#F6F3EC', '#FFFFFF'), skin=('#B98252', '#9E6A3E', '#784C26')),
}


def jamadagni(k):
    L = LOOKS_JM[k]
    t, r = K.sage(K.CALM, L['cloth'], L['hair'], L['skin'])
    F.m_arms(r, far=(-20, 26, 0), near=(18, -26, 0)); V.soft_brows(r)
    V.sit_cross(r, L['cloth'], L['skin'])
    write(t, f'jamadagni-{k}')


# ---------- Kashyapa (the sage who receives the earth) ----------
LOOKS_KS = {
    'A': dict(name='long white beard, deep indigo cloth, a senior sage', cloth=('#4A5A9A', '#3A4A86', '#2A3866', '#1C2648'), hair=('#B9B2A6', '#D2CCC0', '#E8E4DA', '#F6F3EC', '#FFFFFF'), skin=('#E3B283', '#CC9666', '#A46E44')),
    'B': dict(name='silver-grey hair, white and gold', cloth=('#F6F2E8', '#E4DECE', '#C8C0AC', '#A09886'), hair=('#6E686A', '#8E888A', '#B2ACA8', '#D2CDC4', '#E6E1D8'), skin=('#E3B283', '#CC9666', '#A46E44')),
}


def kashyapa(k):
    L = LOOKS_KS[k]
    t, r = K.sage(K.CALM, L['cloth'], L['hair'], L['skin'])
    F.m_arms(r, far=(-34, -70, -10), near=(16, -10, 0)); Wm.palm(r, 'hand-far', L['skin'])
    write(t, f'kashyapa-rishi-{k}')


if __name__ == '__main__':
    for k in 'ABC':
        kartavirya(k)
    for k in 'AB':
        jamadagni(k); kashyapa(k)
