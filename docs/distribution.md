# Distribution and releases

How AISlopGuard is packaged for each host, how a release is cut, and the repository settings the owner manages. Host details were checked against each vendor's documentation on 2026-12-23.

## Packaging model

There is one skill folder, `skills/ai-slop-guard/`. Every manifest points at it; none copies it, and the repository holds no symlinks (GitHub CLI and plugin hosts read Git blobs, so a symlink would install as a text file).

| File | Read by | Notes |
|---|---|---|
| `skills/ai-slop-guard/SKILL.md` | Every host, `npx skills`, `gh skill` | The skill's main instructions. Frontmatter keys: `name`, `description`, `license`, `metadata` |
| `skills/ai-slop-guard/agents/openai.yaml` | Codex UI | Display name, a short description of 30 characters or less, default prompt |
| `.claude-plugin/plugin.json` | Claude Code, Anthropic's directory | Version, description, `icon`, documentation and support links |
| `.claude-plugin/marketplace.json` | Claude Code; the ChatGPT desktop app reads it as a legacy-compatible marketplace | One entry with `source: "./"` |
| `.codex-plugin/plugin.json` | Codex and the OpenAI plugin directory | `skills: "./skills/"` and an `interface` block (`shortDescription` at most 30 characters, `capabilities: []`, `composerIcon` and `logo`) |
| `.agents/plugins/marketplace.json` | `codex plugin marketplace add` and the ChatGPT desktop app | One local entry with `policy` and `category` |
| `.cursor-plugin/plugin.json` | Grok Build (formerly Cursor) | Metadata and `logo`; skills come from the default `skills/` scan |
| `gemini-extension.json` | Gemini CLI | Name, version and description; skills in `skills/` are bundled |

OpenAI's guide now prefers a portable root `plugin.json` (Agent Plugins schema with `extensions.com.openai`) and treats `.codex-plugin/plugin.json` as a compatibility fallback. Grok Build reads either. This repository uses the separate host folders; a root `plugin.json` that sets `extensions.com.openai` would replace the `.codex-plugin` overlay rather than merge with it, so add one only if you mean to switch.

Keep these in sync (`scripts/check_repo.py` enforces it):

- **Version** in `SKILL.md` (`metadata.version`), `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `gemini-extension.json` and the newest `CHANGELOG.md` heading. Marketplace entries carry no version.
- **Description**, identical in every manifest and in both Claude marketplace description fields: "Agent skill for two jobs: spot AI-like writing patterns with quoted evidence, or rewrite text in a natural voice that keeps every fact."
- **Short description** "Spot and rewrite AI-like text" (29 characters) in `.codex-plugin/plugin.json` and `agents/openai.yaml`.
- **Icon** `assets/icon.png`, a 1024 × 1024 PNG under 2 MB, referenced by the Claude, Codex and Grok Build manifests.

The icon is not in the repository yet. `check_repo.py` warns until it exists, and `claude plugin validate .` reports `ICON_INVALID` as a directory warning. Anthropic's directory takes the icon only the first time a plugin is saved or submitted, so add it before any directory submission.

## Install paths per host

| Host | Install |
|---|---|
| Any agent supported by the skills CLI | `npx skills add PragmaSoftwares/ai-slop-guard -g` (add `-a <agent>` to choose agents; `--list` previews) |
| GitHub CLI | `gh skill preview PragmaSoftwares/ai-slop-guard ai-slop-guard`, then `gh skill install PragmaSoftwares/ai-slop-guard ai-slop-guard --scope user`. It installs the **latest release**, falling back to the default branch only when there are no releases, so a fix on `main` reaches `gh` users at the next release. Pin a version with `--pin v0.2.0` |
| Claude Code plugin | `/plugin marketplace add PragmaSoftwares/ai-slop-guard`, then `/plugin install ai-slop-guard@ai-slop-guard` |
| Codex CLI and IDE | `codex plugin marketplace add PragmaSoftwares/ai-slop-guard`, then `codex plugin add ai-slop-guard@ai-slop-guard`; or copy the skill folder to `~/.agents/skills/` |
| ChatGPT desktop app | Adds the repository as a marketplace through `.agents/plugins/marketplace.json` |
| Grok Build (formerly Cursor) | Plugin from the repository (`.cursor-plugin/plugin.json`), or copy the skill folder to `~/.agents/skills/` |
| Gemini CLI | `gemini extensions install https://github.com/PragmaSoftwares/ai-slop-guard`, or `gemini skills install <git-url>` |
| Antigravity CLI | Copy the skill folder to `~/.agents/skills/` or `.agents/skills/`, or use `npx skills` / `gh skill`. Gemini CLI was replaced by Antigravity CLI on 2026-06-18 for unpaid-tier and Google One users; paid Gemini CLI users keep the extension route |
| Claude.ai, Claude Desktop, ChatGPT skills upload, Gemini app | Upload `ai-slop-guard-skill.zip` from the latest release (folder inside the ZIP) |
| Microsoft 365 Copilot Chat, Perplexity Computer | Upload `ai-slop-guard-skill-flat.zip` (`SKILL.md` at the ZIP root) |
| Chat apps without skills | Paste `dist/ai-slop-guard-detect-bundle.md` (detect, explain, compare) or `dist/ai-slop-guard-rewrite-bundle.md` (rewrite) into custom instructions or the start of a chat |

GitHub's own "Download ZIP" is not a valid skill upload: the skill sits two folders deep. Point upload users to the release assets.

## Release assets

`python3 scripts/build_release.py` builds into `dist/` (or `--out DIR`):

