# Voice Direction: S02E01

**Voice:** ElevenLabs `5gaEGrWSk4v20HMfIhgC`, model `eleven_v4` (PIPELINE.md Stage 5), the channel's narrator, for EN and HI. One full take per language, beats as paragraphs; delivery from the inline tags.
**ElevenLabs flow:** `WnznNW6bFOdFYNu4ZOjF` ("S02E01 Ashwatthama: voice"). The old channel flow `NvM1H2Qyly5DBYGmdnbi` now answers "You do not have access to this template" and is gone from the flow list (2026-12-09); nothing was charged by that failed call.
**Narration:** script v3.1 (2026-12-09), after the owner approved the silent preview (Stage 4b, 2026-12-09).
**Word times:** EN from offline Whisper (`small.en`, word timestamps) on the real take: free, and measured from the audio rather than echoed from the prompt (Scribe's free queue was busy). HI from Scribe (no multilingual Whisper model cached).

**The arc:** a grave question (cursed… why?) → plain storytelling with a somber turn at the trick → tense and low for the raid, soft at the five sons → urgent for the hunt → grave for the unborn baby → solemn, then Krishna stern and measured → somber for the jewel, a pause, warm relief at "And the baby?" → mysterious for "still wanders", firm for the number → intrigued tease.

## Prompts (as sent; the tags are not spoken)
### EN
```
[grave, intrigued] Krishna himself cursed this warrior to wander the earth for three thousand years, alone and sick. [pause] [intrigued] Why?

[storytelling] His name was Ashwatthama. [somber] In the great war, his father was killed by a trick.

[tense, low] So on the war's last night, he took revenge. He crept into the camp of his enemies, the Pandavas, and killed their sleeping warriors, [softly] and their five young sons.

[urgent] The Pandavas hunted him down. He fired the deadliest weapon there is, [tense] and couldn't take it back.

[grave] So he turned it on an unborn baby, the last heir of the Pandavas.

[solemn] That's when Krishna cursed him: [stern, measured] "The baby will live. And you will wander three thousand years: alone, smelling of pus and blood, with every disease."

[storytelling] The Pandavas let him live, but took the jewel he was born with, the one that kept disease away. [somber] Now nothing could protect him from the curse. He walked into the forest. [pause] [warm] And the baby? Krishna saved him himself. He grew up to be a king.

[mysterious, softly] Some say Ashwatthama still wanders. [firm] The Mahabharata says three thousand years.

[intrigued] Next on Shraap: the curse on Duryodhana's thigh.
```

### HI
```
[grave, intrigued] ख़ुद कृष्ण ने इस योद्धा को शाप दिया: तीन हज़ार साल धरती पर भटको, अकेले और बीमार। [pause] [intrigued] क्यों?

[storytelling] इनका नाम था अश्वत्थामा। [somber] महायुद्ध में इनके पिता को छल से मारा गया था।

[tense, low] तो युद्ध की आख़िरी रात, इन्होंने बदला लिया। दुश्मनों, यानी पांडवों के शिविर में चुपके से घुसे, और सोते योद्धाओं [softly] और पांडवों के पाँच बेटों को मार डाला।

[urgent] पांडवों ने इन्हें ढूँढ़ निकाला। तब अश्वत्थामा ने सबसे भयानक अस्त्र छोड़ा, [tense] पर उसे वापस नहीं ले पाए।

[grave] तो उसे एक अजन्मे बच्चे पर मोड़ दिया, पांडवों के आख़िरी वारिस पर।

[solemn] तब कृष्ण ने शाप दिया: [stern, measured] "बच्चा जिएगा। और तुम तीन हज़ार साल भटकोगे: अकेले, पीप और ख़ून की गंध लिए, हर रोग से घिरे।"

[storytelling] पांडवों ने उनकी जान बख़्श दी, पर जन्म से माथे पर लगी वो मणि ले ली, जो हर रोग दूर रखती थी। [somber] अब शाप से उन्हें कोई नहीं बचा सकता था। वो वन में चले गए। [pause] [warm] और बच्चा? उसे ख़ुद कृष्ण ने बचाया, और वो बड़ा होकर राजा बना।

[mysterious, softly] कुछ लोग कहते हैं, अश्वत्थामा आज भी भटक रहे हैं। [firm] महाभारत कहता है: तीन हज़ार साल।

[intrigued] शाप में आगे: दुर्योधन की जाँघ का शाप।
```

## Takes
| Lang | Status |
|---|---|
| EN | ✅ node `LHzCCXbVLZJuHcMoe1CE`, generation `6T5TIHsnauqkbxAWt6DV`, 1,241 credits · 69.1 s take · word times from offline Whisper (`audio/en.whisper.json`) · 181/182 words matched ("Shraap" interpolated; Whisper hears "Shrop": a listen item, as in S03E07) · every word spoken, no tag read aloud · natural pauses already where wanted (0.64 s before "Why?", 0.68 s before "And the baby?"), none added · **speech ends 70.2 s with the sting** |
| HI | ✅ node `uREnIiR5ojx4gEluC2fs`, generation `43DjzjKuie20kNLXhZOi`, 1,133 credits · 74.9 s take · Scribe node `ozQ2gQoR7fvXJc54IRzE` (retried 2026-12-09 after the busy queue; free) · tags dropped from the echoed transcript (`audio/hi.scribe.json`) · 188/188 words matched · measured pauses 0.62 s before "क्यों?" and 0.50 s before "और बच्चा?" (Scribe's word starts within ~0.05 s of them), none added · **speech ends 76.4 s with the sting** · **needs a human listen** |

**Files:** `audio/<lang>.take.mp3` (the raw take), `en.whisper.json` (word times), `<lang>.mp3` + `<lang>.timestamps.json` (imported by voice:import).

**Length:** EN 70.2 s, HI 76.4 s, inside the series' 75–85 s band or just under it.
