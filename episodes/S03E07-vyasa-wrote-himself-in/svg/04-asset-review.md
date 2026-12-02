# Asset review: S03E07

All made in code from the library rigs (no external generator). Scripts: `svg/make-concepts.py` (looks), `svg/make-cast.py` (poses), `svg/make-props.py` (props). No new background.

## Concept picks (`svg/concepts/sheet.png`) — owner to confirm
| Character | Pick | Why |
|---|---|---|
| **Vyasa** | **B**: dark skin, tawny matted hair and beard, white cloth | The text's picture: dark (*kṛṣṇa*, 1.99.14), tawny matted hair, brown beard (1.100.5). A is the same sage rig in bark-brown, too close to Sharadvan (S03E06); C's grey hair reads older than the epic's middle years. White keeps him apart and dignified. |
| **Vyasa, young** | (follows B) the pandu rig, tawny topknot, bark cloth, sacred thread | "Grown at once" (1.54.3): a young ascetic, not a child. |
| **Satyavati** | **A**: dusky skin, river-blue sari with a gold border, a braid | The fisherman's daughter on the Yamuna; the blue ties her to the river. As queen (years later): a gold crown, grey in her hair, bangles. |
| **Parashara** | one look: the sage rig, grey hair, saffron cloth | On screen once, apart from the mother and baby. |
| **Vaishampayana** | one look: the pandu rig as a young brahmin, white, with a palm-leaf book | On screen once, reciting. |

## Filed to the library
- `assets/characters/vyasa/`: writing, seated-calm, appearing, young-leaving (+ character.json)
- `assets/characters/satyavati/`: holding-baby, farewell, queen-thinking (+ `__eyes-closed`), queen-welcome
- `assets/characters/parashara/standing-calm`, `assets/characters/vaishampayana/reciting`
- `assets/props/`: veda-split, three-cradles, vyasa-family-tree, fire-altar, seven-sages-vyasa
- Sheets: `svg/review/cast-sheet.png`, `svg/review/props-sheet.png`

## Fixes made while checking
- **Vyasa writing:** the arms first hung at his sides with the book floating; the arms now come forward, the stylus hand over a palm-leaf book on his lap.
- **Satyavati welcoming:** the near arm crossed her waist awkwardly; it now hangs, the far arm open toward her son.
- **veda-split:** the two middle books overlapped; the four are now spread apart.
- **Accuracy:** no Ganesha anywhere (the scribe story isn't in the critical edition); Vyasa holds his own palm leaves. The cradles show nothing of how the three were born.

## Stills check (2026-12-02, `render/stills-en`, estimated timing)
- Every shot renders with real assets; no placeholders.
- Fixed: Vyasa seated was small in the hermitage shots (s04b, s08, s10b: scale 0.95 → 1.25–1.3); the cradles were small (1.3 → 1.6); the family tree sat under the captions (moved up to y 0.40); the fire altar stood below the courtyard floor (y 0.86 → 0.82); the hook shot's armies covered Vyasa (pushed back, Vyasa larger).
- To check at render: the hook (s01, thumbnail candidate) with real timing; s02b (the baby is small in Satyavati's arms).
