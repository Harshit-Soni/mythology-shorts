"""S03E06 scene spec. Narration is parsed from 02-script.md (never retyped; markdown *italics* stripped).
The series sting plus shots for 12 beats; the picture changes about every 3 s. Close-ups are the same rigs at scale 2+.
Axis: Sharadvan and Kripa are always on the left facing right; whoever they face (Arjuna, Yudhishthira, Parikshit) is on the right,
mirrored. Shantanu comes from the right. Option A (owner): the night raid is not shown; beat 8 is an empty field at dusk, no bodies.
Beat 3 (v1.1): the sage walks away with no babies in shot; the reeds glow only after he has gone.
Run:  python3 episodes/S03E06-kripa-born-in-the-reeds/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S03E06-kripa-born-in-the-reeds'
src = open(f'{ep}/02-script.md').read()

def beats(section):
    out = {}
    for line in section.split('\n'):
        m = re.match(r'^\| (\d+)[^|]*\| (.*?) \|', line)
        if m: out[int(m.group(1))] = m.group(2).strip().replace('*', '')
    return out
EN = beats(src.split('## English')[1].split('**Word count')[0])
HI = beats(src.split('## हिंदी')[1].split('**Word count')[0])
assert len(EN) == 12 and len(HI) == 12, (len(EN), len(HI))
N = lambda b: {'en': EN[b], 'hi': HI[b]}
E = {'en': '', 'hi': ''}
W = lambda en, hi: {'en': en, 'hi': hi}
def C(id, pose, x, y, scale, flip=False, action='breathe', **kw):
    d = {'id': id, 'pose': pose, 'x': x, 'y': y, 'scale': scale, 'flip': flip, 'action': action}; d.update(kw); return d
def P(id, x, y, scale, action='idle', **kw):
    return {'id': id, 'x': x, 'y': y, 'scale': scale, 'action': action, **kw}
def tag(en, hi, sub_en=None, sub_hi=None):
    t = {'en': en, 'hi': hi, 'style': 'name-tag'}
    if sub_en: t['sub'] = {'en': sub_en, 'hi': sub_hi}
    return t
def title(en, hi): return {'en': en, 'hi': hi, 'style': 'plate'}
def title_in(en, hi): return {'onWord': W(en, hi), 'do': 'title-in'}
def stamp(en, hi): return {'en': en, 'hi': hi, 'style': 'stamp-gold'}
def cut(en, hi, target, **kw): return {'onWord': W(en, hi), 'do': 'hard-cut-to', 'target': target, **kw}
def S(id, beat, bg, *, chars=(), props=(), cam=None, text=None, cues=(), sfx=(), fx=(), variant=None, light=None,
      narr=None, transition='cut', notes='', type='character', **kw):
    d = {'id': id, 'beat': beat, 'type': type, 'background': bg}
    if variant: d['backgroundVariant'] = variant
    if light: d['light'] = light
    d.update({'fx': list(fx), 'characters': list(chars), 'props': list(props),
              'camera': cam or {'move': 'slow-zoom-in', 'from': 1.0, 'to': 1.06},
              'narration': narr or E, 'onScreenText': text, 'cues': list(cues), 'sfx': list(sfx)})
    d.update(kw); d.update({'transition': transition, 'notes': notes}); return d
def zoom(a, b, f=None, move='slow-zoom-in'):
    c = {'move': move, 'from': a, 'to': b}
    if f: c['focus'] = f
    return c
snd = lambda id, en=None, hi=None, at=0, vol=0.6, off=0: ({'id': id, 'onWord': W(en, hi), 'volume': vol, 'offset': off} if en else {'id': id, 'at': at, 'volume': vol})

e03 = json.load(open(f'{root}/episodes/S01E03-urvashi-curses-arjuna/03-scenes.json'))
# The new series sting: the same timing as Shraap's, with its own mark (an undying lamp) instead of the curse stamp.
sting = {'id': 's00', 'beat': 0, 'type': 'title-card', 'background': 'parchment-card', 'characters': [],
         'props': [{'id': 'chiranjeevi-seal', 'x': 0.5, 'y': 0.42, 'scale': 1.2, 'action': 'stamp-in'}], 'overlay': 'folk-art-border',
         'camera': {'move': 'static'}, 'narration': E, 'fixedDurationSec': 1.0,
         'onScreenText': {'en': 'CHIRANJEEVI VI', 'hi': 'चिरंजीवी VI', 'style': 'stamp-gold'}, 'cues': [],
         'sfx': [{'id': 'temple-bells', 'at': 0, 'volume': 0.6}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.8}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Series sting for S03 Chiranjeevi, reused every episode: the border closes, an undying lamp lands, numbered VI.'}




RM, HM, FH, HP, RS, HS, IS = 'reed-marsh', 'hermitage', 'forest-hunt', 'hastinapura-palace', 'red-sky-plain', 'heaven-sky', 'indra-sabha'
# NEW background: reed-marsh (a clump of tall reeds by a forest stream; feet expected ~0.86; reeds also in layer-front).
# Library: hermitage feet 0.76-0.80; forest-hunt 0.86; hastinapura-palace 0.90; red-sky-plain 0.80-0.82; heaven-sky no ground.
GOLD, SAFF, FIRE, BLUE, ROSE = '#E8B53A', '#F2A541', '#E07A2E', '#9CC8FF', '#F4C6CF'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
sparks = lambda n=16: {'type': 'sparks', 'n': n}
embers = lambda n=16: {'type': 'embers', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
KR = lambda pose, x, y, sc, **kw: C('kripa', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
SH = lambda pose, x, y, sc, **kw: C('sharadvan', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
SN = lambda pose, x, y, sc, **kw: C('shantanu', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
TWINS = lambda x=0.5, y=0.78, sc=0.9, **kw: P('twins-in-reeds', x, y, sc, 'still', **kw)
MBH = tag('Mahabharata', 'महाभारत', 'Adi Parva', 'आदि पर्व')

scenes = [sting,
 # 1 hook: a bundle in the reeds -> the old warrior-teacher
 S('s01', 1, RM, variant='dawn', light='dawn', narr=N(1), fx=[glow(0.5, 0.74, 0.22, GOLD), dust(8)], props=[TWINS(0.5, 0.80, 1.0)], frontLayer=True,
   cam=zoom(1.0, 1.08, [0.5, 0.7]), cues=[cut('grew', 'बड़ा', 's01b')], sfx=[snd('wind-desolate', at=0, vol=0.4)], music=0.9,
   notes='Hook: a cloth bundle in a clump of reeds by a forest stream, a soft glow. Thumbnail candidate (with s01b).'),
 S('s01b', 1, RS, variant='dawn', light='silhouette', fx=[dust(10)], props=[P('kripa-silhouette', 0.5, 0.56, 1.3, 'still')], cam=zoom(1.0, 1.06),
   sfx=[snd('drum-boom-deep', at=0, vol=0.5)], transition='dissolve', notes='The same child, grown old: the warrior-teacher with his bow, against the dawn.'),
 # 2 the father, the archer-sage; Indra sends an apsara
 S('s02', 2, HM, light='dawn', narr=N(2), fx=[dust(6)], chars=[SH('tapas-bow', 0.4, 0.79, 0.95, expression='calm')], text=MBH,
   cam=zoom(1.0, 1.05), cues=[cut('Indra', 'इन्द्र', 's02b')], sfx=[snd('gong-soft', at=0, vol=0.4)],
   notes='Sharadvan, a sage with bow and arrows at his side, deep in tapas. Source tag. MBh CE 1.120.2-4.'),
 S('s02b', 2, HS, light='divine', fx=[glow(0.5, 0.45, 0.3, ROSE), stars(12)], props=[P('apsara-silhouette', 0.5, 0.5, 1.1, 'descend')], cam=zoom(1.0, 1.04),
   sfx=[snd('shimmer-descend', at=0, vol=0.4)], notes="Indra's apsara sent down in light: a dignified silhouette, never sensual. 1.120.5-6."),
 # 3 the bow falls; he walks away; twins born in the reeds (v1.1: no babies in shot while he walks)
 S('s03', 3, HM, light='dawn', narr=N(3), fx=[glow(0.8, 0.5, 0.2, ROSE)], chars=[SH('bow-falling', 0.36, 0.79, 0.95, expression='shocked')], props=[P('apsara-silhouette', 0.78, 0.36, 0.45, 'still')],
   cam=zoom(1.0, 1.05, [0.4, 0.5]), cues=[cut('walked', 'और', 's03b'), cut('But', 'पर', 's03c')], sfx=[snd('bowstring-creak', at=0.3, vol=0.5)],
   notes='His bow slips from his hands; the apsara small and distant in her light. 1.120.8-9.'),
 S('s03b', 3, FH, light='dawn', fx=[dust(6)], chars=[SH('walking-away', 0.55, 0.86, 0.9, flip=True, action='walk-left')], cam=zoom(1.0, 1.03),
   notes='He walks away into the forest, not looking back. No babies in shot: he never knew. 1.120.12.'),
 S('s03c', 3, RM, variant='dawn', light='divine', fx=[glow(0.5, 0.74, 0.3, GOLD), rays(0.5, 0.7)], props=[TWINS(0.5, 0.80, 1.2)], frontLayer=True, cam=zoom(1.0, 1.08, [0.5, 0.72]),
   sfx=[snd('shimmer-descend', at=0, vol=0.4)], notes='Only after he has gone: the reed clump glows, and two babies lie in it. 1.120.12-13.'),
 # 4 Shantanu hunting; a soldier finds them
 S('s04', 4, FH, narr=N(4), fx=[dust(8)], chars=[SN('hunting', 0.62, 0.86, 1.0, expression='calm')], text=tag('Shantanu', 'शान्तनु', 'king of the Kurus', 'कुरु राजा'),
   cam=zoom(1.0, 1.04), cues=[cut('soldier', 'सैनिक', 's04b')], sfx=[snd('drum-hit', at=0, vol=0.3)], notes='King Shantanu out hunting, bow in hand. 1.120.14.'),
 S('s04b', 4, RM, chars=[C('guard', 'pointing', 0.74, 0.86, 0.95, flip=False, action='point', expression='strain')], props=[TWINS(0.4, 0.80, 1.0)], frontLayer=True,
   cam=zoom(1.0, 1.05, [0.5, 0.7]), notes='A soldier parts the reeds and points: the twins, beside a bow and arrows. 1.120.14-15.'),
 # 5 pity; "these are my children"; the names
 S('s05', 5, RM, light='dawn', narr=N(5), fx=[glow(0.5, 0.62, 0.3, GOLD)], chars=[SN('kneeling-lifting', 0.56, 0.90, 1.4, expression='gentle', speaking=True)], frontLayer=True,
   cam=zoom(1.0, 1.06, [0.55, 0.6]), cues=[cut('named', 'नाम', 's05b')], sfx=[snd('temple-bells', at=0, vol=0.2)],
   notes='Shantanu kneels and lifts the twins: "These are my children." 1.120.16.'),
 S('s05b', 5, HP, fx=[glow(0.5, 0.55, 0.3, GOLD)], chars=[SN('holding-twins', 0.5, 0.90, 1.05, flip=False, expression='gentle')],
   text=tag('Kripa · Kripi', 'कृप · कृपी', 'kripa = pity', 'कृपा = दया'), cam=zoom(1.0, 1.05, [0.5, 0.5]),
   notes='Home at Hastinapura, the twins in his arms; the names and their meaning. 1.120.17-18.'),
 # 6 the father teaches him; the princes' first teacher
 S('s06', 6, HM, narr=N(6), fx=[dust(6)], chars=[SH('teaching', 0.3, 0.79, 0.95, expression='calm'), KR('boy-bow', 0.66, 0.80, 0.75, flip=True)],
   cam=zoom(1.0, 1.04), cues=[cut('Kripa', 'कृप', 's06b')], sfx=[snd('bowstring-creak', at=0.5, vol=0.4)], notes='Sharadvan teaches the boy to draw a bow. 1.120.19-20.'),
 S('s06b', 6, HP, chars=[KR('teaching', 0.3, 0.90, 1.0, expression='calm', speaking=True)], props=[P('young-pandavas-group', 0.7, 0.80, 1.7, 'still')],
   text=tag('Kripacharya', 'कृपाचार्य', "the princes' first teacher", 'राजकुमारों के पहले गुरु'), cam=zoom(1.0, 1.04),
   notes='Kripa, grown, teaching a row of young princes in the palace courtyard. 1.120.21.'),
 # 7 the war: against his own pupils
 S('s07', 7, RS, light='fire', narr=N(7), fx=[embers(12), dust(10)], chars=[KR('drawing-bow', 0.34, 0.82, 1.0, expression='stern', action='draw-bow')], props=[P('two-armies', 0.5, 0.66, 1.4, 'still')],
   cam=zoom(1.0, 1.05, move='shake-then-zoom'), cues=[cut('against', 'अपने', 's07b')], sfx=[snd('battle-distant', at=0, vol=0.5)], music=1.2,
   notes='Kurukshetra: Kripa among the Kaurava ranks, drawing his bow. No blood.'),
 S('s07b', 7, RS, light='fire', fx=[embers(10)], chars=[C('arjuna', 'drawing-bow', 0.66, 0.82, 1.05, flip=True, action='still', expression='earnest')],
   cam=zoom(1.0, 1.05), sfx=[snd('bowstring-creak', at=0, vol=0.5)], notes='Facing him: Arjuna, his own pupil.'),
 # 8 only three left
 S('s08', 8, RS, variant='dusk', light='dusk', narr=N(8), fx=[dust(14)], props=[P('war-remains', 0.5, 0.82, 1.5, 'still')],
   cam=zoom(1.0, 0.96, move='slow-zoom-out'), cues=[cut('three', 'तीन', 's08b')], sfx=[snd('wind-desolate', at=0, vol=0.5)], music=0.5,
   notes='Dusk over an empty field of broken chariots and banners. No bodies.'),
 S('s08b', 8, RS, variant='dusk', light='silhouette', fx=[glow(0.5, 0.55, 0.22, GOLD)], props=[P('three-survivors', 0.5, 0.6, 1.3, 'still')], text=tag('Kripa', 'कृपाचार्य', 'one of three', 'तीन में से एक'),
   cam=zoom(1.0, 1.05, [0.5, 0.55]), notes='Three silhouettes standing; the light on the middle one, Kripa. 9.1.33-34.'),
 # 9 Parikshit; he taught Arjuna, now Arjuna's grandson
 S('s09', 9, HP, variant='dusk', light='dusk', narr=N(9), chars=[KR('old-receiving', 0.28, 0.90, 1.0, expression='calm'), C('parikshit', 'boy-standing', 0.5, 0.90, 0.7, flip=True),
   C('yudhishthira', 'entrusting', 0.74, 0.90, 1.0, flip=True, action='still', expression='calm')], cam=zoom(1.0, 1.04),
   cues=[cut('Parikshit', 'परीक्षित', 's09a'), cut('had', 'कभी', 's09b'), cut('now', 'अब', 's09c')], sfx=[snd('gong-soft', at=0, vol=0.4)],
   notes='Yudhishthira, in bark cloth for the last journey, hands the boy Parikshit to the white-haired Kripa. 17.1.13.'),
 S('s09a', 9, HP, variant='dusk', light='dusk', fx=[glow(0.4, 0.55, 0.3, GOLD)], chars=[KR('old-receiving', 0.3, 1.1, 1.6, expression='calm'), C('parikshit', 'boy-standing', 0.66, 1.1, 1.15, flip=True)],
   cam=zoom(1.0, 1.05, [0.45, 0.45]), notes='Closer: the old teacher holds out his hand to the boy Parikshit.'),
 S('s09b', 9, HP, fx=[dust(6)], chars=[KR('teaching', 0.3, 0.90, 1.0, expression='calm'), C('arjuna', 'drawing-bow', 0.66, 0.90, 0.9, flip=False)], transition='dissolve',
   notes='Memory: the young teacher with the young Arjuna, who shoots away to the right (never at his teacher).'),
 S('s09c', 9, HP, variant='dusk', light='dusk', fx=[glow(0.5, 0.6, 0.3, GOLD)], chars=[KR('old-teaching', 0.3, 0.90, 1.0, expression='calm'), C('parikshit', 'boy-bow', 0.62, 0.90, 0.72, flip=False)],
   cam=zoom(1.0, 1.05), notes='Now: the old Kripa teaching the boy Parikshit the bow, the same way.'),
 # 10 the Puranas: one of the seven sages of the next age; until then he lives on
 S('s10', 10, HS, variant='night', light='divine', narr=N(10), fx=[stars(30), glow(0.5, 0.45, 0.4, BLUE)], props=[P('seven-sages', 0.5, 0.46, 1.4, 'circle')],
   text=tag('Vishnu Purana · Bhagavata', 'विष्णु पुराण · भागवत'), cam=zoom(1.0, 1.06, [0.5, 0.45]), cues=[cut('Until', 'तब', 's10b')], sfx=[snd('shimmer-descend', at=0, vol=0.4)], music=1.1,
   notes='Seven sages in a ring of starlight, one of them Kripa. VP 3.2.17; Bhagavata 8.13.15-16.'),
 S('s10b', 10, HM, variant='dusk', light='dusk', fx=[glow(0.36, 0.62, 0.25, GOLD), dust(6)], chars=[KR('old-seated', 0.36, 0.79, 0.95, expression='calm')],
   cam=zoom(1.0, 1.04), notes='The old Kripa alone in a forest hermitage at dusk: "for now they live in their own hermitages".'),
 # 11 that's why he's a Chiranjeevi
 S('s11', 11, HM, variant='dusk', light='divine', narr=N(11), fx=[glow(0.46, 0.5, 0.4, GOLD), stars(16)], chars=[KR('old-seated', 0.46, 1.0, 2.3, expression='calm')],
   text=tag('Chiranjeevi', 'चिरंजीवी', 'one who never died', 'जो कभी नहीं मरे'), cam=zoom(1.0, 1.05, [0.46, 0.4]), music=1.0, sfx=[snd('temple-bells', at=0, vol=0.3)],
   transition='dissolve', notes='Close on the old Kripa, at peace. The series tag. (Pause before this line in the voice.)'),
 # 12 tease
 S('s12', 12, HM, variant='dusk', light='silhouette', narr=N(12), props=[P('vyasa-silhouette', 0.5, 0.56, 1.3, 'still')], text=tag('Vyasa', 'वेदव्यास', 'next episode', 'अगली कड़ी'),
   cam=zoom(1.0, 1.06), sfx=[snd('drum-boom-deep', at=0, vol=0.6)], transition='cut-to-black', notes='A sage-poet with a palm-leaf book, in silhouette. (S03E07; research first.)'),
]

have = lambda kind, i: os.path.exists(f'{root}/assets/{kind}/{i}.svg')
poses, bgs, prs, ovs = {}, [], [], []
for s in scenes:
    for c in s['characters']: poses.setdefault(c['id'], {})[c['pose']] = 'library' if have(f"characters/{c['id']}", c['pose']) else 'new'
    if s['background'] not in bgs: bgs.append(s['background'])
    for p in s['props']:
        if p['id'] == 'seal-stamp': continue
        if p['id'] not in prs: prs.append(p['id'])
    if s.get('overlay') and s['overlay'] not in ovs: ovs.append(s['overlay'])
st = lambda kind, i: {'id': i, 'status': 'library' if have(kind, i) else 'new'}
TITLE = {'en': 'The Twins Found in the Reeds', 'hi': 'सरकंडों में मिले जुड़वाँ'}
doc = {
 'id': 'S03E06', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Mahabharata (Adi, Shalya, Mahaprasthanika) · Vishnu Purana 3.2', 'hi': 'महाभारत (आदि, शल्य, महाप्रस्थानिक) · विष्णु पुराण 3.2'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's05b', 'at': 0.5, 'series': {'en': 'Chiranjeevi · Episode 6', 'hi': 'चिरंजीवी · भाग 6'},
   'title': TITLE, 'titleLines': {'en': ['The Reed Baby', 'Never Died.'], 'hi': ['सरकंडों में मिला,', 'कभी नहीं मरा']}},
 'scenes': scenes,
 'assets': {'characters': [{'id': i, 'status': 'library' if all(v == 'library' for v in p.values()) else 'new', 'poses': p} for i, p in poses.items()],
            'backgrounds': [st('backgrounds', i) for i in bgs], 'props': [st('props', i) for i in prs] + [{'id': 'seal-stamp', 'status': 'library'}],
            'overlays': [st('overlays', i) for i in ovs]}}

# --- checks (same as S01E08) ---------------------------------------------------
errs, ids = [], [s['id'] for s in scenes]
assert len(ids) == len(set(ids))
clean = lambda t: [re.sub(r"[^\wऀ-ॣ०-ॿ]", '', w).lower() for w in t.split()]
norm = lambda w: w.lower().replace("'", '').replace('-', '')
parent = {}
for s in scenes:
    if any(s['narration'].values()): parent[s['beat']] = s
for s in scenes:
    refs = [c for c in s['cues']] + [x for x in s['sfx'] if isinstance(x, dict) and 'onWord' in x]
    for r in refs:
        for l in ('en', 'hi'):
            full = clean((s if any(s['narration'].values()) else parent[s['beat']])['narration'][l])
            if not any(s['narration'].values()):            # an insert hears only the words after its own cut, up to the next
                cs = [c for c in parent[s['beat']]['cues'] if c['do'] == 'hard-cut-to']
                at = lambda c: [i for i, w in enumerate(full) if norm(c['onWord'][l]) in w][c.get('nth', {}).get(l, 1) - 1]
                a = at(next(c for c in cs if c['target'] == s['id'])); b = min([at(c) for c in cs if at(c) > a] + [len(full)])
                full = full[a:b]
            hits = [w for w in full if norm(r['onWord'][l]) in w]
            if len(hits) < r.get('nth', {}).get(l, 1): errs.append((s['id'], l, r['onWord'][l], 'not heard'))
            elif hits[r.get('nth', {}).get(l, 1) - 1] not in (norm(r['onWord'][l]), norm(r['onWord'][l]) + 's'): errs.append((s['id'], l, r['onWord'][l], f'matches inside "{hits[0]}"'))
        if r.get('do') == 'hard-cut-to':
            t = next((x for x in scenes if x['id'] == r['target']), None)
            if not t or t['beat'] != s['beat'] or any(t['narration'].values()): errs.append((s['id'], 'bad insert', r['target']))
    for el in s['characters'] + s['props']:
        if el['x'] > 0.88: errs.append((s['id'], 'x>0.88', el['id']))
for s in scenes:
    if s['beat'] and not any(s['narration'].values()) and not any(c.get('target') == s['id'] for x in scenes for c in x['cues']): errs.append((s['id'], 'never cut to'))
for b in range(1, 13):
    if b not in parent or parent[b]['narration'] != N(b): errs.append((b, 'narration not verbatim'))
print('errors:', errs)
json.dump(doc, open(f'{ep}/03-scenes.json', 'w'), ensure_ascii=False, indent=2); open(f'{ep}/03-scenes.json', 'a').write('\n')
print('scenes', len(scenes), '| new:', {k: [x['id'] + (':' + ','.join(p for p, v in x['poses'].items() if v == 'new') if 'poses' in x else '') for x in v if x['status'] == 'new'] for k, v in doc['assets'].items()})
