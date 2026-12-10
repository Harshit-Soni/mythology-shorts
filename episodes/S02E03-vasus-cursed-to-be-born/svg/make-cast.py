"""S02E03 cast, made in code from the library rigs (reuse before create).

vasishtha  NEW: the sage rig, white hair and beard, ochre-yellow cloth, a tulasi bead string: cursing (angry, a palm thrown up),
           palm-raised (calm, softening the curse)
shantanu   his S03E06 look (the pandu rig, indigo and gold, tall crown, moustache): grieving (head bowed, eyes closed, silent),
           stopping (a palm flung out, shouting)
ganga      her S01E04 look: holding-light (a small light cradled in her arms; never a baby)

All poses face right; scenes mirror with flip.
Run from the repo root:  python3 episodes/S02E03-vasus-cursed-to-be-born/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s02e03-concepts']
spec = importlib.util.spec_from_file_location('k21', 'episodes/S02E01-ashwatthama-cursed-to-wander/svg/make-concepts.py')
K1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K1)
spec = importlib.util.spec_from_file_location('k36', 'episodes/S03E06-kripa-born-in-the-reeds/svg/make-concepts.py')
K36 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K36)
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location('c04', 'episodes/S01E04-amba-vow-bhishma/svg/make-cast.py')
E4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E4)
sys.argv = _argv
H, X, M, F, C, Wm, K, V = K1.H, K1.X, K1.M, K1.F, K1.C, K1.Wm, K1.K, K1.V
group, frag = C.group, C.frag
INK, GOLD, GOLD_D, NS = K1.INK, K1.GOLD, K1.GOLD_D, K1.NS
EP = 'S02E03-vasus-cursed-to-be-born'
POSES = {}


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S02E03, made by episodes/{EP}/svg/make-cast.py.')):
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


# ================= Vasishtha =================
VS_HAIR = ('#8F887C', '#B9B2A6', '#DAD4C8', '#F2EEE6', '#FFFFFF')
VS_SKIN = ('#E3B283', '#CC9666', '#A46E44')
VS_CLOTH = ('#E2B84A', '#C9982E', '#A0741C', '#70500E')     # ochre yellow, apart from Maitreya's terracotta and Narada's saffron


def vasishtha_base():
    t, r = K.sage(K.CALM, VS_CLOTH, VS_HAIR, VS_SKIN)
    group(r, 'upper-body').extend(frag(
        '<path d="M430 372 Q520 470 610 372" stroke="#6A4A2A" stroke-width="4" fill="none" />'
        + ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#8A5A2E" stroke="{INK}" stroke-width="1.5" />'
                  for x, y in ((446, 392), (470, 412), (496, 424), (520, 428), (544, 424), (570, 412), (594, 392)))))
    return t, r


def vasishtha():
    t, r = vasishtha_base(); F.m_arms(r, far=(-24, -118, 20), near=(10, -20, 0)); Wm.palm(r, 'hand-far', VS_SKIN); M.male_brows(r, 'angry'); M.tilt(r, -4)
    save(t, 'vasishtha', 'cursing', 'Vasishtha · furious, a palm thrown up: the curse')
    t, r = vasishtha_base(); F.m_arms(r, far=(-20, -90, -20), near=(10, -20, 0)); Wm.palm(r, 'hand-far', VS_SKIN); V.soft_brows(r)
    save(t, 'vasishtha', 'palm-raised', 'Vasishtha · calmer, a palm raised, softening the curse')


# ================= Shantanu =================
def shantanu():
    L = K36.LOOKS_SN['A']; sk = L['skin']
    t, r = K36.shantanu_base('A'); Wm.arms(r, far=(14, 10, 0), near=(-14, -10, 0)); M.eyes_closed(r); M.male_brows(r, 'sad'); M.tilt(r, 14)
    save(t, 'shantanu', 'grieving', 'Shantanu · head bowed, eyes closed, grieving in silence')
    t, r = K36.shantanu_base('A'); Wm.arms(r, far=(-96, -30, -40), near=(16, -60, 0)); Wm.palm(r, 'hand-far', sk); M.male_brows(r, 'up'); M.mouth_open(r); M.tilt(r, -4)
    save(t, 'shantanu', 'stopping', 'Shantanu · a palm flung out, shouting "Stop!"')


# ================= Ganga =================
ORB = ('<g transform="translate(540 590)">'          # warm gold, so it stands out against her white sari
       '<circle cx="0" cy="0" r="150" fill="#FFC44A" opacity="0.30" /><circle cx="0" cy="0" r="100" fill="#FFB52E" opacity="0.50" />'
       f'<circle cx="0" cy="0" r="58" fill="#FFC23C" stroke="{INK}" stroke-width="3" /><circle cx="0" cy="0" r="30" fill="#FFF3C4" /></g>')


def ganga_calm():
    """rising__calm: her S01E04 rising pose rests with an open mouth, so in a shot where someone
    else speaks she seemed to say their line. Mouth closed, the brows gentle."""
    import os, re
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'assets', 'characters', 'ganga')
    s = open(os.path.join(root, 'rising.svg')).read()
    assert s.count('<g id="mouth-closed" style="display:none">') == 1 and s.count('<g id="mouth-open">') == 1
    s = s.replace('<g id="mouth-closed" style="display:none">', '<g id="mouth-closed">').replace('<g id="mouth-open">', '<g id="mouth-open" style="display:none">')
    s, n = re.subn(r'<g id="brows">.*?</g>', '<g id="brows"><path d="M514 164 Q537 160 560 152" stroke="#3C3031" stroke-width="5" fill="none" /><path d="M582 152 Q590 154 598 159" stroke="#3C3031" stroke-width="4" fill="none" /></g>', s, count=1, flags=re.S)
    assert n == 1
    open(os.path.join(root, 'rising__calm.svg'), 'w').write(s)


def ganga():
    sk = C.WOMEN['ganga']['skin']
    t, r = E4.ganga_base()
    Wm.arms(r, far=(8, 82, 20), near=(-5, -99, -20)); Wm.palm(r, 'hand-far', sk, narrow=True); Wm.palm(r, 'hand-near', sk, narrow=True)
    M.female_brows(r, 'sad'); Wm.mouth(r, smile=True)
    Wm.add_front(r, ORB, before_arms=False)
    save(t, 'ganga', 'holding-light', 'Ganga · a small light cradled in her arms')


NEW = {
    'vasishtha': dict(divine=False, name={'en': 'Vasishtha', 'hi': 'वसिष्ठ'}, role='The sage whose cow the Vasus stole, and who cursed them',
                      look='The sage rig, white hair and beard, ochre-yellow cloth, a bead string.', sourceNotes='MBh CE 1.93.5-39 (Apava, son of Varuna).'),
}


def character_json():
    for cid, d in NEW.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        exprs = sorted({f.split('__')[1] for f in files if '__' in f})
        out = {'id': cid, **d, 'poses': POSES[cid], 'expressions': exprs, 'appearsIn': ['S02E03'], 'files': files, 'facing': 'right',
               'facingByPose': {p: 'right' for p in POSES[cid]}, 'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)
    for cid in ('shantanu', 'ganga'):
        p = f'{OUT}/{cid}/character.json'
        d = json.load(open(p))
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        d['files'] = files
        d['poses'] = list(dict.fromkeys((d.get('poses') or []) + POSES[cid]))
        d['expressions'] = sorted(set(d.get('expressions') or []) | {f.split('__')[1] for f in files if '__' in f})
        if 'S02E03' not in d.get('appearsIn', []):
            d['appearsIn'] = d.get('appearsIn', []) + ['S02E03']
        fb = d.get('facingByPose')
        if isinstance(fb, dict):
            for pz in POSES[cid]:
                fb[pz] = 'right'
        note = f' S02E03 poses ({", ".join(POSES[cid])}) by episodes/{EP}/svg/make-cast.py.'
        d['notes'] = (d.get('notes') or '').replace(note, '') + note      # safe to re-run
        json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    vasishtha(); shantanu(); ganga(); ganga_calm()
    if OUT == 'assets/characters':
        character_json()
