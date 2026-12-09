"""S02E02 scene spec (Shraap S2E2: Maitreya curses Duryodhana's thigh). Narration is parsed from 02-script.md (never retyped).
Axis: whoever speaks to Duryodhana stands left facing right; Duryodhana right, flipped to face them. In the duel Duryodhana is left, Bhima right (flipped).
Sensitivity: no dice-hall scene; the blow is a swing and a fall, never an injury.
Run:  python3 episodes/S02E02-maitreya-curses-duryodhana/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S02E02-maitreya-curses-duryodhana'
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
# Shraap's sting, numbered per season like S1's: CURSED II, SEASON 2 under it.
sting = {'id': 's00', 'beat': 0, 'type': 'title-card', 'background': 'parchment-card', 'characters': [],
         'props': [{'id': 'shaap-stamp', 'x': 0.49, 'y': 0.43, 'scale': 1.25, 'action': 'stamp-in'}], 'overlay': 'folk-art-border',
         'camera': {'move': 'static'}, 'narration': E, 'fixedDurationSec': 1.0,
         'onScreenText': {'en': 'CURSED II', 'hi': 'शाप II', 'style': 'stamp-gold', 'sub': {'en': 'SEASON 2', 'hi': 'सीज़न 2'}}, 'cues': [],
         'sfx': [{'id': 'drum-hit', 'at': 0, 'volume': 0.7}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.9}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Shraap series sting: CURSED II / शाप II, SEASON 2 / सीज़न 2 under it.'}

KC, RS, FH, YB, HP, PC = 'king-court', 'red-sky-plain', 'forest-hunt', 'yamuna-bank', 'hastinapura-palace', 'parchment-card'
# Ground: king-court standing figures on the bottom step (feet ≈ 0.88, S01E01/S02E01 s14); red-sky-plain feet 0.80-0.82;
# forest-hunt 0.86; yamuna-bank 0.84; hastinapura-palace 0.90.
GOLD, FIRE, BLUE, RED = '#E8B53A', '#E07A2E', '#9CC8FF', '#C8442E'
dust = lambda n=15: {'type': 'dust', 'n': n}
embers = lambda n=16: {'type': 'embers', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
DU = lambda pose, x, y, sc, **kw: C('duryodhana', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
BH = lambda pose, x, y, sc, **kw: C('bhima', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
MA = lambda pose, x, y, sc, **kw: C('maitreya', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
def stampcue(en, hi): return {'onWord': W(en, hi), 'do': 'stamp-next', 'target': 'shaap-stamp'}
STAMP = lambda y=0.24, sc=0.7: P('shaap-stamp', 0.5, y, sc, 'stamp-in')

scenes = [sting,
 # 1 hook: the slap, and where the mace landed
 S('s01', 1, KC, light='dusk', narr=N(1), fx=[dust(6)], chars=[DU('slapping-thigh', 0.5, 0.92, 1.45, expression='smirk')],
   cam=zoom(1.0, 1.06, [0.5, 0.45], move='push-in-fast'), cues=[cut('Years', 'बरसों', 's01b')], sfx=[snd('drum-hit', at=0, vol=0.6)], music=0.9,
   notes='Hook: close on the prince, smiling, his hand slapping his thigh (Vana 3.11.28).'),
 S('s01b', 1, RS, variant='dusk', light='fire', fx=[dust(18), embers(10)], chars=[BH('swinging-low', 0.5, 0.84, 1.2)], text=tag('Bhima', 'भीम', 'the strongest Pandava', 'सबसे बलवान पांडव'),
   cam=zoom(1.0, 1.06, [0.5, 0.6], move='shake-then-zoom'), sfx=[snd('drum-boom-deep', at=0, vol=0.8)],
   notes='Hard cut: a mace swinging low across the frame (Bhima, from behind/side; no injury). 9.57.43-44.'),
 # 2 who he is: the crooked dice game; the cousins sent to the forest
 S('s02', 2, KC, light='dusk', narr=N(2), fx=[dust(6)], chars=[DU('refusing', 0.5, 0.88, 1.05, expression='proud')],
   text=tag('Duryodhana', 'दुर्योधन', 'a Kuru prince', 'कुरु राजकुमार'), cam=zoom(1.0, 1.04),
   cues=[cut('crooked', 'छल', 's02b'), cut('sent', 'वन', 's02c')], sfx=[snd('drum-boom-deep', at=0, vol=0.4)],
   notes='Duryodhana in the Kuru court, proud.'),
 S('s02b', 2, PC, fx=[dust(6)], props=[P('dice-board', 0.5, 0.52, 1.4, 'still')], cam=zoom(1.0, 1.08, [0.5, 0.5]),
   sfx=[snd('coins-spill', at=0, vol=0.3)], notes='The dice board: the crooked game (Sabha). No Draupadi scene.'),
 S('s02c', 2, FH, variant='dusk', light='dusk', fx=[dust(8)], props=[P('pandavas-exile', 0.5, 0.86, 1.0, 'walk-left')],
   text=tag('the Pandavas', 'पांडव', 'his cousins', 'उनके चचेरे भाई'), cam=zoom(1.0, 1.03),
   notes='Five grown brothers walking into the forest (exile): pandavas-exile, made for this episode.'),
 # 3 the sage begs for peace
 S('s03', 3, KC, light='dusk', narr=N(3), fx=[dust(6), glow(0.3, 0.55, 0.22, GOLD)], chars=[MA('palm-open', 0.30, 0.88, 1.0, expression='calm', speaking=True),
   DU('refusing', 0.74, 0.88, 1.0, flip=True, expression='proud')],
   text=tag('Maitreya', 'मैत्रेय', 'Mahabharata, Vana Parva 3.11', 'महाभारत, वन पर्व 3.11'), cam=zoom(1.0, 1.04), cues=[cut('Make', 'संधि', 's03b')],
   notes='The sage, gentle, palm open, speaking to the prince (3.11.18-27). Duryodhana faces him (flipped).'),
 S('s03b', 3, KC, light='divine', fx=[glow(0.5, 0.45, 0.25, GOLD)], chars=[MA('palm-open', 0.5, 1.05, 1.8, expression='calm', speaking=True)],
   cam=zoom(1.0, 1.05, [0.5, 0.4]), notes='Close: the sage, gentle, palm open: "Make peace with them." (3.11.20-27)'),
 # 4 the smile and the slap
 S('s04', 4, KC, light='dusk', narr=N(4), fx=[dust(6)], chars=[DU('slapping-thigh', 0.5, 0.92, 1.45, expression='smirk')],
   cam=zoom(1.0, 1.08, [0.5, 0.5]), sfx=[snd('drum-hit', 'slapped', 'हाथ', vol=0.6)], notes='Close: the smile; the slap on the thigh (3.11.28-29).'),
 # 5 the curse
 S('s05', 5, KC, light='fire', narr=N(5), fx=[embers(8), glow(0.42, 0.5, 0.25, RED)], chars=[MA('cursing', 0.42, 0.98, 1.5, expression='angry', speaking=True)],
   cam=zoom(1.0, 1.06, [0.42, 0.42], move='push-in-fast'), cues=[cut('Bhima', 'भीम', 's05b')], music=1.0,
   notes='The sage, eyes red, hand raised: the curse (3.11.30-34).'),
 S('s05b', 5, RS, variant='dusk', light='fire', fx=[embers(12), dust(10)], props=[STAMP(0.24)], chars=[BH('with-mace', 0.5, 0.84, 1.15)],
   text=stamp('CURSED', 'शाप'), cam=zoom(1.0, 1.05), cues=[stampcue('thigh', 'जाँघ')], sfx=[snd('stamp-thud', 'thigh', 'जाँघ', vol=0.9)],
   notes='A glimpse of Bhima with his mace; CURSED stamps on "thigh".'),
 # 6 the way out
 S('s06', 6, KC, light='dusk', narr=N(6), fx=[dust(6)], chars=[C('dhritarashtra', 'begging', 0.30, 0.88, 1.0, action='still', expression='worried'),
   MA('palm-open', 0.72, 0.88, 1.0, flip=True, expression='calm')], cam=zoom(1.0, 1.04),
   cues=[cut('sage', 'ऋषि', 's06b')], notes='His father, the blind king, hands joined, begs (3.11.35).'),
 S('s06b', 6, KC, light='divine', fx=[glow(0.5, 0.45, 0.25, GOLD)], chars=[MA('palm-open', 0.5, 1.05, 1.8, flip=True, expression='calm', speaking=True)],
   cam=zoom(1.0, 1.05, [0.5, 0.4]), sfx=[snd('shimmer-descend', at=0, vol=0.4)], notes='Close: the sage, calm: "If your son makes peace…" (3.11.36).'),
 # 7 no peace; the war
 S('s07', 7, RS, light='fire', narr=N(7), fx=[embers(16), dust(12)], props=[P('two-armies', 0.5, 0.64, 1.5, 'still')],
   cam=zoom(1.0, 1.06, [0.3, 0.6]), cues=[cut('whole', 'पूरी', 's07b')], sfx=[snd('battle-distant', at=0, vol=0.5)], music=1.0,
   notes='The two armies; banners.'),
 S('s07b', 7, RS, variant='dusk', light='dusk', fx=[dust(14)], props=[P('war-remains', 0.5, 0.80, 1.3, 'still')], cam=zoom(1.0, 1.03, move='slow-zoom-out'),
   sfx=[snd('wind-desolate', at=0, vol=0.5)], notes='An empty field at dusk: his army gone.'),
 # 8 the last duel; thirteen years of training
 S('s08', 8, RS, variant='dusk', light='dusk', narr=N(8), fx=[dust(10)], chars=[DU('with-mace', 0.30, 0.82, 0.95, expression='angry'),
   BH('with-mace', 0.72, 0.82, 0.95, flip=True)], text=tag('Mahabharata', 'महाभारत', 'Shalya Parva', 'शल्य पर्व'),
   cam=zoom(1.0, 1.04), cues=[cut('thirteen', 'तेरह', 's08b')], sfx=[snd('drum-boom-deep', at=0, vol=0.5)],
   notes='The last day: Duryodhana and Bhima face each other, maces raised (9.32-9.57).'),
 S('s08b', 8, HP, variant='night', light='night', fx=[dust(6)], chars=[C('iron-bhima', 'standing', 0.68, 0.90, 0.95, flip=True, action='still'), DU('with-mace', 0.32, 0.90, 0.95, expression='angry', action='step-forward')],
   cam=zoom(1.0, 1.04), notes='Flashback: years of practice on an iron figure of Bhima (9.32.4).'),
 # 9 the leap; the low blow
 S('s09', 9, RS, variant='dusk', light='fire', narr=N(9), fx=[dust(14), embers(8)], chars=[DU('with-mace', 0.32, 0.82, 0.95, expression='angry', action='step-forward'),
   BH('with-mace', 0.70, 0.82, 0.95, flip=True, action='step-forward')], cam=zoom(1.0, 1.05, move='shake-then-zoom'),
   cues=[cut('leapt', 'उछले', 's09b'), cut('thighs', 'मारी', 's09c')], sfx=[snd('scale-clank-boom', at=0, vol=0.6)], music=1.2,
   notes='The duel: maces clash, sparks (9.57.19-38).'),
 S('s09b', 9, RS, variant='dusk', light='fire', fx=[dust(16)], chars=[DU('leaping', 0.38, 0.70, 1.0, expression='angry'), BH('swinging-low', 0.70, 0.84, 1.0, flip=True)],
   cam=zoom(1.0, 1.06, move='shake-then-zoom'), sfx=[snd('arrow-whoosh-magic', at=0, vol=0.5)],
   notes='He leaps; Bhima swings low at his thighs (9.57.41-43). No impact shown.'),
 S('s09c', 9, RS, variant='dusk', light='dusk', fx=[dust(22)], chars=[DU('fallen', 0.5, 0.67, 1.0, expression='pain')], cam=zoom(1.06, 1.0, move='slow-zoom-out'),
   sfx=[snd('drum-boom-deep', at=0, vol=0.9)], notes='He has fallen; dust, the earth shaking (9.57.45-46). No injury shown.'),
 # 10 against the rules; Krishna names the curse
 S('s10', 10, RS, variant='dusk', light='dusk', narr=N(10), fx=[dust(10)], chars=[DU('fallen', 0.32, 0.67, 0.85, expression='pain'), BH('with-mace', 0.70, 0.82, 0.95, flip=True)],
   cam=zoom(1.0, 1.04), cues=[cut('Krishna', 'कृष्ण', 's10b')], notes='Bhima stands over the fallen prince: "It was against the rules" (9.59.5-6).'),
 S('s10b', 10, RS, variant='dusk', light='dusk', fx=[dust(8), glow(0.6, 0.5, 0.3, BLUE)], chars=[C('krishna', 'envoy', 0.6, 0.84, 1.15, flip=True, action='still', expression='calm', speaking=True)],
   text=tag('Krishna', 'कृष्ण'), cam=zoom(1.0, 1.05, [0.6, 0.45]), notes='Krishna, calm: "A sage cursed that thigh, long ago" (9.59.14-15).'),
 # 11 one word
 S('s11', 11, RS, variant='night', light='night', narr=N(11), fx=[dust(10)], chars=[DU('fallen', 0.5, 0.67, 0.85, expression='pain')],
   text=title('peace', 'संधि'), cam=zoom(1.0, 1.03, move='slow-zoom-out'), cues=[title_in('peace', 'संधि')], music=0.6,
   sfx=[snd('wind-desolate', at=0, vol=0.4)], notes='The fallen prince, small, at night; the word "peace" appears on "peace".'),
 # 12 tease: Ganga and her seven sons
 S('s12', 12, YB, variant='dawn', light='dawn', narr=N(12), fx=[glow(0.5, 0.6, 0.3, '#B8F0FF')], chars=[C('ganga', 'rising', 0.5, 0.86, 1.0, action='still')],
   text=tag('Ganga', 'गंगा', 'next, on Shraap', 'आगे, शाप में'), cam=zoom(1.0, 1.05, [0.5, 0.5]), transition='cut-to-black',
   sfx=[snd('shimmer-descend', at=0, vol=0.4)], notes='Tease: the river goddess rising at dawn (Adi 1.93).'),
]

have = lambda kind, i: os.path.exists(f'{root}/assets/{kind}/{i}.svg')
poses, bgs, prs, ovs = {}, [], [], []
for s in scenes:
    for c in s['characters']: poses.setdefault(c['id'], {})[c['pose']] = 'library' if have(f"characters/{c['id']}", c['pose']) else 'new'
    if s['background'] not in bgs: bgs.append(s['background'])
    for p in s['props']:
        if p['id'] not in prs: prs.append(p['id'])
    if s.get('overlay') and s['overlay'] not in ovs: ovs.append(s['overlay'])
BUILTIN = {'shaap-stamp', 'seal-stamp', 'falling-light', 'stake-tip-glint'}   # drawn by the renderer (SCENE_SPEC)
st = lambda kind, i: {'id': i, 'status': 'library' if have(kind, i) or i in BUILTIN else 'new'}
TITLE = {'en': 'The Prince Who Slapped His Thigh', 'hi': 'जाँघ पर पड़ा शाप'}
doc = {
 'id': 'S02E02', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Mahabharata (Vana, Shalya Parva)', 'hi': 'महाभारत (वन, शल्य पर्व)'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's01', 'at': 0.4, 'series': {'en': 'Shraap · Season 2 · Episode 2', 'hi': 'शाप · सीज़न 2 · भाग 2'},
   'title': TITLE, 'titleLines': {'en': ['One Mockery,', 'One Curse.'], 'hi': ['एक मज़ाक़,', 'एक शाप']}},
 'scenes': scenes,
 'assets': {'characters': [{'id': i, 'status': 'library' if all(v == 'library' for v in p.values()) else 'new', 'poses': p} for i, p in poses.items()],
            'backgrounds': [st('backgrounds', i) for i in bgs], 'props': [st('props', i) for i in prs],
            'overlays': [st('overlays', i) for i in ovs]}}

# --- checks (same as S03E07) ---------------------------------------------------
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
