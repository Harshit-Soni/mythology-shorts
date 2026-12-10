"""S02E03 scene spec (Shraap S2E3: Vasishtha curses the Vasus; Ganga; Bhishma). Narration is parsed from 02-script.md (never retyped).
Ganga left or centre, whoever faces her on the right (flipped). Sensitivity: no baby in or near water; the sons are a lamp on the
river at night, then lights rising.
Run:  python3 episodes/S02E03-vasus-cursed-to-be-born/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S02E03-vasus-cursed-to-be-born'
src = open(f'{ep}/02-script.md').read()

def beats(section):
    out = {}
    for line in section.split('\n'):
        m = re.match(r'^\| (\d+)[^|]*\| (.*?) \|', line)
        if m: out[int(m.group(1))] = m.group(2).strip().replace('*', '')
    return out
EN = beats(src.split('## English')[1].split('**Word count')[0])
HI = beats(src.split('## हिंदी')[1].split('**Word count')[0])
assert len(EN) == 13 and len(HI) == 13, (len(EN), len(HI))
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
         'onScreenText': {'en': 'CURSED III', 'hi': 'शाप III', 'style': 'stamp-gold', 'sub': {'en': 'SEASON 2', 'hi': 'सीज़न 2'}}, 'cues': [],
         'sfx': [{'id': 'drum-hit', 'at': 0, 'volume': 0.7}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.9}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Shraap series sting: CURSED III / शाप III, SEASON 2 / सीज़न 2 under it.'}

YB, HP, HM, HS, BR, RS = 'yamuna-bank', 'hastinapura-palace', 'hermitage', 'heaven-sky', 'banyan-road', 'red-sky-plain'
# Ground: yamuna-bank (the Ganga bank here) feet 0.84, river 0.62-0.80; hastinapura-palace 0.90; hermitage 0.76-0.80;
# banyan-road 0.84; heaven-sky none; red-sky-plain 0.80-0.82.
GOLD, FIRE, BLUE, AQUA = '#E8B53A', '#E07A2E', '#9CC8FF', '#B8F0FF'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
GA = lambda pose, x, y, sc, **kw: C('ganga', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
SH = lambda pose, x, y, sc, **kw: C('shantanu', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
VA = lambda pose, x, y, sc, **kw: C('vasishtha', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
BH = lambda pose, x, y, sc, **kw: C('bhishma', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
def stampcue(en, hi): return {'onWord': W(en, hi), 'do': 'stamp-next', 'target': 'shaap-stamp'}
STAMP = lambda y=0.24, sc=0.7: P('shaap-stamp', 0.5, y, sc, 'stamp-in')
LAMP = lambda x=0.5, y=0.72, sc=0.8, **kw: P('river-lamp', x, y, sc, kw.pop('action', 'slide-right'))

# Sensitivity: never a baby in or near water; the sons are a small lamp carried off on the night river, later lights rising.
scenes = [sting,
 # 1 hook
 S('s01', 1, YB, variant='night', light='night', narr=N(1), fx=[stars(20), glow(0.46, 0.60, 0.2, FIRE)], props=[LAMP(0.40, 0.585, 1.25)],
   cam=zoom(1.0, 1.08, [0.45, 0.6]), cues=[cut('She', 'वो', 's01b')], sfx=[snd('drum-hit', at=0, vol=0.5), snd('wind-desolate', at=0, vol=0.4)], music=0.8,
   notes='Hook: a small lamp carried away on the dark river (a son, never shown as a baby). 1.92.44.'),
 S('s01b', 1, YB, variant='night', light='night', fx=[stars(16), glow(0.5, 0.55, 0.28, AQUA)], chars=[GA('rising', 0.5, 0.86, 1.05, expression='calm')],
   cam=zoom(1.0, 1.05, [0.5, 0.45]), sfx=[snd('shimmer-descend', at=0, vol=0.4)], notes='Ganga, rising from the river, calm. Thumbnail.'),
 # 2 her condition
 S('s02', 2, YB, variant='dawn', light='dawn', narr=N(2), fx=[glow(0.32, 0.55, 0.2, AQUA)], chars=[GA('rising', 0.30, 0.86, 1.0, expression='calm'), SH('hunting', 0.72, 0.84, 0.95, flip=True)],
   text=tag('Ganga', 'गंगा', 'Mahabharata, Adi Parva', 'महाभारत, आदि पर्व'), cam=zoom(1.0, 1.04), cues=[cut('Shantanu', 'शांतनु', 's02b')],
   notes='The meeting by the river (1.92.24-36). Shantanu faces her (flipped).'),
 S('s02b', 2, YB, variant='dawn', light='dawn', fx=[dust(6)], chars=[SH('hunting', 0.5, 1.02, 1.6, flip=True)],
   text=tag('King Shantanu', 'राजा शांतनु'), cam=zoom(1.0, 1.04, [0.5, 0.4]), notes='Close: the king, smitten.'),
 # 3 she gives each son to the river; he says nothing
 S('s03', 3, YB, variant='night', light='night', narr=N(3), fx=[stars(18), glow(0.60, 0.60, 0.18, FIRE)], props=[LAMP(0.56, 0.585, 1.1)], chars=[GA('rising', 0.24, 0.86, 0.95, expression='calm')],
   cam=zoom(1.0, 1.04), cues=[cut('king', 'राजा', 's03b')], sfx=[snd('wind-desolate', at=0, vol=0.4)], music=0.5,
   notes='The goddess by the river at night; a lamp drifting off.'),
 S('s03b', 3, YB, variant='night', light='night', fx=[stars(12)], chars=[SH('grieving', 0.42, 0.84, 1.0, flip=True)],
   cam=zoom(1.0, 1.03), notes='The king turned away, silent, grieving. NEW pose.'),
 # 4 he breaks at the eighth
 S('s04', 4, YB, variant='night', light='night', narr=N(4), fx=[stars(12), glow(0.42, 0.5, 0.22, FIRE)], chars=[SH('stopping', 0.42, 1.02, 1.55, expression='shocked', speaking=True)],
   cam=zoom(1.0, 1.06, [0.42, 0.42], move='push-in-fast'), cues=[cut('Who', 'कौन', 's04b')], sfx=[snd('drum-hit', at=0, vol=0.6)], notes='Close: arm out, shouting "Stop!" (1.92.46-47). NEW pose.'),
 S('s04b', 4, YB, variant='night', light='night', fx=[stars(12), glow(0.5, 0.45, 0.25, AQUA)], chars=[GA('rising', 0.5, 1.02, 1.5, flip=True, expression='calm')],
   cam=zoom(1.0, 1.05, [0.5, 0.4]), notes='Close: Ganga, turning to him, calm.'),
 # 5 who she is, who they were
 S('s05', 5, YB, variant='night', light='divine', narr=N(5), fx=[glow(0.5, 0.45, 0.35, AQUA), rays(0.5, 0.4, '#D6F4FF')],
   chars=[GA('rising', 0.5, 0.86, 1.1, speaking=True)], text=tag('Ganga', 'गंगा'), cam=zoom(1.0, 1.04), cues=[cut('gods', 'देवता', 's05b')],
   sfx=[snd('shimmer-descend', at=0, vol=0.5)], notes='"I am Ganga": the goddess in glory (1.92.49).'),
 S('s05b', 5, HS, variant='night', light='divine', fx=[stars(20), rays(0.5, 0.4, '#D6F4FF')], props=[P('vasu-lights', 0.5, 0.44, 1.5, 'idle')],
   text=tag('the Vasus', 'वसु', 'eight gods', 'आठ देवता'), cam=zoom(1.0, 1.05, [0.5, 0.45]), notes='The eight Vasus as lights in the sky (1.92.50).'),
 # 6 the cow and the curse
 S('s06', 6, HM, variant='dusk', light='dusk', narr=N(6), fx=[dust(8)], props=[P('homa-cow', 0.40, 0.80, 0.9, 'slide-right'), P('vasu-lights', 0.44, 0.54, 0.75, 'slide-right')],
   text=tag("Vasishtha's cow", 'वसिष्ठ की गाय'), cam=zoom(1.0, 1.04), cues=[cut('So', 'तो', 's06b')], sfx=[snd('temple-bells', at=0, vol=0.3)],
   notes="The sage's forest: his cow being led off by glowing figures (1.93.13-27)."),
 S('s06b', 6, HM, variant='dusk', light='fire', fx=[dust(6), glow(0.42, 0.5, 0.22, FIRE)], chars=[VA('cursing', 0.42, 1.08, 1.45, expression='angry')], props=[STAMP(0.24)],
   text=stamp('CURSED', 'शाप'), cam=zoom(1.0, 1.05, [0.42, 0.42]), cues=[stampcue('eight', 'शाप')], sfx=[snd('stamp-thud', 'eight', 'शाप', vol=0.9)],
   notes='The sage, furious, hand raised: the curse lands (1.93.28-33). NEW character.'),
 # 7 the softened curse
 S('s07', 7, HM, variant='dusk', light='dusk', narr=N(7), fx=[dust(6), glow(0.4, 0.5, 0.22, GOLD)], chars=[VA('palm-raised', 0.38, 0.80, 1.1, expression='calm')], text=tag('Vasishtha', 'वसिष्ठ', 'the sage', 'ऋषि'),
   cam=zoom(1.0, 1.04, [0.4, 0.45]), cues=[cut('thief', 'चोर', 's07b')], notes='The sage, calmer, palm raised: seven freed within a year (1.93.34-38). NEW pose.'),
 S('s07b', 7, HS, variant='night', light='night', fx=[stars(24)], props=[P('seven-and-one', 0.5, 0.46, 1.1, 'idle')], cam=zoom(1.0, 1.04, [0.5, 0.45]),
   notes='Seven lights bright, one small and dim: the thief, left on earth. NEW prop.'),
 # 8 the bargain
 S('s08', 8, YB, variant='night', light='night', narr=N(8), fx=[stars(16), glow(0.5, 0.35, 0.25, GOLD)], props=[P('vasu-lights', 0.5, 0.36, 0.8, 'idle')], chars=[GA('rising', 0.5, 0.86, 1.0, expression='calm')],
   cam=zoom(1.0, 1.04), sfx=[snd('shimmer-descend', at=0, vol=0.4)], notes='The eight lights above Ganga on the night river; she agrees (1.91.14-19).'),
 # 9 seven freed; the eighth is the thief
 S('s09', 9, HS, variant='night', light='divine', narr=N(9), fx=[stars(24), rays(0.5, 0.5, '#D6F4FF')], props=[P('rising-lights', 0.5, 0.55, 1.2, 'ascend')],
   cam=zoom(1.0, 1.05), cues=[cut('eighth', 'आठवाँ', 's09b')], sfx=[snd('temple-bells', at=0, vol=0.4)], notes='Seven lights rise into the sky, freed (1.93.41).'),
 S('s09b', 9, YB, variant='night', light='night', fx=[stars(14), glow(0.5, 0.5, 0.2, GOLD)], chars=[GA('holding-light', 0.5, 0.90, 1.15)],
   cam=zoom(1.0, 1.05, [0.5, 0.45]), notes='One small light left, in Ganga\'s arms. NEW pose.'),
 # 10 she takes him, brings him back grown
 S('s10', 10, YB, variant='dusk', light='dusk', narr=N(10), fx=[dust(6)], chars=[GA('holding-light', 0.5, 0.86, 1.0, action='step-forward')],
   cam=zoom(1.0, 1.03), cues=[cut('Years', 'बरसों', 's10b')], notes='Ganga goes into the river, the light in her arms.'),
 S('s10b', 10, YB, variant='dawn', light='dawn', fx=[glow(0.4, 0.6, 0.25, AQUA)], props=[P('arrow-wall', 0.70, 0.60, 0.85, 'still')], chars=[GA('rising', 0.24, 0.86, 0.95, expression='calm'), BH('standing-bow', 0.50, 0.86, 0.95)],
   cam=zoom(1.0, 1.04), notes='She brings him back grown, a young archer; a wall of arrows across the calm river shows his skill (1.94.21-36). NEW prop.'),
 # 11 the vow
 S('s11', 11, HP, variant='dawn', light='dawn', narr=N(11), fx=[dust(6)], chars=[BH('vow-hand-raised', 0.5, 0.90, 1.05)],
   cam=zoom(1.0, 1.05, [0.5, 0.5]), cues=[cut('gods', 'देवताओं', 's11b')], notes='The young prince in white, hand raised, swearing (1.94.86-88).'),
 S('s11b', 11, HP, variant='dawn', light='divine', fx=[rays(0.5, 0.35), glow(0.5, 0.45, 0.28, GOLD)], props=[P('flower-rain', 0.5, 0.30, 1.2, 'descend')], chars=[BH('vow-hand-raised', 0.5, 1.00, 1.4)],
   text=tag('Bhishma', 'भीष्म'), cam=zoom(1.0, 1.05, [0.5, 0.45]), sfx=[snd('temple-bells', at=0, vol=0.4)], notes='Flowers fall from the sky; they name him Bhishma (1.94.90). NEW prop.'),
 # 12 the curse had said it first
 S('s12', 12, YB, variant='night', light='night', narr=N(12), fx=[stars(20)], chars=[BH('bow-still', 0.5, 0.86, 0.85)], props=[STAMP(0.22)],
   text=stamp('CURSED', 'शाप'), cam=zoom(1.0, 1.03, move='slow-zoom-out'), cues=[stampcue('curse', 'शाप')], sfx=[snd('stamp-thud', 'curse', 'शाप', vol=0.8), snd('wind-desolate', at=0, vol=0.4)], music=0.7,
   notes='Old Bhishma, alone at night by his mother\'s river; the stamp lands on "curse".'),
 # 13 tease
 S('s13', 13, RS, variant='dusk', light='dusk', narr=N(13), fx=[dust(8)], chars=[C('arjuna', 'standing-bow', 0.5, 0.82, 1.05, action='still', expression='worried')],
   text=tag('Arjuna', 'अर्जुन', 'next, on Shraap', 'आगे, शाप में'), cam=zoom(1.0, 1.06, [0.5, 0.5]), sfx=[snd('drum-boom-deep', 'Arjuna', 'अर्जुन', vol=0.6)], transition='cut-to-black',
   notes="Tease: Arjuna (the Vasus' curse; Ashvamedhika 14.82)."),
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
TITLE = {'en': 'The Mother Who Drowned Her Sons', 'hi': 'गंगा ने सात बेटे क्यों डुबोए'}
doc = {
 'id': 'S02E03', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Mahabharata (Adi Parva)', 'hi': 'महाभारत (आदि पर्व)'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's01b', 'at': 0.5, 'series': {'en': 'Shraap · Season 2 · Episode 3', 'hi': 'शाप · सीज़न 2 · भाग 3'},
   'title': TITLE, 'titleLines': {'en': ['She Drowned', 'Seven Sons.'], 'hi': ['सात बेटे', 'क्यों डुबोए?']}},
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
for b in range(1, 14):
    if b not in parent or parent[b]['narration'] != N(b): errs.append((b, 'narration not verbatim'))
print('errors:', errs)
json.dump(doc, open(f'{ep}/03-scenes.json', 'w'), ensure_ascii=False, indent=2); open(f'{ep}/03-scenes.json', 'a').write('\n')
print('scenes', len(scenes), '| new:', {k: [x['id'] + (':' + ','.join(p for p, v in x['poses'].items() if v == 'new') if 'poses' in x else '') for x in v if x['status'] == 'new'] for k, v in doc['assets'].items()})
