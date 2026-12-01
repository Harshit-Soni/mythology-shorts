"""S03E03 cast, made in code from the library rigs, in the looks picked at the concept check (svg/04-concept-brief.md: all A).

Ravana      <- pandu rig: dark "like a heap of collyrium" (6.98.6), maroon and gold, tall crown, moustache;
               nine smaller bare-headed heads in a fan behind the crowned main head (concept A)
Vibhishana  <- pandu rig: the same dark family skin (slate), white and silver, a smaller crown; the tall crown once he is king
Brahma      <- the sage rig: golden skin, red cloth, white beard, three of four faces, gold crowns, halo, standing on a lotus
Lakshmana   <- pandu rig like Rama's: fair skin, yellow silk, green sash, quiver; pouring sea water from a gold pot (6.13.7-9)

All poses face right; scenes mirror with flip.
Run from the repo root:  python3 episodes/S03E03-vibhishana-chose-dharma/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e03-concepts']   # make-concepts reads an out dir at import; nothing is written
spec = importlib.util.spec_from_file_location('k33', 'episodes/S03E03-vibhishana-chose-dharma/svg/make-concepts.py')
K3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K3)
sys.argv = _argv
KC = K3.KC
H, X, M, F, C, Wm = KC.H, KC.X, KC.M, KC.F, KC.C, KC.Wm
V, K = X.V, X.K
group, frag = C.group, C.frag
INK, GOLD, GOLD_D, NS = KC.INK, KC.GOLD, KC.GOLD_D, KC.NS
EP = 'S03E03-vibhishana-chose-dharma'
SEAT = ('#FFF8E9', '#F3EEDF', '#D6C7AF', '#B7A68F')


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S03E03, made by episodes/{EP}/svg/make-cast.py.')):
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


# ================= Ravana =================
RV_SKIN = K3.RV_SKIN


def rv_base(mood):
    t, r = F.pandu(RV_SKIN, K3.RV_DHOTI, K3.RV_SASH)
    KC.tall_crown(r); KC.moustache(r)
    M.male_brows(r, {'proud': 'angry', 'calm': 'calm', 'furious': 'angry'}[mood])
    if mood == 'proud':
        X.k_smile(r)
    elif mood == 'furious':
        M.mouth_open(r)
    return t, r


def heads(r):
    K3.extra_heads(r, K3.FAN, scale=0.62)     # after the face is set, so all ten faces agree


def ravana():
    cid, sk = 'ravana', RV_SKIN
    for expr in (None, 'proud'):
        t, r = rv_base(expr or 'calm'); Wm.arms(r, far=(-22, 30, 0), near=(20, -30, 0)); V.sit_cross(r, tuple(K3.RV_DHOTI[k] for k in SEAT), sk); heads(r)
        save(t, cid, 'enthroned', 'Ravana · ten-headed, seated on his throne' + (', proud' if expr else ''), expr)
    t, r = rv_base('calm'); M.folded_hands(r, sk); M.eyes_closed(r); heads(r)
    save(t, cid, 'tapas', 'Ravana · standing in penance, palms joined, eyes closed')
    for expr in (None, 'proud'):
        t, r = rv_base(expr or 'calm'); Wm.arms(r, far=(-70, -60, -10), near=(10, -24, 0)); Wm.palm(r, 'hand-far', sk); heads(r)
        save(t, cid, 'asking', 'Ravana · an open hand held out as he asks for his boon' + (', proud' if expr else ''), expr)
    t, r = rv_base('furious'); Wm.arms(r, far=(-100, -10, 0), near=(16, -40, 0)); V.Z.pointing(r, 'hand-far', sk); heads(r)
    save(t, cid, 'furious', 'Ravana · pointing, shouting: shame on you')


# ================= Vibhishana =================
LV = K3.LOOKS_VB['A']
VB_SKIN = LV['skin']
VB_BAND = '#6E90B4'


def vb_base(mood='calm', king=False):
    t, r = F.pandu(VB_SKIN, LV['dhoti'], LV['sash'])
    if king:
        KC.tall_crown(r, '#6E90B4')
    else:
        group(r, 'crown').set('transform', 'translate(510 115) scale(0.85 0.8) translate(-510 -115)')
    if mood == 'calm':
        M.male_brows(r, 'calm'); X.k_smile(r)
    elif mood == 'worried':
        M.male_brows(r, 'sad')
    elif mood == 'moved':
        M.male_brows(r, 'up'); X.k_smile(r)
    return t, r


def vibhishana():
    cid, sk = 'vibhishana', VB_SKIN
    t, r = vb_base(); M.folded_hands(r, sk); Wm.eyes_up(r)
    save(t, cid, 'praying', 'Vibhishana · palms joined, looking up, calm: let my mind stay with what is right')
    for expr in (None, 'worried'):
        t, r = vb_base(expr or 'calm'); Wm.arms(r, far=(-90, -30, 0), near=(-40, -70, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk); M.lean(r, 5)
        save(t, cid, 'pleading', 'Vibhishana · both hands held out, pleading: give her back' + (', worried' if expr else ''), expr)
    t, r = vb_base(); Wm.arms(r, far=(-150, -20, 0), near=(-120, 10, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk)
    H.whole(r, 'rotate(-30 500 900)')
    save(t, cid, 'flying', 'Vibhishana · rising into the sky, both arms reaching ahead (6.10.12; the mace he carried is left out so it never covers his face)')
    for expr in (None, 'moved'):
        t, r = vb_base(expr or 'calm'); Wm.arms(r, far=(-8, 8, 0), near=(10, -16, 0))
        save(t, cid, 'standing', 'Vibhishana · standing, arms at his sides, calm' + (', moved' if expr else ''), expr)
    for expr in (None, 'moved'):
        t, r = vb_base(expr or 'calm'); M.folded_hands(r, sk); K.sit_kneel(r, LV['dhoti'], VB_BAND, lean=4); M.tilt(r, 8)
        if expr:
            M.eyes_closed(r)
        save(t, cid, 'kneeling', 'Vibhishana · kneeling, palms joined, head bowed to be anointed' + (', moved' if expr else ''), expr)
    t, r = vb_base(king=True); Wm.arms(r, far=(-22, 30, 0), near=(20, -30, 0)); V.sit_cross(r, tuple(LV['dhoti'][k] for k in SEAT), sk)
    save(t, cid, 'enthroned', 'Vibhishana · king of Lanka, seated on the throne, the tall crown, calm')


# ================= Brahma =================
LB = K3.LOOKS_BR['A']
LOTUS = ('<g id="lotus">'
         + ''.join(f'<path d="M500 1560 Q{500 + dx * 0.55:.0f} {1460 - abs(dx) * 0.05:.0f} {500 + dx} {1520 + abs(dx) * 0.1:.0f} Q{500 + dx * 0.7:.0f} 1575 500 1575Z" fill="{f}" stroke="{INK}" stroke-width="4" />'
                   for dx, f in ((-260, '#E07A92'), (260, '#E07A92'), (-190, '#F29AAE'), (190, '#F29AAE'), (-110, '#F6B6C4'), (110, '#F6B6C4')))
         + f'<ellipse cx="500" cy="1572" rx="250" ry="22" fill="#5E8A4E" stroke="{INK}" stroke-width="4" /></g>')


def brahma_base(mood):
    t, r = K.sage(K.CALM, LB['cloth'], K3.BR_HAIR, LB['skin'])
    F.m_arms(r, far=(-125, -30, -10), near=(16, -10, 0)); Wm.palm(r, 'hand-far', LB['skin'])
    group(r, 'head').extend(frag(f'<path d="M462 112 Q520 60 590 110 L578 80 L556 92 L532 54 L508 92 L486 74 L474 100Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" />'))
    if mood == 'smile':
        X.k_smile(r)
    K3.extra_heads(r, [(-86, 6), (78, 4)], scale=0.86, crowns=True)
    M.halo(r, rad=190); group(r, 'halo').set('opacity', '0.6')
    ch = group(r, 'character')
    ch.extend(frag(LOTUS))
    return t, r


def brahma():
    for expr in (None, 'smile'):
        t, r = brahma_base(expr or 'calm')
        save(t, 'brahma', 'blessing', 'Brahma · four-faced (three seen), on a lotus, a palm raised in blessing' + (', smiling' if expr else ''), expr)


# ================= Lakshmana =================
L_SKIN = ('#EDC594', '#D6A876', '#B08250')
L_DHOTI = KC.V_DHOTI
L_SASH = {'#F3EEDF': '#3E8A5A', '#D6C7AF': '#2A6440'}


def lakshmana():
    import importlib.util as iu
    s = iu.spec_from_file_location('c32', 'episodes/S03E02-bali-three-steps/svg/make-cast.py')
    sys.argv = [sys.argv[0], '/tmp/unused-s03e03-cast']
    B = iu.module_from_spec(s); s.loader.exec_module(B)
    sys.argv = _argv
    t, r = F.pandu(L_SKIN, L_DHOTI, L_SASH)
    M.male_brows(r, 'calm'); X.k_smile(r)
    H.behind(r, H.QUIVER)
    Wm.arms(r, far=(-64, -40, 30), near=(-30, -84, 0)); in_hand(r, 'hand-far', B.GOLD_POT); M.tilt(r, 6)
    save(t, 'lakshmana', 'pouring-water', 'Lakshmana · pouring sea water from a gold pot: anointing a king')


def character_json():
    cast = {
        'ravana': dict(divine=False, name={'en': 'Ravana', 'hi': 'रावण'}, role='The ten-headed rakshasa king of Lanka',
                       look='Concept A: dark slate-blue skin, maroon and gold, a tall crown and moustache on the main head; nine smaller bare heads in a fan behind it.',
                       sourceNotes='Valmiki CE 6.98.6 (dark, like collyrium); Dashagriva, ten-necked (7.9). Colours are a design choice. Proud and fearsome, never a cartoon.',
                       poses=['enthroned', 'tapas', 'asking', 'furious']),
        'vibhishana': dict(divine=False, name={'en': 'Vibhishana', 'hi': 'विभीषण'}, role="Ravana's youngest brother, who chose dharma; king of Lanka; a Chiranjeevi",
                           look='Concept A: dark slate skin (his brother\'s family), white and silver, a smaller crown; the tall crown when enthroned.',
                           sourceNotes='Valmiki CE 7.9.27 (dharmatma), 7.10.27-30, 6.10.12 (rises into the sky, mace in hand). Calm and dignified, never sly.',
                           poses=['praying', 'pleading', 'flying', 'standing', 'kneeling', 'enthroned']),
        'brahma': dict(divine=True, name={'en': 'Brahma', 'hi': 'ब्रह्मा'}, role='The creator, Pitamaha, giver of boons',
                       look='Concept A: golden skin, red cloth, white beard, four faces (three seen) with gold crowns, halo, on a lotus.',
                       sourceNotes='Four faces and the lotus are the traditional iconography; colours are a design choice.', poses=['blessing']),
        'lakshmana': dict(divine=False, name={'en': 'Lakshmana', 'hi': 'लक्ष्मण'}, role="Rama's brother",
                          look="Rama's rig: fair skin, yellow silk, green sash, crown, quiver.", sourceNotes='Valmiki CE 6.13.7-9: he anoints Vibhishana with sea water at Rama\'s word.',
                          poses=['pouring-water']),
    }
    for cid, d in cast.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        out = {'id': cid, **d, 'appearsIn': ['S03E03'], 'files': files, 'facing': 'right', 'facingByPose': {p: 'right' for p in d['poses']},
               'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    ravana(); vibhishana(); brahma(); lakshmana(); character_json()
