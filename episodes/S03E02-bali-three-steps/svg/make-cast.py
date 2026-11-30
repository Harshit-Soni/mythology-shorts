"""S03E02 cast, made in code from the library rigs, in the looks picked at the concept check (svg/04-concept-brief.md:
Bali A, Vamana A, Vishnu A, Trivikrama B).

Bali          <- pandu rig: warm skin, a tall crown, a curled moustache, red and gold: a generous king, never a monster
Vamana        <- pandu rig at child size: shyama blue-dark, saffron cloth, deerskin, sacred thread, topknot, parasol, water-pot
Shukracharya  <- the sage rig: an old guru in white, white hair and beard; worried, then cursing
Vishnu        <- pandu rig: deep blue, four arms (conch and discus), tall crown, halo; blessing

All poses face right; scenes mirror with flip.
Run from the repo root:  python3 episodes/S03E02-bali-three-steps/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e02-concepts']   # make-concepts reads an out dir at import; nothing is written
spec = importlib.util.spec_from_file_location('k32', 'episodes/S03E02-bali-three-steps/svg/make-concepts.py')
KC = importlib.util.module_from_spec(spec)
spec.loader.exec_module(KC)
sys.argv = _argv
H, X, M, F, C, Wm = KC.H, KC.X, KC.M, KC.F, KC.C, KC.Wm
V, K = X.V, X.K
group, frag, recolor = C.group, C.frag, C.recolor
INK, GOLD, GOLD_D, GOLD_L, NS = KC.INK, KC.GOLD, KC.GOLD_D, KC.GOLD_L, KC.NS
EP = 'S03E02-bali-three-steps'


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S03E02, made by episodes/{EP}/svg/make-cast.py.')):
        e = root.find(NS + tag)
        if e is not None:
            e.text = text
    name = f'{pose}__{expr}' if expr else pose
    path = f'{OUT}/{cid}/{name}.svg'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tree.write(path, encoding='unicode')
    print('wrote', path)


def in_hand(r, gid, xml, back=True):
    h = group(r, gid)
    for n, e in enumerate(frag(xml)):
        if back:
            h.insert(n, e)
        else:
            h.append(e)


# ================= Bali =================
LB = KC.LOOKS_B['A']
B_SKIN, B_DHOTI, B_SASH = LB['skin'], LB['dhoti'], LB['sash']
B_BAND = '#86261C'
GOLD_POT = (f'<g transform="translate(0 70)"><path d="M-56 0 Q-70 90 0 110 Q70 90 56 0 Q36 -16 0 -16 Q-36 -16 -56 0Z" fill="{GOLD}" stroke="{INK}" stroke-width="5" />'
            f'<path d="M-40 20 Q0 34 40 20" stroke="{GOLD_D}" stroke-width="5" /><path d="M56 16 Q100 0 110 -40" stroke="{INK}" stroke-width="10" /><path d="M56 16 Q100 0 110 -40" stroke="{GOLD}" stroke-width="6" />'
            f'<path d="M110 -40 q10 16 2 40" stroke="#7FB8D8" stroke-width="8" opacity="0.9" /></g>')
COINS = ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="{GOLD}" stroke="{INK}" stroke-width="3" />' for x, y in ((-20, 70), (10, 60), (0, 86), (24, 80)))


def bali_base():
    t, r = F.pandu(B_SKIN, B_DHOTI, B_SASH)
    KC.tall_crown(r); KC.moustache(r); M.male_brows(r, 'calm')
    return t, r


def b_face(r, mood):
    if mood == 'smile':
        X.k_smile(r)
    elif mood == 'awed':
        M.male_brows(r, 'up'); M.mouth_open(r)
    elif mood == 'moved':
        M.male_brows(r, 'up'); X.k_smile(r)
    elif mood == 'firm':
        M.male_brows(r, 'angry')


def bali():
    cid, sk = 'bali', B_SKIN
    for expr in (None, 'smile', 'awed'):
        t, r = bali_base(); Wm.arms(r, far=(-8, 8, 0), near=(10, -16, 0)); b_face(r, expr or 'calm')
        save(t, cid, 'standing', 'Bali · standing, a king' + (f', {expr}' if expr else ''), expr)
    for expr in (None, 'smile'):
        t, r = bali_base(); Wm.arms(r, far=(-22, 30, 0), near=(20, -30, 0)); b_face(r, expr or 'calm')
        V.sit_cross(r, tuple(B_DHOTI[k] for k in ('#FFF8E9', '#F3EEDF', '#D6C7AF', '#B7A68F')), sk)
        save(t, cid, 'enthroned', 'Bali · seated on a throne' + (f', {expr}' if expr else ''), expr)
    t, r = bali_base(); Wm.arms(r, far=(-70, -26, -10), near=(10, -24, 0)); Wm.palm(r, 'hand-far', sk); in_hand(r, 'hand-far', COINS, back=False); b_face(r, 'smile')
    save(t, cid, 'giving', 'Bali · holding out gold in an open hand, smiling')
    t, r = bali_base(); Wm.arms(r, far=(-104, -10, 0), near=(60, -10, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk); b_face(r, 'smile'); M.tilt(r, -6)
    save(t, cid, 'arms-wide', 'Bali · arms wide, smiling: ask for more!')
    t, r = bali_base(); Wm.arms(r, far=(-64, -40, 30), near=(-30, -84, 0)); in_hand(r, 'hand-far', GOLD_POT); b_face(r, 'calm'); M.tilt(r, 6)
    save(t, cid, 'pouring-water', 'Bali · pouring water from a golden pot to seal the gift')
    t, r = bali_base(); Wm.arms(r, far=(-2, 6, 0), near=(16, -146, 40)); b_face(r, 'calm'); M.tilt(r, -3)
    save(t, cid, 'resolute', 'Bali · a hand on his heart, calm and firm: a promise is a promise')
    t, r = bali_base(); M.folded_hands(r, sk); K.sit_kneel(r, B_DHOTI, B_BAND, lean=26); M.tilt(r, 16); M.eyes_closed(r)
    save(t, cid, 'kneeling-bowed', 'Bali · kneeling, head bowed, palms joined: on my head')
    t, r = bali_base(); M.folded_hands(r, sk); K.sit_kneel(r, B_DHOTI, B_BAND, lean=0); M.tilt(r, -10); Wm.eyes_up(r); b_face(r, 'moved')
    save(t, cid, 'kneeling-bowed', 'Bali · kneeling, palms joined, looking up, moved', 'moved')


# ================= Vamana =================
LV = KC.LOOKS_V['A']


def vamana_base():
    t, r = F.pandu(LV['skin'], LV['dhoti'], KC.DEERSKIN)
    M.hide(r, 'crown')
    group(r, 'head').extend(frag('<path d="M478 142 Q520 96 588 132 Q566 108 528 108 Q496 112 478 142Z" fill="#2A2224" /><ellipse cx="500" cy="104" rx="26" ry="20" fill="#2A2224" stroke="#2B1F1C" stroke-width="3" />'))
    group(r, 'upper-body').extend(frag('<path d="M424 350 Q520 520 610 640" stroke="#F4EFE2" stroke-width="6" />'))
    M.male_brows(r, 'calm'); X.k_smile(r)
    return t, r


def child(r):
    H.baby(r, head=1.25)
    cp = group(r, 'canvas-placement')
    cp.set('transform', cp.get('transform').replace('scale(0.55)', 'scale(0.62)'))


def vamana():
    cid, sk = 'vamana', LV['skin']
    t, r = vamana_base(); Wm.arms(r, far=(-30, -70, 100), near=(16, -44, 0)); in_hand(r, 'hand-far', KC.umbrella()); in_hand(r, 'hand-near', KC.kamandalu(), back=False); child(r)
    save(t, cid, 'standing', 'Vamana · a small brahmin boy with a parasol and a water-pot, calm')
    t, r = vamana_base(); Wm.arms(r, far=(-30, -70, 100), near=(24, -30, 0)); in_hand(r, 'hand-far', KC.umbrella()); in_hand(r, 'hand-near', KC.kamandalu(), back=False); M.lean(r, 4); child(r)
    save(t, cid, 'walking', 'Vamana · walking in, parasol up')
    t, r = vamana_base(); Wm.arms(r, far=(-40, -110, -10), near=(16, -44, 0)); Wm.palm(r, 'hand-far', sk); in_hand(r, 'hand-near', KC.kamandalu(), back=False); child(r)
    save(t, cid, 'asking', 'Vamana · a hand raised as he asks for three steps')


# ================= Shukracharya =================
SH_CLOTH = ('#F4EFE2', '#E2DAC6', '#BFB49C', '#948A72')
SH_HAIR = ('#B9B2A6', '#D4CEC2', '#E8E4DA', '#F6F3EC', '#FFFFFF')
SH_SKIN = ('#E3B486', '#CC9A6A', '#A6744A')


def shukracharya():
    cid = 'shukracharya'
    t, r = K.sage(K.CALM, SH_CLOTH, SH_HAIR, SH_SKIN); F.m_arms(r, far=(-70, -24, -10), near=(16, -10, 0)); Wm.palm(r, 'hand-far', SH_SKIN); M.male_brows(r, 'sad'); M.lean(r, 6)
    save(t, cid, 'warning', 'Shukracharya · an old guru, a hand held out to stop him, worried')
    t, r = K.sage(K.CALM, SH_CLOTH, SH_HAIR, SH_SKIN); F.m_arms(r, far=(-150, -20, 0), near=(16, -10, 0)); Wm.palm(r, 'hand-far', SH_SKIN); M.male_brows(r, 'angry'); M.mouth_open(r)
    save(t, cid, 'cursing', 'Shukracharya · a palm raised high, cursing')


# ================= Vishnu =================
def vishnu():
    L = KC.LOOKS_VI['A']
    t, r = F.pandu(L['skin'], KC.V_DHOTI, KC.V_SASH)
    KC.tall_crown(r, '#2E8A6E'); M.halo(r, rad=170); M.male_brows(r, 'calm'); X.k_smile(r)
    Wm.arms(r, far=(-34, -100, -10), near=(10, -24, 0)); Wm.palm(r, 'hand-far', L['skin'])
    sk1 = L['skin'][1]
    H.behind(r, ''.join(f'<g transform="translate({x} 420) rotate({rot})"><path d="M-24 0 Q-30 120 -10 230 L26 230 Q34 120 24 0Z" fill="{sk1}" stroke="{INK}" stroke-width="4" />'
                        f'<circle cx="8" cy="236" r="30" fill="{sk1}" stroke="{INK}" stroke-width="4" /><g transform="translate(8 286)">{obj}</g></g>'
                        for x, rot, obj in ((420, 150, KC.CONCH), (610, -150, KC.CHAKRA))))
    save(t, 'vishnu', 'blessing', 'Vishnu · four arms, conch and discus, a palm raised in blessing')


def character_json():
    cast = {
        'bali': dict(divine=False, name={'en': 'Bali (Mahabali)', 'hi': 'बलि'}, role='The generous asura king, grandson of Prahlada; a Chiranjeevi',
                     look='Concept A: warm skin, a tall gold crown, a curled moustache, red and gold. Never a monster.', sourceNotes='Bhagavata 8.15-23; Valmiki 1.28. Colours are a design choice.',
                     poses=['standing', 'enthroned', 'giving', 'arms-wide', 'pouring-water', 'resolute', 'kneeling-bowed']),
        'vamana': dict(divine=True, name={'en': 'Vamana', 'hi': 'वामन'}, role='Vishnu as a dwarf brahmin boy', look='Concept A: shyama blue-dark, saffron cloth, deerskin, sacred thread, topknot, parasol, water-pot; child size.',
                       sourceNotes='Bhagavata 8.18.2, 14-17, 23-25.', poses=['standing', 'walking', 'asking']),
        'shukracharya': dict(divine=False, name={'en': 'Shukracharya', 'hi': 'शुक्राचार्य'}, role="Bali's guru, of Bhrigu's line", look='The sage rig: white cloth, white hair and beard.',
                             sourceNotes='Bhagavata 8.19.29-43, 8.20.14-15. Two eyes: the lost-eye story is a later telling.', poses=['warning', 'cursing']),
        'vishnu': dict(divine=True, name={'en': 'Vishnu', 'hi': 'विष्णु'}, role='The preserver', look='Concept A: deep blue, four arms with conch and discus, a tall crown, yellow silk, halo.',
                       sourceNotes='Not to be mistaken for Krishna or Rama: four arms, discus, no peacock feather, no bow.', poses=['blessing']),
    }
    for cid, d in cast.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        out = {'id': cid, **d, 'appearsIn': ['S03E02'], 'files': files, 'facing': 'right', 'facingByPose': {p: 'right' for p in d['poses']},
               'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    bali(); vamana(); shukracharya(); vishnu(); character_json()
