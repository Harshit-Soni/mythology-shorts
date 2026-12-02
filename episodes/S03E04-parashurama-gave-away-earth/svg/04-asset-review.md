# Asset review: S03E04

Everything was made in code by Claude (`make-concepts.py`, `make-cast.py`, `make-props.py`) from the library rigs. Nothing came from an outside generator. All backgrounds are from the library.

## Concept check (`concepts/sheet.png`)
Claude picked these looks; **the owner hasn't confirmed them yet.** To swap a look, change `PICK` in `make-cast.py` and re-run it.

| Who | Options | Picked | Why |
|---|---|---|---|
| **Kartavirya** (thousand-armed) | A: twelve open hands fanned behind him · B: eight more arms, all holding weapons · C: a faint aura of eighteen arms | **A** | Reads as "thousand-armed" at phone size. B's weapons are cluttered and add violence; C turns to mush when small. |
| **Jamadagni** | A: white hair, saffron bark cloth · B: pale bark cloth, darker skin | **A** | Warm and gentle, and clearly apart from his son's red-brown. |
| **Kashyapa** | A: indigo cloth · B: white and gold, silver-grey hair | **B** | Indigo is too close to the healer Kashyapa in the library (blue-green, S01E07). |

**Note on Kashyapa:** the library `kashyapa` is the healer from Parikshit's story (Mahabharata 1.38–39), a different man. The sage who receives the earth gets his own id, **`kashyapa-rishi`**. Both show "Kashyapa" on screen.

## New in the library
- **Characters:**
  - **parashurama:** axe-raised (furious), offering, empty-hands, meditating (eyes closed, with the axe laid on the ground in front of him). His S01E04/E05 look is unchanged.
  - **jamadagni:** seated-calm (cross-legged, eyes closed).
  - **kartavirya:** seizing (reaching out, proud), arms-spread (every arm flung wide, shouting).
  - **kashyapa-rishi:** receiving (both hands out), pointing-away.
  - **drona:** asking (cupped hands held out).
- **Props:** calf-led-away, arms-falling, princes-silhouette, fallen-water-pot, crowns-falling, ancestors-spirits, earth-orb, axe-and-bow, markandeya-silhouette.
- **Character files:** parashurama, drona and yudhishthira had their `character.json` extended, not replaced.

## Checked (2026-12-02)
- **All 10 new poses and 9 props** were rendered on sheets. These were fixed after the first pass:
  - **axe-raised:** the axe head ran off the top, then pointed sideways out of frame. The arm is now lower and the axe points straight up.
  - **meditating:** the axe was hidden behind his knees. It now lies on the ground in front.
  - **drona asking:** one hand was raised as if refusing. Both hands are now held out, cupped.
  - **arms-falling:** the first version was a ring of arms radiating from the centre, which could read as a pinwheel or a symbol (LEARNINGS → silhouettes). It's now a loose cascade, each arm apart at its own angle.
- **All 27 stills**, EN and HI, were rendered with real art. Fixed after the first pass (previous spec in `review/03-scenes.pre-asset-fix.json`):
  - s03b: the calf was tiny at the frame edge. It's now scale 1.0 at x 0.64.
  - s11b, s11c: the seated figure's face sat in the caption zone. It now scales 1.4 at y 0.83, and 2.0 at y 0.93.
  - s12: the silhouette was small and low. It's now scale 1.4 at y 0.52.
- **Facing:** Parashurama faces right everywhere, except s01b (his back to the earth below) and s05c (turning back toward the cry).
  - Kartavirya, Jamadagni (s02), Kashyapa, Drona and Yudhishthira face left, toward him.
  - The cow faces right toward the calf.
- **Dignity and violence:**
  - No blood or bodies anywhere: falling arm shapes, falling crowns, an empty seat with a fallen pot.
  - Renuka is never shown (option A).
  - Parashurama is fierce in the anger beats and calm at the end.
- **Devanagari** renders correctly in captions, tags, the sting (चिरंजीवी IV) and the "इक्कीस बार" plate.

## Known limits
- **Kartavirya** shows 14 arms, not a thousand: the convention for "many-armed" at phone size.
- **The ancestors** are pale glowing figures made from library sage poses (Parashurama's teaching pose and Drona's raised palm). As glowing figures they read as forefathers, not as anyone in particular.
- **s09:** the small climbing figure sits just under the caption line on the Himalaya path. The crane-up move keeps him visible; check this in the render.
- **The Markandeya silhouette** shows a boy beside a linga, not clinging to it. Revisit it after E05's research.
