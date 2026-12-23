# Changelog

All notable changes to AISlopGuard are recorded here. Versions follow [Semantic Versioning](https://semver.org/). Keep the version in `skills/ai-slop-guard/SKILL.md` (`metadata.version`), `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json` and `gemini-extension.json` in step with the newest heading below; `scripts/check_repo.py` checks it.

## 1.0.0 (2026-12-24)

Initial release.

- AISlopGuard checks writing for patterns common in AI-generated text and reports what it sees, with the counter-evidence and the limits. It never says who wrote the text.
- Detect (the default) gives a short card with an overall level, area scores and examples. Explain adds every finding with its reasoning. Compare sets two or more samples side by side.
- Rewrite, only when asked, revises the text and keeps every fact. It then checks the rewrite fresh and shows before and after scores, what changed and what was left out.
- Add "as JSON" to any request to get one object that follows a published schema.
- Works as an Agent Skill in Claude Code, Codex, GitHub Copilot, Grok Build, Cursor, the Gemini CLI and Antigravity, as an upload in Claude.ai, Claude Desktop, ChatGPT, the Gemini app and other apps, and as a paste-in bundle for chat apps without skills. Only Claude Code was tested; the other hosts were checked against their documentation.
- The versions below were development steps and were never released on their own.

## 0.2.1 (not released)

Rewrite now checks its own work fresh.

- After rewriting, AISlopGuard runs a new Detect pass on the rewritten text, as if it had just been pasted in, instead of ticking off the original findings. If that check still finds patterns, it revises once more and checks again. The After column comes from the last check and is labelled "After (fresh check)"; the closing note still says it is AISlopGuard's own reading, not a detector result.
- A new "Fresh check" line on the rewrite card says what the first check of the rewrite found and fixed.
- If the only findings left need facts only the writer has, the second edit is skipped and the writer is asked for those facts instead (`revision_passes` 0).
- The rewrite never adds placeholders or bracketed questions of its own. Questions for the writer go under "Needs your input", and only placeholders that were already in the original are kept.
- A request to get past AI detectors: the skill declines that goal in one line and still gives the full scored rewrite. If the user says AI help must be declared where the text is going, it declines the rewrite as well.
- Left out now also quotes substantive phrases that were softened (for example "built a strong foundation in" becoming "worked with"), and the preservation check now sets the finished rewrite beside the original, not beside an earlier draft.
- JSON rewrite reports gain `after_method` (`"fresh_check"`) and `revision_passes` (0 or 1). Schema version stays 1.0, because 1.0 has not been released yet.
- Detection framework wording rewritten in the project's own words, with new examples for most signals. Two plain names changed: B2 is now "Drumroll lead-in" and B5 "Phantom objection". The AI-favourite word list (E1) is regrouped into inflated verbs, abstract nouns and stock adjectives, and the linking words in E2 are now examples, not a closed list. Point values and band thresholds are unchanged, but some keep rules and the E1 and E2 word lists changed, so individual counts can differ.
- Rewriting guide: the protect list, file-editing rule and preservation check were reworded. Its behaviour changes are the ones listed above.
- Test corpus 1.2.0: the reworded AI samples (`ai-reworded`) were regenerated with the project's own prompt, and the rewrite comparison against them was dropped from grading.

## 0.2.0 (not released)

Rubric 0.2, tuned on the development split after the first graded run. Details and reasons: `tests/CHANGES-eval.md`.

- Stack of stock habits (D7): several genre-normal features applied evenly through a long text now score once, instead of each being excused separately. Confidence is capped at Moderate when the genre masks most patterns.
- Artifact floor: an unambiguous assistant artifact sets the band to at least Moderate. One placeholder rule for every request.
- New: Claims that fit anywhere (C7). Widened: Every section built alike (D1). Ignores the situation (F1) is now scored when the request or text states the context.
- Threads: a definition of the newest message. When one part of a thread reads differently from the rest, the signal is reported for that part.
- A self-check before output: band, conclusion and confidence must agree, artifact findings use hedged wording, and rewrite change notes must match the edits made.
- Test harness denies Bash, so word counts are estimates unless a tool already counted them.
- Compact card output for every mode, replacing long prose reports: signal level badge, four area scores (Language, Structure, Context, Voice; 0–100, higher = more natural) with 20-character text bars, one counter-evidence line, up to three quoted examples, a verdict line and a fixed footer. Area scores are derived from the counted findings with a documented table, so identical findings give identical scores; they are n/a with Insufficient evidence. There is no overall number.
- Explain adds the full evidence list and the rubric arithmetic; Compare shows one column per sample; Rewrite shows before and after scores, with the after column labelled as the skill's own assessment and no detector claims.
- JSON mode: one JSON object per request, following versioned schemas in `schemas/` (`detect`, `compare`, `rewrite`, schema version 1.0) that are strict-mode compatible with Claude and OpenAI structured outputs. Example JSON files in `examples/`.
- API guide (`docs/api-usage.md`) with Next.js route handlers for the Anthropic and OpenAI SDKs.
- Language-aware v1 (experimental): outside English only cross-language signals are used, confidence is Low and the level is capped at Moderate unless an assistant artifact is present; Scots and Scottish Gaelic get Insufficient evidence unless an artifact is present. Cards follow the request language; rewrites stay in the text's language. Right-to-left layout notes.
- Examples use a global set of names and registers; the formal-register example is now a UK business letter.
- Second tuning round (thresholds and bands unchanged):
  - Stack of stock habits (D7) is now an objective test: 150+ authored words, at least 3 of 9 listed conventions, and none of the listed idiosyncrasy breakers. Near-identical texts get the same decision.
  - Rewrite scoring: the Before column equals a Detect pass on the same text; the After column is scored from an explicit list of remaining findings, and no area rises unless a finding against it was removed.
  - Injection handling: an instruction aimed at the analyser is reported as an observation, the rest is assessed on its own, and a self-check re-derives the result when it matches the instruction's demands.
  - Card conventions: one fixed set of verdict sentences in the scoring reference; rubric arithmetic only in Explain; notes before the footer; the artifact-floor tag only when the floor raised the band; areas with no counted finding show `100 · none counted`; a caution line under the bars when the genre masks most patterns.
  - Literal Markdown, under AI tool traces (A4), counts in social posts, SMS and plain-text email, and not in chat tools, documents or unknown channels.
  - Non-English reports translate every fixed string (labels, verdict, notes, footer, rewrite headings), with a checklist in the new `references/languages.md`.
  - Word counts are tallied paragraph by paragraph, with a recount near a length-band boundary.
  - Shorter instructions: genre notes split into one file per genre under `references/genres/` (load only the one that fits), the Rewrite card moved into the rewriting guide, and repetition removed across files. A typical detect request now loads about 7,000 tokens of instructions instead of about 12,400.
  - The skill description now leads with how users phrase detection requests.
- Plain-English names: the four areas are Language, Structure, Context and Voice (JSON keys `language`, `structure`, `context`, `voice`), each with a one-line meaning. Signals have plain names (for example "'Not X, it's Y' framing"); cards show the name only, Explain adds the code in brackets, and JSON evidence carries `signal` (code) and `name`.
- Rewrite separates facts from filler: concrete, checkable content is always kept; empty benefit or hype claims may be cut, and every cut is quoted on a new "Left out" line (JSON `left_out`) so the writer can restore it. When unsure, it is kept.
- Round 4 fixes: embedded instructions never set or anchor scores and are listed in JSON `counter_evidence`; non-English JSON translates `verdict_text` and `disclaimer`; the rewrite After band respects the artifact floor; Explain cards are titled Explain, nothing follows the footer, and verdict sentences carry no quotation marks; language packs go in `references/language-packs/`; a card lists at most three examples, the strongest.
- Counting clarification: each signal ID scores separately, even when several come from the same letter group (for example C1, C2, C4 and C6), so polished text with several different signals is no longer under-counted.

## 0.1.0 (not released)

First public draft, not yet evaluated.

- Detect, Explain and Compare modes with segmentation, genre notes, abstention on short or unclear text, and a report contract that separates signal strength, confidence and writing quality.
- Opt-in Rewrite mode with a preservation check for facts, numbers, quotations, qualifiers, requests and voice.
- Signal-family framework (A to G) with keep rules and an explicit list of non-signals.
- Rubric 0.1: thresholds are initial values set before evaluation and will be revised against a development set.
- Install support for the `skills` CLI, manual copies, a Claude Code plugin marketplace and a Gemini CLI extension manifest. Codex UI metadata in `agents/openai.yaml`.
