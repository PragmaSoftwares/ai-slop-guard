# Output formats

Layouts beyond the Detect card in `SKILL.md`: Explain, Compare, abstention and threads. The Rewrite card is in `rewriting-guide.md`; JSON is in `json-output.md`; other languages in `languages.md`.

## Shared rules

- Plain Markdown: no HTML, colour or images; meaning never depends on colour or emoji. Bars and badges go in a `text` code block, labels padded so bars line up.
- Areas as in the `SKILL.md` card: Language (natural wording), Structure (varied sentence and paragraph shapes), Context (specific details tied to the situation), Voice (a real person comes through).
- A bar is 20 characters (one `█` per 5 points, `░` for the rest), then the number. An area with no counted finding shows `100 · none counted`; a null score shows `n/a` with no bar. Bar lines and the badge line carry nothing else.
- The overall result is the band only. Never an overall number, a percentage or a probability.
- Verdict sentences come word for word from the conclusion table in `scoring-and-reporting.md`, without quotation marks.
- Notes go after the verdict and before the footer; the footer is the last line of the report.

## Explain

The card titled "AISlopGuard · Explain" (not Detect), then:

- **Evidence:** every counted finding as `"quote" (plain name (ID), Strong/Moderate/Weak, area)`: why it counts here, the plausible human explanation, and what would change the reading.
- **Set aside:** candidates excused by a keep rule or genre note, one line each. For structured genres, the D7 test result with the convention letters and any breaker.
- **Band basis:** the families with their points, the length band and its thresholds, and whether the breadth rule, artifact floor or language cap applied. This is the only place rubric arithmetic appears; label it "rubric arithmetic, not an overall score".
- **What this cannot tell you:** authorship, the share of AI involvement, intent, or accuracy.

In Explain, move the footer from the card to the very end, after these sections.

## Compare

```text
AISlopGuard · Compare
                         Sample A                    Sample B
Words                    ~50                         ~170
AI-writing signals       LOW                         MODERATE
Confidence               Moderate                    Moderate
Language                 ████████████████████ 100    ██████████████████░░ 90
Structure                ████████████████████ 100    ████████████████░░░░ 80
Context                  ████████████████████ 100    ████████████░░░░░░░░ 60
Voice                    ████████████████████ 100    ████████████████████ 100
```

Then **Attribution basis** (the user's labels), **Differences** (after allowing for genre, audience, topic, language, editing and time), **Differences the controls explain**, the verdict "A change in style is not evidence of AI use on its own.", and the footer. In Compare, "none counted" may be left off the columns to keep them aligned. With three or more samples, one row per sample and numbers without bars.

## Abstention and threads

- **Insufficient evidence:** keep the card, every area `n/a`, and replace the Examples list with one line saying why (too short, mostly template, translated, unclear authorship, damaged). Use the Insufficient-evidence verdict sentence and add a note on what more text would allow.
- **Empty or non-prose input:** no card. Say what was received and ask for the text.
- **Threads and mixed documents:** one card for the newest message (or the segment the user asked about), then a **Segments** note listing the other segments with their band, or "not assessed (under 50 words)". Report a segment contrast in the Examples of the segment it describes, labelled "segment contrast".
