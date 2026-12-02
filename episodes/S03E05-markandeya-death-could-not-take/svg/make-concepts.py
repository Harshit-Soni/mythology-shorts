"""S03E05 concept check: Yama and Shiva (both new to the library), made in code from the pandu rig (via the exile rig's
matted topknot). The chosen looks become make-cast.py. Shiva must read with dignity; Yama as a god doing his duty, not a monster.

Run from the repo root:  python3 episodes/S03E05-markandeya-death-could-not-take/svg/make-concepts.py <out_dir>
"""
import importlib.util
import os
import sys

OUT = sys.argv[1]
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e05-concepts']
spec = importlib.util.spec_from_file_location('k34', 'episodes/S03E04-parashurama-gave-away-earth/svg/make-concepts.py')
K4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K4)
sys.argv = _argv
H, X, M, F, C, Wm, K, V, KC = K4.H, K4.X, K4.M, K4.F, K4.C, K4.Wm, K4.K, K4.V, K4.KC
Z = V.Z
group, frag, recolor = C.group, C.frag, C.recolor
INK, GOLD, GOLD_D, NS = K4.INK, K4.GOLD, K4.GOLD_D, K4.NS
SILVER = '#C9CED6'


def write(t, name):
    os.makedirs(OUT, exist_ok=True)
    t.write(f'{OUT}/{name}.svg', encoding='unicode')
    print('wrote', name)


def in_hand(r, gid, xml, back=True):
    h = group(r, gid)
    for n, e in enumerate(frag(xml)):
        if back:
            h.insert(n, e)
        else:
            h.append(e)


# ---------- held objects (hand frame: the hand hangs along +y from the wrist) ----------
TRIDENT = (f'<g transform="translate(0 60)"><path d="M0 -520 L0 520" stroke="{INK}" stroke-width="22" /><path d="M0 -520 L0 520" stroke="#8A6A44" stroke-width="13" />'
           f'<path d="M-90 -560 Q-86 -470 0 -450 Q86 -470 90 -560" stroke="{INK}" stroke-width="22" /><path d="M-90 -560 Q-86 -470 0 -450 Q86 -470 90 -560" stroke="{SILVER}" stroke-width="13" />'
           f'<path d="M-104 -560 L-90 -620 L-74 -560Z M-14 -500 L0 -680 L14 -500Z M74 -560 L90 -620 L104 -560Z" fill="{SILVER}" stroke="{INK}" stroke-width="5" />'
           f'<path d="M-34 -420 Q0 -400 34 -420 L34 -380 Q0 -360 -34 -380Z" fill="#B8462E" stroke="{INK}" stroke-width="4" /></g>')   # the damaru-ribbon band
NOOSE = (f'<g><path d="M0 60 Q30 200 -20 300" stroke="{INK}" stroke-width="16" /><path d="M0 60 Q30 200 -20 300" stroke="#C9A24A" stroke-width="9" />'
         f'<ellipse cx="-30" cy="380" rx="90" ry="70" stroke="{INK}" stroke-width="16" /><ellipse cx="-30" cy="380" rx="90" ry="70" stroke="#C9A24A" stroke-width="9" /></g>')
MACE = (f'<g transform="translate(0 40)"><path d="M0 0 L0 420" stroke="{INK}" stroke-width="20" /><path d="M0 0 L0 420" stroke="#6E4A2A" stroke-width="12" />'
        f'<circle cx="0" cy="470" r="62" fill="{GOLD_D}" stroke="{INK}" stroke-width="7" /><path d="M-40 440 L40 500 M40 440 L-40 500" stroke="{GOLD}" stroke-width="8" /></g>')


