# Learnings

Lessons from making and publishing episodes. One line per lesson, with the episode it came from. Scripts, storyboards and asset briefs must read this file first.

## Research & accuracy
- Popular retellings often swap details: check the god, the weapon and the numbers against the primary text. S01E01: the epic says **Dharma**, not Yama; a **stake**, not a trident; the age limit is **14** in the critical edition. (S01E01)
- Cutting a script can change its facts: "twelve years of tapas: …, standing in the Yamuna, …" became "twelve years… standing in the Yamuna" (the text: one year). After every cut, re-check each shortened line against its research row, in both languages. (S01E04 v2)
- The BORI critical text is searchable at bombay.indology.info (`MBh<book>.txt`): check TBC items there. Ganguli's extra details (four fingers of earth, the left wheel) are often vulgate-only. (S01E05)
- Translations can contradict themselves (Ganguli: "twelfth year" and "fourteen" in one speech): cross-check with the critical edition. (S01E01)

## Script & length
- Hindi narration runs ~20% longer than the English for the same beats: S01E01 EN 148 words = 61.7 s, HI 183 words = 73.3 s. Budget ≤ ~140 words per language for ≤ 60 s. (S01E01)

## Assets
- **Check the resting mouth of a stock pose** (S02E03): Ganga’s `rising` pose rests with an open mouth, so in a reaction shot during the king’s line she looked like the speaker. A pose for a listening character needs a closed-mouth variant (`rising__calm`). It applies to a speaking character too: use the closed-mouth file with `speaking: true`, so the mouth moves only on the quote (S02E04 s09b).
- Generators keep a style once batch 1 is approved: always do the main characters first, and give later batches the approved files as references. (S01E01)
- Make expressions about twice as strong as feels natural; open mouths must show through beards; every pose must read as a silhouette; held objects must be unambiguous (a cloth read as a blade). (S01E01 batch 1)
- Silhouettes can accidentally form religious symbols (a figure on a pole read as a cross). Check every silhouette. (S01E01)
- A tall pointed crown on a black silhouette reads as a hood at phone size: give silhouettes broad, low crowns and light one feature (white beard, hair). (S01E03 Bhishma)
- Folk-art icons with two dark dots in a circle read as faces (the family-vine medallions): draw full small figures instead. (S01E03)
- Deities: shocked faces can tip into slapstick (round "googly" eyes). Keep the eye shape and widen it instead. (S01E01)
- Facing: judge by the ear rule (the visible ear is the back of the head), and only zoomed in. Thumbnails misled us into "fixing" three poses that were correct. (S01E01)
- Concept PNG first for anything with no approved example (architecture, the signature border). Test overlays opaque at phone size over a real scene. (S01E01)
- Name the architecture rule explicitly (classical ancient Indian: carved pillars, chaitya arches, nagara spires; no onion domes or pointed arches). (S01E01)
- Silhouette vultures with scalloped wings read as bats: specify straight-edged wings with "finger" feathers. (S01E01 batch 3)
- A redraw can quietly change a pose's facing (the detailed cast turned 6 front-facing poses to a side). Check facing in a zoomed crop of the **real scene still**, not just the asset sheet: that's how the s08 king facing away was caught. (S01E01 detailed cast)
- Detailed redraws tend to soften expressions and shrink heads; ask again for "twice as strong" faces, and check them at frame size. (S01E01 detailed cast)

## Illustrated images (Nano Banana 2.1 on Higgsfield)
- Flat SVG sheets as references pull the output toward a flat cartoon. Make ink-wash character sheets first, then use those as references. (S01E01)
- The model ignores "turn left" on sheets; mirror the sheet instead (free) when the design is symmetrical. (S01E01)
- With a location sheet attached, it copies the sheet's whole composition (small characters, even its blank paper strip). Say "Image N is ONLY for the look of the place; do not copy its composition or camera angle" and describe the new framing explicitly. (S01E01 sh01, sh02)
- To change a shot's composition, don't attach the old version as a reference: the model copies it almost unchanged (sh05b v2). Attach the old image only for small edits (e.g. "paint in the bottom strip", which worked for sh03). (S01E01)
- Soul 2.0 takes one reference and replaces our style and faces: not usable for consistent illustrated shots. (S01E01)

