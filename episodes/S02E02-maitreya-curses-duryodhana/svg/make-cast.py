"""S02E02 cast, made in code from the library rigs (reuse before create).

maitreya      NEW: the sage rig, white hair and beard, terracotta cloth, rudraksha: palm-open (gentle, advising), cursing (angry,
              a raised palm wet with the water he touched, 3.11.32)
dhritarashtra NEW: the sage rig as an old king: white hair and beard, a crown, royal maroon and gold, eyes closed (blind):
              begging (hands joined)
duryodhana    his S01E08 look (the pandu rig, maroon and gold, crown, moustache): slapping-thigh (smiling, his palm on his
              thigh), with-mace (a mace raised), leaping (in the air, mace up), fallen (lying on his back, eyes closed)
bhima         at war: the pandu rig made broad, a crown, olive-green and a bronze cuirass, a moustache: with-mace (raised),
              swinging-low (the mace swung out low and forward)

All poses face right; scenes mirror with flip.
Run from the repo root:  python3 episodes/S02E02-maitreya-curses-duryodhana/svg/make-cast.py [out_dir]
"""
import importlib.util
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets/characters'
_argv = sys.argv
sys.argv = [sys.argv[0], '/tmp/unused-s02e02-concepts']
spec = importlib.util.spec_from_file_location('k21', 'episodes/S02E01-ashwatthama-cursed-to-wander/svg/make-concepts.py')
K1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K1)
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location('c08', 'episodes/S01E08-gandhari-curses-krishna/svg/make-cast.py')
E8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E8)
spec = importlib.util.spec_from_file_location('c06', 'episodes/S01E06-nahusha-becomes-a-snake/svg/make-cast.py')
E6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E6)
sys.argv = _argv
K6 = K1.K6
H, X, M, F, C, Wm, K, V = K1.H, K1.X, K1.M, K1.F, K1.C, K1.Wm, K1.K, K1.V
group, frag = C.group, C.frag
INK, GOLD, GOLD_D, NS = K1.INK, K1.GOLD, K1.GOLD_D, K1.NS
in_hand = K1.in_hand
EP = 'S02E02-maitreya-curses-duryodhana'
POSES = {}


def save(tree, cid, pose, title, expr=None):
    root = tree.getroot()
    root.set('data-character', cid)
    for tag, text in (('title', title), ('desc', f'{title}. S02E02, made by episodes/{EP}/svg/make-cast.py.')):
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


# ---------- held objects (hand frame: +y runs on from the wrist, past the fingers) ----------
def gada(metal='#8A8F98', band=GOLD):
    """A mace: a gold-banded shaft through the fist, a heavy ribbed head beyond the fingers."""
    ribs = ''.join(f'<path d="M{x} 300 Q{x * 0.6} 360 {x} 420" stroke="{INK}" stroke-width="3" fill="none" />' for x in (-36, 0, 36))
    return (f'<g transform="translate(4 40)">'
            f'<path d="M0 -70 L0 300" stroke="{INK}" stroke-width="22" stroke-linecap="round" /><path d="M0 -70 L0 300" stroke="#7A5232" stroke-width="14" stroke-linecap="round" />'
            f'<rect x="-13" y="230" width="26" height="22" fill="{band}" stroke="{INK}" stroke-width="3" />'
            f'<ellipse cx="0" cy="360" rx="62" ry="78" fill="{metal}" stroke="{INK}" stroke-width="5" />{ribs}'
            f'<ellipse cx="-18" cy="330" rx="14" ry="22" fill="#FFFFFF" opacity="0.35" />'
            f'<rect x="-30" y="282" width="60" height="18" rx="6" fill="{band}" stroke="{INK}" stroke-width="3" />'
            f'<circle cx="0" cy="446" r="14" fill="{band}" stroke="{INK}" stroke-width="3" /></g>')


SLAP = (f'<g transform="translate(0 70)" opacity="0.9">'
        f'<path d="M-70 -10 Q-86 30 -70 70" stroke="#FFE6B0" stroke-width="8" fill="none" stroke-linecap="round" />'
        f'<path d="M-96 -24 Q-118 30 -96 86" stroke="#FFE6B0" stroke-width="6" fill="none" stroke-linecap="round" />'
        f'<path d="M70 -10 Q86 30 70 70" stroke="#FFE6B0" stroke-width="8" fill="none" stroke-linecap="round" /></g>')


