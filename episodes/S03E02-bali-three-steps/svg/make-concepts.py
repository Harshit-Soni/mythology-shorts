"""S03E02 concept check: looks for Bali, Vamana, Vishnu and the giant form (Trivikrama), made in code from the
library rigs like every cast so far. The chosen looks become make-cast.py.

Run from the repo root:  python3 episodes/S03E02-bali-three-steps/svg/make-concepts.py <out_dir>
"""
import copy
import importlib.util
import os
import sys
import xml.etree.ElementTree as ET

_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('c31', 'episodes/S03E01-hanuman-never-died/svg/make-cast.py')
H = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H)
sys.argv = _argv
OUT = sys.argv[1]
X, M, F, C, Wm = H.X, H.M, H.F, H.C, H.Wm
group, frag, recolor, joint = C.group, C.frag, C.recolor, C.joint
INK, GOLD, GOLD_D, GOLD_L, NS = H.INK, H.GOLD, H.GOLD_D, H.GOLD_L, H.NS


def write(t, name):
    os.makedirs(OUT, exist_ok=True)
    t.write(f'{OUT}/{name}.svg', encoding='unicode')
    print('wrote', name)


def moustache(r, c='#241C1E'):
    group(r, 'head').extend(frag(f'<path d="M548 240 Q570 228 594 234 Q614 238 622 222 Q616 254 590 249 Q566 245 548 256 Q536 252 548 240Z" fill="{c}" transform="translate(10 -12)" />'))


def tall_crown(r, gem='#C9463A'):
    group(r, 'crown').set('transform', 'translate(510 115) scale(1.15 1.45) translate(-510 -115)')
    group(r, 'head').extend(frag(f'<circle cx="530" cy="70" r="10" fill="{gem}" stroke="{INK}" stroke-width="3" />'))


