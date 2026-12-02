"""S03E07 scene spec (the series finale). Narration is parsed from 02-script.md (never retyped; markdown *italics* stripped).
The series sting plus shots for 12 beats; the picture changes about every 3 s. Close-ups are the same rigs at scale 2+.
Axis: Vyasa is always on the left facing right; whoever he faces (his mother, the court) is on the right, mirrored.
Sensitivity: beat 2 shows only the mother and baby, the sage apart; beat 6 is three cradles and three names.
Ganesha (the scribe) is never shown: the hook and beat 8 show Vyasa himself with the palm leaves.
Run:  python3 episodes/S03E07-vyasa-wrote-himself-in/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S03E07-vyasa-wrote-himself-in'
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
         'onScreenText': {'en': 'CHIRANJEEVI VII', 'hi': 'चिरंजीवी VII', 'style': 'stamp-gold'}, 'cues': [],
         'sfx': [{'id': 'temple-bells', 'at': 0, 'volume': 0.6}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.8}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Series sting for S03 Chiranjeevi, reused every episode: the border closes, an undying lamp lands, numbered VII.'}




YB, HM, HP, RS, HS, PC = 'yamuna-bank', 'hermitage', 'hastinapura-palace', 'red-sky-plain', 'heaven-sky', 'parchment-card'
# Library: yamuna-bank feet 0.84 (river 0.62-0.80); hermitage feet 0.76-0.80 (seated under the tree x 0.27); hastinapura-palace 0.90;
# red-sky-plain 0.80-0.82; heaven-sky no ground. No new background.
GOLD, SAFF, FIRE, BLUE, ROSE = '#E8B53A', '#F2A541', '#E07A2E', '#9CC8FF', '#F4C6CF'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
embers = lambda n=16: {'type': 'embers', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
VY = lambda pose, x, y, sc, **kw: C('vyasa', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
SV = lambda pose, x, y, sc, **kw: C('satyavati', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
MBH = tag('Mahabharata', 'महाभारत', 'Adi Parva', 'आदि पर्व')

scenes = [sting,
 # 1 hook: the author, and the war behind him
 S('s01', 1, RS, variant='dusk', light='dusk', narr=N(1), fx=[glow(0.36, 0.7, 0.25, GOLD), dust(10)], chars=[VY('writing', 0.36, 0.90, 1.35, expression='calm')],
   props=[P('two-armies', 0.66, 0.6, 0.8, 'still')], cam=zoom(1.0, 1.07, [0.4, 0.6]), cues=[cut('grandfather', 'दोनों', 's01b')],
   sfx=[snd('wind-desolate', at=0, vol=0.4)], music=0.9,
   notes='Hook: the dark sage with tawny matted hair writing on palm leaves; behind him, far off, two armies face each other. Thumbnail candidate.'),
 S('s01b', 1, RS, light='fire', fx=[embers(14), dust(10)], props=[P('two-armies', 0.5, 0.64, 1.5, 'still')], cam=zoom(1.0, 1.06, move='shake-then-zoom'),
   sfx=[snd('drum-boom-deep', at=0, vol=0.5)], notes='Both sides of the war, face to face: Kauravas in maroon, Pandavas in blue.'),
 # 2 born on an island in the Yamuna: Krishna Dvaipayana
 S('s02', 2, YB, variant='dawn', light='dawn', narr=N(2), fx=[dust(6)], chars=[C('parashara', 'standing-calm', 0.22, 0.84, 0.9, action='still', expression='calm'),
   SV('holding-baby', 0.64, 0.84, 1.0, expression='gentle')], text=MBH, cam=zoom(1.0, 1.05), cues=[cut('dark', 'रंग', 's02b')],
   sfx=[snd('gong-soft', at=0, vol=0.3)], notes='A river island at dawn: the young Satyavati holding her baby, the sage Parashara standing apart. Nothing staged. 1.57.69.'),
 S('s02b', 2, YB, variant='dawn', light='dawn', fx=[glow(0.55, 0.55, 0.3, GOLD)], chars=[SV('holding-baby', 0.58, 1.05, 1.7, expression='gentle')],
   text=tag('Krishna Dvaipayana', 'कृष्ण द्वैपायन', 'the dark one, born on an island', 'द्वीप पर जन्मा साँवला बालक'), cam=zoom(1.0, 1.05, [0.55, 0.5]),
   notes='Close on the dark baby in her arms; the name and its meaning. 1.57.71; 1.99.14.'),
 # 3 he leaves for tapas: "Think of me, and I will come"
 S('s03', 3, YB, variant='dawn', light='dawn', narr=N(3), fx=[dust(6)], chars=[VY('young-leaving', 0.55, 0.84, 0.95, flip=True, action='walk-left')],
   cam=zoom(1.0, 1.03), cues=[cut('Think', 'जब', 's03b')], notes='Grown at once (1.54.3): the young Vyasa in bark cloth sets off for the forest.'),
 S('s03b', 3, YB, variant='dawn', light='dawn', fx=[glow(0.3, 0.55, 0.2, GOLD)], chars=[VY('young-leaving', 0.3, 0.84, 1.0, expression='gentle', speaking=True),
   SV('farewell', 0.7, 0.84, 1.0, expression='sad')], cam=zoom(1.0, 1.04, [0.45, 0.5]),
   notes='He turns back to his mother, hand raised: "Think of me when you need me, and I will come." 1.57.70. Cut on the first word of the quote.'),
 # 4 one Veda into four: Vyasa, the divider
 S('s04', 4, HS, variant='night', light='divine', narr=N(4), fx=[stars(24), glow(0.5, 0.45, 0.35, GOLD), rays(0.5, 0.45)],
   props=[P('veda-split', 0.5, 0.48, 1.4, 'still')], cam=zoom(1.0, 1.06, [0.5, 0.45]), cues=[cut('Vyasa', 'व्यास', 's04b')],
   sfx=[snd('shimmer-descend', at=0, vol=0.4)], notes='One great glowing palm-leaf book splits into four. 1.54.5; 1.57.73.'),
 S('s04b', 4, HM, light='dawn', fx=[glow(0.3, 0.62, 0.22, GOLD), dust(6)], chars=[VY('seated-calm', 0.32, 0.80, 1.25, expression='calm')],
   text=tag('Vyasa', 'व्यास', 'the divider', 'बाँटने वाले'), cam=zoom(1.0, 1.04), notes='The sage in his hermitage under the tree; the name and its meaning.'),
 # 5 the Kuru line has no heir; she thinks of him; he appears
 S('s05', 5, HP, variant='dusk', light='dusk', narr=N(5), chars=[SV('queen-thinking', 0.6, 0.90, 1.0, expression='sad')], text=tag('Satyavati', 'सत्यवती', 'queen mother of the Kurus', 'कुरुवंश की राजमाता'),
   cam=zoom(1.0, 1.04), cues=[cut('thought', 'याद', 's05b'), cut('moment', 'पल', 's05c')], sfx=[snd('gong-soft', at=0, vol=0.3)],
   notes='Hastinapura at dusk: Satyavati, older and crowned, alone and worried: the royal line has no heir. 1.99.1-17.'),
 S('s05b', 5, HP, variant='dusk', light='dusk', fx=[glow(0.55, 0.45, 0.25, GOLD)], chars=[SV('queen-thinking', 0.55, 1.1, 1.7, expression='eyes-closed')],
   cam=zoom(1.0, 1.05, [0.55, 0.4]), notes='Close: she closes her eyes and thinks of her firstborn. 1.99.21.'),
 S('s05c', 5, HP, variant='dusk', light='divine', fx=[rays(0.3, 0.5), glow(0.3, 0.55, 0.3, GOLD)], chars=[VY('appearing', 0.3, 0.90, 1.0, expression='calm', action='step-forward'),
   SV('queen-welcome', 0.7, 0.90, 1.0, expression='gentle')], cam=zoom(1.0, 1.04), sfx=[snd('shimmer-descend', at=0, vol=0.5)],
   notes='A burst of light, and Vyasa stands before her, a grown sage; she opens her arms. 1.99.22-23.'),
 # 6 the three heirs
 S('s06', 6, HP, light='dawn', narr=N(6), fx=[glow(0.5, 0.65, 0.3, GOLD)], props=[P('three-cradles', 0.5, 0.76, 1.6, 'still')],
   text=tag('Dhritarashtra · Pandu · Vidura', 'धृतराष्ट्र · पाण्डु · विदुर'), cam=zoom(1.0, 1.06, [0.5, 0.75]),
   sfx=[snd('temple-bells', at=0, vol=0.25)], notes='Three cradles in a row in the palace, three names. Nothing else shown. 1.100.'),
 # 7 Kauravas and Pandavas: both sides his grandsons
 S('s07', 7, RS, light='fire', narr=N(7), fx=[embers(10), dust(10)], props=[P('two-armies', 0.5, 0.64, 1.5, 'still')], text=tag('Kauravas · Pandavas', 'कौरव · पांडव'),
   cam=zoom(1.0, 1.05), cues=[cut('Both', 'यानी', 's07b')], sfx=[snd('battle-distant', at=0, vol=0.4)], music=1.1,
   notes="Dhritarashtra's sons on the left, Pandu's on the right."),
 S('s07b', 7, PC, light='divine', fx=[glow(0.5, 0.25, 0.25, GOLD)], props=[P('vyasa-family-tree', 0.5, 0.40, 1.5, 'still')], overlay='folk-art-border',
   cam=zoom(1.0, 1.04, [0.5, 0.3]), sfx=[snd('temple-bells', at=0, vol=0.3)],
   notes='A folk-art family vine: Vyasa at the top, his three sons, and the two branches below: the Kauravas and the Pandavas. 1.54.2.'),
 # 8 he composes the whole story, in three years
 S('s08', 8, HM, light='dawn', narr=N(8), fx=[glow(0.3, 0.62, 0.25, GOLD), dust(6)], chars=[VY('writing', 0.32, 0.80, 1.3, expression='calm')],
   cam=zoom(1.0, 1.05, [0.35, 0.6]), cues=[cut('Mahabharata', 'महाभारत', 's08b')],
   notes='Vyasa at dawn in his hermitage, palm leaves piling up around him. 1.56.32.'),
 S('s08b', 8, RS, light='fire', fx=[embers(16), dust(12)], props=[P('battle-silhouettes', 0.5, 0.66, 1.4, 'still')], cam=zoom(1.0, 1.06),
   sfx=[snd('battle-distant', at=0, vol=0.4)], transition='dissolve', notes='The story he wrote: chariots, elephants and banners, in silhouette.'),
 # 9 first recited at Parikshit's son's sacrifice; Vyasa there in person
 S('s09', 9, HP, variant='dusk', light='fire', narr=N(9), fx=[embers(10), glow(0.5, 0.72, 0.2, FIRE)],
   chars=[C('vaishampayana', 'reciting', 0.26, 0.90, 0.95, action='still', expression='calm', speaking=True), C('king', 'folded-hands', 0.76, 0.90, 0.95, flip=True, action='still', expression='calm')],
   props=[P('fire-altar', 0.5, 0.82, 0.7, 'still')], text=tag('Janamejaya', 'जनमेजय', "Parikshit's son", 'परीक्षित के पुत्र'),
   cam=zoom(1.0, 1.04), cues=[cut('Vyasa', 'व्यास', 's09b')], sfx=[snd('gong-soft', at=0, vol=0.3)],
   notes="A fire altar at Janamejaya's sacrifice; Vyasa's pupil Vaishampayana recites from palm leaves; the king listens, hands folded. 1.54."),
 S('s09b', 9, HP, variant='dusk', light='fire', fx=[glow(0.36, 0.6, 0.3, GOLD)], chars=[VY('seated-calm', 0.36, 1.0, 1.7, expression='calm')],
   cam=zoom(1.0, 1.05, [0.4, 0.5]), notes='The camera finds the old Vyasa, seated in the place of honour, listening to his own story. 1.54.11-16.'),
 # 10 a sage of the next age; until then he lives on
 S('s10', 10, HS, variant='night', light='divine', narr=N(10), fx=[stars(30), glow(0.5, 0.45, 0.4, BLUE)], props=[P('seven-sages-vyasa', 0.5, 0.46, 1.4, 'circle')],
   text=tag('Vishnu Purana', 'विष्णु पुराण'), cam=zoom(1.0, 1.06, [0.5, 0.45]), cues=[cut('Until', 'तब', 's10b')], sfx=[snd('shimmer-descend', at=0, vol=0.4)], music=1.1,
   notes='The seven sages of the next age in a ring of starlight; Vyasa lit in gold. VP 3.2.17.'),
 S('s10b', 10, HM, variant='dusk', light='dusk', fx=[glow(0.3, 0.62, 0.25, GOLD), dust(6)], chars=[VY('seated-calm', 0.32, 0.80, 1.25, expression='calm')],
   cam=zoom(1.0, 1.04), notes='Vyasa alone in his forest hermitage at dusk.'),
 # 11 that's why he's a Chiranjeevi
 S('s11', 11, HM, variant='dusk', light='divine', narr=N(11), fx=[glow(0.4, 0.5, 0.4, GOLD), stars(16)], chars=[VY('seated-calm', 0.4, 1.0, 2.3, expression='calm')],
   text=tag('Chiranjeevi', 'चिरंजीवी', 'one who never died', 'जो कभी नहीं मरे'), cam=zoom(1.0, 1.05, [0.42, 0.4]), music=1.0, sfx=[snd('temple-bells', at=0, vol=0.3)],
   transition='dissolve', notes='Close on Vyasa, at peace. The series tag. (A short pause before this line in the voice.)'),
 # 12 finale tease: the next Vyasa is Ashwatthama
 S('s12', 12, HS, variant='night', light='silhouette', narr=N(12), fx=[stars(20)], props=[P('vyasa-silhouette', 0.5, 0.56, 1.3, 'still')], text=tag('Vishnu Purana 3.3', 'विष्णु पुराण 3.3'),
   cam=zoom(1.0, 1.05), cues=[cut('Ashwatthama', 'अश्वत्थामा', 's12b')], sfx=[snd('gong-soft', at=0, vol=0.4)], music=0.7,
   notes='"And the next Vyasa?" The sage-poet in silhouette under the stars.'),
 S('s12b', 12, RS, variant='night', light='night', fx=[dust(14)], props=[P('ashwatthama-silhouette', 0.48, 0.54, 1.6, 'still')],
   text=tag('Ashwatthama', 'अश्वत्थामा', 'next, on Shraap', 'अगली बार, शाप में'), cam=zoom(1.0, 1.06), sfx=[snd('drum-boom-deep', at=0, vol=0.6)],
   transition='cut-to-black', notes='The lone warrior with the wound on his brow, under a cold sky (the S01E08 prop and framing). VP 3.3.21. Shraap S2 opens with him.'),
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
TITLE = {'en': 'The Poet Who Wrote Himself Into the Epic', 'hi': 'जिसने अपनी ही कथा लिखी'}
doc = {
 'id': 'S03E07', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Mahabharata (Adi Parva) · Vishnu Purana 3.2-3.3', 'hi': 'महाभारत (आदि पर्व) · विष्णु पुराण 3.2-3.3'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's01', 'at': 0.5, 'series': {'en': 'Chiranjeevi · Episode 7', 'hi': 'चिरंजीवी · भाग 7'},
   'title': TITLE, 'titleLines': {'en': ['He Wrote the War.', 'Both Sides Were His.'], 'hi': ['महाभारत लिखी,', 'दोनों पक्ष उनके पोते']}},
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
