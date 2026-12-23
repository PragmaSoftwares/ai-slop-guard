# Languages

Record the language of the text and of the request in the scope line (and `input.language` in JSON).

## Assessing the text

- **English, including regional varieties** (American, British, Scottish, Irish, Australian, Nigerian, Indian, Singaporean, Philippine and others): full framework; regional conventions are non-signals.
- **Other languages (experimental):** use only cross-language families (artifacts, including literal Markdown in a social post, count in every language): A1 to A4, D1, D4, D7, C3, C7, F1 and segment contrast. Skip the English word and phrase lists (B1 to B6 phrasings, C4, C5, E1 to E4) unless the text uses an English phrase, and say so in a note. Confidence is Low; the band is capped at Moderate unless an unambiguous artifact is present. Add "(experimental, cross-language signals only)" to the Confidence line.
- **Scots, Scottish Gaelic and other languages with little published AI-pattern research:** Insufficient evidence unless an unambiguous artifact is present. Dialect spelling or grammar is never a signal.
- **Mixed-language text:** assess only the English parts with the full framework, and say so.

Language packs, when present, live in `references/language-packs/<code>.md` (BCP 47 code); load the one for the text's language with this file.

## Writing the report in another language

Write the whole report in the language of the request; a rewrite stays in the language of the text. Quotes stay in the language of the text. JSON keys and enum values stay English; all JSON free text follows the request, including `verdict_text` and `disclaimer`.

Translate every fixed string, not just the prose; an English label or footer left in a non-English report is an error, and so is the English label shown beside its translation ("AI-writing signals → ..."). Check this list before output:

- Card: the title line ("AISlopGuard · Detect" may keep the product name), "words", "AI-writing signals", the badge word (LOW, MODERATE, HIGH, INSUFFICIENT EVIDENCE), "Confidence in observations" and its level, "Area scores (0–100, higher = more natural)", the four area labels (translate their plain meaning: wording, structure, context, voice), "none counted", "n/a", the caution line, "Counter-evidence", "Examples" and the plain signal names, "Verdict" and the verdict sentence, every note label, and the footer.
- Rewrite card: "Before", "After (fresh check)", "What changed", "Left out", "Fresh check", "Left as is", "Needs your input", "Preservation check" and its items, and the closing note.
- Explain and Compare: every heading and row label.

## Right-to-left scripts (Hebrew, Arabic and others)

- Right-to-left is never a reason to keep English: translate the badge, area labels, note labels and footer exactly as in any other language.
- Keep each bar line in the order label, bar, number, with Western digits. The translated label and the translated "none counted" are the only words on a bar line; put no annotations there or on the badge line.
- Put each quote on its own list line inside quotation marks, so the host's bidirectional layout cannot split it around bar characters. Copy quotes intact, never reversed or transliterated.