| Asset | Contents | Committed? |
|---|---|---|
| `ai-slop-guard-skill.zip` | `ai-slop-guard/` folder with `SKILL.md`, `references/`, `agents/` | No, release only |
| `ai-slop-guard-skill-flat.zip` | The same files with `SKILL.md` at the root | No, release only |
| `ai-slop-guard-detect-bundle.md` | Generated header, `SKILL.md`, detection framework, scoring and reporting, output formats, languages, content types and every `genres/` file | **Yes** |
| `ai-slop-guard-rewrite-bundle.md` | Generated header, `SKILL.md`, detection framework, scoring and reporting, rewriting guide, languages, content types and every `genres/` file | **Yes** |
| `SHA256SUMS.txt` | Checksums for the four files above | No, release only |

The paste bundles are committed so paste users can copy them straight from GitHub. They are generated, never edited by hand: after any change to `SKILL.md` or a reference, run `python3 scripts/build_release.py` and commit the updated bundles. `check_repo.py` and CI fail when a committed bundle differs from a fresh build. Paste users can't load files on demand, so both bundles carry all genre files under "File:" headings, with a note to read only the matching one. JSON output is left out of both. The ZIPs are byte-for-byte reproducible (fixed timestamps and order), so checksums can be re-verified.

## Release process

1. Finish the changes on a branch and merge them through a pull request.
2. On a release branch, set the version in every file listed under "Keep these in sync", and change the `CHANGELOG.md` heading from `## X.Y.Z (unreleased)` to `## X.Y.Z (YYYY-MM-DD)`. Run `python3 scripts/build_release.py` and `python3 scripts/check_repo.py`, then merge.
3. Tag the merge commit on `main` and push the tag: `git tag vX.Y.Z && git push origin vX.Y.Z`.
4. `.github/workflows/release.yml` runs the CI checks, builds the assets, takes the release notes from that version's `CHANGELOG.md` section (it refuses a section still marked unreleased, or a tag that doesn't match the skill version) and creates the GitHub Release "AISlopGuard X.Y.Z" with the ZIPs, bundles and checksums attached. It uses only `GITHUB_TOKEN`, with `contents: write` for the release job alone.

Version rules before 1.0: a minor bump for any change to the output format, JSON schema or scoring; a patch bump for wording fixes. A breaking schema change adds `*.v2.schema.json`.

`gh skill publish --dry-run` checks the skill against the Agent Skills naming and frontmatter rules, which is handy before a release. Don't use `gh skill publish` to release: it creates a release with auto-generated notes and no assets, while the tag workflow adds the notes and assets.

## Continuous integration

`.github/workflows/ci.yml` runs on pushes to `main` and on pull requests, with read-only permissions and actions pinned by commit SHA:

- `scripts/check_repo.py`: all JSON parses; manifest versions, names, descriptions and icon paths agree; `SKILL.md` frontmatter keys and name; icon size; paste bundle drift; relative links; no local user paths.
- `scripts/build_release.py --check` and a full asset build to a temp folder.
- `tests/validate_report.py --json examples/*.json`: the example JSON files against `schemas/`.
- `npx skills@1.12.2 add . --list`: skill discovery.
- `claude plugin validate .` and `claude plugin validate .claude-plugin/marketplace.json` with Claude Code 2.1.332.

Model evaluations never run in CI: they cost money and would need secrets.

## GitHub repository settings (owner)

- **About description:** "Agent skill for two jobs: spot AI-like writing patterns with quoted evidence, or rewrite text in a natural voice that keeps every fact"
- **Website:** empty until the skills.sh page exists, then `https://skills.sh/PragmaSoftwares/ai-slop-guard`.
- **Topics (20):** `agent-skills`, `agent-skill`, `claude-skills`, `skill-md`, `claude-code`, `codex`, `cursor`, `github-copilot`, `gemini-cli`, `gemini-cli-extension`, `antigravity`, `ai-writing`, `ai-detection`, `ai-text-detection`, `ai-content-detection`, `ai-slop`, `writing-tools`, `llm`, `prompt-engineering`, `ai-detector`. `gemini-cli-extension` is required for the Gemini CLI gallery crawler. `ai-detector` stays because it is what people search for, and the About text and README say the skill reports patterns, not authorship. Avoid topics that promise detector evasion.
- **Social preview:** a 1280 × 640 PNG under 1 MB, set in Settings > General > Social preview. Show the name, the one-sentence promise and a cropped result card, with 40 px safe margins and large type. Keep the source as `assets/social-preview.svg` next to the exported PNG.
- **Discussions:** enable them; the issue template chooser links questions there.
- **Tag protection:** add a ruleset that protects `v*` tags, so published releases stay immutable.
- **Releases:** the first tag after the repository goes public makes `gh skill install` use a release instead of `main`.

## Sources

- Claude Code: [plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference), [marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference)
- OpenAI: [build plugins](https://developers.openai.com/plugins/build/plugins), [submission requirements](https://developers.openai.com/plugins/deploy/submission), [skills in Codex](https://learn.chatgpt.com/docs/build-skills)
- Grok Build: [plugins](https://docs.grok.com/build/agents-window/plugins), [plugins reference](https://docs.grok.com/build/agents-window/reference/plugins)
- Gemini CLI: [extension reference](https://geminicli.com/docs/extensions/reference/), [releasing extensions](https://geminicli.com/docs/extensions/releasing/)
- GitHub CLI: [gh skill](https://cli.github.com/manual/gh_skill), [gh skill install](https://cli.github.com/manual/gh_skill_install), [gh skill publish](https://cli.github.com/manual/gh_skill_publish)
- [vercel-labs/skills](https://github.com/vercel-labs/skills), [Agent Plugins](https://agent-plugins.org/)
