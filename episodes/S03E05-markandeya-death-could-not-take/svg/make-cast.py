"""S03E05 cast, made in code from the library rigs, in the looks picked at the concept check (svg/04-asset-review.md).

markandeya    boy (the exile/shringi rig: ochre bark cloth, a topknot): boy-standing, boy-praying, boy-hugging;
              ancient sage (the sage rig, snow-white hair and beard, pale bark cloth): sage-speaking, sage-adrift
mrikandu      the sage rig, grey hair, ochre: praying
yama          pandu rig, concept A: deep green skin, red and gold, crown, moustache; noose and mace: casting-noose, thrown-back, rising
shiva         exile rig, concept A: ash blue-grey, blue throat, matted hair with the moon and the Ganga, third eye, serpent,
              tiger skin, trident, halo: emerging, blessing
bala-krishna  the child on the banyan (MBh 3.186.82-86): flax-blue, lotus-eyed, yellow silk, a small crown with a peacock feather,
              the shrivatsa mark; seated cross-legged on a couch (the couch is part of the pose): seated-couch

All poses face right; scenes mirror with flip.
Run from the repo root:  python3 episodes/S03E05-markandeya-death-could-not-take/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s03e05-concepts']
spec = importlib.util.spec_from_file_location('k35', 'episodes/S03E05-markandeya-death-could-not-take/svg/make-concepts.py')
K5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K5)
sys.argv = _argv
H, X, M, F, C, Wm, K, V, KC, Z = K5.H, K5.X, K5.M, K5.F, K5.C, K5.Wm, K5.K, K5.V, K5.KC, K5.Z
group, frag = C.group, C.frag
INK, GOLD, GOLD_D, NS = K5.INK, K5.GOLD, K5.GOLD_D, K5.NS
in_hand = K5.in_hand
EP = 'S03E05-markandeya-death-could-not-take'
PICK = {'yama': 'A', 'shiva': 'A'}
POSES = {}
SEAT = ('#FFF8E9', '#F3EEDF', '#D6C7AF', '#B7A68F')


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S03E05, made by episodes/{EP}/svg/make-cast.py.')):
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


def sage_folded(r, skin):
    """Palms joined in front of the chest, for the sage rig (its arm lengths differ from the pandu rig's)."""
    F.m_arms(r, far=(-5, 147, 33), near=(-27, -79, -74))
    Wm.palm(r, 'hand-far', skin, narrow=True); Wm.palm(r, 'hand-near', skin, narrow=True)


# ================= Markandeya =================
BOY_SKIN = ('#E2AE7E', '#C99462', '#A06C3E')
BOY_CLOTH = {'#FFF8E9': '#C9A06A', '#F3EEDF': '#B08850', '#D6C7AF': '#8A683A', '#B7A68F': '#644A26'}   # bark cloth
BOY_SASH = {'#F3EEDF': '#8E5A36', '#D6C7AF': '#6A3E22'}
OLD_HAIR = ('#C9C2B6', '#DCD6CA', '#EEEAE0', '#F8F6F0', '#FFFFFF')
OLD_SKIN = ('#D9A372', '#C08758', '#996238')
OLD_CLOTH = ('#E0D2B0', '#C8B894', '#A49474', '#7A6C52')


def boy():
    t, r = Z.exile(BOY_SKIN, BOY_CLOTH, BOY_SASH)
    return t, r


def markandeya():
    cid, sk = 'markandeya', BOY_SKIN
    t, r = boy(); Wm.arms(r, far=(-8, 8, 0), near=(10, -16, 0)); M.male_brows(r, 'calm'); X.k_smile(r)
    save(t, cid, 'boy-standing', 'Markandeya as a boy · standing, calm, in bark cloth')
    t, r = boy(); M.folded_hands(r, sk); M.eyes_closed(r); M.male_brows(r, 'calm')
    V.sit_cross(r, tuple(BOY_CLOTH[k] for k in SEAT), sk)
    save(t, cid, 'boy-praying', 'Markandeya as a boy · seated cross-legged, palms joined, eyes closed, praying')
    t, r = boy(); Wm.arms(r, far=(-84, -14, 0), near=(-72, -22, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk)
    K.sit_kneel(r, BOY_CLOTH, '#8E5A36', lean=10); M.male_brows(r, 'sad'); M.mouth_open(r)
    save(t, cid, 'boy-hugging', 'Markandeya as a boy · kneeling, both arms thrown forward around the linga, afraid')
    t, r = K.sage(K.CALM, OLD_CLOTH, OLD_HAIR, OLD_SKIN); F.m_arms(r, far=(-24, -118, 20), near=(18, -10, 0)); Wm.palm(r, 'hand-far', OLD_SKIN); V.soft_brows(r)
    save(t, cid, 'sage-speaking', 'Markandeya, the ancient sage · white-haired, a hand raised as he tells his story')
    t, r = K.sage(K.CALM, OLD_CLOTH, OLD_HAIR, OLD_SKIN); F.m_arms(r, far=(-70, -20, 0), near=(-60, -30, 0)); V.soft_brows(r); M.eyes_closed(r)
    H.whole(r, 'rotate(38 500 900)')
    save(t, cid, 'sage-adrift', 'Markandeya, the ancient sage · adrift, leaning forward on the water, arms out, worn out')


# ================= Mrikandu =================
MR_HAIR = ('#6E686A', '#8E888A', '#B2ACA8', '#D2CDC4', '#E6E1D8')
MR_CLOTH = ('#E39A3E', '#C97E28', '#9E5C1A', '#6E3E10')


def mrikandu():
    t, r = K.sage(K.CALM, MR_CLOTH, MR_HAIR, OLD_SKIN); sage_folded(r, OLD_SKIN); V.soft_brows(r); M.eyes_closed(r)
    save(t, 'mrikandu', 'praying', 'Mrikandu · standing, palms joined, eyes closed, praying for a son')


# ================= Yama =================
def yama():
    k = PICK['yama']
    sk = K5.LOOKS_YM[k]['skin']
    t, r = K5.yama_base(k); Wm.arms(r, far=(-150, -20, 0), near=(14, -30, 0))
    in_hand(r, 'hand-far', K5.NOOSE, back=False); in_hand(r, 'hand-near', K5.MACE)
    save(t, 'yama', 'casting-noose', 'Yama · the god of death, swinging his noose high, stern')
    t, r = K5.yama_base(k, 'calm'); Wm.arms(r, far=(-150, -40, 0), near=(-120, -40, 0)); Wm.palm(r, 'hand-far', sk); Wm.palm(r, 'hand-near', sk)
    M.male_brows(r, 'up'); M.mouth_open(r); H.whole(r, 'rotate(-14 500 1500)')
    save(t, 'yama', 'thrown-back', 'Yama · thrown back by the light, arms up, shocked (no wound)')
    t, r = K5.yama_base(k, 'calm'); M.folded_hands(r, sk); M.male_brows(r, 'calm')
    save(t, 'yama', 'rising', 'Yama · restored, standing calm with palms joined')


# ================= Shiva =================
TRIDENT_UP = '<g transform="rotate(180)">' + K5.TRIDENT + '</g>'


def shiva():
    k = PICK['shiva']
    sk = K5.LOOKS_SV[k]['skin']
    t, r = K5.shiva_base(k, 'fierce'); Wm.arms(r, far=(-160, -10, 0), near=(14, -60, 0)); Wm.palm(r, 'hand-near', sk)
    in_hand(r, 'hand-far', TRIDENT_UP)
    save(t, 'shiva', 'emerging', 'Shiva · rising in wrath to protect his devotee, the trident raised high')
    t, r = K5.shiva_base(k); Wm.arms(r, far=(-70, -70, -10), near=(14, -40, 0)); Wm.palm(r, 'hand-far', sk)
    in_hand(r, 'hand-near', K5.TRIDENT)
    save(t, 'shiva', 'blessing', 'Shiva · a palm raised in blessing, the trident in his other hand, calm')


# ================= The child on the banyan =================
BK_SKIN = ('#5A7AB8', '#4A68A0', '#344E80')            # "the colour of flax flowers" (atasi, 3.186.86)
BK_SILK = {'#FFF8E9': '#F2C640', '#F3EEDF': '#E0AE28', '#D6C7AF': '#B8881A', '#B7A68F': '#8A6410'}   # pitavasa (3.186.116)
BK_SASH = {'#F3EEDF': '#E8A64A', '#D6C7AF': '#C08A2E'}
FEATHER = (f'<g transform="translate(560 36) rotate(20)"><path d="M0 0 Q-20 -60 0 -110 Q20 -60 0 0Z" fill="#2E8A6A" stroke="{INK}" stroke-width="3" />'
           f'<ellipse cx="0" cy="-80" rx="12" ry="16" fill="#3A5AB8" /><circle cx="0" cy="-80" r="6" fill="#F2C640" /></g>')
COUCH = (f'<g id="couch"><rect x="160" y="1420" width="700" height="90" rx="30" fill="#C9463A" stroke="{INK}" stroke-width="6" />'
         f'<path d="M180 1440 L840 1440" stroke="{GOLD}" stroke-width="10" />'
         f'<rect x="190" y="1505" width="40" height="50" fill="{GOLD_D}" stroke="{INK}" stroke-width="5" /><rect x="790" y="1505" width="40" height="50" fill="{GOLD_D}" stroke="{INK}" stroke-width="5" /></g>')


def bala_krishna():
    t, r = Z.exile(BK_SKIN, BK_SILK, BK_SASH)
    head = group(r, 'head')
    head.set('transform', (head.get('transform', '') + ' translate(530 270) scale(1.22) translate(-530 -270)').strip())   # a child's larger head
    head.extend(frag(f'<path d="M478 92 L486 52 L506 74 L524 40 L542 74 L562 52 L570 92Z" fill="{GOLD}" stroke="{INK}" stroke-width="4" />' + FEATHER))
    group(r, 'upper-body').extend(frag(f'<path d="M548 420 l10 -16 l10 16 l-10 16Z" fill="#F2C640" stroke="{INK}" stroke-width="2" />'))   # the shrivatsa mark
    Wm.arms(r, far=(-40, -110, 0), near=(18, -26, 0)); Wm.palm(r, 'hand-far', BK_SKIN); X.k_smile(r); M.male_brows(r, 'calm')
    V.sit_cross(r, tuple(BK_SILK[k] for k in SEAT), BK_SKIN)
    group(r, 'character').insert(0, frag(COUCH)[0])
    M.halo(r, rad=170); group(r, 'halo').set('opacity', '0.5')
    save(t, 'bala-krishna', 'seated-couch', 'The child on the banyan (Krishna) · seated on a couch spread with cloth, a hand raised, smiling')


NEW = {
    'markandeya': dict(divine=False, name={'en': 'Markandeya', 'hi': 'मार्कण्डेय'}, role='The sage who outlived the end of the world; a Chiranjeevi',
                       look='As a boy: the exile rig in bark cloth, a topknot. As the ancient sage: the sage rig, snow-white hair and beard, pale bark cloth.',
                       sourceNotes='Boy and linga: Tamil temple tradition (Thirukkadavoor). Sage: MBh CE 3.180.39-40, 3.186-187; Bhagavata 12.8-10.'),
    'mrikandu': dict(divine=False, name={'en': 'Mrikandu', 'hi': 'मृकण्डु'}, role="Markandeya's father, a sage", look='The sage rig, grey hair, ochre.', sourceNotes='Temple tradition; Bhagavata 12.8.'),
    'yama': dict(divine=True, name={'en': 'Yama', 'hi': 'यमराज'}, role='The god of death', look='Concept A: the pandu rig, deep green skin, red and gold, a tall crown, moustache; a gold noose and a mace. His buffalo is a prop.',
                 sourceNotes='Traditional iconography (green or dark skin, red garments, noose, staff, buffalo). Shown as a god doing his duty, never a monster; restored after the rescue.'),
    'shiva': dict(divine=True, name={'en': 'Shiva', 'hi': 'शिव'}, role='Mahadeva; Kalantaka, the ender of Death, in the Markandeya legend',
                  look='Concept A: the exile rig, ash blue-grey skin, blue throat, matted topknot with the crescent moon and the Ganga, a closed third eye, ash lines, a serpent and rudraksha at the neck, a tiger skin, the trident, a halo.',
                  sourceNotes='Traditional iconography. Shown with dignity: no gore, the rescue in light.'),
    'bala-krishna': dict(divine=True, name={'en': 'The child on the banyan (Krishna)', 'hi': 'वटवृक्ष पर बालक (कृष्ण)'}, role='Vishnu-Krishna as the child Markandeya sees at the end of the world',
                         look='The exile rig with a larger child head: flax-blue skin, yellow silk, a small crown with a peacock feather, the shrivatsa mark, seated on a red couch.',
                         sourceNotes='MBh CE 3.186.82-86 (seated on a couch on the branch, moon-faced, lotus-eyed, flax-blue, shrivatsa), 3.186.116 (yellow silk), 3.187.50.'),
}


def character_json():
    for cid, d in NEW.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        out = {'id': cid, **d, 'poses': POSES[cid], 'appearsIn': ['S03E05'], 'files': files, 'facing': 'right', 'facingByPose': {p: 'right' for p in POSES[cid]},
               'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    markandeya(); mrikandu(); yama(); shiva(); bala_krishna()
    if OUT == 'assets/characters':
        character_json()
