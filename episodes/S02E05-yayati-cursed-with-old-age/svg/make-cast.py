"""S02E05 cast, made in code from the library rigs (reuse before create).

yayati    young: the pandu rig in royal blue and gold with a tall crown (his S02E04 old look's colours): young-standing,
          young-crowning (a crown held out in both hands). old: the sage rig as an old king, as in S02E04's old-reaching:
          old-stooped (head bowed, arms hanging), old-pleading (palms joined, begging the sage), old-pointing (cursing Yadu)
devayani  NEW: Shukracharya's daughter, Yayati's queen: the women's build in rose and gold: weeping (a hand at her chest, eyes
          closed)
yadu      NEW: the eldest prince: the pandu rig, saffron and gold, a small crown: refusing (a palm up, leaning back)
puru      NEW: the youngest prince: the pandu rig, cream and gold, a small crown, a little smaller: offering (palms joined),
          kneeling (on both knees, palms joined, to be crowned)

All poses face right; scenes mirror with flip.
Run from the repo root:  python3 episodes/S02E05-yayati-cursed-with-old-age/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s02e05-e4']
spec = importlib.util.spec_from_file_location('c24', 'episodes/S02E04-vasus-curse-arjuna/svg/make-cast.py')
P4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P4)
sys.argv = _argv
E2, E4, M3 = P4.E2, P4.E4, P4.M3
C, Wm, K, F, KM, in_hand = P4.C, P4.Wm, P4.K, P4.F, P4.KM, P4.in_hand
group, frag, recolor = C.group, C.frag, C.recolor
NS, INK = C.NS, C.INK
GOLD, GOLD_D = M3.GOLD, M3.GOLD_D
EP = 'S02E05-yayati-cursed-with-old-age'
POSES = {}


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S02E05, made by episodes/{EP}/svg/make-cast.py.')):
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


def prince(skin, dhoti, sash, crown=0.82, size=0.95):
    t, r = E4.pandu(skin, dhoti, sash)
    group(r, 'crown').set('transform', f'translate(510 115) scale({crown}) translate(-510 -115)')
    cp = group(r, 'canvas-placement')
    cp.set('transform', f'translate(500 1550) scale({size}) translate(-500 -1550) ' + cp.get('transform'))
    return t, r


KNEEL_ARJ = ('#A53A2A', '#C0503C', '#8E2A20', '#E07060')


def kneel_recolor(r, dhoti_cols, skin):
    """M3.kneel draws the legs in Arjuna's red and skin; recolour them to this prince."""
    recolor(group(r, 'dhoti'), dict(zip(KNEEL_ARJ, dhoti_cols)))
    recolor(group(r, 'dhoti'), dict(zip(M3.ARJ_SKIN, skin)))


