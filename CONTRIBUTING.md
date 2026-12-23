# Contributing to AISlopGuard

Thanks for helping. AISlopGuard is instructions only: Markdown files that an agent reads. Most contributions are edits to those files, examples or tests.

## Ground rules

- **Public material only.** Never submit real emails, chats, proposals, names, client details or anything confidential, even anonymised. Write synthetic examples from scratch, or use text whose licence allows it and say where it came from.
- **No authorship claims.** Changes must keep the skill from stating who wrote a text or giving a probability of AI authorship.
- **No external services.** Don't add detector APIs, telemetry, network calls or required MCP servers.
- **Original wording.** Write rules, examples and word lists in your own words and structure. Don't copy them from other projects or publications.

## Changing a pattern

A new or changed signal family needs:

1. At least two synthetic examples where the pattern should count.
2. At least two examples of legitimate human use where it should not count, and a keep rule that covers them.
3. A note on which genres it applies to (update the matching files in `references/genres/`, or `content-types.md` for unclear, mixed, translated, template or creative text).
4. A check that it does not disproportionately fire on formal, regional or second-language English.

Prefer folding a new tell into an existing family over adding a new one. Repeat a failure with different wording before adding a rule for it.

## Language packs

Support for languages other than English is experimental: the skill uses only cross-language signals there. Native speakers can help by adding a language pack at `skills/ai-slop-guard/references/language-packs/<code>.md`, where `<code>` is a BCP 47 language code such as `es`, `fr`, `ar` or `he`. A pack should cover:

1. Patterns that model output shows in that language, each with at least two synthetic examples and a keep rule, like the families in `detection-framework.md`.
2. Set phrases, formal registers and regional conventions that must never count, because people write them every day.
3. Notes on translation, mixed-language text and, for right-to-left scripts, how the card should be laid out.
4. Sources for each pattern.

Open a pull request with the pack, add a row for it to the references table in `SKILL.md`, and say which variety it covers. Please don't submit empty placeholder files.

## Changing the output or JSON schemas

The card layout lives in `SKILL.md`, `references/output-formats.md` (Explain and Compare) and `references/rewriting-guide.md` (the Rewrite card); the JSON shapes live in `references/json-output.md` and `schemas/`. Keep them in step. Schemas must stay strict-mode compatible with both the Claude and OpenAI structured-output APIs (see `schemas/README.md`), and a breaking change needs a new major `schema_version` and file name.

## Changing the rubric

Rubric changes must be tested on the development set, never tuned on the holdout set. Record the old and new thresholds, the reason and the evidence in `CHANGELOG.md`, and bump the rubric version in `scoring-and-reporting.md`.

## Before opening a pull request

```bash
python3 scripts/check_repo.py
python3 scripts/build_release.py --check
python3 tests/validate_report.py --json examples/*.json
```

`check_repo.py` checks that versions, names and descriptions match across manifests, the `SKILL.md` frontmatter, JSON syntax, the icon, the paste bundles, relative links and local paths. If you changed `SKILL.md` or a reference file, run `python3 scripts/build_release.py` first and commit the regenerated `dist/*-bundle.md`. The last command validates the example JSON against `schemas/`. If you have Claude Code installed, also run `claude plugin validate .`. See `AGENTS.md` for the full sync rules.

Keep `SKILL.md` short: every word is read on each use. Put detail in the reference files and link it from the table in `SKILL.md`.

## Reporting problems

Open an issue with the input (synthetic, please), the request you made, the host and model, and what the skill got wrong. False positives on human writing are especially useful.
