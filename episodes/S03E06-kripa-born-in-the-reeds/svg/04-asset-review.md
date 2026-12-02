# Asset review: S03E06

Everything was made in code by Claude (`make-concepts.py`, `make-cast.py`, `make-backgrounds.py`, `make-props.py`) from the library rigs. Nothing came from an outside generator.

## Concept check (`concepts/sheet.png`)
Claude picked these looks; **the owner hasn't confirmed them yet.** To swap one, change `PICK` in `make-cast.py` and re-run it (then `make-props.py`, whose silhouettes use the cast).

| Who | Options | Picked | Why |
|---|---|---|---|
| **Kripa** | A: white dhoti, saffron sash · B: ochre, maroon sash · C: cream, deep green sash, browner skin | **A** | A brahmin teacher in plain white; stands apart from Drona (slate blue) and Parikshit (maroon). The same look young and old, so the viewer follows him across 80 years. |
| **Shantanu** | A: indigo and gold · B: saffron and gold · C: forest green and gold | **A** | Royal, and distinct from everyone else in the episode; close to his son Bhishma's blue. |
| **Sharadvan** | A: black hair, bark-brown · B: black hair, saffron · C: grey hair, deerskin tan | **A** | A young sage in bark cloth: reads as a hermit-archer, and doesn't clash with Kripa's saffron sash. |

All Kripa looks: the pandu rig without a crown, a topknot, a sacred thread, a bow (the rig's own draw). Old: white hair and a long white beard.

## New in the library
- **Characters:**
  - **kripa:** boy-bow (larger head), teaching, drawing-bow; old: old-receiving, old-teaching, old-seated.
  - **sharadvan:** tapas-bow (seated, bow on the ground before him, quiver at his back), bow-falling (startled, bow and arrows falling), walking-away, teaching.
  - **shantanu:** hunting, kneeling-lifting (the twins in his hands), holding-twins.
  - **parikshit** (library): boy-standing, boy-bow (no moustache, a larger head).
  - **yudhishthira** (library): entrusting (his exile dress fits the last journey).
- **Background:** **reed-marsh**: a tall reed clump on the bank of a forest stream at dawn; feet 0.86; a `layer-front` of edge reeds and low tufts. Added to GROUND_LINES.md.
- **Props:** **twins-in-reeds** (swaddled twins on flattened reeds over a black deerskin, a bow and arrows beside them, 1.120.15) · **three-survivors** (three warrior silhouettes, the middle one, Kripa, rim-lit; the other two unnamed) · **seven-sages** (a ring of seven sage silhouettes in starlight, Kripa front and centre in gold) · **vyasa-silhouette** (next episode).

## Checks
- **Safety and structure:** all files written by our scripts; no scripts, images, text or external links.
- **Sheets:** `review/cast-sheet.png`, `review/props-sheet.png`.
- **Fixes made after the first sheets:**
  - Old Kripa's raised arm came off at the shoulder (the sage rig's arm helper on the pandu rig): now `Wm.arms`.
  - old-receiving: the near arm crossed the chest; now one open hand held out.
  - Sharadvan bow-falling: arms reworked to a startled raised hand; the falling bow and arrows sit in front.
  - holding-twins: the twins moved down into his arms.
  - twins-in-reeds: one baby's face was hidden and the arrows ran off the edge; the babies now lie side by side, both faces visible.
  - vyasa-silhouette: the book now rests in his lap.
- **Stills check (`render/stills-en/`, not committed):** composition fixes in `build-scenes.py`:
  - **s04b:** the guard's library facing is left, so he now points at the twins (flip off).
  - **s09b and s09c:** Arjuna and the boy Parikshit drew their bows *at their teacher*. Both now shoot away to the right.
  - **s03:** the apsara moved up into the sky, away from the hut roof.
  - **s06b:** the young princes made bigger.
  - **s11:** the close-up's face was below the frame; moved up.
  - **"day" light and variant:** not supported by the renderer; removed (those shots use plain daylight).
- **Sensitivity:** the apsara is a distant, dignified silhouette; the conception is not shown; the battlefield has no bodies.

## Render check (2026-12-02)
- **Sync:** 0 words off in both languages (EN 219/219, HI 222/222); video and audio lengths match. EN 86.3 s, HI 92.9 s.
- **Short inserts fixed:** cues moved so no shot is under ~1.3 s: s02b on "Indra" / "इन्द्र"; s03b on "walked" / "और", s03c on "But" / "पर"; s07b (HI) on "अपने"; s09c on "now" / "अब". A new close shot **s09a** (on "Parikshit" / "परीक्षित") splits the long beat 9 shot.
- **Old Kripa's mouth:** the white-beard helper (`F.old`, made for Bhishma) hid the closed mouth, so old Kripa always showed an open mouth. `white_hair()` now restores it; all three old poses re-filed.
- **s05:** the kneeling Shantanu is scaled up so the captions no longer cross his face.
- **Thumbnail:** s01 (the bundle in the reeds) was dark and hidden under the title, and the EN line "Found in the Reeds." overflowed. Now **s05b** (Shantanu holding the twins), EN "The Reed Baby / Never Died.", HI "सरकंडों में मिला, / कभी नहीं मरा".
- **Hindi:** Devanagari captions render correctly; needs the owner's listen.
