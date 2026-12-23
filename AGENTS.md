# AGENTS.md

Rules for coding agents and contributors working on this repository. Read `CONTRIBUTING.md` for content rules (synthetic examples only, no authorship claims, no external services).

## Layout

- `skills/ai-slop-guard/` is the only copy of the skill: `SKILL.md`, `references/`, `agents/openai.yaml`. Never add a second `SKILL.md`, a copy of the folder or a symlink; every host manifest points at this folder.
- Host manifests: `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.agents/plugins/marketplace.json`, `gemini-extension.json`. See `docs/distribution.md`.
- `dist/*-bundle.md` are generated paste bundles. Don't edit them by hand.
- `schemas/` holds the JSON schemas; `examples/*.json` must validate against them.
- `tests/` is the evaluation harness. Never tune the skill on the holdout split.

## Keep in sync

- **Version:** `SKILL.md` `metadata.version`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `gemini-extension.json`, and the newest `CHANGELOG.md` heading. Marketplace entries have no version.
- **Description:** one sentence, identical in every manifest and both description fields of `.claude-plugin/marketplace.json`.
- **Short description:** 30 characters or less, identical in `.codex-plugin/plugin.json` (`interface.shortDescription`) and `agents/openai.yaml`.
- **Icon:** `assets/icon.png`, a square 1024 px PNG, referenced by the Claude, Codex and Grok Build manifests.
- **SKILL.md frontmatter:** only `name`, `description`, `license`, `metadata` (plus `compatibility` or `allowed-tools` if ever needed). `name` matches the folder. Description at most 1,024 characters.
- **Paste bundles:** after any change to `SKILL.md` or a reference file, run `python3 scripts/build_release.py` and commit the updated `dist/*-bundle.md`.
- **Card and JSON:** the card layout lives in `SKILL.md` and `references/output-formats.md`; JSON shapes in `references/json-output.md` and `schemas/`. Change them together.

## Before a pull request

```bash
python3 scripts/check_repo.py
python3 scripts/build_release.py --check
python3 tests/validate_report.py --json examples/*.json
claude plugin validate .            # if Claude Code is installed
```

Scripts use the Python 3.9 standard library only. Keep `SKILL.md` short: every word is read on each use; put detail in the references.

## Releases

Releases are cut by pushing a `vX.Y.Z` tag; `.github/workflows/release.yml` builds and publishes everything. Before tagging, bump the version everywhere above and replace `(unreleased)` in the changelog heading with the date. Full steps: `docs/distribution.md`.

## Public hygiene

Everything here is public. No personal data, real names of clients or correspondents, private prompts, credentials, provider configuration or local machine paths. `check_repo.py` fails on local user paths; scan for the rest before committing.