def GADA():
    """The mace at the size that keeps it on the canvas."""
    return f'<g transform="scale(0.72)">{gada("#7A7F88")}</g>'


WATER = ''.join(f'<path d="M{x} {y} q-6 12 0 16 q6 -4 0 -16Z" fill="#9CD4F0" stroke="{INK}" stroke-width="1.5" />'
                for x, y in ((-20, 150), (8, 170), (26, 140), (-4, 196)))


def crown_on_sage(r, x=512, y=86):
    """A simple tall gold crown over the sage rig's hair (an old king)."""
    group(r, 'head').extend(frag(
        f'<path d="M{x - 70} {y + 40} L{x - 64} {y - 20} L{x - 36} {y + 6} L{x - 14} {y - 46} L{x + 8} {y + 2} L{x + 32} {y - 30} L{x + 52} {y + 8} L{x + 74} {y - 16} L{x + 72} {y + 40}Z" '
        f'fill="{GOLD}" stroke="{INK}" stroke-width="4" />'
        f'<path d="M{x - 70} {y + 28} L{x + 72} {y + 28}" stroke="{GOLD_D}" stroke-width="6" />'
        f'<circle cx="{x - 14}" cy="{y + 10}" r="9" fill="#C9463A" stroke="{INK}" stroke-width="2.5" /><circle cx="{x + 32}" cy="{y + 14}" r="7" fill="#2F7A5A" stroke="{INK}" stroke-width="2" />'))


def rudraksha(r):
    group(r, 'upper-body').extend(frag(
        '<path d="M440 372 Q520 520 600 372" stroke="#5A3A22" stroke-width="4" fill="none" />'
        + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#7A4A2A" stroke="{INK}" stroke-width="1.5" />'
                  for x, y in ((452, 400), (468, 436), (488, 466), (520, 478), (552, 466), (572, 436), (588, 400)))))


# ================= Maitreya =================
MA_HAIR = ('#8F887C', '#B9B2A6', '#DAD4C8', '#F2EEE6', '#FFFFFF')
MA_SKIN = ('#D9A574', '#C08A58', '#98643A')
MA_CLOTH = ('#C9704A', '#B05A36', '#8A4226', '#622C16')     # terracotta, apart from Narada's saffron and Vyasa's white


def maitreya_base():
    t, r = K.sage(K.CALM, MA_CLOTH, MA_HAIR, MA_SKIN)
    rudraksha(r)
    return t, r


def maitreya():
    t, r = maitreya_base(); F.m_arms(r, far=(-20, -90, -20), near=(10, -20, 0)); Wm.palm(r, 'hand-far', MA_SKIN); V.soft_brows(r)
    save(t, 'maitreya', 'palm-open', 'Maitreya · the sage, a palm held out, gently advising peace')
    t, r = maitreya_base(); F.m_arms(r, far=(-24, -118, 20), near=(10, -20, 0)); Wm.palm(r, 'hand-far', MA_SKIN); in_hand(r, 'hand-far', WATER, back=False)
    M.male_brows(r, 'angry'); M.tilt(r, -4)
    save(t, 'maitreya', 'cursing', 'Maitreya · cursing, eyes red with anger, a palm raised, wet with water')


# ================= Dhritarashtra =================
DH_HAIR = ('#8F887C', '#B9B2A6', '#DAD4C8', '#F2EEE6', '#FFFFFF')
DH_SKIN = ('#E3B283', '#CC9666', '#A46E44')
DH_CLOTH = ('#9A3044', '#7E2436', '#601A28', '#42101A')     # Kuru maroon, as his son


