"""S03E02 scene spec. Narration is parsed from 02-script.md (never retyped; markdown *italics* stripped).
The series sting plus 24 shots for 14 beats. Shots inside a beat stay in one place (wide -> close), so the picture changes
about every 3 s without the story jumping. Close-ups are the same rigs at scale 2+ with the feet below the frame (y > 1).
Axis: Bali is always on the right facing left (flip); Vamana, Shukracharya and Vishnu are on the left facing right.
Run:  python3 episodes/S03E02-bali-three-steps/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S03E02-bali-three-steps'
src = open(f'{ep}/02-script.md').read()

def beats(section):
    out = {}
    for line in section.split('\n'):
        m = re.match(r'^\| (\d+)[^|]*\| (.*?) \|', line)
        if m: out[int(m.group(1))] = m.group(2).strip().replace('*', '')
    return out
EN = beats(src.split('## English')[1].split('**Word count')[0])
HI = beats(src.split('## हिंदी')[1].split('**Word count')[0])
assert len(EN) == 14 and len(HI) == 14, (len(EN), len(HI))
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
         'onScreenText': {'en': 'CHIRANJEEVI II', 'hi': 'चिरंजीवी II', 'style': 'stamp-gold'}, 'cues': [],
         'sfx': [{'id': 'temple-bells', 'at': 0, 'volume': 0.6}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.8}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Series sting for S03 Chiranjeevi, reused every episode: the border closes, an undying lamp lands, numbered II.'}


YG, IS, AC, HS = 'mahendra-ashram', 'indra-sabha', 'amaravati-court', 'heaven-sky'   # library: altar x 0.5, feet 0.84 / throne 0.60 + floor 0.86 / 0.86 / no ground
SU, PC = 'sutala', 'parchment-card'      # NEW: Sutala, a jewelled underworld palace lit by lamps; feet expected 0.86
GOLD, SAFF, FIRE = '#E8B53A', '#F2A541', '#E07A2E'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
sparks = lambda n=16: {'type': 'sparks', 'n': n}
embers = lambda n=16: {'type': 'embers', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
B = lambda pose, x, y, sc, **kw: C('bali', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
VM = lambda pose, x, y, sc, **kw: C('vamana', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
SK = lambda pose, x, y, sc, **kw: C('shukracharya', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
fire = glow(0.5, 0.7, 0.18, FIRE)

scenes = [sting,
 # 1 hook
 S('s01', 1, YG, light='dawn', narr=N(1), fx=[fire, embers(10)], chars=[VM('standing', 0.26, 0.84, 0.42, expression='calm'), B('standing', 0.7, 0.84, 1.0, expression='smile')], cam=zoom(1.0, 1.06, [0.5, 0.5]),
   cues=[cut('lost', 'खो', 's01b')], sfx=[snd('gong-soft', at=0, vol=0.5)], notes='A tiny boy with an umbrella before a tall king, at the fire altar. Thumbnail candidate.'),
 S('s01b', 1, HS, variant='night', light='divine', fx=[stars(40), rays(0.5, 0.4)], props=[P('trivikrama-step', 0.5, 0.42, 1.5, 'glint')], cam=zoom(1.06, 1.0, move='slow-zoom-out'),
   sfx=[snd('drum-boom-deep', at=0, vol=0.6)], transition='dissolve', notes='Where it goes: a giant foot of light crossing the stars.'),
 # 2 Bali, the generous king
 S('s02', 2, IS, light='divine', narr=N(2), fx=[dust(8)], chars=[B('enthroned', 0.5, 0.60, 0.9, flip=False, expression='smile')], text=tag('Bali', 'बलि', 'an asura king', 'असुर राजा'),
   cam=zoom(1.0, 1.05, [0.5, 0.45]), cues=[cut('gave', 'माँगता', 's02b')], sfx=[snd('temple-bells', at=0, vol=0.4)], notes="On Indra's own throne: he has won the three worlds. Bhag. 8.15.33."),
 S('s02b', 2, AC, light='dawn', chars=[B('giving', 0.74, 0.86, 1.0, expression='smile')], props=[P('alms-line', 0.32, 0.8, 1.1, 'still'), P('coins', 0.56, 0.8, 0.4, 'scatter')], cam=zoom(1.0, 1.04),
   sfx=[snd('coins-spill', at=0.3, vol=0.5)], notes='Giving to all who ask (Valmiki 1.28.6): a line of people, gold in his hands. Never a monster.'),
 # 3 the boy at the yagna
 S('s03', 3, YG, light='dawn', narr=N(3), fx=[fire, embers(10)], chars=[VM('walking', 0.3, 0.84, 0.48, action='step-forward', expression='calm'), B('standing', 0.76, 0.84, 0.95, expression='calm')], text=title('The yagna', 'यज्ञ'),
   cam=zoom(1.0, 1.05, [0.45, 0.55]), cues=[title_in('yagna', 'यज्ञ'), cut('three', 'तीन', 's03b')], sfx=[snd('temple-bells', at=0.1, vol=0.35)], notes='The boy with umbrella, staff and water-pot walks in, shining. Bhag. 8.18.23-25.'),
 S('s03b', 3, YG, light='dawn', fx=[fire], chars=[VM('asking', 0.46, 0.98, 2.4, expression='calm', speaking=True)], cam=zoom(1.0, 1.06, [0.46, 0.4]),
   notes='Close: three fingers raised. "Three steps, measured by my own feet." 8.19.16.'),
 # 4 "Only three steps?"
 S('s04', 4, YG, light='dawn', narr=N(4), fx=[fire], chars=[VM('standing', 0.28, 0.84, 0.48, expression='calm'), B('arms-wide', 0.7, 1.1, 1.65, expression='smile', speaking=True)], cam=zoom(1.0, 1.05, [0.6, 0.4]),
   cues=[cut('yes', 'हाँ', 's04b')], sfx=[snd('gong-soft', at=0, vol=0.35)], notes='Bali smiling, arms wide: ask for more! 8.19.18-20.'),
 S('s04b', 4, YG, light='dawn', fx=[fire, sparks(8)], chars=[B('pouring-water', 0.56, 1.1, 1.65, expression='calm')], cam=zoom(1.0, 1.06, [0.55, 0.45]),
   sfx=[snd('temple-bells', at=0, vol=0.35)], notes='He lifts the water-pot to seal the gift. 8.19.28.'),
 # 5 the guru's warning
 S('s05', 5, YG, light='dusk', narr=N(5), fx=[fire], chars=[SK('warning', 0.3, 1.1, 1.65, expression='worried'), B('standing', 0.72, 1.1, 1.65, expression='calm')], text=tag('Shukracharya', 'शुक्राचार्य', "Bali's guru", 'बलि के गुरु'),
   cam=zoom(1.0, 1.05, [0.5, 0.4]), cues=[cut('Vishnu', 'विष्णु', 's05b')], sfx=[snd('heartbeat', at=0, vol=0.4)], music=0.6, notes='The old guru stops him, urgent. A worried teacher, not a villain. 8.19.29-30.'),
 S('s05b', 5, YG, light='dusk', fx=[fire], chars=[SK('warning', 0.46, 1.4, 2.6, expression='worried', speaking=True)], cam=zoom(1.0, 1.08, [0.46, 0.36], 'push-in-fast'),
   music=0.6, notes='Close: "This boy is Vishnu himself." 8.19.30-35.'),
 # 6 a promise is a promise
 S('s06', 6, YG, light='fire', narr=N(6), fx=[fire, embers(12)], chars=[B('resolute', 0.54, 1.4, 2.6, expression='calm', speaking=True)], cam=zoom(1.0, 1.06, [0.54, 0.36]),
   cues=[cut('promise', 'वचन', 's06b')], music=0.8, notes='Close: calm, firm. 8.20.3-5.'),
 S('s06b', 6, YG, light='fire', fx=[fire, embers(12)], chars=[SK('warning', 0.3, 1.1, 1.65, expression='worried'), B('resolute', 0.72, 1.1, 1.65, expression='calm', speaking=True)], cam=zoom(1.0, 1.05, [0.6, 0.4]),
   sfx=[snd('drum-hit', at=0, vol=0.5)], music=0.8, notes='He turns from his guru: "I will not break it."'),
 # 7 the curse
 S('s07', 7, YG, variant='dusk', light='fire', narr=N(7), fx=[sparks(16)], chars=[SK('cursing', 0.46, 1.16, 1.8, action='raise-hand', expression='angry', speaking=True)], props=[P('shaap-stamp', 0.5, 0.2, 0.7, 'stamp-in')], text=stamp('CURSED', 'शाप'),
   cues=[{'onWord': W('cursed', 'शाप'), 'do': 'stamp-next', 'target': 'shaap-stamp'}], cam=zoom(1.0, 1.06, [0.5, 0.45], 'shake-then-zoom'), sfx=[snd('thunder-crack', at=0, vol=0.5), snd('stamp-thud', 'cursed', 'शाप', vol=0.8, off=0.1)], music=1.1, notes='8.20.14-15.'),
 # 8 the boy grows: two steps
 S('s08', 8, YG, light='divine', narr=N(8), fx=[glow(0.36, 0.6, 0.35, GOLD), rays(0.36, 0.5)], chars=[VM('standing', 0.36, 0.84, 0.9, expression='calm'), B('standing', 0.78, 0.84, 0.7, expression='awed')], cam=zoom(1.0, 0.9, [0.36, 0.5], 'slow-zoom-out'),
   cues=[cut('one', 'एक', 's08b'), cut('second', 'दूसरे', 's08c')], sfx=[snd('shimmer-descend', at=0, vol=0.5)], music=1.2, notes='He begins to grow; the camera pulls back as he fills the frame. 8.20.21.'),
 S('s08b', 8, HS, variant='dawn', light='divine', fx=[rays(0.5, 0.3)], props=[P('trivikrama', 0.5, 0.55, 1.7, 'still')], cam=zoom(0.06, -0.06, move='crane-up'),
   sfx=[snd('drum-boom-deep', at=0, vol=0.6)], music=1.2, notes='The giant form, Trivikrama, made of light and stars; one foot on the earth. 8.21.31.'),
 S('s08c', 8, HS, variant='night', light='divine', fx=[stars(50)], props=[P('trivikrama-step', 0.5, 0.36, 1.6, 'glint')], cam=zoom(1.0, 1.08),
   sfx=[snd('drum-boom-deep', at=0, vol=0.6)], music=1.2, transition='dissolve', notes='The second step, over the heavens. 8.20.34.'),
 # 9 nothing left
 S('s09', 9, HS, variant='night', light='divine', narr=N(9), fx=[stars(40), glow(0.5, 0.3, 0.4, GOLD)], props=[P('trivikrama', 0.5, 0.5, 1.7, 'still')], chars=[B('standing', 0.5, 0.86, 0.34, flip=False, expression='awed')],
   cam=zoom(1.0, 1.05, [0.5, 0.5]), music=0.5, notes='The giant form, gentle, looks down at tiny Bali. "Where do I put my third step?" 8.21.29.'),
 # 10 on my head
 S('s10', 10, YG, light='divine', narr=N(10), fx=[rays(0.5, 0.0, '#FFE6B0'), glow(0.5, 0.3, 0.3, GOLD)], chars=[B('kneeling-bowed', 0.56, 0.79, 1.5, expression='calm', speaking=True)], cam=zoom(1.0, 1.06, [0.5, 0.45]),
   sfx=[snd('temple-bells', at=0.2, vol=0.4)], music=0.4, notes='He kneels and bows his head; a soft light comes down toward him. He chose it. 8.22.2.'),
 # 11 Vishnu's words
 S('s11', 11, HS, light='divine', narr=N(11), fx=[rays(0.5, 0.3), glow(0.5, 0.4, 0.4, GOLD)], chars=[C('vishnu', 'blessing', 0.46, 1.4, 2.6, action='still', expression='smile', speaking=True)], cam=zoom(1.0, 1.06, [0.46, 0.36]),
   cues=[cut('everything', 'सब', 's11b')], sfx=[snd('shimmer-descend', at=0, vol=0.5)], music=0.8, notes='Vishnu in his own form, blessing, looking down at Bali. 8.22.33-35.'),
 S('s11b', 11, YG, light='divine', fx=[glow(0.5, 0.45, 0.3, GOLD)], chars=[B('kneeling-bowed', 0.56, 0.79, 1.5, expression='moved')], cam=zoom(1.0, 1.05), music=0.8, notes='Bali, looking up, moved.'),
 # 12 Sutala, and heaven one day
 S('s12', 12, SU, light='fire', narr=N(12), fx=[glow(0.5, 0.45, 0.4, SAFF), dust(8)], chars=[B('enthroned', 0.5, 0.62, 0.9, flip=False, expression='smile')], text=tag('Sutala', 'सुतल लोक', 'a kingdom of his own', 'उनका अपना राज्य'),
   cam=zoom(1.0, 1.05, [0.5, 0.45]), cues=[cut('heaven', 'स्वर्ग', 's12b')], sfx=[snd('temple-bells', at=0, vol=0.4)], notes='A jewelled realm under Vishnu\'s protection. 8.22.32-35.'),
 S('s12b', 12, HS, light='divine', fx=[rays(0.5, 0.4), stars(20)], props=[P('throne-icon', 0.5, 0.52, 1.1, 'glint')], cam=zoom(0.05, -0.05, move='crane-up'),
   sfx=[snd('shimmer-descend', at=0, vol=0.5)], music=1.1, transition='dissolve', notes="Heaven's throne, empty, waiting: Indra in the age of Savarni. 8.22.31."),
 # 13 waiting
 S('s13', 13, SU, light='fire', narr=N(13), fx=[glow(0.5, 0.4, 0.3, SAFF)], chars=[B('enthroned', 0.5, 0.78, 2.4, flip=False, expression='calm')], text=tag('Chiranjeevi', 'चिरंजीवी', 'one who never died', 'जो कभी नहीं मरे'),
   cam=zoom(1.0, 1.06, [0.5, 0.38]), music=1.0, transition='dissolve', notes='Close: Bali on his throne, looking up. Waiting.'),
 # 14 tease
 S('s14', 14, PC, type='prop-hero', narr=N(14), overlay='folk-art-border', props=[P('vibhishana-leaving', 0.5, 0.56, 1.5, 'still')], text=tag('Vibhishana', 'विभीषण', 'next episode', 'अगली कड़ी'), cam=zoom(1.0, 1.06),
   sfx=[snd('drum-boom-deep', at=0, vol=0.6)], transition='cut-to-black', notes="A rakshasa's silhouette walking away from a dark palace toward a light. (S03E03, to research.)"),
]

have = lambda kind, i: os.path.exists(f'{root}/assets/{kind}/{i}.svg')
poses, bgs, prs, ovs = {}, [], [], []
for s in scenes:
    for c in s['characters']: poses.setdefault(c['id'], {})[c['pose']] = 'library' if have(f"characters/{c['id']}", c['pose']) else 'new'
    if s['background'] not in bgs: bgs.append(s['background'])
    for p in s['props']:
        if p['id'] == 'shaap-stamp': continue
        if p['id'] not in prs: prs.append(p['id'])
    if s.get('overlay') and s['overlay'] not in ovs: ovs.append(s['overlay'])
st = lambda kind, i: {'id': i, 'status': 'library' if have(kind, i) else 'new'}
TITLE = {'en': 'The King Who Gave Away Three Steps', 'hi': 'वो राजा, जिसने तीन पग दान दिए'}
doc = {
 'id': 'S03E02', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Bhagavata Purana, Book 8', 'hi': 'भागवत पुराण, स्कंध 8'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's01', 'at': 0.5, 'series': {'en': 'Chiranjeevi · Episode 2', 'hi': 'चिरंजीवी · भाग 2'},
   'title': TITLE, 'titleLines': {'en': ['Three Steps', 'of Land'], 'hi': ['तीन पग', 'ज़मीन']}},
 'scenes': scenes,
 'assets': {'characters': [{'id': i, 'status': 'library' if all(v == 'library' for v in p.values()) else 'new', 'poses': p} for i, p in poses.items()],
            'backgrounds': [st('backgrounds', i) for i in bgs], 'props': [st('props', i) for i in prs] + [{'id': 'shaap-stamp', 'status': 'library'}],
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
for b in range(1, 15):
    if b not in parent or parent[b]['narration'] != N(b): errs.append((b, 'narration not verbatim'))
print('errors:', errs)
json.dump(doc, open(f'{ep}/03-scenes.json', 'w'), ensure_ascii=False, indent=2); open(f'{ep}/03-scenes.json', 'a').write('\n')
print('scenes', len(scenes), '| new:', {k: [x['id'] + (':' + ','.join(p for p, v in x['poses'].items() if v == 'new') if 'poses' in x else '') for x in v if x['status'] == 'new'] for k, v in doc['assets'].items()})
