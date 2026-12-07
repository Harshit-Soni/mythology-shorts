"""S02E01 scene spec (Shraap Season 2 opener). Narration is parsed from 02-script.md (never retyped; markdown *italics* stripped).
The series sting plus shots for 14 beats; the picture changes about every 3 s.
Axis: Ashwatthama is on the left facing right; whoever he faces (the Pandavas, Krishna) is on the right, mirrored.
Sensitivity: the raid (beat 7) is a shadow, tents and lamps going out; the unborn child (beat 10) is only a glow over the sleeping
mother; "pus and blood" is said, never shown. Krishna is calm and grave.
Run:  python3 episodes/S02E01-ashwatthama-cursed-to-wander/svg/build-scenes.py <repo root>
"""
import json, os, re, sys
root = sys.argv[1]
ep = f'{root}/episodes/S02E01-ashwatthama-cursed-to-wander'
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
# Shraap's sting (S1), relabelled for Season 2.
sting = {'id': 's00', 'beat': 0, 'type': 'title-card', 'background': 'parchment-card', 'characters': [],
         'props': [{'id': 'shaap-stamp', 'x': 0.44, 'y': 0.42, 'scale': 1.2, 'action': 'stamp-in'}], 'overlay': 'folk-art-border',
         'camera': {'move': 'static'}, 'narration': E, 'fixedDurationSec': 1.0,
         'onScreenText': {'en': 'SEASON 2', 'hi': 'सीज़न 2', 'style': 'stamp-gold'}, 'cues': [],
         'sfx': [{'id': 'drum-hit', 'at': 0, 'volume': 0.7}, {'id': 'stamp-thud', 'at': 0.15, 'volume': 0.9}],
         'transition': 'border-wipe', 'music': 0.6, 'notes': 'Shraap series sting (S1), now SEASON 2. Border closes in, stamp lands.'}

