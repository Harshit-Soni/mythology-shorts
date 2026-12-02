# Asset review: S03E05

Everything was made in code by Claude (`make-concepts.py`, `make-cast.py`, `make-backgrounds.py`, `make-props.py`) from the library rigs. Nothing came from an outside generator.

## Concept check (`concepts/sheet.png`)
Claude picked these looks; **the owner hasn't confirmed them yet.** To swap one, change `PICK` in `make-cast.py` and re-run it.

| Who | Options | Picked | Why |
|---|---|---|---|
| **Shiva** | A: ash blue-grey with a blue throat · B: deep calendar-blue · C: camphor-white with a blue throat | **A** | Reads as both traditions at once (pale "karpura-gauram" and blue "nilakantha"), and stands apart from Krishna's darker blue in the same episode. |
| **Yama** | A: deep green, red and gold · B: blue-black · C: slate-grey with buffalo horns | **A** | The traditional green-skinned Yama in red. C's horns read as a demon, not a god doing his duty. |

All three Shiva options share his iconography:
- matted hair with the crescent moon and a jet of the Ganga;
- a closed third eye, and ash lines high on the brow;
- a serpent and rudraksha at the neck;
- a tiger skin with stripes clipped to the cloth;
- the trident, and a soft halo.

## New in the library
- **Characters:**
  - **markandeya:** as a boy (the exile rig, bark cloth, topknot): boy-standing, boy-praying, boy-hugging. As the ancient sage (sage rig, snow-white): sage-speaking, sage-adrift.
  - **mrikandu:** praying.
  - **yama:** casting-noose, thrown-back (no wound), rising (restored, palms joined).
  - **shiva:** emerging (the trident raised), blessing.
  - **bala-krishna** (the child on the banyan): seated-couch. Flax-blue and lotus-eyed, with yellow silk, the shrivatsa mark and a larger child's head. He sits on a red couch, following MBh 3.186.82–86, **not on a leaf**.
- **Backgrounds** (all three added to GROUND_LINES.md):
  - **shiva-shrine:** stone walls, a warm-lit inner doorway, oil lamps. Floor 0.78; feet 0.84.
  - **gopuram:** a seven-tier Dravidian temple tower at dusk, with a flagstaff. Feet 0.86.
  - **pralaya-ocean:** one endless sea under storm and lightning. It has a `layer-front` of near water, so a figure adrift sits half in the sea (`frontLayer: true`).
- **Props:** shiva-linga (on its pitha, with ash lines and a bilva leaf), choice-paths, yamaduta-shadows, yama-buffalo, noose-loop, banyan-on-water, world-within, kripa-silhouette.

## Checked (2026-12-02)
- **All 13 new poses, 3 backgrounds and 8 props** were rendered on sheets, and the heads were checked zoomed. These were fixed after the first pass:
  - **Shiva:**
    - The ash lines crossed his eyes; they're now high on the brow, with the third eye above them.
    - The tiger skin was plain orange; it now has stripes.
  - **Mrikandu:** his arms were crossed over his chest; the palms are now joined.
  - **sage-adrift:** he was leaning backwards with his arms up, like dancing. He now leans forward, arms out, eyes closed.
  - **Yama, thrown-back:** he was falling toward Shiva; he now falls away.
  - **yamaduta-shadows:** the glowing red eyes are gone. They're messengers, not demons.
- **All 27 stills**, EN and HI, were rendered with real art. Fixed after the first pass:
  - **s01:** the boy was too small and didn't reach the linga. He's bigger now, and his hands touch it.
  - **s05b:** the buffalo was tiny behind Yama; it's now at scale 1.25.
  - **s06:** the boy's face sat in the caption zone. He's raised, and the noose now circles the linga and his arms.
  - **s09b, s10:** the sage looked as if he were flying over the sea. He's now half in the water (the front layer).
- **Facing:**
  - The boy and the sage face right, toward the linga, Yama, Shiva, Yudhishthira and Krishna.
  - Yama faces left. His buffalo, a prop that can't be mirrored, faces right; he stands in front of it.
- **Dignity:**
  - Shiva rises in light, with no gore.
  - Yama is thrown back with no wound, and is shown restored in s07c.
  - The linga is shown as worshipped.
  - The child Krishna is calm and haloed.
- **Devanagari** renders correctly in the tags, captions and the sting (चिरंजीवी V).

## Known limits
- **The child Krishna** is the adult rig with a larger head, seated: he reads as young, but not as an infant.
- **The Kripa silhouette** is Drona's library pose with a bow. Revisit it once E06 is researched.
- **Yama's buffalo** faces away from Markandeya, because props can't flip.

## Render check (2026-12-02)
- **Sync:** EN 239/239 and HI 244/244 words, 0 off-sync, max drift 0. The videos are 96.7 s (EN) and 100.1 s (HI) with the end card; speech ends at 94.4 / 97.8 s.
- **Motion sheets** were sampled at 5 / 35 / 70 / 95 % of every shot: no layout faults. The shrine, the noose, Shiva rising, the sage half in the sea and the child on the couch all read as planned.
- **Inserts that flashed by**, each with its new cue word (previous spec in `review/03-scenes.pre-render-fix.json`):

  | Shot | Was | Now cut on (EN / HI) |
  |---|---|---|
  | s01b, the light burst | 0.9 s | "and" / "और" |
  | s03b, the two paths (HI) | 0.8 s | "He" / "मृकण्डु" |
  | s07c, Yama restored | 1.5 s | "plea" / "विनती" |

  The shortest shot left is s01b, at 1.3 s.
- **Thumbnails:**
  - EN: "Death Came. / Death Lost." The first version, "Death Came for Him.", ran off the edge.
  - HI: "मौत लेने आई, / और हार गई".
  - Both show Yama looming over the boy at the linga.

## v1.2 (2026-12-02): Bhagavata line removed
- **Beat 12** is now only "That's why he's a Chiranjeevi." Its shots are one close-up of the ancient sage with the Chiranjeevi tag. The Shiva-blessing shot and the "Bhagavata Purana" tag are gone; `shiva/blessing` stays in the library.
- **Source credit:** "Temple tradition (Tamil Nadu) · Mahabharata, Vana Parva". Previous spec in `review/03-scenes.pre-v1.2.json`.
- **Re-rendered:** EN 89.8 s, HI 93.6 s with the end card; sync 222/222 and 226/226, 0 off-sync. Thumbnails unchanged.
