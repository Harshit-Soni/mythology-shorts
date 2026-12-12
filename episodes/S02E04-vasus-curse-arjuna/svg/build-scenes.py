"""S02E04 scene spec (Shraap S2E4: the Vasus curse Arjuna; Babruvahana's arrow; Ulupi's jewel). Narration is parsed from
02-script.md (never retyped). In Manipura the son stands left (facing right) and Arjuna right (flipped), so the arrow, which can
only fly right, goes from son to father; after the revival (s11) Arjuna blesses him from the left. Sensitivity: the fatal arrow is
a streak of light, no blood; Arjuna lies still only briefly; Shikhandi shown as a warrior, nothing about gender.
Run:  python3 episodes/S02E04-vasus-curse-arjuna/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S02E04-vasus-curse-arjuna'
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
         'onScreenText': {'en': 'CURSED IV', 'hi': 'शाप IV', 'style': 'stamp-gold', 'sub': {'en': 'SEASON 2', 'hi': 'सीज़न 2'}}, 'cues': [],
         'sfx': [{'id': 'drum-hit', 'at': 0, 'volume': 0.7}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.9}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Shraap series sting: CURSED IV / शाप IV, SEASON 2 / सीज़न 2 under it.'}

YB, SF, GP, RS, HS, KC = 'yamuna-bank', 'spring-forest', 'gopuram', 'red-sky-plain', 'heaven-sky', 'king-court'
# Ground: spring-forest feet 0.86; gopuram 0.86; red-sky-plain 0.80-0.82; yamuna-bank 0.84 (river 0.62-0.80); heaven-sky none;
# king-court standing on the step 0.88.
GOLD, FIRE, BLUE, AQUA, NAGA, HELL = '#E8B53A', '#E07A2E', '#9CC8FF', '#B8F0FF', '#7FE0B0', '#8A1C1C'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
AR = lambda pose, x, y, sc, **kw: C('arjuna', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
BA = lambda pose, x, y, sc, **kw: C('babruvahana', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
UL = lambda pose, x, y, sc, **kw: C('ulupi', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
BH = lambda pose, x, y, sc, **kw: C('bhishma', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
GA = lambda pose, x, y, sc, **kw: C('ganga', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
def stampcue(en, hi): return {'onWord': W(en, hi), 'do': 'stamp-next', 'target': 'shaap-stamp'}
STAMP = lambda y=0.24, sc=0.7: P('shaap-stamp', 0.5, y, sc, 'stamp-in')

scenes = [sting,
 # 1 hook: the son's arrow; Arjuna falls; the wife who planned it
 S('s01', 1, SF, variant='dusk', light='dusk', narr=N(1), fx=[dust(10), glow(0.38, 0.45, 0.18, GOLD)],
   chars=[BA('drawing-bow', 0.34, 0.86, 1.05)], props=[P('glowing-arrow', 0.62, 0.44, 0.7, 'fly-right')],
   cam=zoom(1.0, 1.08, [0.55, 0.45]), cues=[cut('shot', 'गिरा', 's01b'), cut('wife', 'पत्नी', 's01c')],
   sfx=[snd('drum-hit', at=0, vol=0.5)], music=0.8, notes='Hook: a young king looses an arrow of light (14.78.33). NEW character.'),
 S('s01b', 1, SF, variant='dusk', light='dusk', fx=[dust(8), glow(0.46, 0.42, 0.16, GOLD)], chars=[AR('struck', 0.54, 0.90, 1.2, action='fall', flip=True)],
   cam=zoom(1.0, 1.05, [0.54, 0.45]), sfx=[snd('stamp-thud', at=0.1, vol=0.5)], notes='Arjuna struck, a gold light at his chest, falling back (no blood). NEW pose. Thumbnail.'),
 S('s01c', 1, SF, variant='dusk', light='divine', fx=[glow(0.5, 0.55, 0.26, NAGA)], chars=[UL('holding-jewel', 0.5, 0.88, 1.1)],
   cam=zoom(1.0, 1.04, [0.5, 0.45]), sfx=[snd('shimmer-descend', at=0, vol=0.4)], notes='Ulupi, calm, a glowing jewel in her hands: she planned it, to save him. NEW character.'),
 # 2 the horse leads him to Manipura; the young king
 S('s02', 2, GP, variant='dawn', light='dawn', narr=N(2), fx=[dust(8)], props=[P('yajna-horse', 0.42, 0.78, 0.9, 'slide-right')], chars=[AR('standing-bow', 0.18, 0.86, 0.85)],
   cam=zoom(1.0, 1.04), cues=[cut('young', 'युवा', 's02b')], notes='The sacrificial horse, gold cloth on its back, walks into a southern city; Arjuna behind (14.77.46). NEW prop.'),
 S('s02b', 2, GP, variant='dawn', light='dawn', fx=[dust(6)], chars=[BA('standing', 0.5, 0.96, 1.4, flip=True)],
   text=tag('Babruvahana', 'बभ्रुवाहन', 'Mahabharata, Ashvamedhika Parva', 'महाभारत, आश्वमेधिक पर्व'), cam=zoom(1.0, 1.04, [0.5, 0.4]),
   notes='The young king of Manipura, Arjuna\'s son. NEW character.'),
 # 3 the welcome refused
 S('s03', 3, SF, variant='dawn', light='dawn', narr=N(3), fx=[dust(6)], chars=[BA('greeting-gifts', 0.30, 0.86, 0.95), AR('standing-bow', 0.72, 0.86, 0.95, flip=True)],
   cam=zoom(1.0, 1.04), cues=[cut('angry', 'क्रोधित', 's03b')], notes='The son, head bowed, a tray of gifts; his father faces him (14.78.1). NEW pose.'),
 S('s03b', 3, SF, variant='dawn', light='fire', fx=[glow(0.58, 0.45, 0.2, FIRE)], chars=[AR('pointing', 0.58, 1.0, 1.45, flip=True, expression='angry', speaking=True)],
   cam=zoom(1.0, 1.06, [0.58, 0.42], move='push-in-fast'), sfx=[snd('drum-hit', at=0, vol=0.5)], notes='Close: Arjuna, frowning, pointing: "Why didn\'t you fight?" (14.78.3-7). NEW pose.'),
 # 4 Ulupi rises from the earth
 S('s04', 4, SF, variant='dawn', light='divine', narr=N(4), fx=[glow(0.5, 0.80, 0.30, NAGA), rays(0.5, 0.85, '#CFFFE6')], chars=[UL('rising', 0.5, 0.88, 1.1, speaking=True)],
   text=tag('Ulupi', 'उलूपी', 'a serpent princess', 'नागकन्या'), cam=zoom(1.0, 1.05, [0.5, 0.5]), cues=[cut('Fight', 'युद्ध', 's04b')],
   sfx=[snd('shimmer-descend', at=0, vol=0.5)], notes='Ulupi rising through the earth in a green-gold glow, serpent crown (14.78.8-12). NEW pose.'),
 S('s04b', 4, SF, variant='dawn', light='dawn', fx=[dust(4)], chars=[BA('standing', 0.5, 1.0, 1.45, expression='resolute')],
   cam=zoom(1.0, 1.04, [0.5, 0.4]), notes='Close: the son lifts his head; he will fight (14.78.13).'),
 # 5 the duel, the arrow, the fall
 S('s05', 5, SF, variant='dusk', light='dusk', narr=N(5), fx=[dust(12)], chars=[BA('drawing-bow', 0.26, 0.86, 0.9), AR('drawing-bow', 0.74, 0.86, 0.9, flip=True, expression='calm')],
   cam=zoom(1.0, 1.04), cues=[cut('until', 'फिर', 's05b'), cut('heart', 'हृदय', 's05c')], sfx=[snd('drum-hit', at=0, vol=0.4)],
   notes='Father and son draw on each other, both pleased (14.78.20).'),
 S('s05b', 5, SF, variant='dusk', light='dusk', fx=[dust(8)], chars=[BA('drawing-bow', 0.22, 0.86, 0.9)], props=[P('glowing-arrow', 0.55, 0.48, 0.8, 'fly-right')],
   cam=zoom(1.0, 1.06, [0.45, 0.48]), notes='The arrow of light leaves the son\'s bow (14.78.33).'),
 S('s05c', 5, SF, variant='dusk', light='dusk', fx=[glow(0.54, 0.42, 0.18, GOLD)], chars=[AR('struck', 0.54, 0.90, 1.2, action='fall', flip=True)],
   cam=zoom(1.0, 1.05, [0.54, 0.45]), sfx=[snd('stamp-thud', at=0.1, vol=0.5)], music=0.4, notes='Struck in the chest, a burst of gold light; he falls (14.78.34-35).'),
 # 6 the son's grief
 S('s06', 6, SF, variant='dusk', light='dusk', narr=N(6), fx=[dust(4)], chars=[BA('kneeling-weeping', 0.30, 0.86, 0.95, speaking=True), AR('lying', 0.64, 0.86, 0.85, flip=True)],
   cam=zoom(1.0, 1.04, [0.45, 0.6]), music=0.4, notes='The son on his knees, bow dropped, beside his fallen father (14.80.2-8). NEW poses.'),
 # 7 the jewel
 S('s07', 7, SF, variant='dusk', light='divine', narr=N(7), fx=[glow(0.5, 0.5, 0.24, NAGA)], chars=[UL('holding-jewel', 0.5, 0.88, 1.1)],
   cam=zoom(1.0, 1.05, [0.5, 0.45]), cues=[cut('chest', 'सीने', 's07b')], sfx=[snd('shimmer-descend', at=0, vol=0.5)],
   notes='Ulupi brings the life-giving jewel (14.81.2, 9).'),
 S('s07b', 7, SF, variant='dawn', light='divine', fx=[glow(0.56, 0.70, 0.2, NAGA), rays(0.56, 0.70, '#CFFFE6')], chars=[AR('sitting-up', 0.56, 0.86, 1.0, flip=True)], props=[P('naga-mani', 0.56, 0.70, 0.35, 'glint')],
   cam=zoom(1.0, 1.04, [0.56, 0.6]), sfx=[snd('temple-bells', at=0, vol=0.4)], notes='The jewel on his chest; he sits up as if from sleep (14.81.11-12). NEW pose and prop.'),
 # 8 why: Bhishma brought down from behind another warrior
 S('s08', 8, SF, variant='dawn', light='dawn', narr=N(8), fx=[dust(4)], chars=[UL('speaking', 0.30, 0.88, 1.0), AR('sitting-up', 0.70, 0.86, 0.9, flip=True)],
   cam=zoom(1.0, 1.04), cues=[cut('war', 'युद्ध', 's08b')], transition='memory-ripple', notes='Ulupi tells him why (14.82.6).'),
 S('s08b', 8, RS, variant='dusk', light='fire', fx=[dust(14), glow(0.5, 0.5, 0.2, FIRE)],
   chars=[AR('drawing-bow', 0.20, 0.82, 0.8), C('shikhandi', 'standing-bow', 0.42, 0.82, 0.85, action='still'), BH('bow-still', 0.76, 0.81, 0.9, flip=True)],
   text=tag('Bhishma', 'भीष्म'), cam=zoom(1.0, 1.04, [0.5, 0.5]), sfx=[snd('war-drums', at=0, vol=0.3)], transition='memory-ripple',
   notes='Flashback: old Bhishma, bow lowered, won\'t fight the warrior in front; Arjuna shoots from behind him (14.82.8-9; 6.114.55-60).'),
 # 9 the Vasus curse him; Ganga agrees
 S('s09', 9, YB, variant='night', light='night', narr=N(9), fx=[stars(20), glow(0.5, 0.38, 0.26, GOLD)], props=[P('vasu-lights', 0.5, 0.40, 1.0, 'idle'), STAMP(0.20)],
   text=stamp('CURSED', 'शाप'), cam=zoom(1.0, 1.04), cues=[stampcue('cursed', 'शाप'), cut('Ganga', 'गंगा', 's09b')], sfx=[snd('stamp-thud', 'cursed', 'शाप', vol=0.9)],
   notes="Bhishma's brothers, the eight lights (S02E03), over the Ganga at night: the curse (14.82.12-15)."),
 S('s09b', 9, YB, variant='night', light='night', fx=[stars(12), glow(0.5, 0.45, 0.25, AQUA)], chars=[GA('rising', 0.5, 0.96, 1.4, flip=True, speaking=True)],
   text=tag('Ganga', 'गंगा', "Bhishma's mother", 'भीष्म की माँ'), cam=zoom(1.0, 1.04, [0.5, 0.4]), notes='Ganga, grave: "So be it" (14.82.15).'),
 # 10 hell, unless: the son's arrow is the way out
 S('s10', 10, HS, variant='night', light='night', narr=N(10), fx=[stars(10), glow(0.5, 0.76, 0.36, HELL)], props=[P('vasu-lights', 0.5, 0.36, 0.8, 'idle')],
   cam=zoom(1.0, 1.04, move='slow-zoom-out'), cues=[cut('way', 'रास्ता', 's10b')], music=0.6,
   notes='A dark red glow below: the hell the curse meant (14.82.10).'),
 S('s10b', 10, HS, variant='dawn', light='divine', fx=[rays(0.5, 0.45), glow(0.5, 0.45, 0.25, GOLD)], props=[P('glowing-arrow', 0.5, 0.48, 0.9, 'ascend')],
   cam=zoom(1.0, 1.05), sfx=[snd('temple-bells', at=0, vol=0.4)], notes="The son's arrow again, now rising gold: the way out (14.82.18-19)."),
 # 11 "a son is your own self"
 S('s11', 11, SF, variant='dawn', light='dawn', narr=N(11), fx=[dust(6), glow(0.5, 0.5, 0.22, GOLD)],
   chars=[UL('speaking', 0.20, 0.88, 0.9, speaking=True), AR('blessing', 0.48, 0.86, 0.95), BA('bowing', 0.76, 0.86, 0.9, flip=True)],
   cam=zoom(1.0, 1.04, [0.5, 0.5]), music=0.9, notes='Arjuna, risen, a hand on his son\'s head; the son bows; Ulupi beside them (14.81.13-16; 14.82.20-21).'),
 # 12 tease: Yayati
 S('s12', 12, KC, variant='dusk', light='dusk', narr=N(12), fx=[dust(6)], chars=[C('yayati', 'old-reaching', 0.5, 0.88, 1.0, action='still')],
   text=tag('King Yayati', 'राजा ययाति', 'next, on Shraap', 'आगे, शाप में'), cam=zoom(1.0, 1.06, [0.5, 0.5]), sfx=[snd('drum-boom-deep', 'king', 'राजा', vol=0.6)],
   transition='cut-to-black', notes='Tease: King Yayati, suddenly old, a hand out (Adi 1.78.30-40). NEW character.'),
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
TITLE = {'en': 'The Son Who Shot Arjuna', 'hi': 'बेटे ने ही अर्जुन को गिराया'}
doc = {
 'id': 'S02E04', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Mahabharata (Ashvamedhika Parva)', 'hi': 'महाभारत (आश्वमेधिक पर्व)'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's01b', 'at': 0.3, 'series': {'en': 'Shraap · Season 2 · Episode 4', 'hi': 'शाप · सीज़न 2 · भाग 4'},
   'title': TITLE, 'titleLines': {'en': ['His Own Son', 'Shot Him.'], 'hi': ['अपने ही बेटे', 'का बाण']}},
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
