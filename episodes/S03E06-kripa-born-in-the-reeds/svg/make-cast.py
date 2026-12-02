"""S03E06 cast, made in code from the library rigs, in the looks picked at the concept check (svg/04-asset-review.md).

kripa         concept A: the pandu rig as a brahmin warrior-teacher (no crown, a topknot, a sacred thread), white dhoti,
              saffron sash. boy-bow (a larger head, a boy), teaching, drawing-bow; old (white hair and beard):
              old-receiving, old-teaching, old-seated
sharadvan     concept A: the sage rig, black hair, bark-brown cloth, a quiver: tapas-bow, bow-falling, walking-away, teaching
shantanu      concept A: the pandu rig, indigo and gold, a tall crown, moustache: hunting, kneeling-lifting, holding-twins
parikshit     new poses for the library character, as a boy (his maroon and cream, a small crown, no moustache): boy-standing, boy-bow
yudhishthira  a new pose in his library exile dress: entrusting

All poses face right; scenes mirror with flip.
Run from the repo root:  python3 episodes/S03E06-kripa-born-in-the-reeds/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e06-concepts']
spec = importlib.util.spec_from_file_location('k36', 'episodes/S03E06-kripa-born-in-the-reeds/svg/make-concepts.py')
K6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K6)
sys.argv = _argv
H, X, M, F, C, Wm, K, V, KC, Z = K6.H, K6.X, K6.M, K6.F, K6.C, K6.Wm, K6.K, K6.V, K6.KC, K6.Z
group, frag = C.group, C.frag
INK, GOLD, GOLD_D, NS = K6.INK, K6.GOLD, K6.GOLD_D, K6.NS
in_hand = K6.in_hand
EP = 'S03E06-kripa-born-in-the-reeds'
PICK = {'kripa': 'A', 'shantanu': 'A', 'sharadvan': 'A'}
POSES = {}
SEAT = ('#FFF8E9', '#F3EEDF', '#D6C7AF', '#B7A68F')
BABY_SKIN = ('#E8B48A', '#D49C70', '#B07850')


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S03E06, made by episodes/{EP}/svg/make-cast.py.')):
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


def boy_head(r, s=1.14):
    head = group(r, 'head')
    head.set('transform', (head.get('transform', '') + f' translate(530 300) scale({s}) translate(-530 -300)').strip())


def front(r, xml):
    group(r, 'character').extend(frag(xml))


def twins(cx, cy, s=1.0):
    """Two swaddled babies side by side (the twins), faces to the right."""
    return Wm.baby(cx - 30, cy + 34, BABY_SKIN, s, -8) + Wm.baby(cx + 10, cy - 24, BABY_SKIN, s, -16)


# ================= Kripa =================
def kripa():
    cid, k = 'kripa', PICK['kripa']
    sk = K6.LOOKS_KR[k]['skin']
    t, r = K6.kripa_base(k, 'held'); Wm.arms(r, far=(-12, -14, 45), near=(10, -40, 0)); boy_head(r); M.male_brows(r, 'calm'); X.k_smile(r)
    save(t, cid, 'boy-bow', 'Kripa as a boy · holding his first bow, eager')
    t, r = K6.kripa_base(k); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); Wm.palm(r, 'hand-far', sk); M.male_brows(r, 'calm')
    save(t, cid, 'teaching', 'Kripa, the princes\' teacher · a hand raised as he teaches')
    t, r = K6.kripa_base(k, 'drawn'); M.male_brows(r, 'angry')
    save(t, cid, 'drawing-bow', 'Kripa · at Kurukshetra, drawing his bow')
    t, r = K6.kripa_base(k, old=True); Wm.arms(r, far=(-62, -22, -12), near=(12, -40, 0)); Wm.palm(r, 'hand-far', sk); M.male_brows(r, 'calm')
    save(t, cid, 'old-receiving', 'Kripa, old · white-haired, both hands held out to receive his pupil')
    t, r = K6.kripa_base(k, old=True); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); Wm.palm(r, 'hand-far', sk); M.male_brows(r, 'calm')
    save(t, cid, 'old-teaching', 'Kripa, old · teaching, a hand raised')
    t, r = K6.kripa_base(k, old=True); Wm.arms(r, far=(-8, 8, 0), near=(10, -16, 0)); M.male_brows(r, 'calm'); M.eyes_closed(r)
    V.sit_cross(r, tuple(K6.LOOKS_KR[k]['dhoti'][c] for c in SEAT), sk)
    save(t, cid, 'old-seated', 'Kripa, old · seated cross-legged in his hermitage, eyes closed, at peace')


# ================= Sharadvan =================
BOW_GROUND = (f'<g transform="translate(560 1536) rotate(-90)"><path d="M14 -380 Q-120 40 14 430" stroke="{INK}" stroke-width="24" fill="none" />'
              f'<path d="M14 -380 Q-120 40 14 430" stroke="{K6.WOOD}" stroke-width="14" fill="none" /><path d="M14 -380 L14 430" stroke="#E8DCC0" stroke-width="4" /></g>')
BOW_FALLING = (f'<g transform="translate(760 1180) rotate(-58)"><path d="M14 -330 Q-110 40 14 380" stroke="{INK}" stroke-width="24" fill="none" />'
               f'<path d="M14 -330 Q-110 40 14 380" stroke="{K6.WOOD}" stroke-width="14" fill="none" /><path d="M14 -330 L14 380" stroke="#E8DCC0" stroke-width="4" /></g>'
               + ''.join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0 L0 220" stroke="{INK}" stroke-width="7" /><path d="M0 220 l-12 -6 l12 34 l12 -34Z" fill="#E8DCC0" stroke="{INK}" stroke-width="3" /></g>'
                         for x, y, a in ((660, 1060, -30), (720, 1120, 20)))
               + f'<path d="M700 1000 q20 -30 40 -10 M820 1060 q30 -10 30 20" stroke="{INK}" stroke-width="4" fill="none" opacity="0.6" />')   # motion ticks


def sharadvan():
    cid, k = 'sharadvan', PICK['sharadvan']
    sk = K6.SH_SKIN
    t, r = K6.sharadvan_base(k); F.m_arms(r, far=(-8, 6, 0), near=(10, -20, 0)); V.soft_brows(r); M.eyes_closed(r)
    V.sit_cross(r, K6.LOOKS_SH[k]['cloth'], sk); front(r, BOW_GROUND)
    save(t, cid, 'tapas-bow', 'Sharadvan · seated in tapas, eyes closed, his bow on the ground before him, a quiver at his back')
    t, r = K6.sharadvan_base(k); F.m_arms(r, far=(-118, -24, 0), near=(26, -26, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk)
    M.male_brows(r, 'up'); M.mouth_open(r); front(r, BOW_FALLING)
    save(t, cid, 'bow-falling', 'Sharadvan · startled, hands open, his bow and arrows falling from them')
    t, r = K6.sharadvan_base(k); F.m_arms(r, far=(-6, 4, 0), near=(8, -8, 0)); in_hand(r, 'hand-near', K6.BOW_HELD); V.soft_brows(r); M.tilt(r, 8)
    save(t, cid, 'walking-away', 'Sharadvan · walking away, head bowed, his bow in hand')
    t, r = K6.sharadvan_base(k); F.m_arms(r, far=(-24, -118, 20), near=(10, -20, 0)); Wm.palm(r, 'hand-far', sk); in_hand(r, 'hand-near', K6.BOW_HELD); V.soft_brows(r)
    save(t, cid, 'teaching', 'Sharadvan · teaching his son, a hand raised, bow in the other')


# ================= Shantanu =================
def shantanu():
    cid, k = 'shantanu', PICK['shantanu']
    L = K6.LOOKS_SN[k]; sk = L['skin']
    t, r = K6.shantanu_base(k, 'held'); Wm.arms(r, far=(-12, -14, 45), near=(10, -40, 0)); M.male_brows(r, 'calm')
    save(t, cid, 'hunting', 'Shantanu, king of the Kurus · out hunting, bow in hand')
    t, r = K6.shantanu_base(k); Wm.arms(r, far=(-70, -30, 0), near=(-56, -40, 0)); K.sit_kneel(r, L['dhoti'], GOLD, lean=8)
    M.male_brows(r, 'sad'); X.k_smile(r); front(r, twins(760, 1060, 1.1))
    save(t, cid, 'kneeling-lifting', 'Shantanu · kneeling in the reeds, lifting the twins, moved with pity')
    t, r = K6.shantanu_base(k); Wm.arms(r, far=(-40, -90, 0), near=(-24, -96, 0)); M.male_brows(r, 'calm'); X.k_smile(r); front(r, twins(610, 640, 1.15))
    save(t, cid, 'holding-twins', 'Shantanu · standing, the twins held in his arms, gentle')


# ================= Parikshit as a boy =================
def parikshit_boy(bow=None):
    t, r = F.pandu(V.P_SKIN, V.P_DHOTI, V.P_SASH, bow=bow)
    boy_head(r, 1.16)
    return t, r


def parikshit():
    cid = 'parikshit'
    t, r = parikshit_boy(); Wm.arms(r, far=(-8, 8, 0), near=(10, -16, 0)); M.male_brows(r, 'calm'); X.k_smile(r)
    save(t, cid, 'boy-standing', 'Parikshit as a boy · standing, calm, a small crown')
    t, r = parikshit_boy('drawn'); M.male_brows(r, 'calm')
    save(t, cid, 'boy-bow', 'Parikshit as a boy · drawing a bow, learning')


# ================= Yudhishthira =================
def yudhishthira():
    t, r = Z.exile(Z.YU_SKIN, Z.YU_DHOTI, Z.YU_SASH); Wm.arms(r, far=(-52, -26, -10), near=(12, -40, 0)); Wm.palm(r, 'hand-far', Z.YU_SKIN); M.male_brows(r, 'calm')
    save(t, 'yudhishthira', 'entrusting', 'Yudhishthira (exile dress, the last journey) · a hand out, entrusting the boy to his teacher')


NEW = {
    'kripa': dict(divine=False, name={'en': 'Kripa (Kripacharya)', 'hi': 'कृपाचार्य'}, role='The Kuru princes\' first teacher; one of three Kaurava survivors of Kurukshetra; a Chiranjeevi',
                  look='Concept A: the pandu rig as a brahmin warrior-teacher: no crown, a topknot, a sacred thread, a white dhoti and a saffron sash. A boy (larger head), the young teacher-warrior, and old (white hair and beard).',
                  sourceNotes='MBh CE 1.120 (birth, the names, teacher of the princes), 9.1.33-34 (one of three left), 17.1.13 (Parikshit\'s teacher); Vishnu Purana 3.2.17 (a future Saptarshi).'),
    'sharadvan': dict(divine=False, name={'en': 'Sharadvan (Gautama)', 'hi': 'शरद्वान'}, role="Kripa and Kripi's father, an archer-sage",
                      look='Concept A: the sage rig, black hair and beard, bark-brown cloth, a quiver of arrows at his back, a bow.',
                      sourceNotes='MBh CE 1.120.2-20 ("born together with arrows"; his tapas; the bow falls from his hands).'),
    'shantanu': dict(divine=False, name={'en': 'Shantanu', 'hi': 'शान्तनु'}, role="King of the Kurus (Bhishma's father), who raised the twins out of pity",
                     look='Concept A: the pandu rig, indigo and gold, a tall crown with a green gem, a moustache.', sourceNotes='MBh CE 1.120.14-18.'),
}


def character_json():
    for cid, d in NEW.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        out = {'id': cid, **d, 'poses': POSES[cid], 'appearsIn': ['S03E06'], 'files': files, 'facing': 'right', 'facingByPose': {p: 'right' for p in POSES[cid]},
               'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)
    for cid in ('parikshit', 'yudhishthira'):        # library characters: add the new poses and the episode
        p = f'{OUT}/{cid}/character.json'
        d = json.load(open(p))
        for pose in POSES[cid]:
            if pose not in d['poses']:
                d['poses'].append(pose)
            d.setdefault('files', {})[pose] = f'{pose}.svg'
            if isinstance(d.get('facingByPose'), dict):
                d['facingByPose'][pose] = 'right'
        if 'S03E06' not in d.setdefault('appearsIn', []):
            d['appearsIn'].append('S03E06')
        if cid == 'parikshit':
            d['notes'] = d.get('notes', '') + ' S03E06 added boy poses (boy-standing, boy-bow): no moustache, a larger head.'
        json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    kripa(); sharadvan(); shantanu(); parikshit(); yudhishthira()
    if OUT == 'assets/characters':
        character_json()