# ================= Yayati =================
YA_SKIN_Y = ('#E0AE80', '#C99466', '#A06C44')
YA_DHOTI = {'#FFF8E9': '#3E5FA0', '#F3EEDF': '#2E4A84', '#D6C7AF': '#223866', '#B7A68F': '#162648'}
YA_SASH = {'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}
CROWN = (f'<g transform="translate(0 70)">'
         f'<path d="M-62 30 L-56 -30 L-30 -6 L-10 -52 L10 -6 L30 -30 L52 -6 L62 -30 L62 30Z" fill="{GOLD}" stroke="{INK}" stroke-width="4" />'
         f'<path d="M-62 18 L62 18" stroke="{GOLD_D}" stroke-width="6" /><circle cx="-10" cy="-6" r="8" fill="#C9463A" stroke="{INK}" stroke-width="2.5" />'
         f'<circle cx="30" cy="4" r="6" fill="#2F7A5A" stroke="{INK}" stroke-width="2" /></g>')


def yayati_young():
    t, r = prince(YA_SKIN_Y, YA_DHOTI, YA_SASH, crown=1.0, size=1.0)
    group(r, 'head').extend(frag('<path d="M544 238 Q566 226 590 232 Q608 236 614 224 Q608 252 586 247 Q562 243 544 252 Q532 250 544 238Z" fill="#241C1E" />'))
    return t, r


def yayati_old():
    t, r = K.sage(K.CALM, P4.YA_CLOTH, P4.YA_HAIR, P4.YA_SKIN)
    E2.crown_on_sage(r)
    group(r, 'upper-body').extend(frag(f'<path d="M398 372 Q470 520 640 650 L600 668 Q430 560 372 392Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" />'))
    return t, r


def yayati():
    cid = 'yayati'
    t, r = yayati_young(); Wm.arms(r, far=(-12, -14, 0), near=(10, -40, 0)); M3.male_brows(r, 'calm'); M3.smile(r)
    save(t, cid, 'young-standing', 'King Yayati · young, standing in his court')
    t, r = yayati_young(); Wm.arms(r, far=(-95, -15, 180), near=(10, -40, 0)); in_hand(r, 'hand-far', f'<g transform="translate(0 60) rotate(-90) scale(1.6) translate(0 -70)">{CROWN}</g>', back=False)
    M3.male_brows(r, 'calm'); M3.smile(r); M3.lean(r, 6)
    save(t, cid, 'young-crowning', 'King Yayati · young again, holding out the crown to Puru')
    t, r = yayati_old(); F.m_arms(r, far=(10, 10, 0), near=(-10, -10, 0)); K.worry(r); KM.tilt(r, 12)
    cp = group(r, 'canvas-placement'); cp.set('transform', 'rotate(4 500 1550) ' + cp.get('transform'))
    save(t, cid, 'old-stooped', 'King Yayati · suddenly old, head bowed, stooping')
    t, r = yayati_old(); F.m_arms(r, far=(-40, -100, 40), near=(10, -110, -40)); Wm.palm(r, 'hand-far', P4.YA_SKIN, narrow=True); Wm.palm(r, 'hand-near', P4.YA_SKIN, narrow=True)
    K.worry(r); KM.tilt(r, 6)
    save(t, cid, 'old-pleading', 'King Yayati · old, palms joined, begging the sage')
    t, r = yayati_old(); F.m_arms(r, far=(-90, -10, -10), near=(10, -20, 0)); Wm.palm(r, 'hand-far', P4.YA_SKIN); KM.male_brows(r, 'angry'); KM.tilt(r, -3)
    save(t, cid, 'old-pointing', 'King Yayati · old and angry, a palm thrust out: cursing Yadu')


# ================= Devayani =================
C.WOMEN['devayani'] = dict(skin=('#EDC7A0', '#D9AA80', '#B5865E'), border='#A8323A', border_l='#C9505A',
                           utt=('#E89AAE', '#C9708A', '#F6C6D2'), hair='knot')
ROSE = {'#F3EEDF': '#E89AAE', '#E6DCC6': '#D67E96', '#B7A68F': '#A8506A', '#D6C7AF': '#C26A84'}


def devayani():
    sk = C.WOMEN['devayani']['skin']
    t = C.build('devayani', drape_style='shawl', eye_scale=1.14, warmth=1)
    r = t.getroot()
    recolor(group(r, 'dhoti'), ROSE)
    recolor(group(r, 'kanchuka'), {'#F3EEDF': '#E89AAE'})
    group(r, 'head').extend(frag(f'<path d="M462 118 Q520 98 588 120" stroke="{GOLD}" stroke-width="9" /><path d="M462 118 Q520 98 588 120" stroke="{INK}" stroke-width="1.5" />'
                                 f'<circle cx="524" cy="106" r="8" fill="#C9463A" stroke="{GOLD}" stroke-width="3" />'
                                 f'<path d="M590 196 q4 14 0 24 q-5 -10 0 -24Z" fill="#9CD4F0" stroke="{INK}" stroke-width="1.5" />'))
    M3.bangles(r, 'hand-far', 2); M3.bangles(r, 'hand-near', 2)
    Wm.arms(r, far=(-12, -14, 0), near=(16, -146, 40)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk)
    M3.eyes_closed(r); M3.female_brows(r, 'sad'); M3.tilt(r, 10)
    save(t, 'devayani', 'weeping', 'Devayani · in tears, a hand at her chest, eyes closed')


# ================= Yadu and Puru =================
YD_SKIN = ('#D9A574', '#C08A58', '#98643A')
YD_DHOTI = {'#FFF8E9': '#E08A2E', '#F3EEDF': '#C9741E', '#D6C7AF': '#A05A16', '#B7A68F': '#70400E'}
PU_SKIN = ('#E3B283', '#CC9666', '#A46E44')
PU_DHOTI = {'#FFF8E9': '#F6EDD6', '#F3EEDF': '#E8DCBE', '#D6C7AF': '#CDBE9C', '#B7A68F': '#A8987A'}
PU_KNEEL = ('#E8DCBE', '#F6EDD6', '#CDBE9C', '#F0E6CC')
SASH = {'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}


def yadu():
    t, r = prince(YD_SKIN, YD_DHOTI, SASH, crown=0.82, size=0.97)
    Wm.arms(r, far=(-70, -60, -10), near=(10, -40, 0)); Wm.palm(r, 'hand-far', YD_SKIN)
    M3.male_brows(r, 'sad'); M3.lean(r, -6); M3.tilt(r, -4)
    save(t, 'yadu', 'refusing', 'Yadu · the eldest, leaning back, a palm up: no')


def puru():
    t, r = prince(PU_SKIN, PU_DHOTI, SASH, crown=0.78, size=0.92)
    M3.folded_hands(r, PU_SKIN); M3.male_brows(r, 'calm'); M3.smile(r); M3.tilt(r, 4)
    save(t, 'puru', 'offering', 'Puru · the youngest, palms joined: "Take my youth, Father"')
    t, r = prince(PU_SKIN, PU_DHOTI, SASH, crown=0.78, size=0.92)
    M3.kneel(r); kneel_recolor(r, PU_KNEEL, PU_SKIN); M3.folded_hands(r, PU_SKIN); M3.lean(r, 6, M3.KNEEL_DY); M3.tilt(r, 10); M3.eyes_closed(r)
    save(t, 'puru', 'kneeling', 'Puru · kneeling, palms joined, eyes closed, to be crowned')


NEW = {
    'devayani': dict(divine=False, name={'en': 'Devayani', 'hi': 'देवयानी'}, role="Shukracharya's daughter; Yayati's queen",
                     look="The women's build in rose and gold, a gold diadem.", sourceNotes='MBh CE 1.71-80.'),
    'yadu': dict(divine=False, name={'en': 'Yadu', 'hi': 'यदु'}, role="Yayati's eldest son; ancestor of the Yadavas",
                 look='The pandu rig, saffron and gold, a small crown.', sourceNotes='MBh CE 1.79.1-7; 1.80.26.'),
    'puru': dict(divine=False, name={'en': 'Puru', 'hi': 'पुरु'}, role="Yayati's youngest son; ancestor of the Kurus",
                 look='The pandu rig, cream and gold, a small crown, a little smaller than his brothers.', sourceNotes='MBh CE 1.79.24-30; 1.80.'),
}


def character_json():
    for cid, d in NEW.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        out = {'id': cid, **d, 'poses': POSES[cid], 'expressions': [], 'appearsIn': ['S02E05'], 'files': files, 'facing': 'right',
               'facingByPose': {p: 'right' for p in POSES[cid]}, 'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)
    p = f'{OUT}/yayati/character.json'
    d = json.load(open(p))
    d['files'] = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/yayati')) if f.endswith('.svg')}
    d['poses'] = list(dict.fromkeys((d.get('poses') or []) + POSES['yayati']))
    d['facingByPose'] = {pz: 'right' for pz in d['poses']}
    if 'S02E05' not in d.get('appearsIn', []):
        d['appearsIn'] = d.get('appearsIn', []) + ['S02E05']
    d['look'] = 'Young: the pandu rig in royal blue and gold, a tall crown, a moustache. Old: the sage rig as an old king, white hair and beard, a gold crown, royal blue and gold.'
    note = f' S02E05 poses ({", ".join(POSES["yayati"])}) by episodes/{EP}/svg/make-cast.py.'
    d['notes'] = (d.get('notes') or '').replace(note, '') + note
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    yayati(); devayani(); yadu(); puru()
    if OUT == 'assets/characters':
        character_json()
