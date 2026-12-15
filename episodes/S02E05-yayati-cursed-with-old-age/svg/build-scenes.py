"""S02E05 scene spec (Shraap S2E5, the Season 2 finale: Shukracharya curses Yayati; the sons; Puru; the Yadavas and the Kurus).
Narration is parsed from 02-script.md (never retyped). Yayati stands left, facing right; whoever he faces stands right (flipped).
Sensitivity: Sharmishtha and Yayati shown only as three lamps in a garden at night; old age with dignity.
Run:  python3 episodes/S02E05-yayati-cursed-with-old-age/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S02E05-yayati-cursed-with-old-age'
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
# Shraap's sting, numbered per season like S1's: CURSED III, SEASON 2 under it.
sting = {'id': 's00', 'beat': 0, 'type': 'title-card', 'background': 'parchment-card', 'characters': [],
         'props': [{'id': 'shaap-stamp', 'x': 0.49, 'y': 0.43, 'scale': 1.25, 'action': 'stamp-in'}], 'overlay': 'folk-art-border',
         'camera': {'move': 'static'}, 'narration': E, 'fixedDurationSec': 1.0,
         'onScreenText': {'en': 'CURSED V', 'hi': 'शाप V', 'style': 'stamp-gold', 'sub': {'en': 'SEASON 2', 'hi': 'सीज़न 2'}}, 'cues': [],
         'sfx': [{'id': 'drum-hit', 'at': 0, 'volume': 0.7}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.9}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Shraap series sting: CURSED V / शाप V, SEASON 2 / सीज़न 2 under it.'}

KC, HM, SF, PC, DV, HP = 'king-court', 'hermitage', 'spring-forest', 'parchment-card', 'dvaraka', 'hastinapura-palace'
# Ground: king-court standing on the step 0.88; hermitage 0.76-0.80; spring-forest 0.86; dvaraka 0.86; hastinapura-palace 0.90.
GOLD, FIRE, AQUA = '#E8B53A', '#E07A2E', '#B8F0FF'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
YA = lambda pose, x, y, sc, **kw: C('yayati', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
SK = lambda pose, x, y, sc, **kw: C('shukracharya', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
def stampcue(en, hi): return {'onWord': W(en, hi), 'do': 'stamp-next', 'target': 'shaap-stamp'}
STAMP = lambda y=0.24, sc=0.7: P('shaap-stamp', 0.5, y, sc, 'stamp-in')

scenes = [sting,
 # 1 hook: young, then old in a moment; he asks his sons
 S('s01', 1, KC, variant='dusk', light='dusk', narr=N(1), fx=[dust(8)], chars=[YA('young-standing', 0.5, 0.88, 1.05)],
   cam=zoom(1.0, 1.06, [0.5, 0.45]), cues=[cut('moment', 'बूढ़े', 's01b'), cut('sons', 'बेटों', 's01c')],
   sfx=[snd('drum-hit', at=0, vol=0.5)], music=0.8, notes='Hook: a young king in his court. NEW character pose.'),
 S('s01b', 1, KC, variant='dusk', light='fire', fx=[glow(0.5, 0.45, 0.3, GOLD)], chars=[YA('old-stooped', 0.5, 0.92, 1.25)],
   cam=zoom(1.0, 1.05, [0.5, 0.42], move='push-in-fast'), sfx=[snd('stamp-thud', at=0.05, vol=0.6), snd('wind-desolate', at=0, vol=0.4)],
   notes='A gold flash: the same king, white-haired and bent (1.78.36). NEW pose. Thumbnail.'),
 S('s01c', 1, KC, variant='dusk', light='dusk', fx=[dust(6)], chars=[YA('old-reaching', 0.42, 0.88, 1.05)],
   cam=zoom(1.0, 1.04, [0.45, 0.45]), notes='The old king, a hand out to his sons (1.79).'),
 # 2 who; the warning
 S('s02', 2, KC, variant='dawn', light='dawn', narr=N(2), fx=[dust(6)], chars=[YA('young-standing', 0.5, 0.88, 1.0)],
   text=tag('Yayati', 'ययाति', 'Mahabharata, Adi Parva', 'महाभारत, आदि पर्व'), cam=zoom(1.0, 1.04), cues=[cut('Shukracharya', 'शुक्राचार्य', 's02b')],
   notes='The young king (1.70.30).'),
 S('s02b', 2, HM, variant='dusk', light='dusk', fx=[dust(4)], chars=[SK('warning', 0.5, 0.80, 1.1, flip=True)],
   text=tag('Shukracharya', 'शुक्राचार्य', "his wife's father", 'उनके ससुर'), cam=zoom(1.0, 1.05, [0.5, 0.45]),
   notes='The sage, a finger raised: "never call her to your bed" (1.76.34).'),
 # 3 he broke it; three sons
 S('s03', 3, SF, variant='night', light='night', narr=N(3), fx=[stars(18), glow(0.5, 0.56, 0.3, GOLD)], props=[P('three-lamps', 0.5, 0.50, 2.0, 'idle')],
   cam=zoom(1.0, 1.05, [0.5, 0.6]), music=0.6, notes='A garden at night; three small lamps glowing: the three sons (1.77.26, 1.78.10). NEW prop. Never figures in bed.'),
 # 4 his wife runs to her father; the curse
 S('s04', 4, HM, variant='dusk', light='dusk', narr=N(4), fx=[dust(4)], chars=[C('devayani', 'weeping', 0.30, 0.80, 0.95, action='still'), SK('warning', 0.72, 0.80, 1.0, flip=True)],
   cam=zoom(1.0, 1.04), cues=[cut('cursed', 'शाप', 's04b')], notes='Devayani in tears before her father (1.78.23-29). NEW character.'),
 S('s04b', 4, HM, variant='dusk', light='fire', fx=[dust(6), glow(0.5, 0.5, 0.22, FIRE)], chars=[SK('cursing', 0.5, 1.05, 1.45, flip=True, speaking=True)], props=[STAMP(0.24)],
   text=stamp('CURSED', 'शाप'), cam=zoom(1.0, 1.05, [0.5, 0.42]), cues=[stampcue('Old', 'बुढ़ापा')], sfx=[snd('stamp-thud', 'Old', 'बुढ़ापा', vol=0.9)],
   notes='The sage, furious: "Old age will seize you" (1.78.30).'),
 # 5 old at once
 S('s05', 5, KC, variant='dusk', light='dusk', narr=N(5), fx=[dust(6)], chars=[YA('old-stooped', 0.5, 0.88, 1.1)],
   cam=zoom(1.0, 1.07, [0.5, 0.45], move='push-in-fast'), music=0.6, notes='The king, white-haired and stooped (1.78.36).'),
 # 6 the way out
 S('s06', 6, HM, variant='dusk', light='dusk', narr=N(6), fx=[dust(4), glow(0.66, 0.5, 0.2, GOLD)],
   chars=[YA('old-pleading', 0.30, 0.80, 0.95), SK('warning', 0.72, 0.80, 1.0, flip=True, speaking=True)],
   cam=zoom(1.0, 1.04), cues=[cut('son', 'बेटे', 's06b')], notes='The old king kneeling; the sage, calmer, gives a way out (1.78.37-41). NEW pose.'),
 S('s06b', 6, KC, variant='dusk', light='divine', fx=[dust(4), glow(0.5, 0.42, 0.26, GOLD), rays(0.5, 0.42)],
   cam=zoom(1.0, 1.08, [0.5, 0.42]), notes='The empty throne, lit: the son who takes it will be king (1.78.41).'),
 # 7 Yadu refuses
 S('s07', 7, KC, variant='dusk', light='dusk', narr=N(7), fx=[dust(6)], chars=[YA('old-reaching', 0.28, 0.88, 1.0), C('yadu', 'refusing', 0.72, 0.88, 1.0, flip=True, action='still')],
   text=tag('Yadu', 'यदु', 'the eldest', 'सबसे बड़े'), cam=zoom(1.0, 1.04), notes='The eldest steps back, a palm up: no (1.79.1-6). NEW character.'),
 # 8 Yadu cursed; three more refuse
 S('s08', 8, KC, variant='dusk', light='fire', narr=N(8), fx=[dust(6), glow(0.3, 0.45, 0.2, FIRE)],
   chars=[YA('old-pointing', 0.28, 0.88, 1.0, speaking=True), C('yadu', 'refusing', 0.72, 0.88, 1.0, flip=True, action='still')], props=[P('fallen-crown', 0.74, 0.86, 0.45, 'still')],
   cam=zoom(1.0, 1.04), cues=[cut('Three', 'तीन', 's08b')], notes='Yayati, pointing: "Your line will never share my kingdom" (1.79.7); a crown on the ground at Yadu\'s feet. NEW pose.'),
 S('s08b', 8, KC, variant='dusk', light='dusk', fx=[dust(6)], props=[P('three-brothers', 0.5, 0.70, 1.1, 'idle')],
   cam=zoom(1.0, 1.04, [0.5, 0.6]), notes='Three more princes, in silhouette, turning away (1.79.8-23). NEW prop.'),
 # 9 Puru says yes
 S('s09', 9, KC, variant='dawn', light='divine', narr=N(9), fx=[glow(0.5, 0.5, 0.24, GOLD), rays(0.5, 0.5)],
   chars=[YA('old-reaching', 0.28, 0.88, 1.0), C('puru', 'offering', 0.72, 0.88, 0.95, flip=True, action='still', speaking=True)],
   text=tag('Puru', 'पुरु', 'the youngest', 'सबसे छोटे'), cam=zoom(1.0, 1.04), sfx=[snd('shimmer-descend', at=0, vol=0.4)],
   notes='The youngest, palms joined: "Take my youth, Father" (1.79.27-29); a gold light between them. NEW character.'),
 # 10 a thousand years later: the throne to Puru
 S('s10', 10, KC, variant='dawn', light='divine', narr=N(10), fx=[dust(6), glow(0.5, 0.45, 0.22, GOLD)],
   chars=[YA('young-standing', 0.5, 0.88, 1.05)], cam=zoom(1.0, 1.05, [0.5, 0.45]), cues=[cut('throne', 'राजगद्दी', 's10b')],
   notes='A thousand years on: Yayati young again, the gold light leaving him (1.80.7-11).'),
 S('s10b', 10, KC, variant='dawn', light='dawn', fx=[dust(6), glow(0.62, 0.5, 0.2, GOLD)],
   chars=[YA('young-crowning', 0.34, 0.88, 1.0), C('puru', 'kneeling', 0.68, 0.88, 0.95, flip=True, action='still')],
   cam=zoom(1.0, 1.05, [0.5, 0.5]), sfx=[snd('temple-bells', at=0, vol=0.4)], notes='He places the crown on Puru, over his elder brothers (1.80.10-24). NEW poses.'),
 # 11 the two families
 S('s11', 11, PC, narr=N(11), props=[P('two-families-tree', 0.5, 0.46, 1.45, 'idle')], overlay='sepia-folk-frame',
   cam=zoom(1.0, 1.04, [0.5, 0.45]), cues=[cut('Krishna', 'श्रीकृष्ण', 's11b'), cut('Puru', 'पुरु', 's11c')],
   notes='A folk family vine splitting in two: Yadu\'s branch, Puru\'s branch (1.80.26-27). NEW prop.'),
 S('s11b', 11, DV, variant='dusk', light='dusk', fx=[dust(4)], chars=[C('krishna', 'standing', 0.5, 0.88, 1.1, action='still', expression='smile')],
   text=tag('the Yadavas', 'यादव', "Krishna's people", 'श्रीकृष्ण का कुल'), cam=zoom(1.0, 1.04, [0.5, 0.45]), notes="Krishna at Dvaraka: Yadu's line."),
 S('s11c', 11, HP, variant='dawn', light='dawn', fx=[dust(6)],
   chars=[C('bhishma', 'gesturing', 0.22, 0.90, 0.85, action='still'), C('duryodhana', 'with-mace', 0.52, 0.90, 0.85, action='still'), C('arjuna', 'standing-bow', 0.80, 0.90, 0.85, flip=True, action='still')],
   text=tag('the Kurus', 'कुरु वंश', "Puru's line", 'पुरु का वंश'), cam=zoom(1.0, 1.04), notes="Bhishma, Duryodhana, Arjuna: Puru's line (1.90.96); this season's cursed."),
 # 12 the season closes
 S('s12', 12, PC, narr=N(12), props=[P('two-families-tree', 0.5, 0.50, 1.25, 'idle'), STAMP(0.22)], overlay='folk-art-border',
   text={'en': 'CURSED', 'hi': 'शाप', 'style': 'stamp-gold', 'sub': {'en': 'SEASON 2', 'hi': 'सीज़न 2'}}, cam=zoom(1.0, 1.03, move='slow-zoom-out'),
   cues=[{**stampcue('Shraap', 'शाप'), 'nth': {'en': 1, 'hi': 2}}], sfx=[{**snd('stamp-thud', 'Shraap', 'शाप', vol=0.9), 'nth': {'en': 1, 'hi': 2}}], transition='cut-to-black', music=1.2,
   notes='The finale: the whole vine; the season stamp lands on "Shraap" (Hindi: the second शाप).'),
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
TITLE = {'en': 'The King Who Borrowed His Son’s Youth', 'hi': 'बेटे से माँगी जवानी'}
doc = {
 'id': 'S02E05', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Mahabharata (Adi Parva)', 'hi': 'महाभारत (आदि पर्व)'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's01b', 'at': 0.5, 'series': {'en': 'Shraap · Season 2 · Episode 5', 'hi': 'शाप · सीज़न 2 · भाग 5'},
   'title': TITLE, 'titleLines': {'en': ['Old in', 'a Moment.'], 'hi': ['पल भर में', 'बूढ़े']}},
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
