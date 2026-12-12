"""S02E04 cast, made in code from the library rigs (reuse before create).

babruvahana  NEW: Arjuna's son, king of Manipura: the pandu rig in Arjuna's colouring, a little lighter (his mother
             Chitrangada), forest green and gold, a smaller crown, a shade smaller (young): standing, drawing-bow,
             greeting-gifts (palms joined, head bowed, a tray of gifts at his feet), kneeling-weeping, bowing
ulupi        NEW: the Naga princess (daughter of the Naga Kauravya, Adi 1.206.18): the women's build, teal and jade with gold,
             a five-hooded serpent crown behind her head: rising (out of the earth, arms opening), holding-jewel (the
             life-giving jewel cupped at her chest, 14.81.2), speaking (a palm held out, calm)
arjuna       his S01E03 look: struck (an arrow's gold light at his chest, falling back), pointing (angry, a palm thrust at his
             son), lying (on his back, eyes closed), sitting-up (kneeling upright, a hand at his chest, waking)
yayati       NEW (the S02E05 tease): the sage rig as an old king: white hair and beard, a gold crown, royal blue and gold,
             worried, one hand reaching out (Adi 1.78-79)

All poses face right; scenes mirror with flip.
Run from the repo root:  python3 episodes/S02E04-vasus-curse-arjuna/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s02e04-concepts']
spec = importlib.util.spec_from_file_location('c22', 'episodes/S02E02-maitreya-curses-duryodhana/svg/make-cast.py')
E2 = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], '/tmp/unused-s02e04-e2']
spec.loader.exec_module(E2)
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location('c04', 'episodes/S01E04-amba-vow-bhishma/svg/make-cast.py')
E4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E4)
sys.argv = _argv
M3 = E4.M                                          # S01E03 make-cast: arjuna_base, kneel, lean, tilt, brows
C, Wm = M3.C, M3.Wm
K, F, KM, in_hand = E2.K, E2.F, E2.M, E2.in_hand
group, frag, recolor = C.group, C.frag, C.recolor
NS, INK = C.NS, C.INK
GOLD, GOLD_D = M3.GOLD, M3.GOLD_D
EP = 'S02E04-vasus-curse-arjuna'
POSES = {}


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S02E04, made by episodes/{EP}/svg/make-cast.py.')):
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


def lie_down(r):
    """On his back, head at the left (as Duryodhana's fallen pose, S02E02)."""
    cp = group(r, 'canvas-placement')
    cp.set('transform', 'translate(60 1640) scale(0.6) rotate(-90) ' + cp.get('transform'))


# ================= Babruvahana =================
BA_SKIN = ('#B87E54', '#9C643E', '#784828')          # Arjuna's darkish hue, a shade lighter
BA_DHOTI = {'#FFF8E9': '#3E8A4E', '#F3EEDF': '#2E7040', '#D6C7AF': '#22562F', '#B7A68F': '#163C20'}
BA_SASH = {'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}
KNEEL_COLOURS = {'#A53A2A': '#2E7040', '#C0503C': '#3E8A4E', '#8E2A20': '#22562F', '#E07060': '#7CC08A'}
TRAY = (f'<g transform="translate(700 1488)">'
        f'<ellipse cx="0" cy="22" rx="120" ry="24" fill="{GOLD_D}" stroke="{INK}" stroke-width="4" /><ellipse cx="0" cy="12" rx="120" ry="24" fill="{GOLD}" stroke="{INK}" stroke-width="4" />'
        f'<circle cx="-56" cy="-6" r="24" fill="#F2A541" stroke="{INK}" stroke-width="3" /><circle cx="-24" cy="-14" r="22" fill="#E8D25A" stroke="{INK}" stroke-width="3" />'
        f'<circle cx="54" cy="-4" r="22" fill="#D4566A" stroke="{INK}" stroke-width="3" /><path d="M10 -6 Q24 -40 30 -6Z" fill="#B4683A" stroke="{INK}" stroke-width="3" />'
        f'<path d="M20 -16 Q12 -40 20 -56 Q28 -40 20 -16Z" fill="#F29A3A" stroke="{INK}" stroke-width="2" /></g>')


def ba_base(bow=None):
    t, r = E4.pandu(BA_SKIN, BA_DHOTI, BA_SASH, bow=bow)
    group(r, 'crown').set('transform', 'translate(510 115) scale(0.82) translate(-510 -115)')
    cp = group(r, 'canvas-placement')
    cp.set('transform', 'translate(500 1550) scale(0.95) translate(-500 -1550) ' + cp.get('transform'))
    return t, r


def babruvahana():
    cid = 'babruvahana'
    t, r = ba_base('held'); Wm.arms(r, far=(-12, -14, 45), near=(10, -40, 0)); M3.male_brows(r, 'calm')
    save(t, cid, 'standing', 'Babruvahana · the young king of Manipura, standing with his bow')
    t, r = ba_base('held'); Wm.arms(r, far=(-12, -14, 45), near=(10, -40, 0)); M3.male_brows(r, 'angry'); M3.tilt(r, -3)
    save(t, cid, 'standing', 'Babruvahana · head up, resolved to fight', 'resolute')
    t, r = ba_base('drawn'); M3.male_brows(r, 'calm')
    save(t, cid, 'drawing-bow', 'Babruvahana · drawing his bow')
    t, r = ba_base(); M3.folded_hands(r, BA_SKIN); M3.lean(r, 6); M3.tilt(r, 12); M3.male_brows(r, 'calm')
    group(r, 'canvas-placement').extend(frag(TRAY))
    save(t, cid, 'greeting-gifts', 'Babruvahana · palms joined, head bowed, a tray of gifts at his feet')
    t, r = ba_base(); M3.kneel(r); recolor(group(r, 'dhoti'), KNEEL_COLOURS); recolor(group(r, 'dhoti'), dict(zip(M3.ARJ_SKIN, BA_SKIN)))
    Wm.arms(r, far=(14, 10, 0), near=(-14, -10, 0)); M3.eyes_closed(r); M3.male_brows(r, 'sad'); M3.tilt(r, 16); M3.lean(r, 6, M3.KNEEL_DY)
    save(t, cid, 'kneeling-weeping', 'Babruvahana · on his knees, head bowed, weeping')
    t, r = ba_base(); M3.folded_hands(r, BA_SKIN); M3.lean(r, 9); M3.tilt(r, 12); M3.eyes_closed(r)
    save(t, cid, 'bowing', 'Babruvahana · bowing to his father, palms joined, eyes closed')


# ================= Ulupi =================
C.WOMEN['ulupi'] = dict(skin=('#D9A06E', '#C08454', '#94603A'), border='#1F6B5A', border_l='#2E8C76',
                        utt=('#3FA88A', '#2A7E66', '#7FD6B8'), hair='braid')
JADE = {'#F3EEDF': '#3E9C82', '#E6DCC6': '#2F8069', '#B7A68F': '#1F5A48', '#D6C7AF': '#2A7460'}
HOOD_C = ('#2F7A5A', '#4FA07A', '#1E4E3A')


def hood():
    """A five-headed cobra hood fanned behind her head (a Naga princess): spread hoods with a pale front, a dark
    spectacle mark, and small heads with eyes, so it reads as serpents at phone size."""
    a, b, d = HOOD_C
    out = ''
    for x, y, rot in ((404, 170, -46), (448, 94, -24), (520, 62, 0), (592, 94, 24), (636, 170, 46)):
        out += (f'<g transform="translate({x} {y}) rotate({rot}) scale(1.3)">'
                f'<path d="M-40 70 Q-58 0 -30 -44 Q0 -74 30 -44 Q58 0 40 70Z" fill="{a}" stroke="{INK}" stroke-width="4" />'
                f'<path d="M-22 56 Q-30 4 -14 -26 Q0 -40 14 -26 Q30 4 22 56Z" fill="#CDEBC0" stroke="{INK}" stroke-width="2" />'
                + ''.join(f'<path d="M-{20 - k} {k * 9 - 12} L{20 - k} {k * 9 - 12}" stroke="#8FBF88" stroke-width="2" />' for k in range(1, 7))
                + f'<path d="M-12 -6 Q0 6 12 -6" stroke="{d}" stroke-width="4" fill="none" />'
                f'<path d="M-40 70 Q-58 0 -30 -44" stroke="{GOLD}" stroke-width="4" fill="none" /><path d="M40 70 Q58 0 30 -44" stroke="{GOLD}" stroke-width="4" fill="none" />'
                f'<ellipse cx="0" cy="-52" rx="16" ry="12" fill="{b}" stroke="{INK}" stroke-width="3" />'
                f'<circle cx="-7" cy="-55" r="3" fill="{INK}" /><circle cx="7" cy="-55" r="3" fill="{INK}" /></g>')
    return out


def ul_base():
    t = C.build('ulupi', drape_style='sash', eye_scale=1.16, warmth=1)
    r = t.getroot()
    recolor(group(r, 'dhoti'), JADE)
    recolor(group(r, 'kanchuka'), {'#F3EEDF': '#3E9C82'})
    head = group(r, 'head')
    for k, e in enumerate(frag(hood())):
        head.insert(k, e)
    head.extend(frag(f'<path d="M462 118 Q520 96 590 120" stroke="{GOLD}" stroke-width="10" /><path d="M462 118 Q520 96 590 120" stroke="{INK}" stroke-width="1.5" />'
                     f'<circle cx="526" cy="104" r="10" fill="#7FE0B0" stroke="{GOLD}" stroke-width="4" />'
                     f'<circle cx="450" cy="236" r="11" fill="{GOLD}" stroke="{INK}" stroke-width="2" />'))
    group(r, 'upper-body').extend(frag(f'<path d="M478 352 Q520 400 556 350" stroke="{GOLD}" stroke-width="9" /><circle cx="517" cy="392" r="10" fill="#7FE0B0" stroke="{GOLD}" stroke-width="4" />'))
    M3.bangles(r, 'hand-far', 2); M3.bangles(r, 'hand-near', 2)
    return t, r


JEWEL = ('<g transform="translate(540 590)">'
         '<circle cx="0" cy="0" r="140" fill="#9CF0C8" opacity="0.28" /><circle cx="0" cy="0" r="90" fill="#7FE0B0" opacity="0.45" />'
         f'<path d="M0 -54 L44 -10 L0 56 L-44 -10Z" fill="#2FB27E" stroke="{INK}" stroke-width="4" />'
         '<path d="M0 -54 L44 -10 L0 -10Z" fill="#B8FFE0" /><path d="M-44 -10 L0 -10 L0 56Z" fill="#1E8A5E" />'
         f'<path d="M-44 -10 L44 -10" stroke="{INK}" stroke-width="2.5" /><circle cx="-12" cy="-26" r="7" fill="#FFFFFF" opacity="0.9" /></g>')
EARTH = (f'<g opacity="0.95"><ellipse cx="520" cy="1540" rx="300" ry="40" fill="#7FE0B0" opacity="0.35" />'
         f'<path d="M250 1548 L330 1520 L370 1552 L450 1512 L500 1550 L560 1508 L620 1550 L700 1518 L790 1550" stroke="#5A3A22" stroke-width="8" fill="none" />'
         f'<path d="M250 1548 L330 1520 L370 1552 L450 1512 L500 1550 L560 1508 L620 1550 L700 1518 L790 1550" stroke="#CFFFE6" stroke-width="3" fill="none" /></g>')


def ulupi():
    cid = 'ulupi'; sk = C.WOMEN['ulupi']['skin']
    t, r = ul_base(); Wm.arms(r, far=(-110, 20, -20), near=(70, -20, 30)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk)
    M3.female_brows(r, 'calm'); group(r, 'canvas-placement').extend(frag(EARTH))
    save(t, cid, 'rising', 'Ulupi · rising out of the earth, arms opening')
    t, r = ul_base(); Wm.arms(r, far=(8, 82, 20), near=(-5, -99, -20)); Wm.palm(r, 'hand-far', sk, narrow=True); Wm.palm(r, 'hand-near', sk, narrow=True)
    M3.female_brows(r, 'calm'); Wm.mouth(r, smile=True)
    group(r, 'upper-body-front').extend(frag(JEWEL)) if any(e.get('id') == 'upper-body-front' for e in r.iter()) else group(r, 'upper-body').extend(frag(JEWEL))
    save(t, cid, 'holding-jewel', 'Ulupi · the life-giving jewel cupped at her chest')
    t, r = ul_base(); Wm.arms(r, far=(-70, -50, -10), near=(14, -40, 10)); Wm.palm(r, 'hand-far', sk)
    M3.female_brows(r, 'calm'); Wm.mouth(r, smile=True)
    save(t, cid, 'speaking', 'Ulupi · a palm held out, explaining, calm')


# ================= Arjuna =================
BURST = ('<g transform="translate(560 470)"><circle cx="0" cy="0" r="120" fill="#FFE6A0" opacity="0.35" /><circle cx="0" cy="0" r="70" fill="#FFD266" opacity="0.6" />'
         + ''.join(f'<path d="M0 0 L{int(150 * __import__("math").cos(a / 8 * 6.283))} {int(150 * __import__("math").sin(a / 8 * 6.283))}" stroke="#FFF3C4" stroke-width="10" opacity="0.8" />' for a in range(8))
         + '<circle cx="0" cy="0" r="34" fill="#FFF8E0" /></g>')


def arjuna():
    cid = 'arjuna'; sk = M3.ARJ_SKIN
    t, r = M3.arjuna_base(bow=False); Wm.arms(r, far=(-40, -40, 20), near=(50, -30, 20)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk)
    M3.lean(r, -14); M3.male_brows(r, 'up'); M3.mouth_open(r); M3.tilt(r, -10)
    group(r, 'upper-body').extend(frag(BURST))
    save(t, cid, 'struck', 'Arjuna · struck in the chest by a light, falling back')
    t, r = M3.arjuna_base(bow=False); Wm.arms(r, far=(-85, -10, -20), near=(10, -40, 0)); Wm.palm(r, 'hand-far', sk)
    M3.male_brows(r, 'angry'); M3.tilt(r, -3)
    save(t, cid, 'pointing', 'Arjuna · angry, a palm thrust at his son')
    t, r = M3.arjuna_base(bow=False); Wm.arms(r, far=(20, 30, 0), near=(-10, -20, 0)); M3.eyes_closed(r); M3.male_brows(r, 'calm'); lie_down(r)
    save(t, cid, 'lying', 'Arjuna · fallen, lying on his back, eyes closed')
    t, r = M3.arjuna_base(bow=False); M3.kneel(r); Wm.arms(r, far=(-12, -14, 0), near=(16, -146, 40)); Wm.palm(r, 'hand-near', sk)
    M3.male_brows(r, 'up'); M3.lean(r, -3, M3.KNEEL_DY)
    save(t, cid, 'sitting-up', 'Arjuna · risen to his knees, a hand at his chest, as if waking')


# ================= Yayati =================
YA_HAIR = ('#8F887C', '#B9B2A6', '#DAD4C8', '#F2EEE6', '#FFFFFF')
YA_SKIN = ('#E3B283', '#CC9666', '#A46E44')
YA_CLOTH = ('#3E5FA0', '#2E4A84', '#223866', '#162648')     # royal blue, apart from Dhritarashtra's maroon


def yayati():
    t, r = K.sage(K.CALM, YA_CLOTH, YA_HAIR, YA_SKIN)
    E2.crown_on_sage(r)
    group(r, 'upper-body').extend(frag(f'<path d="M398 372 Q470 520 640 650 L600 668 Q430 560 372 392Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" />'))
    F.m_arms(r, far=(-70, -30, 0), near=(10, -20, 0)); Wm.palm(r, 'hand-far', YA_SKIN)
    K.worry(r); KM.tilt(r, -4)
    save(t, 'yayati', 'old-reaching', 'King Yayati · suddenly old, a hand reaching out to his son')


NEW = {
    'babruvahana': dict(divine=False, name={'en': 'Babruvahana', 'hi': 'बभ्रुवाहन'}, role="Arjuna's son by Chitrangada; king of Manipura",
                        look="The pandu rig in Arjuna's colouring, a shade lighter; forest green and gold; a smaller crown; a little smaller than Arjuna.",
                        sourceNotes='MBh CE 1.209.24; 14.78-82.'),
    'ulupi': dict(divine=False, name={'en': 'Ulupi', 'hi': 'उलूपी'}, role="A Naga princess, daughter of Kauravya; Arjuna's wife",
                  look='The women\'s build in teal and jade with gold; a five-hooded serpent crown behind her head; jade jewels.',
                  sourceNotes='MBh CE 1.206.13-34; 14.78.8-12; 14.81-82.'),
    'yayati': dict(divine=False, name={'en': 'Yayati', 'hi': 'ययाति'}, role='The king Shukracharya cursed with sudden old age',
                   look='The sage rig as an old king: white hair and beard, a gold crown, royal blue and gold.', sourceNotes='MBh CE 1.78.30-40; 1.79.'),
}


def character_json():
    for cid, d in NEW.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        exprs = sorted({f.split('__')[1] for f in files if '__' in f})
        out = {'id': cid, **d, 'poses': POSES[cid], 'expressions': exprs, 'appearsIn': ['S02E04'], 'files': files, 'facing': 'right',
               'facingByPose': {p: 'right' for p in POSES[cid]}, 'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)
    p = f'{OUT}/arjuna/character.json'
    d = json.load(open(p))
    d['files'] = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/arjuna')) if f.endswith('.svg')}
    d['poses'] = list(dict.fromkeys((d.get('poses') or []) + POSES['arjuna']))
    if 'S02E04' not in d.get('appearsIn', []):
        d['appearsIn'] = d.get('appearsIn', []) + ['S02E04']
    fb = d.get('facingByPose')
    if isinstance(fb, dict):
        for pz in POSES['arjuna']:
            fb[pz] = 'right (lying, head at the left)' if pz == 'lying' else 'right'
    note = f' S02E04 poses ({", ".join(POSES["arjuna"])}) by episodes/{EP}/svg/make-cast.py.'
    d['notes'] = (d.get('notes') or '').replace(note, '') + note      # safe to re-run
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    babruvahana(); ulupi(); arjuna(); yayati()
    if OUT == 'assets/characters':
        character_json()
