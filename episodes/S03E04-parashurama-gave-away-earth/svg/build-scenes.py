"""S03E04 scene spec. Narration is parsed from 02-script.md (never retyped; markdown *italics* stripped).
The series sting plus shots for 12 beats. Shots inside a beat stay in one place (wide -> close), so the picture changes
about every 3 s without the story jumping. Close-ups are the same rigs at scale 2+ with the feet below the frame (y > 1).
Axis: Parashurama is always on the left facing right (all his library poses face right); whoever he faces
(Jamadagni, Kartavirya, Kashyapa, Drona, Yudhishthira) is on the right, mirrored to face left. The cow faces right (prop, can't flip).
Option A: Renuka is never shown or named. Violence is symbolic only (falling arm-shapes, falling crowns, red lakes far off).
Run:  python3 episodes/S03E04-parashurama-gave-away-earth/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S03E04-parashurama-gave-away-earth'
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
         'onScreenText': {'en': 'CHIRANJEEVI IV', 'hi': 'चिरंजीवी IV', 'style': 'stamp-gold'}, 'cues': [],
         'sfx': [{'id': 'temple-bells', 'at': 0, 'volume': 0.6}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.8}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Series sting for S03 Chiranjeevi, reused every episode: the border closes, an undying lamp lands, numbered IV.'}



HM, MA, SP, RS, HS, FH, HP, PC = 'hermitage', 'mahendra-ashram', 'sunrise-peak', 'red-sky-plain', 'heaven-sky', 'forest-hunt', 'himalaya-peaks', 'parchment-card'
# library grounds: hermitage feet 0.76-0.80 (hut x >= 0.62, layer-front); mahendra-ashram 0.84 (fire altar x 0.5); sunrise-peak 0.84 (shelf to x 0.70);
# red-sky-plain 0.80-0.82; forest-hunt 0.86; himalaya-peaks: small walkers ~0.80; heaven-sky: no ground
GOLD, SAFF, FIRE, RED = '#E8B53A', '#F2A541', '#E07A2E', '#C0392B'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
sparks = lambda n=16: {'type': 'sparks', 'n': n}
embers = lambda n=16: {'type': 'embers', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
PR = lambda pose, x, y, sc, **kw: C('parashurama', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
JM = lambda pose, x, y, sc, **kw: C('jamadagni', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
KV = lambda pose, x, y, sc, **kw: C('kartavirya', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
KS = lambda pose, x, y, sc, **kw: C('kashyapa-rishi', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)

scenes = [sting,
 # 1 hook: the whole earth below him at dusk; then the same ridge at night, alone
 S('s01', 1, SP, variant='dusk', light='dusk', narr=N(1), fx=[dust(10)], chars=[PR('standing-axe', 0.34, 0.84, 1.0, expression='stern')], cam=zoom(1.0, 1.06, [0.4, 0.5]),
   cues=[cut('night', 'रात', 's01b')], sfx=[snd('drum-boom-deep', at=0, vol=0.5)], notes='A sage with an axe on the rock shelf, the plains of the whole earth below in the sunset. Thumbnail candidate.'),
 S('s01b', 1, SP, variant='night', light='silhouette', fx=[stars(36)], chars=[PR('standing-axe', 0.34, 0.84, 1.0, flip=True)], cam=zoom(1.06, 1.0, move='slow-zoom-out'),
   sfx=[snd('wind-desolate', at=0, vol=0.4)], transition='dissolve', notes='Night: he turns his back on the earth below. Valmiki 1.75.14.'),
 # 2 who he is
 S('s02', 2, HM, light='dawn', narr=N(2), fx=[dust(8)], chars=[PR('standing-axe', 0.3, 0.80, 0.95), JM('seated-calm', 0.7, 0.79, 0.85, expression='calm')],
   text=tag('Parashurama', 'परशुराम', 'Rama with the axe', 'फरसे वाले राम'), cam=zoom(1.0, 1.04), cues=[cut('warrior', 'योद्धा', 's02b')],
   sfx=[snd('temple-bells', at=0, vol=0.3)], notes="Jamadagni's hermitage; the son with his axe beside his old father. 3.116.1-4."),
 S('s02b', 2, HM, light='fire', fx=[embers(16), glow(0.48, 0.4, 0.3, FIRE)], chars=[PR('standing-axe', 0.46, 1.4, 2.6, expression='stern')], cam=zoom(1.0, 1.06, [0.48, 0.36]),
   notes="Close: a warrior's fire (embers). 3.115.25-27."),
 # 3 the calf
 S('s03', 3, HM, light='dusk', narr=N(3), fx=[dust(14)], chars=[KV('seizing', 0.72, 0.80, 1.0, expression='proud')], props=[P('homa-cow', 0.3, 0.66, 0.7, 'still')],
   text=tag('Kartavirya', 'कार्तवीर्य', 'the thousand-armed king', 'हज़ार भुजाओं वाला राजा'), cam=zoom(1.0, 1.04), cues=[cut('calf', 'बछड़ा', 's03b')],
   sfx=[snd('drum-hit', at=0, vol=0.4)], notes='The thousand-armed king in the hermitage; the cow on the left, facing him. Vana 3.116.19-21 (Shanti: his sons, 12.49.40).'),
 S('s03b', 3, HM, light='dusk', props=[P('homa-cow', 0.34, 0.62, 1.2, 'still'), P('calf-led-away', 0.64, 0.64, 1.0, 'slide-right')], cam=zoom(1.0, 1.05, [0.4, 0.5]),
   sfx=[snd('wind-desolate', at=0, vol=0.3)], notes='The calf pulled away to the right on a rope; the cow cries after it. No people needed.'),
 # 4 the thousand arms
 S('s04', 4, RS, light='dusk', narr=N(4), fx=[dust(18)], chars=[PR('axe-raised', 0.3, 0.81, 1.0, expression='furious'), KV('arms-spread', 0.72, 0.81, 1.0, expression='angry')],
   cam=zoom(1.0, 1.05, [0.5, 0.5]), cues=[cut('cut', 'काट', 's04b')], sfx=[snd('drum-hit', at=0, vol=0.5)], music=1.1,
   notes='He goes after the king. Wide, a fighter on each side.'),
 S('s04b', 4, RS, variant='dusk', light='silhouette', type='prop-hero', fx=[sparks(20)], props=[P('arms-falling', 0.55, 0.45, 1.3, 'plunge')], cam=zoom(1.0, 1.08, move='shake-then-zoom'),
   sfx=[snd('thunder-crack', at=0, vol=0.5)], music=1.2, notes='Symbolic: a fan of gold-bangled arm shapes breaks apart and falls, black against the red sky. No blood. 3.116.24; 12.49.41.'),
 # 5 his father killed
 S('s05', 5, HM, variant='dusk', light='dusk', narr=N(5), fx=[dust(8)], chars=[JM('seated-calm', 0.5, 0.79, 1.0, flip=False, expression='calm')], props=[P('princes-silhouette', 0.8, 0.62, 0.9, 'still')],
   cam=zoom(1.0, 1.04), cues=[cut('killed', 'मार', 's05b'), cut('calling', 'पुकारते', 's05c')], sfx=[snd('heartbeat', at=0, vol=0.4)], music=0.5,
   notes='The old sage at prayer; armed silhouettes at the hut. 3.116.25-27. No violence shown.'),
 S('s05b', 5, HM, variant='dusk', light='dusk', props=[P('fallen-water-pot', 0.5, 0.74, 0.8, 'still')], cam=zoom(1.0, 1.08, [0.5, 0.7]),
   sfx=[snd('drum-boom-deep', at=0, vol=0.5)], music=0.3, notes='The empty seat and a fallen water-pot.'),
 S('s05c', 5, FH, variant='dusk', light='dusk', fx=[dust(6)], chars=[PR('standing-axe', 0.6, 0.86, 1.0, flip=True, expression='worried')], cam=zoom(1.0, 1.05, [0.6, 0.45]),
   music=0.3, notes='Far off in the forest with his firewood, he turns back toward the cry. (3.116.28: he comes back with firewood in his hands.)'),
 # 6 the vow, twenty-one times, the ancestors
 S('s06', 6, HM, variant='night', light='fire', narr=N(6), fx=[embers(20)], chars=[PR('axe-raised', 0.36, 0.80, 1.0, expression='furious')], props=[P('pyre-flames', 0.72, 0.70, 0.9, 'flicker-distant')],
   cam=zoom(1.0, 1.06), cues=[cut('Twenty-one', 'इक्कीस', 's06b'), cut('ancestors', 'पूर्वज', 's06c')], sfx=[snd('thunder-crack', at=0, vol=0.4)], music=1.1,
   notes="By his father's pyre he raises the axe: the vow. 3.117.5-6."),
 S('s06b', 6, RS, variant='dusk', light='dusk', type='prop-hero', fx=[embers(14)], props=[P('crowns-falling', 0.5, 0.42, 1.2, 'plunge'), P('fallen-crown', 0.3, 0.74, 0.5, 'still'), P('fallen-crown', 0.7, 0.76, 0.45, 'still')],
   text={'en': '21 TIMES', 'hi': 'इक्कीस बार', 'style': 'plate'}, cam=zoom(1.0, 1.06), sfx=[snd('drum-boom-deep', at=0, vol=0.5)],
   notes='Crowns raining down on the red plain, a counter plate. Red lakes only as far-off water. 3.117.9; 1.2.4.'),
 S('s06c', 6, HS, light='divine', fx=[glow(0.6, 0.35, 0.35, '#CFE3FF'), rays(0.6, 0.2)], chars=[PR('axe-raised', 0.3, 1.1, 1.4, expression='furious')], props=[P('ancestors-spirits', 0.66, 0.4, 1.1, 'descend')],
   cam=zoom(1.0, 1.04), sfx=[snd('shimmer-descend', at=0, vol=0.5)], music=0.6,
   notes='His ancestors (Richika and the forefathers) appear, hands raised: "Forgive. Stop." 1.2.6; 3.117.10.'),
 # 7 the gift
 S('s07', 7, MA, light='fire', narr=N(7), fx=[embers(12)], chars=[PR('offering', 0.3, 0.84, 0.95, expression='calm'), KS('receiving', 0.7, 0.84, 0.95, expression='calm')], props=[P('earth-orb', 0.5, 0.52, 0.45, 'glint')],
   text=tag('Kashyapa', 'कश्यप'), cam=zoom(1.0, 1.04), cues=[cut('whole', 'पूरी', 's07b')], sfx=[snd('temple-bells', at=0, vol=0.4)],
   notes='The great sacrifice (fire altar at x 0.5): he holds out the earth to Kashyapa. 12.49.56; Valmiki 1.74.25.'),
 S('s07b', 7, HS, light='divine', type='prop-hero', fx=[glow(0.5, 0.45, 0.4, GOLD), rays(0.5, 0.3)], props=[P('earth-orb', 0.5, 0.45, 1.3, 'circle')], cam=zoom(1.0, 1.06, [0.5, 0.45]),
   sfx=[snd('shimmer-descend', at=0, vol=0.4)], music=1.1, notes='The whole earth, mountains and seas, given away.'),
 # 8 "never live in my land"
 S('s08', 8, MA, light='dusk', narr=N(8), chars=[KS('pointing-away', 0.52, 1.4, 2.6, expression='stern', speaking=True)], cam=zoom(1.0, 1.06, [0.52, 0.36]),
   sfx=[snd('gong-soft', at=0, vol=0.4)], notes='Close on Kashyapa, one hand pointing away: "You must never live in my land." 12.49.58; Valmiki 1.75.13.'),
 # 9 not a night on earth; Mahendra
 S('s09', 9, HP, variant='night', light='moon', narr=N(9), fx=[stars(36)], chars=[PR('standing-axe', 0.44, 0.80, 0.45, shadow=False)], cam=zoom(0.06, -0.04, move='crane-up'),
   cues=[cut('Mahendra', 'महेंद्र', 's09b')], sfx=[snd('wind-desolate', at=0, vol=0.4)], music=0.6,
   notes='Night falls on the plains; he climbs into the peaks. Valmiki 1.75.14.'),
 S('s09b', 9, MA, variant='dusk', light='dusk', fx=[dust(6)], chars=[PR('standing-axe', 0.3, 0.84, 0.9)], text=title('Mahendra mountain', 'महेंद्र पर्वत'), cam=zoom(1.0, 1.04),
   transition='dissolve', notes='His home: the ashram on Mahendra. 3.117.14.'),
 # 10 he kept nothing: Drona
 S('s10', 10, MA, light='dawn', narr=N(10), chars=[PR('empty-hands', 0.3, 0.84, 0.95, expression='calm'), C('drona', 'asking', 0.7, 0.84, 0.95, flip=True, action='still', expression='calm')],
   text=tag('Drona', 'द्रोण'), cam=zoom(1.0, 1.04), cues=[cut('body', 'शरीर', 's10b'), cut('weapons', 'अस्त्र', 's10c')],
   notes='Drona, palms joined, asks for wealth; a pause in the voice after "He kept nothing." 1.121.16-20.'),
 S('s10b', 10, MA, light='dawn', chars=[PR('empty-hands', 0.48, 1.4, 2.6, expression='calm', speaking=True)], cam=zoom(1.0, 1.06, [0.48, 0.36]), notes='Close: his empty hands.'),
 S('s10c', 10, MA, light='dawn', type='prop-hero', fx=[sparks(10)], props=[P('axe-and-bow', 0.5, 0.48, 1.2, 'glint')], cam=zoom(1.0, 1.06), sfx=[snd('bowstring-creak', at=0, vol=0.4)],
   notes='Only his weapons left: the axe and the bow. 1.121.20-22.'),
 # 11 Yudhishthira; lives even today
 S('s11', 11, MA, variant='dawn', light='dawn', narr=N(11), fx=[rays(0.75, 0.3)], chars=[PR('standing-axe', 0.3, 0.84, 0.95, expression='calm'), C('yudhishthira', 'arriving', 0.7, 0.84, 0.95, flip=True, action='bow', expression='calm')],
   text=tag('Yudhishthira', 'युधिष्ठिर'), cam=zoom(1.0, 1.04), cues=[cut('Bhagavata', 'भागवत', 's11b'), cut('Chiranjeevi', 'चिरंजीवी', 's11c')],
   notes='Ages later, Yudhishthira bows to him on Mahendra. 3.117.16-18.'),
 S('s11b', 11, MA, variant='dusk', light='divine', fx=[glow(0.5, 0.55, 0.35, GOLD), dust(6)], chars=[PR('meditating', 0.5, 0.83, 1.4, expression='calm')],
   text=tag('Bhagavata Purana', 'भागवत पुराण', 'he lives there even today', 'वो आज भी वहीं हैं'), cam=zoom(1.0, 1.05, [0.5, 0.55]), transition='dissolve',
   notes='Seated in meditation, the axe laid down beside him, at peace. Bhagavata 9.16.26.'),
 S('s11c', 11, MA, variant='dusk', light='divine', fx=[glow(0.5, 0.55, 0.4, GOLD), stars(20)], chars=[PR('meditating', 0.5, 0.93, 2.0, expression='calm')],
   text=tag('Chiranjeevi', 'चिरंजीवी', 'one who never died', 'जो कभी नहीं मरे'), cam=zoom(1.0, 1.04, [0.5, 0.4]), music=1.0, notes='Closer, calm. The series tag.'),
 # 12 tease
 S('s12', 12, HM, variant='dusk', light='silhouette', narr=N(12), props=[P('markandeya-silhouette', 0.5, 0.52, 1.4, 'still')], text=tag('Markandeya', 'मार्कण्डेय', 'next episode', 'अगली कड़ी'),
   cam=zoom(1.0, 1.06), sfx=[snd('drum-boom-deep', at=0, vol=0.6)], transition='cut-to-black', notes='A boy clinging to a Shiva linga, in silhouette at dusk. (S03E05; research before voicing.)'),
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
TITLE = {'en': 'The Sage Who Gave Away the Earth', 'hi': 'जिसने पूरी धरती दान कर दी'}
doc = {
 'id': 'S03E04', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Mahabharata, Vana & Shanti Parva · Valmiki Ramayana', 'hi': 'महाभारत, वन और शांति पर्व · वाल्मीकि रामायण'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's01', 'at': 0.5, 'series': {'en': 'Chiranjeevi · Episode 4', 'hi': 'चिरंजीवी · भाग 4'},
   'title': TITLE, 'titleLines': {'en': ['He Gave Away', 'the Whole Earth'], 'hi': ['पूरी धरती', 'दान कर दी']}},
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