RS, YB, HP, HS, FH, BR, WC, PC = 'red-sky-plain', 'yamuna-bank', 'hastinapura-palace', 'heaven-sky', 'forest-hunt', 'banyan-road', 'war-camp', 'parchment-card'
# Library ground: red-sky-plain feet 0.80-0.82; yamuna-bank 0.84 (the Ganga bank here); hastinapura-palace 0.90; forest-hunt 0.86;
# banyan-road 0.84; heaven-sky no ground. New background: war-camp (the Pandava camp at night; expected feet ~0.86, measure at render).
GOLD, FIRE, BLUE, RED = '#E8B53A', '#E07A2E', '#9CC8FF', '#C8442E'
dust = lambda n=15: {'type': 'dust', 'n': n}
stars = lambda n=30: {'type': 'stars', 'n': n}
embers = lambda n=16: {'type': 'embers', 'n': n}
rays = lambda x, y, c='#FFE6B0': {'type': 'rays', 'x': x, 'y': y, 'color': c}
glow = lambda x, y, r, c: {'type': 'glow', 'x': x, 'y': y, 'r': r, 'color': c, 'pulse': True}
AS = lambda pose, x, y, sc, **kw: C('ashwatthama', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
DR = lambda pose, x, y, sc, **kw: C('drona', pose, x, y, sc, action=kw.pop('action', 'still'), **kw)
KR = lambda pose, x, y, sc, **kw: C('krishna', pose, x, y, sc, flip=kw.pop('flip', True), action=kw.pop('action', 'still'), **kw)
def stampcue(en, hi): return {'onWord': W(en, hi), 'do': 'stamp-next', 'target': 'shaap-stamp'}
STAMP = lambda y=0.24, sc=0.7: P('shaap-stamp', 0.5, y, sc, 'stamp-in')

scenes = [sting,
 # 1 hook: the popular picture, then the number
 S('s01', 1, RS, variant='night', light='night', narr=N(1), fx=[dust(18)], props=[P('ashwatthama-silhouette', 0.48, 0.56, 1.6, 'still'), STAMP(0.22)],
   text=stamp('3000', '3000'), cam=zoom(1.0, 1.07, [0.48, 0.45]), cues=[stampcue('three', 'तीन')],
   sfx=[snd('wind-desolate', at=0, vol=0.5), snd('stamp-thud', 'three', 'तीन', vol=0.9)], music=0.9,
   notes='Hook: the lone warrior of the popular story walking through a storm; a gold 3000 stamps over him on "three". 10.16.10.'),
 # 2 Drona's son, on the Kaurava side
 S('s02', 2, RS, variant='dusk', light='dusk', narr=N(2), fx=[dust(10)], chars=[DR('standing-bow', 0.34, 0.82, 0.95, expression='stern'),
   AS('armoured-standing', 0.64, 0.82, 0.95, expression='proud')], text=tag('Ashwatthama', 'अश्वत्थामा', "Drona's son", 'द्रोण के पुत्र'),
   cam=zoom(1.0, 1.04), cues=[cut('war', 'युद्ध', 's02b')], sfx=[snd('drum-boom-deep', at=0, vol=0.4)],
   notes='Father and son side by side, armoured, both facing right (toward the enemy).'),
 S('s02b', 2, RS, light='fire', fx=[embers(12), dust(10)], props=[P('two-armies', 0.5, 0.64, 1.5, 'still')], text=tag('Kauravas', 'कौरव'),
   cam=zoom(1.0, 1.06, [0.3, 0.6]), sfx=[snd('battle-distant', at=0, vol=0.4)], notes='The two armies; the camera leans to the maroon (Kaurava) side.'),
 # 3 "Ashwatthama is dead": an elephant
 S('s03', 3, RS, variant='dusk', light='fire', narr=N(3), fx=[embers(10)], chars=[DR('standing-bow', 0.40, 0.98, 1.5, expression='shocked')],
   text=tag('Mahabharata', 'महाभारत', 'Drona Parva', 'द्रोण पर्व'), cam=zoom(1.0, 1.06, [0.42, 0.45], move='push-in-fast'), cues=[cut('meant', 'मरा', 's03b')],
   sfx=[snd('drum-hit', 'dead', 'मारा', vol=0.7)], notes='Close on Drona as the words reach him: "Ashwatthama is dead." 7.164.71-106.'),
 S('s03b', 3, RS, variant='dusk', light='dusk', fx=[dust(10)], props=[P('fallen-elephant', 0.5, 0.80, 1.4, 'still')],
   text=tag('Ashwatthama', 'अश्वत्थामा', 'an elephant', 'एक हाथी'), cam=zoom(1.0, 1.04),
   notes='The truth: a fallen war elephant named Ashwatthama, in silhouette. No wound shown. 7.164.71-73.'),
 # 4 he lays down his weapons, and is killed
 S('s04', 4, RS, variant='dusk', light='dusk', narr=N(4), fx=[dust(8)], chars=[DR('laying-down-bow', 0.46, 0.82, 1.05, expression='eyes-closed')],
   cam=zoom(1.0, 1.05, [0.46, 0.5]), cues=[{'onWord': W('killed', 'मारे'), 'do': 'life-fade', 'target': 'drona'}],
   sfx=[snd('gong-soft', at=0, vol=0.3), snd('drum-boom-deep', 'killed', 'मारे', vol=0.6)], music=0.5, transition='fade-to-night',
   notes='Drona sets his bow down, eyes closed; on "killed" he fades. No blow shown. 7.165.34-47.'),
 # 5 the last night; he can't sleep
 S('s05', 5, FH, variant='night', light='night', narr=N(5), fx=[stars(20), dust(6)], props=[P('three-survivors', 0.5, 0.84, 1.2, 'still')],
   text=tag('Mahabharata', 'महाभारत', 'Sauptika Parva', 'सौप्तिक पर्व'), cam=zoom(1.0, 1.04),
   cues=[cut('Ashwatthama', 'ग़ुस्से', 's05b')], sfx=[snd('night-crickets', at=0, vol=0.5)], music=0.5,
   notes='Night in the forest: the three left alive (the S03E06 prop). 10.1.30-33.'),
 S('s05b', 5, FH, variant='night', light='night', fx=[stars(12), glow(0.42, 0.55, 0.2, FIRE)], chars=[AS('seated-awake', 0.42, 0.82, 1.9, expression='furious')],
   cam=zoom(1.0, 1.05, [0.42, 0.4]), notes='Close: Ashwatthama sitting up, wide awake, burning with rage, while the other two sleep.'),
 # 6 the owl and the crows
 S('s06', 6, BR, variant='night', light='night', narr=N(6), fx=[stars(16)], props=[P('banyan-crows', 0.5, 0.52, 1.3, 'still'), P('owl', 0.62, 0.34, 0.9, 'descend')],
   cam=zoom(1.0, 1.06, [0.55, 0.45]), cues=[cut('That', 'उन्हें', 's06b')], sfx=[snd('night-crickets', at=0, vol=0.4), snd('wind-desolate', 'swooped', 'झपट्टा', vol=0.5)],
   notes='A banyan full of sleeping crows; an owl drops on them out of the dark (silhouettes; feathers, no gore). 10.1.34-41.'),
 S('s06b', 6, FH, variant='night', light='night', fx=[glow(0.42, 0.45, 0.22, FIRE)], chars=[AS('seated-awake', 0.42, 1.02, 2.6, expression='furious')],
   cam=zoom(1.0, 1.06, [0.42, 0.35], move='push-in-fast'), notes='Push in on his eyes: "This bird has taught me." 10.1.43-44.'),
 # 7 the raid: symbolic
 S('s07', 7, WC, variant='night', light='silhouette', narr=N(7), fx=[stars(12), dust(6)], chars=[AS('walking-away', 0.36, 0.86, 0.9, action='step-forward')],
   props=[P('torch', 0.76, 0.80, 0.8, 'flicker-distant')], cam=zoom(1.0, 1.04), cues=[cut('Draupadi', 'द्रौपदी', 's07b')], music=0.4,
   notes='The Pandava camp at night: tents, banners, one torch; a shadow with a sword slips between the tents. No killing shown. 10.8.'),
 S('s07b', 7, WC, variant='night', light='night', fx=[stars(10), glow(0.5, 0.74, 0.3, FIRE)], props=[P('five-lamps', 0.5, 0.70, 1.7, 'still')], cam=zoom(1.0, 1.05, [0.5, 0.65]),
   sfx=[snd('gong-soft', at=0, vol=0.3)], music=0.3, transition='fade-to-night',
   notes="Five small lamps outside a tent go out one by one: Draupadi's five sons. 10.8.44-49."),
 # 8 found by the Ganga; a blade of grass becomes a Brahmastra
 S('s08', 8, YB, variant='dawn', light='dawn', narr=N(8), fx=[dust(6)], chars=[AS('grass-blade', 0.26, 0.84, 0.9, expression='furious'),
   KR('standing', 0.62, 0.84, 0.9, expression='calm'), C('arjuna', 'standing-bow', 0.82, 0.84, 0.9, flip=True, action='still', expression='worried')],
   cam=zoom(1.0, 1.04), cues=[cut('blade', 'घास', 's08b')], sfx=[snd('drum-hit', at=0, vol=0.5)],
   notes='By the Ganga at dawn: Krishna and Arjuna arrive; Ashwatthama faces them. 10.13.12-16.'),
 S('s08b', 8, YB, variant='dawn', light='fire', fx=[embers(20), glow(0.52, 0.42, 0.3, FIRE), rays(0.52, 0.42, '#FFB070')],
   chars=[AS('grass-blade', 0.40, 1.12, 2.0, expression='furious')], cam=zoom(1.0, 1.06, [0.48, 0.42], move='shake-then-zoom'),
   sfx=[snd('arrow-whoosh-magic', 'Brahmastra', 'ब्रह्मास्त्र', vol=0.8)], music=1.2,
   notes='Close: the blade of grass in his hand bursts into fire: "apandavaya!" 10.13.17-20. Thumbnail candidate.'),
 # 9 two weapons; the sages; Arjuna takes his back; Ashwatthama can't
 S('s09', 9, HS, variant='dusk', light='fire', narr=N(9), fx=[embers(16), dust(10)], props=[P('astra-ring', 0.32, 0.46, 1.1, 'still'), P('astra-ring-dark', 0.68, 0.46, 1.1, 'still')],
   cam=zoom(1.0, 1.05, move='shake-then-zoom'), cues=[cut('sages', 'ऋषि', 's09b'), cut('Ashwatthama', 'अश्वत्थामा', 's09c')],
   sfx=[snd('thunder-crack', at=0, vol=0.6)], music=1.2, notes="Arjuna's weapon (gold) meets his (dark) in the sky; the earth shakes. 10.14.6-10."),
 S('s09b', 9, YB, variant='dusk', light='divine', fx=[rays(0.5, 0.4), glow(0.5, 0.5, 0.3, GOLD)], chars=[C('vyasa', 'appearing', 0.36, 0.84, 0.95, action='step-forward', expression='calm'),
   C('narada', 'palm-raised', 0.64, 0.84, 0.95, flip=True, action='step-forward', expression='calm')], text=tag('Vyasa · Narada', 'व्यास · नारद'),
   cam=zoom(1.0, 1.04), sfx=[snd('shimmer-descend', at=0, vol=0.5)],
   notes='Vyasa and Narada stand between the two fires, palms raised. Arjuna takes his back (10.14.11-10.15.10).'),
 S('s09c', 9, YB, variant='dusk', light='fire', fx=[embers(14), glow(0.5, 0.42, 0.25, FIRE)], chars=[AS('grass-blade', 0.40, 1.12, 2.0, expression='desperate')],
   cam=zoom(1.0, 1.04, [0.45, 0.42]), notes='Close: the fire still in his hand; he cannot call it back. 10.15.11-12.'),
 # 10 he turns it on Uttara's unborn son
 S('s10', 10, HS, variant='night', light='night', narr=N(10), fx=[stars(24)], props=[P('glowing-arrow', 0.5, 0.40, 1.0, 'descend')],
   cam=zoom(1.0, 1.04), cues=[cut('Uttara', 'उत्तरा', 's10b')], sfx=[snd('arrow-whoosh-magic', at=0, vol=0.5)], music=0.6,
   notes='The fire bends away and falls through the night sky. 10.15.31-33.'),
 S('s10b', 10, HP, variant='night', light='night', fx=[glow(0.5, 0.66, 0.26, '#FFD98A'), stars(8)], chars=[C('uttara', 'resting', 0.5, 0.95, 1.7, flip=True, action='breathe', expression='eyes-closed')],
   text=tag('Uttara', 'उत्तरा', "Abhimanyu's wife", 'अभिमन्यु की पत्नी'), cam=zoom(1.0, 1.04),
   notes='Uttara asleep in the palace; a soft glow settles over her. No harm shown. 10.16.2-7.'),
 # 11 Krishna's words: the curse
 S('s11', 11, YB, variant='dusk', light='dusk', narr=N(11), fx=[dust(6), glow(0.6, 0.5, 0.3, BLUE)], chars=[KR('envoy', 0.6, 0.84, 1.15, expression='stern', speaking=True)],
   text=tag('Sauptika Parva 10.16', 'सौप्तिक पर्व 10.16'), cam=zoom(1.0, 1.05, [0.6, 0.45]),
   cues=[cut('you', 'तुम', 's11b'), cut('alone', 'अकेले', 's11c')], music=0.8,
   notes='Krishna, calm and grave, palm raised toward Ashwatthama (off frame left): "The child will be born dead, and then live long." 10.16.8.'),
 S('s11b', 11, RS, variant='night', light='night', fx=[dust(12)], props=[STAMP(0.26), P('ashwatthama-silhouette', 0.5, 0.58, 1.3, 'still')],
   text=stamp('CURSED', 'शाप'), cam=zoom(1.0, 1.05), cues=[stampcue('thousand', 'हज़ार')], sfx=[snd('stamp-thud', 'thousand', 'हज़ार', vol=0.9)],
   notes='The curse lands on "thousand": three thousand years. 10.16.10.'),
 S('s11c', 11, FH, variant='night', light='night', fx=[dust(10)], chars=[AS('walking-away', 0.5, 0.86, 0.6, flip=True, action='walk-left')],
   cam=zoom(1.0, 1.03), sfx=[snd('wind-desolate', at=0, vol=0.5)], music=0.5,
   notes='Alone, small, in empty wild land. "Pus and blood" is said, not shown. 10.16.10-12.'),
 # 12 the jewel that kept disease away; he gives it up
 S('s12', 12, YB, variant='dusk', light='dusk', narr=N(12), fx=[glow(0.52, 0.32, 0.18, '#B8F0FF'), dust(6)], chars=[AS('giving-jewel', 0.42, 1.08, 2.1, expression='sad')],
   cam=zoom(1.0, 1.05, [0.48, 0.35]), cues=[cut('walked', 'वन', 's12b')], sfx=[snd('shimmer-descend', at=0, vol=0.4)],
   notes='Close: the jewel he was born with glows on his brow; he holds it out to give it up (sahaja mani, 10.15.29; 10.16.19). Thumbnail candidate.'),
 S('s12b', 12, FH, variant='dusk', light='dusk', fx=[dust(8)], chars=[AS('walking-away', 0.5, 0.86, 0.85, flip=True, action='walk-left')],
   cam=zoom(1.0, 1.03), transition='dissolve', notes='He walks into the forest.'),
 # 13 the baby lives: Parikshit; and Ashwatthama: three thousand years, not forever
 S('s13', 13, HP, variant='dawn', light='divine', narr=N(13), fx=[rays(0.5, 0.45), glow(0.5, 0.55, 0.3, GOLD)], chars=[C('krishna', 'holding-baby', 0.5, 0.90, 1.05, action='still', expression='smile')],
   cam=zoom(1.0, 1.05, [0.5, 0.5]), cues=[cut('Parikshit', 'परीक्षित', 's13b'), cut('Ashwatthama', 'अश्वत्थामा', 's13c')], music=1.0,
   sfx=[snd('temple-bells', 'back', 'जीवित', vol=0.4)], notes='Krishna holds the newborn; light: he brings him back to life. 14.65.9; 14.68.18-21.'),
 S('s13b', 13, HP, variant='dawn', light='dawn', fx=[glow(0.5, 0.5, 0.25, GOLD)], chars=[C('parikshit', 'waiting', 0.5, 0.90, 1.0, action='still', expression='calm')],
   text=tag('King Parikshit', 'राजा परीक्षित'), cam=zoom(1.0, 1.04), notes='The boy grown: King Parikshit (the S01E07 king). 10.16.13-15.'),
 S('s13c', 13, RS, variant='dusk', light='dusk', fx=[dust(14)], props=[P('ashwatthama-silhouette', 0.5, 0.62, 0.9, 'still')],
   text=title('3000 years', '3000 साल'), cam=zoom(1.0, 1.03, move='slow-zoom-out'), cues=[title_in('Three', 'तीन')], music=0.7,
   notes='The wanderer, small, on a long empty plain; the plate "3000 years" on "Three". A pause before "And Ashwatthama?" in the voice.'),
 # 14 tease: Maitreya's curse on Duryodhana's thigh
 S('s14', 14, 'king-court', light='dusk', narr=N(14), fx=[dust(6)], chars=[C('duryodhana', 'refusing', 0.6, 0.88, 1.05, flip=True, action='still', expression='proud')],
   text=tag('Duryodhana', 'दुर्योधन', 'next, on Shraap', 'आगे, शाप में'), cam=zoom(1.0, 1.06, [0.6, 0.5]),
   sfx=[snd('drum-boom-deep', 'thigh', 'जाँघ', vol=0.7)], transition='cut-to-black',
   notes='Tease: Duryodhana in the Kuru court, turning away from advice (a different court from Parikshit\'s palace in s13b). Next: the sage Maitreya\'s curse (Vana 3.11).'),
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
TITLE = {'en': 'The Warrior Cursed to Wander', 'hi': 'तीन हज़ार साल का शाप'}
doc = {
 'id': 'S02E01', 'title': TITLE,
 'format': 'short', 'width': 1080, 'height': 1920, 'fps': 30,
 'sourceCredit': {'en': 'Mahabharata (Drona, Sauptika, Ashvamedhika Parva)', 'hi': 'महाभारत (द्रोण, सौप्तिक, आश्वमेधिक पर्व)'},
 'safeZone': {'bottom': 0.2, 'right': 0.12}, 'grade': {'grain': 0.12, 'vignette': 0.45, 'shadows': True}, 'sound': e03['sound'],
 'thumbnail': {'scene': 's12', 'at': 0.5, 'series': {'en': 'Shraap · Season 2', 'hi': 'शाप · सीज़न 2'},
   'title': TITLE, 'titleLines': {'en': ['3000 Years.', 'Not Forever.'], 'hi': ['3000 साल,', 'हमेशा नहीं']}},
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
for b in range(1, 15):
    if b not in parent or parent[b]['narration'] != N(b): errs.append((b, 'narration not verbatim'))
print('errors:', errs)
json.dump(doc, open(f'{ep}/03-scenes.json', 'w'), ensure_ascii=False, indent=2); open(f'{ep}/03-scenes.json', 'a').write('\n')
print('scenes', len(scenes), '| new:', {k: [x['id'] + (':' + ','.join(p for p, v in x['poses'].items() if v == 'new') if 'poses' in x else '') for x in v if x['status'] == 'new'] for k, v in doc['assets'].items()})
