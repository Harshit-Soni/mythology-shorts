# Asset review: S02E02 (2026-12-09)

All new assets were made in code from the library rigs (reuse before create), checked on contact sheets in the browser pane, then in the stills render.

## New in the library
| Asset | File(s) | Notes |
|---|---|---|
| `maitreya` (new) | palm-open, cursing | the sage rig, white hair and beard, **terracotta** cloth (apart from Narada's saffron and Vyasa's white), rudraksha beads; cursing: eyes angry, a raised palm with drops of water (he touches water before the curse, 3.11.32) |
| `dhritarashtra` (new) | begging | the sage rig as an old king: white hair and beard, a gold crown, Kuru maroon and a gold sash, **eyes closed** (blind), a palm held out, pleading (3.11.35) |
| `duryodhana` | slapping-thigh, with-mace, leaping, fallen | his S01E08 look (maroon, gold, crown, moustache). slapping-thigh: an open palm on his thigh with small impact arcs, a one-sided smirk under the moustache (3.11.28–29). fallen: lying on his back, eyes closed, no injury |
| `bhima` | with-mace, swinging-low | **at war**: the pandu rig made broad, a crown, olive green, a bronze cuirass (his S01E06 poses are his exile dress) |
| `iron-bhima` (new) | standing | Bhima's mace pose recoloured to iron greys on a stone base: the iron figure Duryodhana trained on for thirteen years (*āyase puruṣe*, 9.32.4) |
| prop `pandavas-exile` (new) | | five grown brothers as silhouettes with a warm rim, walking (the library's `young-pandavas-group` reads as boys) |

The mace (*gadā*) is drawn in code (`gada()` in `make-cast.py`): a gold-banded shaft and a heavy ribbed head, at 0.72 size so it stays on the canvas.

## Fixes made during the check
- **The mace ran off the canvas** (top in with-mace, right in swinging-low): drawn smaller; Bhima's swing angled down and forward.
- **Maitreya's open palm** reached past the canvas edge: brought in to chest height.
- **Dhritarashtra's hands** crossed on his chest read as nothing: now a palm held out, pleading.
- **The fallen pose** ran off the canvas: smaller, fully inside.
- **The thigh slap**: the hand first sat at the waist; now an open palm on the thigh with impact arcs. The rig's arm can't reach lower, so the arcs carry it. **The smile** was hidden by the moustache: a smirk line added.
- **Stills framing (`build-scenes.py`):** the slap close-ups (s01, s04) had the hand under the captions → the figure raised and made smaller; the fallen prince (s09c, s11) lay under the captions → placed further back on the plain, above them.

## Silent preview (Stage 4b, 2026-12-09)
`render/S02E02-en-preview.mp4` (≈ 88 s) and `-hi-preview.mp4` (≈ 79 s), estimated timing, captions on, debug labels. Motion sheets checked in both languages. Fixes from them:
- two inserts flashed by in under a second (the empty field s07b, the fallen prince s09c): cuts moved earlier ("whole" / "पूरी", "thighs" / "मारी");
- two long holds: a Maitreya close-up added on "Make peace" / "संधि" (s03b); beat 10 now opens on Bhima over the fallen prince ("against the rules") and cuts to Krishna (s10b);
- Bhima's tag ("the strongest Pandava") moved to the hook's mace shot (s01b), since beat 5's text slot holds the CURSED stamp.
24 shots; every shot holds at least 1.4 s. Waiting for the owner's OK before any voice credits.

## Still to judge in motion
- s01 / s04: does the slap read at phone size (an open palm on the thigh with arcs)?
- s09b: Duryodhana in the air, Bhima's mace swinging low beneath him: does it read as the blow without showing it?

## Final render (2026-12-09)
`render/S02E02-en.mp4` 80.1 s and `-hi.mp4` 84.7 s (timed from the voice), thumbnails `S02E02-thumb-en|hi.png` (s01, the slap: "One Mockery, / One Curse." / "एक मज़ाक़, / एक शाप", "Shraap · Season 2 · Episode 2"). Sync: 200/200 and 206/206 words, 0 off-sync; video and audio lengths match. **The mix peaked at 0 dB** (+0.01 EN, +0.03 HI): the audio was lowered 1.5 dB after the render (video stream copied, untouched) → peaks −1.5 dB in both. Motion sheets checked in both languages.
