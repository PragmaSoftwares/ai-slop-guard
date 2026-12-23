# Scoring and reporting

Rubric version **0.2**. Turns findings into a band, a confidence level, a conclusion and four area scores.

The signal score is a weighted count of distinct pattern families in one segment, after allowing for genre. It is not a probability, not a share of AI-written text, not calibrated and not comparable with other tools. Thresholds are initial values; changes are recorded in the project changelog.

## Rubric

Score each segment (author, speaker or section) separately.

| Finding | Points |
|---|---|
| Each Strong family (A1 to A4) | 3 |
| Each Moderate family (B, C, pervasive D, D7, F1 with a known context) | 2 |
| Each Weak family (E, non-pervasive D) | 1, only when a Strong or Moderate family is present; Weak total capped at 3 |
| A Moderate family recurring in three or more separate paragraphs or messages | +1 each, capped at +3 |

- A family is one signal ID: C1, C2 and C4 are three families and score separately. The letter groups (A to F) only organise the list and matter for the breadth rule. Count each family once per segment. Only findings that survived their keep rule and the genre notes count. F2, F3, G1, segment contrast and non-signals never score.
- Counterevidence never subtracts points; it lowers confidence.
- **Breadth:** High needs findings from at least two letter groups; otherwise cap at Moderate.
- **Artifact floor:** an unambiguous artifact (A1, A2 or A3, or an A4 fingerprint naming an AI tool) sets the band to at least Moderate in every length band and the conclusion to "AI-like patterns present". It never lifts to High. Tag the badge "(artifact floor)" only when the points alone would have given a lower band.
- **Genre clusters:** before settling on a low score in a structured genre, run the D7 test.
- **Language cap:** see `languages.md` (cross-language families only, confidence Low, band at most Moderate unless an unambiguous artifact is present).

## Length bands and abstention

Use the authored word count after exclusions (tallied per paragraph, see `SKILL.md`).

| Authored words | Low | Moderate | High | Highest confidence |
|---|---|---|---|---|
| Under 50 | Insufficient evidence, or Moderate with an unambiguous artifact | | | Low |
| 50 to 149 | 0 to 2 | 3 to 5 | 6 or more | Moderate |
| 150 to 599 | 0 to 3 | 4 to 7 | 8 or more | High |
| 600 or more | 0 to 4 | 5 to 9 | 10 or more | High |

Report **Insufficient evidence**, whatever the score, when: the segment is under 50 authored words with no unambiguous artifact; the text is mostly template, boilerplate or quotes; authorship is unknown and cannot be separated; extraction damage makes patterns unreadable; or the input is empty, not prose or not the intended text.

## Confidence

About the reliability of the reading, not authorship. Start at **Moderate**.

- **High** when all hold: 150+ authored words, one clear author, genre identified, findings (or their absence) consistent across the text.
- **Low** when any holds: translated or not English, mixed or unclear authorship, mostly template, unclear genre that the findings depend on, extraction damage.
- **Masked by genre:** when the band is Low and two or more candidates were set aside only because the genre expects them, confidence is at most Moderate, and the card adds the caution line under the bars.
- Template suspicion does not lower confidence for an unambiguous artifact. Never exceed the length band's cap.

## Conclusion and verdict sentence

This is the only list of verdict sentences. Use the sentence word for word (translated outside English), without the quotation marks shown here. Add any qualification as a note, not in the Verdict line.

| Band | Confidence | Conclusion | Verdict sentence |
|---|---|---|---|
| Insufficient evidence | any | Inconclusive | "There is too little assessable text for a reading. Authorship remains inconclusive." |
| Low | any | Few observable signals | "Few AI-like writing patterns found. This does not show that a person wrote it." |
| Moderate from the artifact floor only | any | AI-like patterns present | "An assistant artifact was found, which is consistent with AI tool use. It does not show who wrote the text or how much." |
| Moderate | Low | Inconclusive | "Some AI-like writing patterns were found, but confidence is too low for a firm reading. Authorship remains inconclusive." |
| Moderate or High | Moderate or High | AI-like patterns present | "AI-like writing patterns detected. Authorship remains inconclusive." |

"Moderate from the artifact floor only" means the points alone would have given Low. A Low band never sits next to "patterns present"; Moderate or High never next to "Few".

## Area scores

Derived from the same counted findings; they add no evidence.

| Area | What it asks | Families counted against it |
|---|---|---|
| Language | Does the wording sound natural? | B1, B2, B4, B6, C4, C5, E1 to E4 |
| Structure | Do sentence and paragraph shapes vary the way people write? | D1 to D5, D7 |
| Context | Does it have real, specific details tied to the situation (names, dates, numbers)? | A2, C1, C2, C3, C6, C7, F1 |
| Voice | Does a real person come through? | A1, A3, A4, B3, B5, D6 |

Area = 100 − 10 × (rubric points of its counted findings, including recurrence), floored at 0, rounded to 5. Strong = 30, Moderate = 20, Weak = 10, recurrence = 10.

- Use exactly the findings and points that produced the band: the area deductions before flooring at 0 add up to 10 × the band's points. Uncounted Weak findings, segment contrast, G1, F2, F3 and non-signals never lower an area. Counterevidence never raises one. No judgement is added after the arithmetic, so identical findings give identical scores.
- An area with no counted finding is `100 · none counted` (in JSON: score 100, `reason` starting "None counted"). It is not proof of anything. When a family was skipped (English word lists on a non-English text), say so in the reason or a note.
- Insufficient evidence: every area `n/a` (JSON `null`) with the reason. There is no overall number; the overall result is the band.

Example: A1 (3) + B1 (2) + C1 (2) + E1 (1) = 8 in the 150–599 band, breadth met: High. Areas: Language 70, Structure 100 · none counted, Context 80, Voice 70.

## Wording

| Use | Avoid |
|---|---|
| "shows AI-like patterns", "few observable signals" | "AI-generated", "human-written", "authentic" |
| "contains a chat-assistant artifact, consistent with AI tool use" | "proves", "shows an AI tool was involved" |
| "the anecdote lacks checkable detail" | "fabricated" |
| "a question about the project would clarify" | "cheated", "confront them" |

Rubric arithmetic ("signal score 6, 150–599 band: Moderate is 4–7") appears only in Explain's band basis, never on a Detect card or in JSON `verdict_text`.
