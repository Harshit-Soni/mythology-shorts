"""S02E01 cast, made in code from the library rigs, in the look picked at the concept check (svg/04-asset-review.md).

ashwatthama  NEW, concept A: the pandu rig (as Kripa, his uncle), a brahmin's topknot, a gold cuirass, a maroon (Kaurava)
             dhoti, the jewel he was born with on his brow. armoured-standing (bow), seated-awake (cross-legged, furious),
             grass-blade (a blade of grass burning in his raised hand), giving-jewel (the jewel held out, his brow bare),
             walking-away (bare brow)
drona        his S01E05 look (sage rig, white hair, slate blue, gold sash): standing-bow (+ __shocked), laying-down-bow (eyes closed)
krishna      his S01E08 look: holding-baby (the newborn Parikshit in his arms, smiling)
uttara       her S01E03 look: resting (lying asleep on her back, hands on her chest, head at the left)
narada       NEW: the sage rig, white hair and topknot, saffron and white, a veena: palm-raised

All poses face right (Uttara lies head-left); scenes mirror with flip.
Run from the repo root:  python3 episodes/S02E01-ashwatthama-cursed-to-wander/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s02e01-concepts']
spec = importlib.util.spec_from_file_location('k21', 'episodes/S02E01-ashwatthama-cursed-to-wander/svg/make-concepts.py')
K1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K1)
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location('c08', 'episodes/S01E08-gandhari-curses-krishna/svg/make-cast.py')
E8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E8)
spec = importlib.util.spec_from_file_location('c03', 'episodes/S01E03-urvashi-curses-arjuna/svg/make-cast.py')
E3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E3)
sys.argv = _argv
K7, K6 = K1.K7, K1.K6
H, X, M, F, C, Wm, K, V = K1.H, K1.X, K1.M, K1.F, K1.C, K1.Wm, K1.K, K1.V
group, frag = C.group, C.frag
INK, GOLD, GOLD_D, NS = K1.INK, K1.GOLD, K1.GOLD_D, K1.NS
in_hand = K1.in_hand
EP = 'S02E01-ashwatthama-cursed-to-wander'
PICK = 'A'
POSES = {}


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S02E01, made by episodes/{EP}/svg/make-cast.py.')):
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


# ---------- held objects (hand frame: the hand hangs along +y from the wrist) ----------
GRASS_FIRE = ('<g transform="translate(6 60) rotate(8)">'
              '<ellipse cx="6" cy="250" rx="70" ry="120" fill="#FFB347" opacity="0.35" />'
              f'<path d="M6 250 Q-40 190 -8 120 Q8 170 30 110 Q62 190 6 250Z" fill="#F07A2A" stroke="{INK}" stroke-width="3" transform="translate(0 260) scale(1 -1) translate(0 -250)" />'
              f'<path d="M6 250 Q-14 210 2 170 Q10 196 22 168 Q36 214 6 250Z" fill="#FFE07A" transform="translate(0 260) scale(1 -1) translate(0 -250)" />'
              f'<path d="M0 0 Q10 120 4 260" stroke="{INK}" stroke-width="9" fill="none" /><path d="M0 0 Q10 120 4 260" stroke="#9CB85A" stroke-width="5" fill="none" /></g>')
JEWEL_HELD = ('<g transform="translate(-4 110)"><circle cx="0" cy="0" r="46" fill="#BFF4FF" opacity="0.35" />'
              f'<path d="M0 -26 L19 0 L0 26 L-19 0Z" fill="#5FC8E8" stroke="{INK}" stroke-width="4" /><path d="M0 -26 L19 0 L0 0Z" fill="#BFF4FF" />'
              f'<path d="M0 0 L-19 0 L0 26Z" fill="#2A86A8" /></g>')
BOW_LOWERED = f'<g transform="translate(0 60) rotate(-28)">{K6.BOW_HELD}</g>'
VEENA = ('<g transform="translate(10 40) rotate(-24)">'
         f'<path d="M0 -330 L0 260" stroke="{INK}" stroke-width="16" /><path d="M0 -330 L0 260" stroke="#8A5A2E" stroke-width="10" />'
         f'<circle cx="0" cy="250" r="62" fill="#C98A3E" stroke="{INK}" stroke-width="4" /><circle cx="0" cy="-250" r="44" fill="#C98A3E" stroke="{INK}" stroke-width="4" />'
         f'<path d="M-6 -330 L-6 250 M6 -330 L6 250" stroke="#E8DCC0" stroke-width="1.5" /></g>')


# ================= Ashwatthama =================
def ashwatthama():
    cid, L = 'ashwatthama', K1.LOOKS[PICK]
    sk, cloth = L['skin'], tuple(L['dhoti'][c] for c in ('#FFF8E9', '#F3EEDF', '#D6C7AF', '#B7A68F'))

    def base(jewel=True):
        t, r = F.pandu(sk, L['dhoti'], L['sash'])
        K6.topknot(r, L['hair']); K1.armour(r, *L['armour'])
        if jewel:
            K1.jewel(r)
        return t, r
    t, r = base(); Wm.arms(r, far=(-8, 8, 0), near=(10, -16, 0)); in_hand(r, 'hand-far', K6.BOW_HELD); M.male_brows(r, 'calm')
    save(t, cid, 'armoured-standing', "Ashwatthama · Drona's son, armoured, a bow in his hand")
    t, r = base(); Wm.arms(r, far=(-8, 6, 0), near=(10, -20, 0)); M.male_brows(r, 'angry'); V.sit_cross(r, cloth, sk)
    save(t, cid, 'seated-awake', 'Ashwatthama · sitting up awake at night, burning with rage')
    t, r = base(); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); in_hand(r, 'hand-far', GRASS_FIRE, back=False); M.male_brows(r, 'angry')
    save(t, cid, 'grass-blade', 'Ashwatthama · a blade of grass bursting into fire in his raised hand (the Brahmastra)')
    t, r = base(); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); in_hand(r, 'hand-far', GRASS_FIRE, back=False); M.male_brows(r, 'sad')
    save(t, cid, 'grass-blade', 'Ashwatthama · the fire still in his hand: he cannot call it back', 'desperate')
    t, r = base(jewel=False); Wm.arms(r, far=(-62, -30, -20), near=(10, -16, 0)); Wm.palm(r, 'hand-far', sk); in_hand(r, 'hand-far', JEWEL_HELD, back=False)
    M.male_brows(r, 'sad'); M.tilt(r, 6)
    save(t, cid, 'giving-jewel', 'Ashwatthama · holding out the jewel he was born with, his brow bare')
    t, r = base(jewel=False); Wm.arms(r, far=(14, 10, 0), near=(-14, -10, 0)); M.lean(r, 3); M.male_brows(r, 'sad')
    save(t, cid, 'walking-away', 'Ashwatthama · walking away, alone')


# ================= Drona =================
DR_HAIR = ('#8F887C', '#B9B2A6', '#DAD4C8', '#F2EEE6', '#FFFFFF')
DR_SKIN = ('#E3B283', '#CC9666', '#A46E44')
DR_CLOTH = ('#8FA6C4', '#6C86A8', '#4C6486', '#344860')


def drona_base():
    t, r = K.sage(K.CALM, DR_CLOTH, DR_HAIR, DR_SKIN)
    ub = group(r, 'upper-body')
    ub.insert(list(ub).index(group(r, 'head')), frag(
        f'<path d="M398 372 Q470 520 640 650 L600 668 Q430 560 372 392Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" /><path d="M392 392 Q470 540 612 652" stroke="{GOLD_D}" stroke-width="5" />')[0])
    return t, r


def drona():
    for expr in (None, 'shocked'):
        t, r = drona_base(); F.m_arms(r, far=(-8, 6, 0), near=(10, -20, 0)); in_hand(r, 'hand-far', K6.BOW_HELD)
        if expr:
            M.male_brows(r, 'up')
        save(t, 'drona', 'standing-bow', 'Drona · the teacher in battle, a bow in his hand' + (', stricken by the news' if expr else ''), expr)
    t, r = drona_base(); F.m_arms(r, far=(-20, 6, 0), near=(12, -10, 0)); in_hand(r, 'hand-far', BOW_LOWERED); M.eyes_closed(r); M.tilt(r, 10)
    save(t, 'drona', 'laying-down-bow', 'Drona · laying down his bow, eyes closed')


# ================= Krishna, Uttara, Narada =================
def krishna():
    t, r = E8.krishna_base(); Wm.arms(r, far=(8, 82, 20), near=(-5, -99, -20)); Wm.add_front(r, Wm.baby(530, 530, ('#F2CBA6', '#E0B088', '#BE8A62'), s=1.35), before_arms=False); E8.k_smile(r)
    save(t, 'krishna', 'holding-baby', 'Krishna · holding the newborn Parikshit, brought back to life, smiling')


def uttara():
    sk = C.WOMEN['uttara']['skin']
    t = C.build('uttara', drape_style='sash', eye_scale=1.22, head_scale=1.06, warmth=2)
    r = t.getroot()
    C.recolor(group(r, 'dhoti'), {'#F3EEDF': '#FFF1D6'})
    Wm.arms(r, far=(10, 117, 53), near=(-15, -116, -49)); Wm.palm(r, 'hand-far', sk, narrow=True); Wm.palm(r, 'hand-near', sk, narrow=True)
    M.eyes_closed(r)
    cp = group(r, 'canvas-placement')
    cp.set('transform', 'translate(10 1660) scale(0.58) rotate(-90) ' + cp.get('transform'))
    save(t, 'uttara', 'resting', 'Princess Uttara · asleep, lying on her back, hands on her chest')


NA_HAIR = ('#8F887C', '#B9B2A6', '#DAD4C8', '#F2EEE6', '#FFFFFF')
NA_SKIN = ('#E8B98A', '#D29E6E', '#AA7448')
NA_CLOTH = ('#F2A541', '#DD8A2A', '#B5651A', '#844810')


def narada():
    t, r = K.sage(K.CALM, NA_CLOTH, NA_HAIR, NA_SKIN)
    F.m_arms(r, far=(-24, -118, 20), near=(10, -20, 0)); Wm.palm(r, 'hand-far', NA_SKIN); in_hand(r, 'hand-near', VEENA, back=True); V.soft_brows(r)
    save(t, 'narada', 'palm-raised', 'Narada · the sage with his veena, a palm raised to stop the weapons')


NEW = {
    'ashwatthama': dict(divine=False, name={'en': 'Ashwatthama', 'hi': 'अश्वत्थामा'}, role="Drona's son; the warrior Krishna cursed to wander three thousand years; named among the Chiranjeevi and as the next Vyasa",
                        look='Concept A: the pandu rig (as Kripa), a dark topknot, a gold cuirass, a maroon (Kaurava) dhoti and gold sash, the jewel he was born with on his brow.',
                        sourceNotes='MBh CE 10.11.20, 10.15.29 (born with the jewel; it kept away weapons, disease, hunger), 10.16.8-19 (the curse; he gives up the jewel). No forehead wound in the text.'),
    'narada': dict(divine=False, name={'en': 'Narada', 'hi': 'नारद'}, role='The wandering sage; with Vyasa, he stands between the two Brahmastras',
                   look='The sage rig, white hair, saffron cloth, a veena.', sourceNotes='MBh CE 10.14.11-12.'),
}


def character_json():
    for cid, d in NEW.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        exprs = sorted({f.split('__')[1] for f in files if '__' in f})
        out = {'id': cid, **d, 'poses': POSES[cid], 'expressions': exprs, 'appearsIn': ['S02E01'], 'files': files, 'facing': 'right',
               'facingByPose': {p: 'right' for p in POSES[cid]}, 'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)
    for cid in ('drona', 'krishna', 'uttara'):
        p = f'{OUT}/{cid}/character.json'
        d = json.load(open(p))
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        d['files'] = files
        d['poses'] = list(dict.fromkeys(d.get('poses', []) + POSES[cid]))
        d['expressions'] = sorted(set(d.get('expressions', [])) | {f.split('__')[1] for f in files if '__' in f})
        if 'S02E01' not in d.get('appearsIn', []):
            d['appearsIn'] = d.get('appearsIn', []) + ['S02E01']
        fb = d.get('facingByPose')
        if isinstance(fb, dict):
            for pz in POSES[cid]:
                fb[pz] = 'left (lying, head at the left)' if pz == 'resting' else 'right'
        d['notes'] = d.get('notes', '') + f' S02E01 poses ({", ".join(POSES[cid])}) by episodes/{EP}/svg/make-cast.py.'
        json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    ashwatthama(); drona(); krishna(); uttara(); narada()
    if OUT == 'assets/characters':
        character_json()