# ---------- Yama: the god of death, with his noose (pasha) and staff (danda); his buffalo is a separate prop ----------
LOOKS_YM = {
    'A': dict(name='deep green skin, red and gold, a gold crown: the traditional "dark-green" Yama', skin=('#3E6A52', '#30573F', '#20402C'),
              dhoti={'#FFF8E9': '#A8262A', '#F3EEDF': '#8A1C20', '#D6C7AF': '#661418', '#B7A68F': '#440C10'}),
    'B': dict(name='blue-black skin, red and gold', skin=('#2E3450', '#242842', '#181A30'),
              dhoti={'#FFF8E9': '#A8262A', '#F3EEDF': '#8A1C20', '#D6C7AF': '#661418', '#B7A68F': '#440C10'}),
    'C': dict(name='slate-grey skin, black and gold, a crown with buffalo horns', skin=('#5E6470', '#4C525E', '#363B46'),
              dhoti={'#FFF8E9': '#2C2830', '#F3EEDF': '#221E26', '#D6C7AF': '#18141A', '#B7A68F': '#0E0A10'}),
}
YM_SASH = {'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}
HORNS = (f'<path d="M470 96 Q420 70 404 20 Q440 50 486 70Z" fill="#E8DCC0" stroke="{INK}" stroke-width="4" />'
         f'<path d="M560 92 Q612 62 630 12 Q594 44 548 66Z" fill="#E8DCC0" stroke="{INK}" stroke-width="4" />')


def yama_base(k, mood='stern'):
    L = LOOKS_YM[k]
    t, r = F.pandu(L['skin'], L['dhoti'], YM_SASH)
    KC.tall_crown(r, '#2E6A5A' if k != 'C' else '#8E1E2A'); KC.moustache(r)
    if k == 'C':
        group(r, 'head').extend(frag(HORNS))
    M.male_brows(r, 'angry' if mood == 'stern' else 'calm')
    return t, r


def yama(k):
    t, r = yama_base(k)
    Wm.arms(r, far=(-150, -20, 0), near=(14, -30, 0))
    in_hand(r, 'hand-far', NOOSE, back=False); in_hand(r, 'hand-near', MACE)
    write(t, f'yama-{k}')


# ---------- Shiva: matted hair with the crescent moon and the Ganga, a third eye, a serpent at the neck, rudraksha,
# a tiger-skin cloth, the trident. "Karpura-gauram" (camphor-white) and "nila-kantha" (blue-throated) are both traditional. ----------
LOOKS_SV = {
    'A': dict(name='ash-pale blue-grey skin, blue throat, tiger skin', skin=('#B8C8D8', '#9AAEC4', '#7690AA')),
    'B': dict(name='deep blue skin (calendar art), tiger skin', skin=('#5E7EB8', '#4A68A0', '#344E80')),
    'C': dict(name='camphor-white skin (karpura-gauram), blue throat, tiger skin', skin=('#ECECE6', '#D6D8D2', '#B4B8B2')),
}
TIGER = {'#FFF8E9': '#E8A040', '#F3EEDF': '#D08A2E', '#D6C7AF': '#A86A1E', '#B7A68F': '#7E4E12'}
SV_SASH = {'#F3EEDF': '#E8DCC0', '#D6C7AF': '#C4B49A'}
JATA = (f'<path d="M478 102 Q456 24 506 -6 Q560 -24 584 20 Q600 62 566 96 Q526 116 478 102Z" fill="#3A2C2A" stroke="{INK}" stroke-width="4" />'
        f'<path d="M494 80 Q520 40 552 58 M500 40 Q528 10 560 30" stroke="#5E4A44" stroke-width="5" />'
        f'<path d="M552 0 Q590 -10 600 26 Q578 12 556 18Z" fill="#F4F2EA" stroke="{INK}" stroke-width="3" />'          # the crescent moon
        f'<path d="M500 -4 Q480 -40 500 -70" stroke="#9CC8FF" stroke-width="10" /><path d="M500 -4 Q480 -40 500 -70" stroke="#E8F4FF" stroke-width="4" />')   # the Ganga, a jet from the hair


def shiva_base(k, mood='calm'):
    L = LOOKS_SV[k]
    t, r = Z.exile(L['skin'], TIGER, SV_SASH)
    head = group(r, 'head')
    head.extend(frag(JATA))
    head.extend(frag(f'<path d="M548 118 L596 116" stroke="#F4F2EA" stroke-width="5" /><path d="M548 127 L596 125" stroke="#F4F2EA" stroke-width="5" />'))    # tripundra (ash lines), high on the brow
    head.extend(frag(f'<path d="M568 120 Q573 108 578 120 Q573 132 568 120Z" fill="#C9463A" stroke="{INK}" stroke-width="2" />'))   # third eye, closed (open only in wrath)
    if k != 'B':
        group(r, 'upper-body').extend(frag(f'<path d="M500 262 Q540 300 590 268 L586 290 Q540 318 504 286Z" fill="#4E6AA8" opacity="0.8" />'))    # the blue throat
    group(r, 'upper-body-front').extend(frag(
        f'<path d="M440 300 Q520 380 610 310" stroke="{INK}" stroke-width="22" /><path d="M440 300 Q520 380 610 310" stroke="#4E7A4A" stroke-width="14" />'
        f'<path d="M606 312 Q640 280 626 252 Q600 266 602 300Z" fill="#4E7A4A" stroke="{INK}" stroke-width="4" />'    # the serpent at the neck
        + ''.join(f'<circle cx="{460 + i * 16}" cy="{330 + abs(i - 6) ** 1.6:.0f}" r="7" fill="#7A3A22" stroke="{INK}" stroke-width="2" />' for i in range(0, 13))))
    M.male_brows(r, 'angry' if mood == 'fierce' else 'calm')
    if mood == 'calm':
        X.k_smile(r)
    M.halo(r, rad=190); group(r, 'halo').set('opacity', '0.55')
    tiger_stripes(r)
    return t, r


def tiger_stripes(r):
    """Dark stripes over the dhoti, clipped to the dhoti's own shape (so they follow any pose)."""
    dh = group(r, 'dhoti')
    ch = next(p for p in r.iter() if dh in list(p))
    import copy
    clip = frag('<clipPath id="sv-tiger-clip"></clipPath>')[0]
    for e in dh.iter():
        if e.tag in (NS + 'path', NS + 'ellipse', NS + 'rect', NS + 'circle', NS + 'polygon') and e.get('fill') not in (None, 'none'):
            c = copy.deepcopy(e); c.attrib.pop('id', None); clip.append(c)
    stripes = ''.join(f'<path d="M{x} {y} q30 -18 60 -4 q-26 4 -60 4Z" fill="#3A2410" />' for x in range(200, 860, 70) for y in range(640, 1560, 90) if (x // 70 + y // 90) % 2 == 0)
    g = frag(f'<g clip-path="url(#sv-tiger-clip)">{stripes}</g>')[0]
    ch.insert(list(ch).index(dh) + 1, g)
    r.insert(0, clip)


def shiva(k):
    t, r = shiva_base(k)
    Wm.arms(r, far=(-70, -70, -10), near=(14, -40, 0)); Wm.palm(r, 'hand-far', LOOKS_SV[k]['skin'])
    in_hand(r, 'hand-near', TRIDENT)
    write(t, f'shiva-{k}')


if __name__ == '__main__':
    for k in 'ABC':
        yama(k); shiva(k)
