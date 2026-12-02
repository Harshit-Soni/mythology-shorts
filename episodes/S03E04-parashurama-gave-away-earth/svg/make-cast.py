"""S03E04 cast, made in code from the library rigs, in the looks picked at the concept check (svg/04-concept-brief.md).

parashurama      <- his S01E04/E05 look (sage rig, red-brown dhoti): axe-raised, offering, empty-hands, meditating
jamadagni        <- sage rig, concept A: old, white hair and beard, saffron bark cloth; seated-calm
kartavirya       <- pandu rig, concept A: the thousand-armed Haihaya king, twelve more open hands fanned behind him; seizing, arms-spread
kashyapa-rishi   <- sage rig, concept B: silver-grey hair, white and gold (not the library `kashyapa`, the healer of S01E07); receiving, pointing-away
drona            <- his S01E05 look: asking (palms joined)

All poses face right; scenes mirror with flip. Existing characters' character.json files are extended, not replaced.
Run from the repo root:  python3 episodes/S03E04-parashurama-gave-away-earth/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e04-concepts']
spec = importlib.util.spec_from_file_location('k34', 'episodes/S03E04-parashurama-gave-away-earth/svg/make-concepts.py')
K4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K4)
sys.argv = _argv
H, X, M, F, C, Wm, K, V = K4.H, K4.X, K4.M, K4.F, K4.C, K4.Wm, K4.K, K4.V
Z = V.Z
group, frag = C.group, C.frag
INK, GOLD, GOLD_D, NS = K4.INK, K4.GOLD, K4.GOLD_D, K4.NS
EP = 'S03E04-parashurama-gave-away-earth'
PICK = {'kartavirya': 'A', 'jamadagni': 'A', 'kashyapa-rishi': 'B'}
POSES = {}


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S03E04, made by episodes/{EP}/svg/make-cast.py.')):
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


# an axe held at the end of its shaft, the head at the far end (+y of the hand): for a raised strike
AXE_FAR = '<g transform="translate(0 190) scale(1.0) rotate(180)">' + F.AXE + '</g>'
# the axe lying on the ground beside a seated figure (canvas units)
AXE_LYING = '<g transform="translate(600 1548) rotate(-90) scale(1.0)">' + F.AXE + '</g>'


# ================= Parashurama =================
def parashurama():
    cid, sk, cloth = 'parashurama', Wm.MANDAVYA_SKIN, K.PARA
    # the vow and the chase: the axe raised high, a furious face
    t, r = K.sage(K.FURY, cloth)
    K.fury_near(r, 16, -10, 0)
    C.joint(r, 'upper-arm-far', 'translate(635 390) rotate(-112)')
    C.joint(r, 'forearm-far', 'translate(0 215.205) rotate(-44)')
    C.joint(r, 'hand-far', 'translate(0 178.045) rotate(-45)')
    group(r, 'hand-far').extend(frag(AXE_FAR))
    save(t, cid, 'axe-raised', 'Parashurama · the axe raised high, furious')
    # the gift: both hands held out, palms up (the earth is a separate prop between him and Kashyapa)
    t, r = K.sage(K.CALM, cloth)
    F.m_arms(r, far=(-62, -40, -10), near=(-48, -46, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk)
    save(t, cid, 'offering', 'Parashurama · both hands held out, giving')
    # "all I have left is my body": open, empty hands, low
    t, r = K.sage(K.CALM, cloth)
    F.m_arms(r, far=(-36, -34, -20), near=(-18, -40, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk); M.tilt(r, 4)
    save(t, cid, 'empty-hands', 'Parashurama · empty hands open: I kept nothing')
    # Mahendra, even today: cross-legged in meditation, eyes closed, the axe laid down beside him
    t, r = K.sage(K.CALM, cloth)
    F.m_arms(r, far=(-20, 26, 0), near=(18, -26, 0)); V.soft_brows(r); M.eyes_closed(r)
    V.sit_cross(r, cloth, sk)
    ch = group(r, 'character')
    ch.append(frag(AXE_LYING)[0])
    save(t, cid, 'meditating', 'Parashurama · seated in meditation, eyes closed, his axe laid down beside him')


# ================= Jamadagni =================
def jamadagni():
    L = K4.LOOKS_JM[PICK['jamadagni']]
    t, r = K.sage(K.CALM, L['cloth'], L['hair'], L['skin'])
    F.m_arms(r, far=(-20, 26, 0), near=(18, -26, 0)); V.soft_brows(r); M.eyes_closed(r)
    V.sit_cross(r, L['cloth'], L['skin'])
    save(t, 'jamadagni', 'seated-calm', 'Jamadagni · old, seated cross-legged at prayer, eyes closed')


# ================= Kartavirya =================
def kartavirya():
    cid, sk = 'kartavirya', K4.KV_SKIN
    # seizing: the far arm reaching out to grab, proud
    t, r = K4.kartavirya_base('proud')
    Wm.arms(r, far=(-84, -24, 10), near=(14, -20, 0)); Wm.palm(r, 'hand-far', sk); M.lean(r, 4)
    K4.extra_arms(r, K4.FAN_A)
    save(t, cid, 'seizing', 'Kartavirya · the thousand-armed king, reaching out to seize, proud')
    # arms-spread: every arm flung wide, shouting
    t, r = K4.kartavirya_base('angry')
    M.mouth_open(r)
    Wm.arms(r, far=(-120, -14, 0), near=(70, -30, 0)); Wm.palm(r, 'hand-far', sk)
    K4.extra_arms(r, [-170, -150, -130, -110, -90, -66, 66, 90, 110, 130, 150, 170])
    save(t, cid, 'arms-spread', 'Kartavirya · every arm flung wide, shouting')


# ================= Kashyapa (the sage who receives the earth) =================
def kashyapa():
    L = K4.LOOKS_KS[PICK['kashyapa-rishi']]
    cid, sk = 'kashyapa-rishi', L['skin']
    t, r = K.sage(K.CALM, L['cloth'], L['hair'], L['skin'])
    F.m_arms(r, far=(-62, -40, -10), near=(-48, -46, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk)
    save(t, cid, 'receiving', 'Kashyapa · both hands held out to receive the earth')
    t, r = K.sage(K.CALM, L['cloth'], L['hair'], L['skin'])
    F.m_arms(r, far=(-96, -6, 0), near=(16, -10, 0)); Z.pointing(r, 'hand-far', sk); M.male_brows(r, 'angry')
    save(t, cid, 'pointing-away', 'Kashyapa · an arm out, pointing away: you must never live in my land')


# ================= Drona =================
def drona():
    hair = ('#8F887C', '#B9B2A6', '#DAD4C8', '#F2EEE6', '#FFFFFF')
    skin = ('#E3B283', '#CC9666', '#A46E44')
    t, r = K.sage(K.CALM, ('#8FA6C4', '#6C86A8', '#4C6486', '#344860'), hair, skin)
    F.m_arms(r, far=(-56, -44, -10), near=(-44, -50, 0)); Wm.palm(r, 'hand-far', skin, narrow=True); Wm.palm(r, 'hand-near', skin, narrow=True); M.tilt(r, 6)
    ub = group(r, 'upper-body')
    ub.insert(list(ub).index(group(r, 'head')), frag(
        f'<path d="M398 372 Q470 520 640 650 L600 668 Q430 560 372 392Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" /><path d="M392 392 Q470 540 612 652" stroke="{GOLD_D}" stroke-width="5" />')[0])
    save(t, 'drona', 'asking', 'Drona · cupped hands held out, asking')


NEW = {
    'jamadagni': dict(divine=False, name={'en': 'Jamadagni', 'hi': 'जमदग्नि'}, role="Parashurama's father, an ascetic of the Bhrigus",
                      look='Concept A: the sage rig, old, white hair and beard, saffron bark cloth.', sourceNotes='MBh CE 3.116.1-4, 25-27; 12.49.27-29, 42-43. Shown only at prayer; his death is never shown.'),
    'kartavirya': dict(divine=False, name={'en': 'Kartavirya Arjuna', 'hi': 'कार्तवीर्य अर्जुन'}, role='The thousand-armed king of the Haihayas',
                       look='Concept A: the pandu rig, warm brown skin, deep teal and gold, a tall crown and moustache; twelve more arms with open hands fanned behind him (reads as "thousand-armed" at phone size).',
                       sourceNotes='MBh CE 12.49.30-32 (sahasrabahu), 3.116.19-24. Colours are a design choice.'),
    'kashyapa-rishi': dict(divine=False, name={'en': 'Kashyapa', 'hi': 'कश्यप'}, role='The sage who received the earth from Parashurama',
                           look='Concept B: the sage rig, silver-grey hair, white and gold cloth.',
                           sourceNotes='MBh CE 12.49.56-60; Valmiki CE 1.74.25, 1.75.13. Not the healer Kashyapa (`kashyapa`, S01E07).'),
}
OLD = {'parashurama': 'Parashurama', 'drona': 'Drona'}


def character_json():
    for cid, d in NEW.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        out = {'id': cid, **d, 'poses': POSES[cid], 'appearsIn': ['S03E04'], 'files': files, 'facing': 'right', 'facingByPose': {p: 'right' for p in POSES[cid]},
               'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)
    for cid in OLD:
        p = f'{OUT}/{cid}/character.json'
        d = json.load(open(p)) if os.path.exists(p) else {'id': cid, 'poses': [], 'facingByPose': {}, 'appearsIn': []}
        for pose in POSES[cid]:
            if pose not in d['poses']:
                d['poses'].append(pose)
            d.setdefault('facingByPose', {})[pose] = 'right'
        if 'S03E04' not in d.get('appearsIn', []):
            d.setdefault('appearsIn', []).append('S03E04')
        if 'files' in d:
            d['files'] = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        d['notes'] = d.get('notes', '').rstrip() + f' S03E04 poses ({", ".join(POSES[cid])}) by episodes/{EP}/svg/make-cast.py.'
        json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    parashurama(); jamadagni(); kartavirya(); kashyapa(); drona()
    if OUT == 'assets/characters':
        character_json()
