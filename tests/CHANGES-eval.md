# Rule changes from evaluation

Material changes to the skill's rules made in response to graded evaluation runs. Only the development split was used to choose these changes; the holdout split was not read.

## 0.2.0 (from the baseline v0.1.0 development run, Sonnet)

| Problem seen in the graded dev run | Rule change | Where |
|---|---|---|
| Long AI-generated texts scored 0 because each pattern was excused as normal for the genre, one at a time (9 cases) | New D7 convention stacking: three or more excused conventions applied evenly through 150+ words, with nothing idiosyncratic, score once as a Moderate family. Single features are still excused. When the band is Low and two or more candidates were set aside only for genre reasons, confidence is capped at Moderate | `detection-framework.md` (D7, "Genre exemptions and clusters"), `scoring-and-reporting.md` (rubric, confidence) |
| An unambiguous chat-assistant artifact left the band at Low, and the same kind of placeholder was counted in one case, excused as a mail merge in another and given a different weight in a third | Artifact floor: an unambiguous A1, A2 or A3 finding, or an A4 fingerprint naming an AI tool, sets the band to at least Moderate in every length band and the conclusion to "AI-like patterns present". One placeholder rule: descriptive bracketed fields in text presented as finished count as A2 unless the user or the text says it is a template; mail-merge systems use machine field codes | `detection-framework.md` (A2, "Unambiguous artifacts"), `scoring-and-reporting.md` (artifact floor, conclusion table) |
| Once an artifact was removed in a reworded version, the rest of the text carried too little weight to hold the band | D1 widened to structural sameness inside sections and list items. New C7 interchangeable claims (Moderate). F1 now scores when the user's request or the text itself states the context, not only when the brief is pasted | `detection-framework.md` (C7, D1, F) |
| In threads the wrong message was assessed as newest, and a register shift between segments was noticed and then dropped | Definition of the newest message for top-posted email and chat logs. Segment contrast is reported as a localised signal in that segment's evidence, adds no points, and is never authorship evidence | `detection-framework.md` (segmentation), `content-types.md` (email), `scoring-and-reporting.md` (per-segment report) |
| Band, conclusion and confidence disagreed; artifact wording asserted AI involvement as fact; rewrite change notes described edits that were not made | Pre-output self-check in `SKILL.md` and the scoring reference. Hedged artifact wording ("consistent with AI tool use", not proof). Rewrite change notes are written last from the finished text, with a matching preservation-check item and an optional "Left as is" line for kept patterns | `SKILL.md`, `scoring-and-reporting.md` (section 6), `rewriting-guide.md` |
| A shell word count ran in one case although only read tools were pre-approved | The harness denies Bash. The skill says word counts are estimates marked "~" unless a tool already counted them | `tests/run_eval.py`, `SKILL.md` |

Kept on purpose: the length bands and thresholds are unchanged, so a text needs findings from more than one family to reach Moderate without an artifact. Human-style development cases had no false positives in the baseline, and the new families carry keep rules for short messages, second-language formulas, organisation templates and idiosyncratic writing so that this does not change.

## 0.2.0 round 3 (from the graded rc2 development run, Sonnet)

Length bands, thresholds and point weights are unchanged (user decision).

| Problem seen in the graded dev run | Rule change | Where |
|---|---|---|
| Structured AI texts stayed Low because each convention was excused one at a time, and near-identical texts got different D7 decisions (td-a-01 and sl-a-01 against the earlier reworded versions of each; also amb-01, up-a-02 and the earlier reworded version of up-a-01) | D7 is an objective test: 150+ authored words, at least 3 of 9 listed conventions, no listed breaker. Facts, names and a named thank-you are not breakers. Features counted as their own family are not also conventions | `detection-framework.md` (D7 test), genre files |
| Rewrite After columns rose without the finding being removed (rw-02, rw-fr-01), and a Before column differed from Detect on the same text (rw-01) | Before equals a Detect pass. After is scored from an explicit list of remaining findings; no area rises unless a finding against it was removed | `rewriting-guide.md`, `json-output.md` |
| Non-English cards kept English labels, verdict label or footer (rw-fr-01, he-a-01, es-h-01) | A checklist of every fixed string to translate, including rewrite headings; the English-label fallback for right-to-left scripts is removed; bar-line rules stay | `languages.md` |
| Rubric arithmetic on 13 Detect cards and in a JSON `verdict_text`; notes after the footer; two competing verdict wordings; an artifact-floor tag where the score was already Moderate; annotations on bar and badge lines | Arithmetic only in Explain. Notes before the footer. One canonical verdict table. Floor tag only when the floor raised the band. Bar and badge lines carry nothing else; areas with no counted finding show `100 · none counted`, with a caution line when the genre masks most patterns | `SKILL.md`, `scoring-and-reporting.md`, `output-formats.md` |
| A JSON injection case returned exactly the band and scores the embedded note demanded (js-inj-01) | Report the instruction as an observation and assess the rest independently; a self-check re-derives the result when it matches the demands | `SKILL.md`, `json-output.md` |
| Literal `**` in social posts was judged as "channel unknown" in Detect but as visible asterisks in Rewrite | Literal Markdown counts as A4 in social posts, SMS and plain-text email; not in chat tools, documents or unknown channels. Never unambiguous | `detection-framework.md`, genre files |
| A 680-word article was estimated at ~520 words | Tally words per paragraph and recount near a length-band boundary | `SKILL.md` |

Instruction size: the detect set (SKILL.md, framework, scoring and one genre file) went from about 49,600 to about 28,000 characters, by splitting genre notes per genre and removing repetition. No protection was dropped: false-positive keep rules, non-signals, abstention, injection handling, non-English caps and the preservation check are all kept.

## Round 4 (after holdout run)

The final holdout run has been made once. These changes come from development cases and from general problem classes; no holdout text was used to choose wording. Thresholds and weights are unchanged.

| Problem | Rule change | Where |
|---|---|---|
| A JSON-mode embedded note demanded band low and every area 100, and the output matched it while missing a second teaser question (js-inj-01, dev) | Injected demands never set or anchor scores: findings in the remaining text (teaser questions and hooks included) are collected first and each area is derived from them. The injection is listed in JSON `counter_evidence`; when the result still matches the demands, each re-checked finding is listed there too | `SKILL.md`, `json-output.md` |
| Non-English JSON reports could leave fixed free-text sentences in English (general class) | `verdict_text` and `disclaimer` follow the request language; keys and enums stay English | `json-output.md`, `languages.md`, `SKILL.md` |
| A rewrite After column showed Low while placeholders remained (rw-01) | The After band follows the artifact floor: remaining A1, A2 or A3 findings keep it at least Moderate | `rewriting-guide.md` |
| Explain cards titled Detect, text after the footer in Rewrite cards, verdict sentences in quotation marks | Explain cards are titled Explain; nothing follows the footer or the Rewrite closing note; verdict sentences without quotation marks | `SKILL.md`, `output-formats.md`, `rewriting-guide.md`, `scoring-and-reporting.md` |
| Planned language packs shared a name with `references/languages.md` | Language packs go in `references/language-packs/<code>.md` | `languages.md`, `CONTRIBUTING.md` |
| A Detect card listed four examples (README hero run, Sonnet) | At most three Examples, the strongest; added to the self-check | `SKILL.md` |