def dhritarashtra():
    t, r = K.sage(K.CALM, DH_CLOTH, DH_HAIR, DH_SKIN)
    crown_on_sage(r)
    group(r, 'upper-body').extend(frag(f'<path d="M398 372 Q470 520 640 650 L600 668 Q430 560 372 392Z" fill="{GOLD}" stroke="{INK}" stroke-width="3" />'))
    F.m_arms(r, far=(-40, -100, 40), near=(10, -110, -40)); Wm.palm(r, 'hand-far', DH_SKIN, narrow=True); Wm.palm(r, 'hand-near', DH_SKIN, narrow=True)
    M.eyes_closed(r); K.worry(r); M.tilt(r, 6)
    save(t, 'dhritarashtra', 'begging', 'Dhritarashtra · the blind old king, eyes closed, a palm out, pleading with the sage')


def smirk(r):
    """A one-sided smile under the moustache, so the smile reads at phone size."""
    group(r, 'head').extend(frag(f'<path d="M566 262 Q584 270 604 254" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round" />'))


# ================= Duryodhana =================
def dy_base():
    t, r = F.pandu(E8.DY_SKIN, E8.DY_DHOTI, E8.DY_SASH)
    group(r, 'head').extend(frag('<path d="M544 238 Q566 226 590 232 Q608 236 614 224 Q608 252 586 247 Q562 243 544 252 Q532 250 544 238Z" fill="#241C1E" />'))
    return t, r


def duryodhana():
    t, r = dy_base(); Wm.arms(r, far=(-8, 8, 0), near=(-25, 20, 0)); Wm.palm(r, 'hand-near', E8.DY_SKIN); in_hand(r, 'hand-near', SLAP, back=False); M.male_brows(r, 'calm'); E8.k_smile(r); smirk(r); M.tilt(r, -4)
    save(t, 'duryodhana', 'slapping-thigh', 'Duryodhana · smiling, slapping his thigh to mock the sage')
    t, r = dy_base(); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); in_hand(r, 'hand-far', GADA(), back=False); M.male_brows(r, 'angry')
    save(t, 'duryodhana', 'with-mace', 'Duryodhana · at war, his mace raised')
    t, r = dy_base(); Wm.arms(r, far=(-40, -130, -10), near=(-20, -70, 0)); in_hand(r, 'hand-far', GADA(), back=False); M.male_brows(r, 'angry')
    cp = group(r, 'canvas-placement'); cp.set('transform', 'translate(0 -150) rotate(-6 500 1100) ' + cp.get('transform'))
    save(t, 'duryodhana', 'leaping', 'Duryodhana · leaping up, his mace raised')
    t, r = dy_base(); Wm.arms(r, far=(20, 30, 0), near=(-10, -20, 0)); M.eyes_closed(r); M.male_brows(r, 'sad')
    cp = group(r, 'canvas-placement'); cp.set('transform', 'translate(60 1640) scale(0.6) rotate(-90) ' + cp.get('transform'))
    save(t, 'duryodhana', 'fallen', 'Duryodhana · fallen, lying on his back, eyes closed')


# ================= Bhima (at war) =================
BH_DHOTI = {'#FFF8E9': '#6E7F3E', '#F3EEDF': '#58682E', '#D6C7AF': '#425022', '#B7A68F': '#2C3816'}
BH_SASH = {'#F3EEDF': GOLD, '#D6C7AF': GOLD_D}


def bh_base():
    t, r = F.pandu(E6.BH_SKIN, BH_DHOTI, BH_SASH)
    K1.armour(r, '#A8743A', '#E0B060', '#425022')
    E6.broad(r)
    return t, r


def bhima():
    t, r = bh_base(); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); in_hand(r, 'hand-far', GADA(), back=False); M.male_brows(r, 'angry')
    save(t, 'bhima', 'with-mace', 'Bhima · at war, his mace raised')
    t, r = bh_base(); Wm.arms(r, far=(-70, -10, 45), near=(-50, -20, -10)); in_hand(r, 'hand-far', GADA(), back=False); M.male_brows(r, 'angry'); M.lean(r, 10)
    save(t, 'bhima', 'swinging-low', 'Bhima · swinging his mace low and forward')


