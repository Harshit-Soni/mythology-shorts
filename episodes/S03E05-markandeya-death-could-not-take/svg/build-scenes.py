"""S03E05 scene spec. Narration is parsed from 02-script.md (never retyped; markdown *italics* stripped).
The series sting plus shots for 13 beats. Shots inside a beat stay in one place (wide -> close), so the picture changes
about every 3 s without the story jumping. Close-ups are the same rigs at scale 2+ with the feet below the frame (y > 1).
Axis: Markandeya (boy and sage) is always on the left facing right; whoever he faces (the linga, Yama, Shiva,
Yudhishthira, Krishna) is on the right, mirrored to face left. Beats 2-7 are the temple tradition (framed by a source tag on s02,
closed in beat 8); beats 8-11 the Mahabharata; beat 12 the Bhagavata. Violence symbolic: Yama is thrown back in light, then restored.
Run:  python3 episodes/S03E05-markandeya-death-could-not-take/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S03E05-markandeya-death-could-not-take'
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
         'onScreenText': {'en': 'CHIRANJEEVI V', 'hi': 'चिरंजीवी V', 'style': 'stamp-gold'}, 'cues': [],
         'sfx': [{'id': 'temple-bells', 'at': 0, 'volume': 0.6}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.8}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Series sting for S03 Chiranjeevi, reused every episode: the border closes, an undying lamp lands, numbered V.'}



SS, GP, PO, HM, HS, FH = 'shiva-shrine', 'gopuram', 'pralaya-ocean', 'hermitage', 'heaven-sky', 'forest-hunt'
# NEW backgrounds: shiva-shrine (stone shrine, floor ~0.84, linga as a prop), gopuram (temple tower at dusk, feet ~0.86),
# pralaya-ocean (one endless dark sea; no ground, the water line ~0.62). Library: hermitage feet 0.76-0.80; forest-hunt 0.86; heaven-sky no ground
GOLD, SAFF, FIRE, BLUE = '#E8B53A', '#F2A541', '#E07A2E', '#9CC8FF'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
sparks = lambda n=16: {'type': 'sparks', 'n': n}
embers = lambda n=16: {'type': 'embers', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
MK = lambda pose, x, y, sc, **kw: C('markandeya', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
YM = lambda pose, x, y, sc, **kw: C('yama', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
SV = lambda pose, x, y, sc, **kw: C('shiva', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
LINGA = lambda x=0.64, y=0.70, sc=0.8, **kw: P('shiva-linga', x, y, sc, 'still', **kw)
TRAD = tag('Temple tradition', 'मंदिर-परंपरा', 'Thirukkadavoor, Tamil Nadu', 'तिरुक्कडवूर, तमिलनाडु')

scenes = [sting,
 # 1 hook: Death looms over a boy hugging a linga; then light bursts from the linga
 S('s01', 1, SS, light='night', narr=N(1), fx=[embers(8)], chars=[MK('boy-hugging', 0.4, 0.84, 0.95, expression='afraid'), YM('casting-noose', 0.8, 0.86, 1.1, expression='stern')], props=[LINGA(0.6, 0.72, 0.75)],
   cam=zoom(1.0, 1.06, [0.55, 0.5]), cues=[cut('lost', 'हार', 's01b')], sfx=[snd('drum-boom-deep', at=0, vol=0.5)], music=1.1,
   notes='Hook: the god of death looms over a boy clinging to a Shiva linga. Thumbnail candidate.'),
 S('s01b', 1, SS, light='divine', type='prop-hero', fx=[rays(0.5, 0.55, '#CFE3FF'), glow(0.5, 0.6, 0.45, '#CFE3FF')], props=[LINGA(0.5, 0.66, 1.1)], cam=zoom(1.0, 1.08, [0.5, 0.6]),
   sfx=[snd('shimmer-descend', at=0, vol=0.5)], transition='flash-white', notes='Light bursts from the linga.'),
 # 2 the frame: temple tradition; Mrikandu prays
 S('s02', 2, GP, variant='dusk', light='dusk', narr=N(2), fx=[dust(8)], text=TRAD, cam=zoom(1.0, 1.05, [0.5, 0.4]),
   cues=[cut('Mrikandu', 'मृकण्डु', 's02b')], sfx=[snd('temple-bells', at=0, vol=0.5)], notes='The frame: a Dravidian temple tower at dusk, with a source tag. (Shulman; Tevaram.)'),
 S('s02b', 2, HM, light='dawn', fx=[dust(6)], chars=[C('mrikandu', 'praying', 0.4, 0.79, 0.95, action='still', expression='calm')], text=tag('Mrikandu', 'मृकण्डु', 'a sage', 'एक ऋषि'),
   cam=zoom(1.0, 1.05), notes='The sage Mrikandu, palms joined, praying for a son.'),
 # 3 the choice
 S('s03', 3, HS, light='divine', narr=N(3), fx=[rays(0.72, 0.3)], chars=[C('mrikandu', 'praying', 0.28, 0.9, 0.9, action='still', expression='calm'), SV('blessing', 0.72, 0.9, 1.0, expression='calm', speaking=True)],
   text=tag('Shiva', 'शिव'), cam=zoom(1.0, 1.04), cues=[cut('chose', 'चुना', 's03b')], sfx=[snd('gong-soft', at=0, vol=0.4)], notes='Shiva appears and offers the choice.'),
 S('s03b', 3, HS, light='divine', type='prop-hero', fx=[glow(0.62, 0.4, 0.3, GOLD)], props=[P('choice-paths', 0.5, 0.48, 1.3, 'still')], cam=zoom(1.0, 1.06, [0.6, 0.45]),
   notes='Two paths of light: a long dim one, and a short bright one he chooses.'),
 # 4 the boy; his last day
 S('s04', 4, HM, light='dawn', narr=N(4), fx=[dust(6)], chars=[MK('boy-standing', 0.42, 0.80, 0.8, expression='calm')], text=tag('Markandeya', 'मार्कण्डेय'), cam=zoom(1.0, 1.05),
   cues=[cut('truth', 'सच', 's04b')], notes='The boy, in bark cloth, devoted to Shiva.'),
 S('s04b', 4, SS, light='fire', fx=[embers(10)], chars=[MK('boy-praying', 0.38, 0.84, 0.85, expression='calm')], props=[LINGA()], cam=zoom(1.0, 1.05, [0.5, 0.55]),
   sfx=[snd('temple-bells', at=0, vol=0.3)], notes='He sits before the linga to pray on his last day.'),
 # 5 Death comes
 S('s05', 5, SS, variant='night', light='night', narr=N(5), fx=[glow(0.4, 0.62, 0.3, GOLD)], chars=[MK('boy-praying', 0.36, 0.84, 0.85, expression='calm')], props=[LINGA(), P('yamaduta-shadows', 0.8, 0.6, 0.9, 'still')],
   cam=zoom(1.0, 1.04), cues=[cut('Yama', 'यमराज', 's05b')], sfx=[snd('heartbeat', at=0, vol=0.4)], music=0.6,
   notes="Death's messengers, dark shapes, held back at the edge of his glow."),
 S('s05b', 5, SS, variant='night', light='night', fx=[embers(10)], chars=[YM('casting-noose', 0.62, 0.86, 1.15, expression='stern')], props=[P('yama-buffalo', 0.74, 0.74, 1.25, 'still')],
   text=tag('Yama', 'यमराज', 'the god of death', 'मृत्यु के देवता'), cam=zoom(1.0, 1.06, [0.6, 0.45]), sfx=[snd('drum-boom-deep', at=0, vol=0.6)],
   notes='Yama himself, with his buffalo, throwing the noose. A god doing his duty, not a monster.'),
 # 6 the noose catches both
 S('s06', 6, SS, variant='night', light='night', narr=N(6), fx=[sparks(10)], chars=[MK('boy-hugging', 0.38, 0.9, 1.2, expression='afraid')], props=[LINGA(0.62, 0.62, 1.0), P('noose-loop', 0.52, 0.56, 1.35, 'still')],
   cam=zoom(1.0, 1.06, [0.55, 0.55], 'shake-then-zoom'), sfx=[snd('thunder-crack', at=0, vol=0.4)], notes='Close: the boy hugging the linga; the noose loops around both.'),
 # 7 Shiva; forever sixteen; Yama revived
 S('s07', 7, SS, light='divine', narr=N(7), fx=[rays(0.55, 0.5, '#CFE3FF'), sparks(16)], chars=[SV('emerging', 0.52, 0.80, 1.2, expression='fierce'), YM('thrown-back', 0.8, 0.86, 1.0, expression='shocked')], props=[LINGA(0.5, 0.74, 0.8)],
   cam=zoom(1.0, 1.06, move='shake-then-zoom'), cues=[cut('sixteen', 'सोलह', 's07b'), cut('Yama', 'यमराज', 's07c')], sfx=[snd('thunder-crack', at=0, vol=0.6)], music=1.3,
   notes='Shiva rises from the linga in light, trident raised; Yama is thrown back. No blood. (Kalantaka.)'),
 S('s07b', 7, SS, light='divine', fx=[glow(0.46, 0.55, 0.35, GOLD)], chars=[MK('boy-standing', 0.46, 1.25, 2.2, expression='calm')], cam=zoom(1.0, 1.05, [0.46, 0.4]),
   notes='The boy, glowing: sixteen forever.'),
 S('s07c', 7, HS, light='divine', fx=[rays(0.5, 0.3)], chars=[YM('rising', 0.6, 0.9, 1.0, expression='calm')], cam=zoom(1.0, 1.04), transition='dissolve',
   notes="At the gods' plea, Yama rises again, restored."),
 # 8 the Mahabharata: the ancient sage
 S('s08', 8, FH, light='dawn', narr=N(8), fx=[dust(8)], chars=[MK('sage-speaking', 0.34, 0.86, 1.0, expression='calm'), C('yudhishthira', 'answering', 0.72, 0.86, 0.95, flip=True, action='still', expression='calm')],
   text=tag('Mahabharata', 'महाभारत', 'Vana Parva', 'वन पर्व'), cam=zoom(1.0, 1.04), cues=[cut('ancient', 'हज़ारों', 's08b')], sfx=[snd('gong-soft', at=0, vol=0.4)], transition='dissolve',
   notes="The Pandavas' forest camp: the ancient sage arrives. MBh CE 3.180.39-40."),
 S('s08b', 8, FH, light='dawn', chars=[MK('sage-speaking', 0.46, 1.35, 2.4, expression='calm')], text=tag('Markandeya', 'मार्कण्डेय', 'thousands of years old', 'हज़ारों बरस पुराने'),
   cam=zoom(1.0, 1.05, [0.46, 0.36]), notes='Close: the same Markandeya, ancient, white-bearded.'),
 # 9 the end of the world
 S('s09', 9, FH, light='dusk', narr=N(9), chars=[MK('sage-speaking', 0.34, 0.86, 1.0, expression='calm', speaking=True), C('yudhishthira', 'answering', 0.72, 0.86, 0.95, flip=True, action='still', expression='calm')],
   cam=zoom(1.0, 1.04), cues=[cut('ocean', 'सागर', 's09b')], notes='He tells Yudhishthira. 3.186.1-12.'),
 S('s09b', 9, PO, variant='night', light='moon', fx=[stars(10)], chars=[MK('sage-adrift', 0.46, 0.80, 0.6, shadow=False)], frontLayer=True, cam=zoom(1.0, 0.95, move='slow-zoom-out'), sfx=[snd('wind-desolate', at=0, vol=0.5)], music=0.5,
   notes='One endless ocean; he alone, adrift. 3.186.77-80.'),
 # 10 the banyan, the child, the world inside
 S('s10', 10, PO, variant='dusk', light='dusk', narr=N(10), fx=[glow(0.62, 0.42, 0.25, BLUE)], props=[P('banyan-on-water', 0.6, 0.48, 1.6, 'still')], chars=[MK('sage-adrift', 0.2, 0.80, 0.5, shadow=False)], frontLayer=True,
   cam=zoom(1.0, 1.05, [0.6, 0.45]), cues=[cut('child', 'बालक', 's10b'), {**cut('inside', 'भीतर', 's10c'), 'nth': {'en': 2, 'hi': 2}}], sfx=[snd('shimmer-descend', at=0, vol=0.4)],
   notes='A great banyan on the water. 3.186.81.'),
 S('s10b', 10, PO, variant='dusk', light='divine', fx=[glow(0.5, 0.5, 0.35, BLUE), rays(0.5, 0.4)], chars=[C('bala-krishna', 'seated-couch', 0.5, 0.86, 1.6, action='still', expression='smile', speaking=True)],
   cam=zoom(1.0, 1.05, [0.5, 0.5]), notes='Close: the child seated on a couch on the branch, flax-blue, lotus-eyed: "You\'re tired. Rest inside me." 3.186.82-89 (not on a leaf).'),
 S('s10c', 10, HS, light='divine', type='prop-hero', fx=[glow(0.5, 0.45, 0.4, GOLD), stars(20)], props=[P('world-within', 0.5, 0.45, 1.4, 'circle')], cam=zoom(1.0, 1.08, [0.5, 0.45]),
   sfx=[snd('shimmer-descend', at=0, vol=0.4)], music=1.2, notes='Inside the child: the whole earth, rivers and cities. 3.186.92-93.'),
 # 11 that child was Krishna
 S('s11', 11, FH, light='dawn', narr=N(11), chars=[MK('sage-speaking', 0.3, 0.86, 1.0, expression='calm', speaking=True), C('krishna', 'standing', 0.72, 0.86, 1.0, flip=True, action='still', expression='smile')],
   cam=zoom(1.0, 1.04), cues=[cut('boon', 'वर', 's11b')], notes='He points out Krishna, standing among them: "this Janardana, your kinsman". 3.187.50.'),
 S('s11b', 11, FH, light='dawn', chars=[MK('sage-speaking', 0.46, 1.35, 2.4, expression='calm', speaking=True)], cam=zoom(1.0, 1.05, [0.46, 0.36]),
   notes='Close: "By his boon, I have a long life, and I die only when I choose." 3.187.51.'),
 # 12 the Bhagavata: Shiva's boon
 S('s12', 12, HM, variant='dusk', light='divine', narr=N(12), fx=[rays(0.7, 0.3), glow(0.4, 0.55, 0.3, GOLD)], chars=[MK('sage-speaking', 0.32, 0.80, 0.95, expression='calm'), SV('blessing', 0.7, 0.80, 1.0, expression='calm')],
   text=tag('Bhagavata Purana', 'भागवत पुराण'), cam=zoom(1.0, 1.04), cues=[cut("That's", 'इसीलिए', 's12b')], sfx=[snd('temple-bells', at=0, vol=0.4)],
   notes='Shiva blesses the sage: no old age, no death, until this age ends. Bhagavata 12.10.36.'),
 S('s12b', 12, HM, variant='dusk', light='divine', fx=[glow(0.46, 0.5, 0.4, GOLD), stars(16)], chars=[MK('sage-speaking', 0.46, 1.35, 2.4, expression='calm')],
   text=tag('Chiranjeevi', 'चिरंजीवी', 'one who never died', 'जो कभी नहीं मरे'), cam=zoom(1.0, 1.05, [0.46, 0.4]), music=1.0, transition='dissolve', notes='Close, at peace. The series tag.'),
 # 13 tease
 S('s13', 13, 'red-sky-plain', variant='dusk', light='silhouette', narr=N(13), props=[P('kripa-silhouette', 0.5, 0.55, 1.3, 'still')], text=tag('Kripa', 'कृपाचार्य', 'next episode', 'अगली कड़ी'),
   cam=zoom(1.0, 1.06), sfx=[snd('drum-boom-deep', at=0, vol=0.6)], transition='cut-to-black', notes='A warrior-teacher with a bow, in silhouette. (S03E06; research first.)'),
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
TITLE = {'en': "The Boy Death Couldn't Take", 'hi': 'जिसे मृत्यु न ले सकी'}
doc = {
 'id': 'S03E05', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Temple tradition (Tamil Nadu) · Mahabharata, Vana Parva · Bhagavata Purana', 'hi': 'तमिलनाडु की मंदिर-परंपरा · महाभारत, वन पर्व · भागवत पुराण'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's01', 'at': 0.5, 'series': {'en': 'Chiranjeevi · Episode 5', 'hi': 'चिरंजीवी · भाग 5'},
   'title': TITLE, 'titleLines': {'en': ['Death Came for Him.', 'Death Lost.'], 'hi': ['मौत लेने आई,', 'और हार गई']}},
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