## Storyboard & render
- Characters float unless their `y` sits on the background's measured ground line: measure every new background (GROUND_LINES.md). (S01E01)
- Never mirror a character who must walk the other way: the movement follows facing. (S01E01 s05)
- Characters hiding behind something need a `layer-front` in the background, `frontLayer: true`, and a smaller scale (they're further away). (S01E01 s03)
- `stamp-next` on the `shaap-stamp` prop lands only a ring; the word comes from a `stamp-gold` onScreenText in the same scene. Every curse stamp needs both. (S01E03)
- Cut to an insert on an early word of its sentence, not the last one, or it flashes by (S01E03 Hindi s13b was 1.0 s). (S01E03)
- A scene's `light: silhouette` also darkens its props (a gold ring went grey): use `dusk` and let silhouette props be black on their own. (S01E03 v2)
- Pacing: when an action climax needs a chain of events (raid → who fights → how the hero gets there → the reveal), give each link its own beat; skipping links reads as confusing even if every line is true. (S01E03 v2, owner feedback)
- Pacing, the other side: length doesn't fix a confusing story. Pick one spine and cut every detour (side duels, second curses, set-up beats); pay off the hook inside the story, not halfway through. Each beat should follow from the last with but / so / then. (S01E04 v2, owner feedback: v1 at 140 s still had "hiccups and shifts")
- Mid-shot frames hide motion faults: also sample each moving shot at 5 / 35 / 70 / 95 %. That's how E05's frozen arrows, a prop falling off screen and a stamp lost in the fade-out were caught. Check who's on screen with an open mouth while a quote is spoken, and that the mix peaks below 0 dB. (S01E05)
- A hero object (an insect, a bell) drawn big over a landscape looks like a giant floating in it: put it on a parchment card. For a close-up, use scale ≈ 3 with y ≈ 1.5 so the face sits at ≈ 0.36, above the captions. (S01E05)
- A thumbnail must show who its title names: "The King Who Became a Snake" over Bhima in the coils read as Bhima. Tight curves (snake coils): draw as round-capped strokes, not an offset outline, which folds over itself. (S01E06)
- Kneeling and cross-legged bodies: draw each limb as an outlined thick stroke (`limb()` in S01E05 make-cast.py); one big path reads as a box or a cushion. (S01E05)
- In a fight, keep each fighter on one side of the frame in every shot, and check which way a flying arrow prop points (props can't be flipped). (S01E05 storyboard)
- Insert shots share their parent's beat: they must have empty narration, or real-audio timing duplicates words and desyncs everything after. (S01E01, fixed in the studio)

## Voice
- **Silent preview before any voice credits** (owner, 2026-12-07): render the voiceless preview in both languages (estimated timing, captions on) and get the user's OK before generating voice; every take costs ~1,300–1,500 ElevenLabs credits, and a picture or script change after voicing means paying again. PIPELINE.md → Stage 4b. *(from Lucid Explains)*
- English word times can come from offline Whisper instead of Scribe: `faster-whisper` `small.en` with `word_timestamps=True` gives `[{text,start,end}]`, which `voice:import` takes as-is; it's free and measured from the audio (S02E01 EN: 181/182 matched). Hindi still needs Scribe (no multilingual model cached). If a flow ID starts failing with "no access to this template", make a new flow for the episode (S02E01). (S02E01)
- ElevenLabs free tier: the shared queue is often busy. Generate one take at a time and retry later; failed takes aren't charged. (S01E01)
- Pause-based alignment (`voice:import ... auto`) worked well for beats separated by paragraph breaks: all pauses were accounted for in EN and HI. (S01E01)
- Scribe inside our ElevenLabs flow echoes the prompt (even the [tags]), so "n/n words matched" only proves alignment, not that the words were said. Check English offline: `HF_HUB_OFFLINE=1 uv run --offline --no-project --with faster-whisper` with the cached `small.en` model; Hindi needs a human listen. (S01E05)
- Captions must come from Scribe word times, never the `auto` pause-based import: on S01E02 the estimated words lagged the voice by up to 1.4 s (EN) and 1.7 s (HI), and the user noticed at once. *(S01E02)*

- ElevenLabs sound effects arrive at wildly different levels (peaks from 0 to −46 dBFS), and the music bed is quiet (~−27 dBFS average). Always bring them in with `npm run sound:import` (normalises them) before setting mix volumes. (S01E01)
- Free-tier queue: send all pending sound nodes in **one** run call. Whatever gets a slot runs and the rest cost nothing; one call let all 10 effects through after many failed tries. Effects cost 7–33 credits each, not the 50 estimated; a 75 s music bed costs 1,125. (S01E01)
- Check every final's peaks before calling it done: S02E02's mix (loud drums and stamps on the duel) reached 0 dB in both languages. If it does, lower the audio (e.g. `ffmpeg -i in.mp4 -map 0 -c:v copy -af volume=-1.5dB -c:a aac -b:a 320k out.mp4`) or turn the loudest sfx down in the scene spec. (S02E02)
- To check a mix for clipping, measure the stereo channels: a mono downmix adds the channels and shows false clips 3 dB too high. (S01E01)

- A fall must keep falling: `descend` lands halfway through the scene and then hangs still; use `plunge`. (S01E06)
- A cut to a speaker goes on the **first** word of the quote, or the close-up starts mid-sentence. (S01E06)
- Someone held or attacked faces the attacker, and the power leaving them flows *to* whoever takes it. (S01E06)

- Before voicing, read the script as someone who knows nothing: each event needs a *stated* reason, each quote a named speaker, and the ending must pay off something said earlier. E06 v1 passed every fact check and still lost the viewer after the curse. (S01E06)
- Passing a first-time-viewer table isn't the same as being clear: E08 v1 had an answer for every row, but in cryptic, clever lines. Use plain sentences a twelve-year-old follows; say who fought whom and whose side each person is on; one blame, one curse said in plain parts, ticked off in the same order. (S01E07 v1 and S01E08 v1, owner feedback)
- Cut side stories in the middle, however good (E07's healer and the burnt tree), and don't open on a riddle: the hook states the danger. A joke needs its setup: why he feels safe, then that it's a joke. (S01E07 v1, owner feedback)
- Put the way out inside the curse, so the second half is a promise being kept. (S01E06)
- One episode, one story: S02E01 v1.1 chained three (the father's death by a trick, the owl and the raid, the weapon duel with the sages) and named nine people; the owner found it "super confusing" in the silent preview. Give the backstory one line ("killed by a trick"), cut every link a newcomer must hold in their head (a name that's also an elephant's, two sages, an answering weapon), and say the obvious question out loud (why weren't the Pandavas killed? "they were away that night"). (S02E01 v1.1, owner feedback)
- When a story still confuses after cutting detours, change its shape: open on the outcome a newcomer can grasp ("Krishna cursed this warrior: 3000 years, alone and sick. Why?") and answer it in a straight "so… so… that's when" line, with three names at most, each explained in the line that introduces it. Don't open by correcting a belief the viewer doesn't hold, and put a name tag only on a shot where one person can carry it. (S02E01 v2 → v3, owner feedback)
- Two events in one sentence read as cause and effect: "He gave up the jewel… The baby lived" made the owner ask how the jewel saved the child. Give each object its own purpose in words (why he lost it, what it meant) and answer the other thread separately ("And the baby? Krishna saved him himself."). (S02E01 v3, owner question)
- A season sting must say which series it belongs to: "SEASON 2" alone, opening a video, meant nothing. Number it like Season 1 (CURSED I … VIII): Season 2 opens **CURSED I** with **SEASON 2** under it (HI शाप I / सीज़न 2); thumbnails "Shraap · Season 2 · Episode N". (S02E01, owner feedback)

- A creature that speaks is a character with mouth groups, not a prop: the moving mouth tells the viewer whose line it is. A scene's `transition` plays on its way **out**. (S01E06)

- The stamp's word must be spoken as it lands: no शाप / CURSED over a line that never says it. And don't say "that poison" before any poison is mentioned. (S01E07)
- A single raised finger can look rude: hold small things between finger and thumb. (S01E07)

## Hooks
- *(none yet: fill in after the first published episodes)*

## Topics & titles
- Reference signal (another channel, not ours): on The Knowledge Stream, mythology-figure videos (Garuda ~412k, Ashwatthama ~122k) far outperformed their history and general-knowledge videos (2k–19k), as of Nov 2026.