def iron(tree):
    """Recolour every fill and stroke to iron greys by brightness (no filters)."""
    import re as _re
    def grey(m):
        h = m.group(1)
        if len(h) == 3:
            h = ''.join(c * 2 for c in h)
        rr, gg, bb = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        v = int(0.30 * rr + 0.55 * gg + 0.15 * bb)
        v = 40 + int(v * 0.62)
        return f'#{v:02X}{v + 4:02X}{v + 10:02X}'
    for el in tree.getroot().iter():
        for k in ('fill', 'stroke', 'stop-color'):
            if el.get(k, '').startswith('#'):
                el.set(k, _re.sub(r'#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b', grey, el.get(k)))
        if el.get('style'):
            el.set('style', _re.sub(r'#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b', grey, el.get('style')))


def iron_bhima():
    t, r = bh_base(); Wm.arms(r, far=(-28, -112, -6), near=(12, -40, 0)); in_hand(r, 'hand-far', GADA(), back=False); M.male_brows(r, 'angry')
    group(r, 'canvas-placement').extend(frag(f'<rect x="330" y="1520" width="340" height="60" rx="8" fill="#6A6058" stroke="{INK}" stroke-width="5" />'))
    iron(t)
    save(t, 'iron-bhima', 'standing', 'An iron statue of Bhima with a mace, on a stone base (Duryodhana trained on it for thirteen years, 9.32.4)')


NEW = {
    'iron-bhima': dict(divine=False, name={'en': 'iron statue of Bhima', 'hi': 'भीम की लोहे की मूर्ति'}, role='The iron figure Duryodhana trained on for thirteen years',
                       look="Bhima's war pose with a mace, recoloured to iron greys, on a stone base.", sourceNotes='MBh CE 9.32.4 (āyase puruṣe).'),
    'maitreya': dict(divine=False, name={'en': 'Maitreya', 'hi': 'मैत्रेय'}, role="The sage who begged Duryodhana to make peace, and cursed his thigh",
                     look='The sage rig, white hair and beard, terracotta cloth, rudraksha beads.', sourceNotes='MBh CE 3.11.4-36.'),
    'dhritarashtra': dict(divine=False, name={'en': 'Dhritarashtra', 'hi': 'धृतराष्ट्र'}, role="The blind Kuru king, Duryodhana's father",
                          look='The sage rig as an old king: white hair and beard, a gold crown, maroon and gold, eyes closed (blind).', sourceNotes='MBh CE 3.11.35.'),
}


def character_json():
    for cid, d in NEW.items():
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        exprs = sorted({f.split('__')[1] for f in files if '__' in f})
        out = {'id': cid, **d, 'poses': POSES[cid], 'expressions': exprs, 'appearsIn': ['S02E02'], 'files': files, 'facing': 'right',
               'facingByPose': {p: 'right' for p in POSES[cid]}, 'notes': f'Made in code by episodes/{EP}/svg/make-cast.py. Mirror with flip.'}
        json.dump(out, open(f'{OUT}/{cid}/character.json', 'w'), ensure_ascii=False, indent=2)
    for cid in ('duryodhana', 'bhima'):
        p = f'{OUT}/{cid}/character.json'
        d = json.load(open(p))
        files = {f[:-4]: f for f in sorted(os.listdir(f'{OUT}/{cid}')) if f.endswith('.svg')}
        d['files'] = files
        d['poses'] = list(dict.fromkeys(d.get('poses', []) + POSES[cid]))
        d['expressions'] = sorted(set(d.get('expressions', []) or []) | {f.split('__')[1] for f in files if '__' in f})
        if 'S02E02' not in d.get('appearsIn', []):
            d['appearsIn'] = d.get('appearsIn', []) + ['S02E02']
        fb = d.get('facingByPose')
        if isinstance(fb, dict):
            for pz in POSES[cid]:
                fb[pz] = 'right (lying, head at the left)' if pz == 'fallen' else 'right'
        extra = ' At war (S02E02): crown, olive-green, a bronze cuirass.' if cid == 'bhima' else ''
        d['notes'] = d.get('notes', '') + f' S02E02 poses ({", ".join(POSES[cid])}) by episodes/{EP}/svg/make-cast.py.' + extra
        json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    maitreya(); dhritarashtra(); duryodhana(); bhima(); iron_bhima()
    if OUT == 'assets/characters':
        character_json()
