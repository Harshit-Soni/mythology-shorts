"""S03E03 scene spec. Narration is parsed from 02-script.md (never retyped; markdown *italics* stripped).
The series sting plus shots for 13 beats. Shots inside a beat stay in one place (wide -> close), so the picture changes
about every 3 s without the story jumping. Close-ups are the same rigs at scale 2+ with the feet below the frame (y > 1).
Axis: Ravana and Rama's side face each other across the story: Vibhishana is always on the left facing right (toward Ravana, then toward Rama);
Ravana, Brahma's listeners, Rama and the allies are on the right facing left (flip).
Run:  python3 episodes/S03E03-vibhishana-chose-dharma/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S03E03-vibhishana-chose-dharma'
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
# The new series sting: the same timing as Shraap's, with its own mark (an undying lamp) instead of the curse stamp.
sting = {'id': 's00', 'beat': 0, 'type': 'title-card', 'background': 'parchment-card', 'characters': [],
         'props': [{'id': 'chiranjeevi-seal', 'x': 0.5, 'y': 0.42, 'scale': 1.2, 'action': 'stamp-in'}], 'overlay': 'folk-art-border',
         'camera': {'move': 'static'}, 'narration': E, 'fixedDurationSec': 1.0,
         'onScreenText': {'en': 'CHIRANJEEVI III', 'hi': 'चिरंजीवी III', 'style': 'stamp-gold'}, 'cues': [],
         'sfx': [{'id': 'temple-bells', 'at': 0, 'volume': 0.6}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.8}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Series sting for S03 Chiranjeevi, reused every episode: the border closes, an undying lamp lands, numbered III.'}



LC, LN, HS, GZ = 'lanka-court', 'lanka-city', 'heaven-sky', 'himalaya-gorge'   # NEW: Ravana's golden court (throne seat 0.60) / Lanka at night by the sea; library: no ground / feet 0.84
SH, RB, MA, RS, PC = 'sea-shore', 'yamuna-bank', 'mahendra-ashram', 'red-sky-plain', 'parchment-card'  # library: 0.84 / 0.84 (as the Sarayu) / 0.84 / 0.81
GOLD, SAFF, FIRE = '#E8B53A', '#F2A541', '#E07A2E'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
sparks = lambda n=16: {'type': 'sparks', 'n': n}
embers = lambda n=16: {'type': 'embers', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
VB = lambda pose, x, y, sc, **kw: C('vibhishana', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
RV = lambda pose, x, y, sc, **kw: C('ravana', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
RM = lambda pose, x, y, sc, **kw: C('rama', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
BR = lambda pose, x, y, sc, **kw: C('brahma', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)

scenes = [sting,
 # 1 hook
 S('s01', 1, LC, light='fire', narr=N(1), fx=[embers(12)], chars=[RV('enthroned', 0.5, 0.60, 1.1, flip=False, expression='proud')], cam=zoom(1.0, 1.06, [0.5, 0.42]),
   cues=[cut('youngest', 'छोटे', 's01b')], sfx=[snd('drum-boom-deep', at=0, vol=0.5)], notes='Ten-headed Ravana on his golden throne. Thumbnail candidate.'),
 S('s01b', 1, HS, light='divine', fx=[glow(0.5, 0.4, 0.35, GOLD), stars(20)], chars=[VB('praying', 0.48, 1.4, 2.6, expression='calm')], cam=zoom(1.0, 1.05, [0.48, 0.36]),
   sfx=[snd('temple-bells', at=0.1, vol=0.35)], transition='dissolve', notes='His youngest brother: calm, palms joined, in a soft light.'),
 # 2 the two brothers' tapas
 S('s02', 2, GZ, variant='dusk', light='dusk', narr=N(2), fx=[dust(10)], chars=[VB('praying', 0.3, 0.84, 0.9, expression='calm'), RV('tapas', 0.7, 0.84, 1.0, expression='calm')],
   cam=zoom(1.0, 1.04), cues=[cut('Vibhishana', 'विभीषण', 's02b')], sfx=[snd('wind-desolate', at=0, vol=0.35)], notes='Two brothers in penance, side by side. 7.10.1-12.'),
 S('s02b', 2, GZ, variant='dusk', light='dusk', chars=[VB('praying', 0.48, 1.4, 2.6, expression='calm')], text=tag('Vibhishana', 'विभीषण', "Ravana's youngest brother", 'रावण के सबसे छोटे भाई'),
   cam=zoom(1.0, 1.05, [0.48, 0.36]), notes='Close, with his name.'),
 # 3 Ravana's wish
 S('s03', 3, HS, light='divine', narr=N(3), fx=[rays(0.3, 0.3)], chars=[BR('blessing', 0.3, 0.86, 0.9, expression='calm'), RV('asking', 0.72, 0.86, 1.0, expression='proud', speaking=True)], text=tag('Brahma', 'ब्रह्मा'),
   cam=zoom(1.0, 1.05), cues=[cut('Humans', 'इंसान', 's03b')], sfx=[snd('gong-soft', at=0, vol=0.4)], notes='Ravana before Brahma: "never to die; no god or demon may kill me". 7.10.16-17.'),
 S('s03b', 3, HS, light='divine', chars=[RV('asking', 0.52, 1.4, 2.6, expression='proud', speaking=True)], props=[P('grass-blade', 0.24, 0.42, 0.5, 'circle')], cam=zoom(1.0, 1.06, [0.52, 0.36]),
   notes='Close: "humans are straw". A wisp of straw drifts. 7.10.18.'),
 # 4 Vibhishana's wish
 S('s04', 4, HS, light='divine', narr=N(4), fx=[glow(0.5, 0.4, 0.3, GOLD)], chars=[VB('praying', 0.48, 1.4, 2.6, expression='calm', speaking=True)], cam=zoom(1.0, 1.06, [0.48, 0.36]),
   music=0.6, sfx=[snd('temple-bells', at=0, vol=0.3)], notes='Close: palms joined. 7.10.27.'),
 # 5 Brahma's gift
 S('s05', 5, HS, light='divine', narr=N(5), fx=[rays(0.6, 0.35), glow(0.62, 0.55, 0.3, GOLD)], chars=[BR('blessing', 0.3, 0.86, 0.9, expression='smile', speaking=True), VB('praying', 0.68, 0.86, 0.9, flip=True, expression='calm')],
   props=[P('seal-stamp', 0.5, 0.2, 0.6, 'stamp-in')], text=stamp('AMAR', 'अमर'), cues=[{'onWord': W('die', 'मरोगे'), 'do': 'stamp-next', 'target': 'seal-stamp'}],
   cam=zoom(1.0, 1.05), sfx=[snd('stamp-thud', 'die', 'मरोगे', vol=0.8, off=0.1)], music=1.1, notes='Brahma gives deathlessness, unasked. 7.10.29-30.'),
 # 6 "Give her back"
 S('s06', 6, LC, light='fire', narr=N(6), fx=[embers(12)], chars=[RV('enthroned', 0.5, 0.60, 0.9, flip=False, expression='proud'), VB('pleading', 0.24, 0.88, 0.85, expression='worried')], text=title('Lanka', 'लंका'),
   cam=zoom(1.0, 1.04, [0.5, 0.5]), cues=[cut('Give', 'लौटा', 's06b')], sfx=[snd('gong-soft', at=0, vol=0.35)], notes="Ravana's court; Vibhishana pleading at the foot of the throne. 6.9."),
 S('s06b', 6, LC, light='fire', chars=[VB('pleading', 0.48, 1.4, 2.6, expression='worried', speaking=True)], cam=zoom(1.0, 1.06, [0.48, 0.36]), notes='Close: "give her back". 6.9.16-22.'),
 # 7 "Shame on you"
 S('s07', 7, LC, light='fire', narr=N(7), fx=[sparks(14)], chars=[RV('furious', 0.52, 1.4, 2.6, expression='furious', speaking=True)], cam=zoom(1.0, 1.08, [0.52, 0.36], 'shake-then-zoom'),
   sfx=[snd('thunder-crack', at=0, vol=0.5)], music=1.1, notes='Close: Ravana, furious, pointing. No kick (that is Tulsidas). 6.10.11.'),
 # 8 he leaves
 S('s08', 8, LN, variant='night', light='moon', narr=N(8), fx=[stars(30)], chars=[VB('flying', 0.45, 0.62, 1.0, action='ascend', expression='calm', shadow=False)], cam=zoom(0.05, -0.06, move='crane-up'),
   cues=[cut('crossed', 'समुद्र', 's08b')], sfx=[snd('wind-desolate', at=0, vol=0.45)], music=0.6, notes='He rises above Lanka\'s towers. 6.10.12-20.'),
 S('s08b', 8, SH, variant='night', light='moon', fx=[stars(30), glow(0.75, 0.75, 0.2, FIRE)], chars=[VB('flying', 0.4, 0.45, 0.7, expression='calm', shadow=False)], cam=zoom(0.0, 0.05, move='slow-pan-right'),
   transition='dissolve', notes="Over the sea toward the camp's fires. 6.11.1."),
 # 9 "Don't trust him"
 S('s09', 9, SH, variant='dusk', light='dusk', narr=N(9), props=[P('vanara-crowd', 0.68, 0.84, 1.3, 'still')], chars=[VB('standing', 0.2, 0.86, 0.9, expression='calm')], cam=zoom(1.0, 1.04),
   sfx=[snd('battle-distant', at=0, vol=0.25)], music=0.6, notes='Rama\'s camp: the monkey army, wary; Vibhishana alone before them. 6.11.16-20.'),
 # 10 Rama's vow
 S('s10', 10, SH, variant='dusk', light='dusk', narr=N(10), props=[P('vanara-crowd', 0.34, 0.96, 1.7, 'still')], chars=[RM('standing', 0.66, 0.84, 0.95, expression='calm', speaking=True)], cam=zoom(1.0, 1.05, [0.6, 0.45]),
   cues=[cut('Ravana', 'रावण', 's10b')], sfx=[snd('gong-soft', at=0, vol=0.4)], notes='Rama speaks to his allies (Sugriva), seen over the monkey chiefs\' shoulders: not to Vibhishana\'s face. 6.12.20-21.'),
 S('s10b', 10, SH, variant='dusk', light='divine', chars=[RM('standing', 0.52, 1.4, 2.6, expression='calm', speaking=True)], cam=zoom(1.0, 1.06, [0.52, 0.36]), music=1.0, notes='Close: "even if it were Ravana himself".'),
 # 11 crowned before the war; Ravana falls
 S('s11', 11, SH, light='dawn', narr=N(11), fx=[sparks(10)], chars=[C('lakshmana', 'pouring-water', 0.68, 0.82, 0.95, flip=True, action='still', expression='calm'), VB('kneeling', 0.44, 0.82, 0.9, expression='moved')],
   cam=zoom(1.0, 1.05), cues=[cut('killed', 'मारा', 's11b')], sfx=[snd('temple-bells', at=0, vol=0.4)], notes='Lakshmana anoints him king with sea water, at Rama\'s word. 6.13.7-9. A pause in the voice before the next sentence.'),
 S('s11b', 11, RS, variant='night', light='night', type='prop-hero', fx=[embers(14)], props=[P('fallen-crown', 0.5, 0.72, 1.1, 'still'), P('glowing-arrow', 0.56, 0.6, 0.6, 'still')], cam=zoom(1.0, 1.06),
   sfx=[snd('drum-boom-deep', at=0, vol=0.6)], music=0.5, transition='dissolve', notes="Ravana's fallen crown and one arrow: no body, no blood. 6.97."),
 # 12 rule as long as people live
 S('s12', 12, RB, variant='dawn', light='dawn', narr=N(12), fx=[rays(0.8, 0.35)], chars=[VB('standing', 0.34, 1.1, 1.65, expression='moved'), RM('hand-on-shoulder', 0.66, 1.1, 1.65, expression='calm', speaking=True)], cam=zoom(1.0, 1.05, [0.5, 0.4]),
   cues=[cut('Chiranjeevi', 'इसीलिए', 's12b')], music=0.6, notes='Rama, leaving, his hand on Vibhishana\'s shoulder. 7.98.21-23.'),
 S('s12b', 12, LC, light='divine', fx=[glow(0.5, 0.45, 0.35, GOLD)], chars=[VB('enthroned', 0.5, 0.60, 0.9, expression='calm')], text=tag('Chiranjeevi', 'चिरंजीवी', 'one who never died', 'जो कभी नहीं मरे'),
   cam=zoom(1.0, 1.05, [0.5, 0.45]), music=1.0, transition='dissolve', notes='Vibhishana, crowned, on the throne of Lanka.'),
 # 13 tease
 S('s13', 13, MA, variant='dusk', light='silhouette', narr=N(13), chars=[C('parashurama', 'standing-axe', 0.5, 0.84, 1.0, action='still')], text=tag('Parashurama', 'परशुराम', 'next episode', 'अगली कड़ी'),
   cam=zoom(1.0, 1.06), sfx=[snd('drum-boom-deep', at=0, vol=0.6)], transition='cut-to-black', notes='A sage with an axe, in silhouette at dusk. (S03E04.)'),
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
TITLE = {'en': 'The Brother Who Chose the Other Side', 'hi': 'वो भाई, जिसने दूसरा पक्ष चुना'}
doc = {
 'id': 'S03E03', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Valmiki Ramayana, Yuddha & Uttara Kanda', 'hi': 'वाल्मीकि रामायण, युद्ध और उत्तर कांड'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's01', 'at': 0.5, 'series': {'en': 'Chiranjeevi · Episode 3', 'hi': 'चिरंजीवी · भाग 3'},
   'title': TITLE, 'titleLines': {'en': ['Ravana Asked.', 'His Brother Got It.'], 'hi': ['रावण ने माँगी,', 'भाई को मिली']}},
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
for b in range(1, 14):
    if b not in parent or parent[b]['narration'] != N(b): errs.append((b, 'narration not verbatim'))
print('errors:', errs)
json.dump(doc, open(f'{ep}/03-scenes.json', 'w'), ensure_ascii=False, indent=2); open(f'{ep}/03-scenes.json', 'a').write('\n')
print('scenes', len(scenes), '| new:', {k: [x['id'] + (':' + ','.join(p for p, v in x['poses'].items() if v == 'new') if 'poses' in x else '') for x in v if x['status'] == 'new'] for k, v in doc['assets'].items()})
