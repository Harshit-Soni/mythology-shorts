"""S03E07 cast, made in code from the library rigs, in the looks picked at the concept check (svg/04-asset-review.md).

vyasa          concept B: the sage rig, dark skin, tawny matted hair and beard, white cloth. Old: writing (seated, a palm-leaf
               book across his lap, a stylus), seated-calm, appearing (standing, a palm raised). Young (grown at once,
               1.54.3): young-leaving (the pandu rig, a tawny topknot, bark cloth, a hand raised as he speaks)
satyavati      concept A: the women's rig, dusky skin, a river-blue sari, a braid. Young: holding-baby, farewell. Queen (a gold
               crown, grey in her hair, years later): queen-thinking (+ __eyes-closed), queen-welcome
parashara      the sage rig, grey hair, saffron cloth: standing-calm
vaishampayana  the pandu rig as a young brahmin (topknot, sacred thread, white): reciting from a palm-leaf book

All poses face right; scenes mirror with flip.
Run from the repo root:  python3 episodes/S03E07-vyasa-wrote-himself-in/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e07-concepts']
spec = importlib.util.spec_from_file_location('k37', 'episodes/S03E07-vyasa-wrote-himself-in/svg/make-concepts.py')
K7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K7)
sys.argv = _argv
H, X, M, F, C, Wm, K, V, KC, Z = K7.H, K7.X, K7.M, K7.F, K7.C, K7.Wm, K7.K, K7.V, K7.KC, K7.Z
group, frag = C.group, C.frag
INK, GOLD, GOLD_D, NS = K7.INK, K7.GOLD, K7.GOLD_D, K7.NS
in_hand = K7.in_hand
EP = 'S03E07-vyasa-wrote-himself-in'
PICK = {'vyasa': 'B', 'satyavati': 'A'}
POSES = {}


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S03E07, made by episodes/{EP}/svg/make-cast.py.')):
        e = root.find(NS + tag)
        if e is not None:
            e.text = text
    name = f'{pose}__{expr}' if expr else pose
    path = f'{OUT}/{cid}/{name}.svg'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tree.write(path, encoding='unicode')
    POSES.setdefault(cid, [])
    if pose not in POSES[cid]:
        POSES[cid].append(pose)
    print('wrote', path)


def front(r, xml):
    group(r, 'character').extend(frag(xml))


# ================= Vyasa =================
def vyasa():
    cid, k = 'vyasa', PICK['vyasa']
    sk, cloth = K7.VY_SKIN, K7.LOOKS_VY[k]['cloth']
    t, r = K7.vyasa_base(k); F.m_arms(r, far=(-14, -44, 0), near=(-20, -62, 10)); in_hand(r, 'hand-near', K7.STYLUS, back=False); V.soft_brows(r)
    V.sit_cross(r, cloth, sk); front(r, K7.lap_book(540, 1300, 1.05))
    save(t, cid, 'writing', 'Vyasa · seated, writing on a palm-leaf book across his lap, written leaves piled beside him')
    t, r = K7.vyasa_base(k); F.m_arms(r, far=(-8, 6, 0), near=(10, -20, 0)); V.soft_brows(r)
    V.sit_cross(r, cloth, sk)
    save(t, cid, 'seated-calm', 'Vyasa · seated cross-legged, calm, listening')
    t, r = K7.vyasa_base(k); F.m_arms(r, far=(-24, -118, 20), near=(10, -20, 0)); Wm.palm(r, 'hand-far', sk); V.soft_brows(r)
    save(t, cid, 'appearing', 'Vyasa · standing, a palm raised: he has come at his mother\'s call')
    t, r = K7.vyasa_young(k); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); Wm.palm(r, 'hand-far', sk); M.male_brows(r, 'calm')
    save(t, cid, 'young-leaving', 'Vyasa, young · in bark cloth, a hand raised as he tells his mother "think of me, and I will come"')


# ================= Satyavati =================
def satyavati():
    cid, k = 'satyavati', PICK['satyavati']
    sk = K7.SV_LOOKS[k]['skin']
    t, r = K7.satyavati_base(k); Wm.arms(r, far=(8, 82, 20), near=(-5, -99, -20)); Wm.add_front(r, Wm.baby(515, 470, K7.VY_SKIN)); Wm.brows(r, 'up'); Wm.mouth(r, smile=True); Wm.head_tilt(r, 6)
    save(t, cid, 'holding-baby', 'Satyavati, young · holding her dark baby, tender')
    t, r = K7.satyavati_base(k); Wm.arms(r, far=(-28, -112, -6), near=(-5, -20, 0)); Wm.palm(r, 'hand-far', sk); Wm.brows(r, 'sad')
    save(t, cid, 'farewell', 'Satyavati, young · a hand raised in farewell to her son, sad')
    for expr in (None, 'eyes-closed'):
        t, r = K7.satyavati_base(k, queen=True); Wm.arms(r, far=(10, 117, 53), near=(-15, -116, -49))
        Wm.palm(r, 'hand-far', sk, narrow=True); Wm.palm(r, 'hand-near', sk, thread=True, narrow=True); Wm.brows(r, 'sad')
        if expr:
            M.eyes_closed(r); Wm.head_tilt(r, 5)
        save(t, cid, 'queen-thinking', 'Satyavati, the Kuru queen mother · palms together, worried' + (', eyes closed, thinking of her son' if expr else ''), expr)
    t, r = K7.satyavati_base(k, queen=True); Wm.arms(r, far=(-62, -22, -12), near=(-2, -12, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk, thread=True)
    Wm.brows(r, 'up'); Wm.mouth(r, smile=True)
    save(t, cid, 'queen-welcome', 'Satyavati, the Kuru queen mother · arms open to welcome her son, moved')


# ================= Parashara, Vaishampayana =================
def parashara():
    t, r = K7.parashara_base(); F.m_arms(r, far=(-8, 6, 0), near=(10, -20, 0)); V.soft_brows(r)
    save(t, 'parashara', 'standing-calm', 'Parashara · the sage, standing calm')


def vaishampayana():
    t, r = K7.vaishampayana_base(); Wm.arms(r, far=(-28, -112, -6), near=(-30, -70, 0)); Wm.palm(r, 'hand-far', K7.VA_SKIN)
    in_hand(r, 'hand-near', K7.BOOK_HELD, back=False); M.male_brows(r, 'calm')
    save(t, 'vaishampayana', 'reciting', 'Vaishampayana · reciting the Mahabharata from a palm-leaf book, a hand raised')


NEW = {
    'vyasa': dict(divine=False, name={'en': 'Vyasa (Krishna Dvaipayana, Vedavyasa)', 'hi': 'वेदव्यास'}, role='The sage who divided the Veda and composed the Mahabharata; grandfather of the Kauravas and the Pandavas; a Chiranjeevi',
                  look='Concept B: the sage rig, dark skin, tawny matted hair and beard, white cloth. Young: the pandu rig with a tawny topknot, bark cloth and a sacred thread.',
                  sourceNotes='MBh CE 1.57.69-75 (birth on a Yamuna island; divided the Veda), 1.99.14 (dark: Krishna), 1.100.5 (tawny matted hair, brown beard), 1.54 (at Janamejaya\'s sacrifice); Vishnu Purana 3.2.17, 3.3.21.'),
    'satyavati': dict(divine=False, name={'en': 'Satyavati', 'hi': 'सत्यवती'}, role="Vyasa's mother; a fisherman's daughter on the Yamuna, later Shantanu's queen and the Kuru queen mother",
                      look='Concept A: the women\'s rig, dusky skin, a river-blue sari with a gold border, a braid. Queen: a gold crown, grey in her hair, bangles.',
                      sourceNotes='MBh CE 1.57.54-71; 1.99.'),
    'parashara': dict(divine=False, name={'en': 'Parashara', 'hi': 'पराशर'}, role="A great sage; Vyasa's father (and the narrator of the Vishnu Purana)",
                      look='The sage rig, grey hair and beard, saffron cloth.', sourceNotes='MBh CE 1.57.56-69; Vishnu Purana 3.2.17 ("my son Vyasa").'),
    'vaishampayana': dict(divine=False, name={'en': 'Vaishampayana', 'hi': 'वैशम्पायन'}, role="Vyasa's pupil, who first recited the Mahabharata at Janamejaya's sacrifice",
                          look='The pandu rig as a young brahmin: topknot, sacred thread, white dhoti, a palm-leaf book.', sourceNotes='MBh CE 1.54.21-24; 1.57.74-75.'),
}


def character_json():
    for cid, d in NEW.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        exprs = sorted({f.split('__')[1] for f in files if '__' in f})
        out = {'id': cid, **d, 'poses': POSES[cid], 'expressions': exprs, 'appearsIn': ['S03E07'], 'files': files, 'facing': 'right',
               'facingByPose': {p: 'right' for p in POSES[cid]}, 'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    vyasa(); satyavati(); parashara(); vaishampayana()
    if OUT == 'assets/characters':
        character_json()
