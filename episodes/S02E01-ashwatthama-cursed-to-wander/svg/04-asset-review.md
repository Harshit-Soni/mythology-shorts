# Asset review: S02E01 (2026-12-07)

All new assets were made in code from the library rigs (reuse before create), then checked on contact sheets and in the stills render.

## Concept check: Ashwatthama
`svg/concepts/ashwatthama-A|B|C.svg` (`make-concepts.py`): the pandu rig, as his uncle Kripa (S03E06), with a brahmin's topknot, a cuirass and the jewel on his brow.

| Look | | Verdict |
|---|---|---|
| A | maroon dhoti (the Kaurava side), gold cuirass | **picked**: it matches the maroon army in `two-armies` and stands apart from his father Drona's slate blue when they share a frame (s02) |
| B | slate blue (Drona's colour), bronze cuirass | blends into Drona in s02 |
| C | charcoal and blood red, iron armour, darker skin | reads as a villain; the script keeps him a grieving son first |

**Look to confirm (owner):** Ashwatthama A.
**Accuracy:** the jewel sits on his brow (*sahaja mani*, born with him, 10.11.20); no forehead wound anywhere (the text has none; he gives the jewel, 10.16.19). After he gives it (giving-jewel, walking-away) the brow is bare.

## New in the library
| Asset | File(s) | Notes |
|---|---|---|
| `ashwatthama` (new) | armoured-standing, seated-awake, grass-blade (+ `__desperate`), giving-jewel, walking-away | concept A |
| `narada` (new) | palm-raised | the sage rig, white hair, saffron, a veena |
| `drona` | standing-bow (+ `__shocked`), laying-down-bow | his S01E05 look |
| `krishna` | holding-baby | his S01E08 look; the newborn Parikshit cradled in front of his arms |
| `uttara` | resting | her S01E03 look, lying asleep, hands on her chest (head left; scenes flip) |
| props | `fallen-elephant`, `banyan-crows`, `owl`, `five-lamps` | |
| background | `war-camp` | night camp; ground line in `assets/backgrounds/GROUND_LINES.md` (feet 0.86) |

## Fixes made during the check
- **Armour:** the first cuirass was a flat box; reshaped to taper to the waist, with gold bands.
- **Jewel:** sat on the hairline; moved down onto the brow.
- **Drona laying down his bow:** the bow lay across his body; now it's lowered toward the ground.
- **Krishna holding the baby:** the baby was hidden behind his arms; now cradled in front, larger.
- **Uttara resting:** ran off the right of the canvas; scaled to fit.
- **The owl** read as a bat (scalloped wings: LEARNINGS, the S01E01 vultures); redrawn with straight-edged wings, finger primaries and a pale facial disc.
- **Stills framing (`build-scenes.py`):** the sting's "CURSED · SEASON 2" was too small to read → "SEASON 2" (the S01E08 stamp); Ashwatthama's seated close-ups (s05b, s06b) and the jewel close-up (s12) sat under the captions → raised; the five lamps (s07b) were lost in the dark → larger, with a warm glow; Uttara (s10b) was tiny → larger.

## Silent preview (Stage 4b, 2026-12-07)
Rendered `render/S02E01-en-preview.mp4` and `-hi-preview.mp4` (estimated timing, captions on, debug labels). Motion sheets checked in both languages; one fix: s09b's Vyasa and Narada overlapped → spread to x 0.27 / 0.73.

## Still to judge in motion
- s09's two weapon rings (`astra-ring`, `astra-ring-dark`, from S01) read as "two weapons meeting" only with the shake; check it in motion.
- s07 is very dark by design (the raid); check it on a phone.

## Script v2 (2026-12-09)
The owner found the v1.1 preview "super confusing" and the "SEASON 2" sting unplaceable. v2 is one thread in 10 beats, 22 shots (was 29). Now unused in this episode but kept in the library: `narada`, `fallen-elephant`, `banyan-crows`, `owl`, the sages' shot and the weapon rings. The sting is CURSED I with SEASON 2 under it (owner, 2026-12-09; a bare "SEASON 2" stamp said nothing); the thumbnail is s08 (the jewel), series line "Shraap · Season 2 · Episode 1".

## Script v3 (2026-12-09)
v2 was "still confusing". v3 opens on Krishna and the curse, then answers why: 9 beats, 20 shots, three names. s02 is now Ashwatthama alone in close-up, so his name tag can't be read as the old man beside him. Drona's name, the Kauravas, Parikshit's name and the king-crowning shot are out. Thumbnail: s07 (the jewel), "Cursed for / 3000 Years." / "3000 साल / का शाप".

## Script v3.1 (2026-12-09)
The owner asked how the jewel helped the baby: it did not, but v3 showed them side by side. Beat 7 now says the jewel was the price of his life and his only protection from disease, then "And the baby? Krishna saved him himself." New insert s07n: him alone, bare brow, on "Now nothing could protect him" (it also breaks up a 12 s close-up).

## Final render (2026-12-09)
`render/S02E01-en.mp4` 72.3 s and `-hi.mp4` 78.5 s (timed from the voice), thumbnails `S02E01-thumb-en|hi.png` (s07, "Cursed for 3000 Years." / "3000 साल का शाप"). Sync: 182/182 and 188/188 words, 0 off-sync; video and audio lengths match; mix peaks −1.0 dB (EN) and −0.6 dB (HI). Motion sheets checked in both languages.