# ---------- Bali ----------
LOOKS_B = {
    'A': dict(name='Kerala Mahabali: warm skin, red and gold', skin=('#E3B27E', '#CC955E', '#A6703E'),
              dhoti={'#FFF8E9': '#C9463A', '#F3EEDF': '#A93528', '#D6C7AF': '#86261C', '#B7A68F': '#5E1810'}, sash={'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}),
    'B': dict(name='dark asura king: indigo-grey, purple and gold', skin=('#6E6A8E', '#58547A', '#3E3A5C'),
              dhoti={'#FFF8E9': '#6A3E8E', '#F3EEDF': '#552E76', '#D6C7AF': '#3E2058', '#B7A68F': '#2A143E'}, sash={'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}),
    'C': dict(name='bronze: deep bronze skin, maroon and gold', skin=('#A0683E', '#86522C', '#62381A'),
              dhoti={'#FFF8E9': '#7E2234', '#F3EEDF': '#661A2A', '#D6C7AF': '#4C121E', '#B7A68F': '#330A12'}, sash={'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}),
}


def bali(k):
    L = LOOKS_B[k]
    t, r = F.pandu(L['skin'], L['dhoti'], L['sash'])
    tall_crown(r); moustache(r); M.male_brows(r, 'calm'); X.k_smile(r)
    Wm.arms(r, far=(-62, -30, -20), near=(10, -24, 0)); Wm.palm(r, 'hand-far', L['skin'])
    write(t, f'bali-{k}')


# ---------- Vamana ----------
def umbrella():
    """A brahmin student's parasol for the far hand (hand-local; the shaft runs up -y)."""
    return (f'<g transform="translate(0 30)"><path d="M0 120 L0 -520" stroke="{INK}" stroke-width="12" /><path d="M0 120 L0 -520" stroke="#8A5A2A" stroke-width="6" />'
            f'<path d="M-260 -470 Q0 -640 260 -470 Q130 -500 0 -490 Q-130 -500 -260 -470Z" fill="#E8C66A" stroke="{INK}" stroke-width="7" />'
            + ''.join(f'<path d="M0 -600 L{x} -478" stroke="#B8923A" stroke-width="5" />' for x in (-200, -100, 0, 100, 200))
            + f'<circle cx="0" cy="-606" r="14" fill="{GOLD}" stroke="{INK}" stroke-width="4" /></g>')


def kamandalu():
    return (f'<g transform="translate(0 60)"><path d="M-46 0 Q-60 80 0 96 Q60 80 46 0 Q30 -14 0 -14 Q-30 -14 -46 0Z" fill="#B4643A" stroke="{INK}" stroke-width="5" />'
            f'<path d="M46 20 Q86 6 96 -30" stroke="{INK}" stroke-width="9" /><path d="M46 20 Q86 6 96 -30" stroke="#B4643A" stroke-width="5" />'
            f'<path d="M-30 -14 Q0 -60 30 -14" stroke="{INK}" stroke-width="5" /></g>')


LOOKS_V = {
    'A': dict(name='shyama blue-dark, saffron cloth (Vishnu as a boy)', skin=('#4E6A9E', '#3E5686', '#2A3C62'),
              dhoti={'#FFF8E9': '#E8A64A', '#F3EEDF': '#D08A2E', '#D6C7AF': '#A86A1E', '#B7A68F': '#7E4E12'}),
    'B': dict(name='dark brown, ochre cloth (an ordinary brahmin boy)', skin=('#8E5E3A', '#764C2A', '#56361A'),
              dhoti={'#FFF8E9': '#D8B070', '#F3EEDF': '#C09A58', '#D6C7AF': '#9A7A40', '#B7A68F': '#6E5428'}),
}
DEERSKIN = {'#F3EEDF': '#C8A27A', '#D6C7AF': '#A6805A'}


def vamana(k):
    L = LOOKS_V[k]
    t, r = F.pandu(L['skin'], L['dhoti'], DEERSKIN)
    M.hide(r, 'crown')
    group(r, 'head').extend(frag(f'<path d="M478 142 Q520 96 588 132 Q566 108 528 108 Q496 112 478 142Z" fill="#2A2224" /><ellipse cx="500" cy="104" rx="26" ry="20" fill="#2A2224" stroke="{INK}" stroke-width="3" />'))  # topknot
    group(r, 'upper-body').extend(frag(f'<path d="M424 350 Q520 520 610 640" stroke="#F4EFE2" stroke-width="6" />'))  # sacred thread
    Wm.arms(r, far=(-30, -70, 100), near=(16, -44, 0)); M.male_brows(r, 'calm'); X.k_smile(r)
    h = group(r, 'hand-far')
    for n, e in enumerate(frag(umbrella())):
        h.insert(n, e)
    group(r, 'hand-near').extend(frag(kamandalu()))
    H.baby(r, head=1.25)
    group(r, 'canvas-placement').set('transform', group(r, 'canvas-placement').get('transform').replace('scale(0.55)', 'scale(0.62)'))
    write(t, f'vamana-{k}')


# ---------- Vishnu ----------
CHAKRA = (f'<g><circle r="58" fill="{GOLD_L}" stroke="{INK}" stroke-width="5" /><circle r="40" fill="none" stroke="{GOLD_D}" stroke-width="4" />'
          + ''.join(f'<path d="M0 -58 L8 -76 L-8 -76Z" fill="{GOLD}" stroke="{INK}" stroke-width="2" transform="rotate({a})" />' for a in range(0, 360, 30))
          + f'<circle r="12" fill="{GOLD_D}" /></g>')
CONCH = (f'<g><path d="M-30 -40 Q20 -60 40 -10 Q50 30 10 50 Q-30 60 -40 20 Q-46 -10 -30 -40Z" fill="#F7F2E6" stroke="{INK}" stroke-width="5" />'
         f'<path d="M-20 -20 Q10 -30 20 0 Q20 24 0 30" stroke="#C9C0AE" stroke-width="4" /></g>')
LOOKS_VI = {
    'A': dict(name='four arms: conch and discus held up behind, deep blue', skin=('#3E5A9E', '#2F4886', '#1F3262'), arms=4),
    'B': dict(name='two arms; the discus floats at his shoulder, deep blue', skin=('#3E5A9E', '#2F4886', '#1F3262'), arms=2),
}
V_DHOTI = {'#FFF8E9': '#F2C230', '#F3EEDF': '#DDA81E', '#D6C7AF': '#B78514', '#B7A68F': '#86600C'}
V_SASH = {'#F3EEDF': '#C9463A', '#D6C7AF': '#93301F'}


def vishnu(k):
    L = LOOKS_VI[k]
    t, r = F.pandu(L['skin'], V_DHOTI, V_SASH)
    tall_crown(r, '#2E8A6E'); M.halo(r, rad=170); M.male_brows(r, 'calm'); X.k_smile(r)
    Wm.arms(r, far=(-34, -100, -10), near=(10, -24, 0)); Wm.palm(r, 'hand-far', L['skin'])
    if L['arms'] == 4:
        sk0, sk1 = L['skin'][0], L['skin'][1]
        extra = ''.join(f'<g transform="translate({x} 420) rotate({rot})"><path d="M-24 0 Q-30 120 -10 230 L26 230 Q34 120 24 0Z" fill="{sk1}" stroke="{INK}" stroke-width="4" />'
                        f'<g transform="translate(8 270)">{obj}</g></g>' for x, rot, obj in ((410, 150, CONCH), (620, -150, CHAKRA)))
        H.behind(r, extra)
    else:
        group(r, 'upper-body').extend(frag(f'<g transform="translate(700 300)">{CHAKRA}</g>'))
    write(t, f'vishnu-{k}')


# ---------- Trivikrama (the giant form) ----------
spec = importlib.util.spec_from_file_location('p31', 'episodes/S03E01-hanuman-never-died/svg/make-props.py')
_argv = sys.argv; sys.argv = sys.argv[:1]
PR = importlib.util.module_from_spec(spec); spec.loader.exec_module(PR)
sys.argv = _argv


def trivikrama(k):
    W, Hh = 1000, 1300
    if k == 'A':      # a giant of gold light
        body = PR.glow(500, 600, 600, '#FFE6B0', 4, .14) + PR.fig('krishna/rising.svg', 500, 1280, 0.8, '#F6D27A', rim='#FFF4D6')
    else:             # the night sky in a giant's shape: deep blue, full of stars
        import random
        random.seed(3)
        body = PR.glow(500, 600, 600, '#9CB8F0', 3, .12) + PR.fig('krishna/rising.svg', 500, 1280, 0.8, '#1E2C5E', rim='#9CB8F0')
        body += ''.join(f'<circle cx="{random.uniform(330, 670):.0f}" cy="{random.uniform(80, 1250):.0f}" r="{random.choice((2, 3, 4))}" fill="#FFF4D6" />' for _ in range(90))
    svg = f'<svg xmlns="{PR.SVG}" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" fill="none" stroke-linecap="round" stroke-linejoin="round" style="background:#2E3A6E">{body}</svg>'
    ET.fromstring(svg)
    open(f'{OUT}/trivikrama-{k}.svg', 'w').write(svg)
    print('wrote', f'trivikrama-{k}')


if __name__ == '__main__':
    for k in 'ABC':
        bali(k)
    for k in 'AB':
        vamana(k); vishnu(k); trivikrama(k)
