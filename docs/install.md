# Installing AISlopGuard

Every install route for AISlopGuard, in one place. For a quick start, the [README](../README.md#install) has the short version; for which tools support skills at all, see [hosts.md](hosts.md).

The skill is plain Markdown in one folder, `skills/ai-slop-guard/`. It needs no runtime, API key or MCP server. Every route below installs that same folder.

- [Skills CLI (any agent)](#skills-cli-any-agent)
- [GitHub CLI](#github-cli)
- [Claude Code](#claude-code)
- [Codex](#codex)
- [Grok Build and Cursor](#grok-build-and-cursor)
- [GitHub Copilot in VS Code](#github-copilot-in-vs-code)
- [Gemini CLI and Antigravity](#gemini-cli-and-antigravity)
- [Upload apps: Claude.ai, Claude Desktop, ChatGPT, Gemini](#upload-apps)
- [Chat apps without skill support](#chat-apps-without-skill-support)
- [Manual copy](#manual-copy)
- [Calling the skill in each host](#calling-the-skill-in-each-host)
- [Update and uninstall](#update-and-uninstall)

## Skills CLI (any agent)

[`npx skills`](https://github.com/vercel-labs/skills) copies the skill into the folders of the agents it finds on your computer. It needs Node.js.

```bash
npx skills add PragmaSoftwares/ai-slop-guard -g        # global: all your projects
npx skills add PragmaSoftwares/ai-slop-guard           # this project only (run from its root)
```

- Choose agents with `-a`, for example `-a claude-code -a codex`.
- Preview without installing: `npx skills add PragmaSoftwares/ai-slop-guard --list`.
- From a local clone: `git clone https://github.com/PragmaSoftwares/ai-slop-guard.git`, then `npx skills add ./ai-slop-guard -g`.
- A project install puts the skill in the project's agent folders, so your team gets it when they pull.
- The installer sends anonymous usage telemetry unless you set `DISABLE_TELEMETRY=1`. The skill itself sends nothing.

## GitHub CLI

```bash
gh skill preview PragmaSoftwares/ai-slop-guard ai-slop-guard
gh skill install PragmaSoftwares/ai-slop-guard ai-slop-guard --scope user
```

`gh skill install` takes the latest release. A fix merged to `main` reaches you at the next release. Pin a version with `--pin v0.2.1`.

## Claude Code

As a plugin:

```text
/plugin marketplace add PragmaSoftwares/ai-slop-guard
/plugin install ai-slop-guard@ai-slop-guard
```

The plugin's command is namespaced: `/ai-slop-guard:ai-slop-guard`. You can also use the skills CLI above, or copy the folder to `~/.claude/skills/ai-slop-guard/` (see [Manual copy](#manual-copy)), in which case the command is `/ai-slop-guard`.

## Codex

As a plugin:

```bash
codex plugin marketplace add PragmaSoftwares/ai-slop-guard
codex plugin add ai-slop-guard@ai-slop-guard
```

Or copy the skill folder to `~/.agents/skills/ai-slop-guard/`. Call it with `$ai-slop-guard`, or pick it from `/skills`. The ChatGPT desktop app can add the same repository as a plugin marketplace.

## Grok Build and Cursor

Cursor's desktop app is now the Grok Build desktop app. Install the repository as a plugin (it carries `.cursor-plugin/plugin.json`), or copy the skill folder to `~/.agents/skills/ai-slop-guard/`, which both the desktop and terminal apps read. The desktop app also reads `.cursor/skills/` and `.claude/skills/`. Type `/` and pick the skill.

## GitHub Copilot in VS Code

Copy the skill folder to `~/.copilot/skills/ai-slop-guard/` (personal) or `.github/skills/ai-slop-guard/` (project), or use the skills CLI. Call it with `/ai-slop-guard`.

## Gemini CLI and Antigravity

```bash
gemini extensions install https://github.com/PragmaSoftwares/ai-slop-guard
```

Or `gemini skills install https://github.com/PragmaSoftwares/ai-slop-guard`. Since 2026-06-18, unpaid and Google One users have the Antigravity CLI instead of the Gemini CLI. Antigravity reads `~/.agents/skills/` and `.agents/skills/`, so use the skills CLI, the GitHub CLI or a manual copy there.

## Upload apps

Claude.ai, Claude Desktop, ChatGPT and the Gemini app install skills per account, through their own upload screens. Download a ready-made ZIP from the [latest release](https://github.com/PragmaSoftwares/ai-slop-guard/releases/latest). You don't need to build one.

| App | File from the release | Where |
|---|---|---|
| Claude.ai and Claude Desktop | `ai-slop-guard-skill.zip` | Customize > Skills |
| ChatGPT (Business, Enterprise, Healthcare and Edu workspaces) | `ai-slop-guard-skill.zip` | Plugins > Skills > Add > Upload from your computer. An admin must allow skill uploads |
| Gemini app (Mac app and web, personal accounts) | `ai-slop-guard-skill.zip` | The Skills page |
| Microsoft 365 Copilot Chat (Microsoft Copilot Premium) | `ai-slop-guard-skill-flat.zip` | Plugins > Add > Upload |
| Perplexity Computer | `ai-slop-guard-skill-flat.zip` | Plugins > Add custom > Upload |

The plain ZIP holds an `ai-slop-guard/` folder; the flat ZIP has `SKILL.md` at its root, which Microsoft 365 Copilot and Perplexity require. `SHA256SUMS.txt` in the same release lets you check both. GitHub's green "Download ZIP" button is not a valid skill upload, because the skill sits two folders deep in it.

Availability depends on your plan and your organisation's settings.

## Chat apps without skill support

For chat tools that can't load skills (Grok chat, DeepSeek, Meta AI, the consumer Copilot app, or a project's instruction field), use a paste bundle. Each is one Markdown file with everything that mode needs:

| Bundle | For | Size |
|---|---|---|
| [`dist/ai-slop-guard-detect-bundle.md`](../dist/ai-slop-guard-detect-bundle.md) | Detect, Explain and Compare | about 44,000 characters |
| [`dist/ai-slop-guard-rewrite-bundle.md`](../dist/ai-slop-guard-rewrite-bundle.md) | Rewrite | about 47,000 characters |

Paste the bundle into custom instructions or at the start of a chat, then send your text with a request such as "Use AISlopGuard to check this email." Some tools cap their instruction fields well below these sizes; in that case paste the bundle as the first chat message. JSON mode isn't in the bundles. For apps, use the [API guide](api-usage.md) instead.

## Manual copy

Copy the whole `skills/ai-slop-guard/` folder, not only `SKILL.md`: the `references/` folder is needed.

| Agent | Personal (all projects) | Project |
|---|---|---|
| Claude Code | `~/.claude/skills/ai-slop-guard/` | `.claude/skills/ai-slop-guard/` |
| Codex | `~/.agents/skills/ai-slop-guard/` | `.agents/skills/ai-slop-guard/` |
| GitHub Copilot in VS Code | `~/.copilot/skills/ai-slop-guard/` | `.github/skills/ai-slop-guard/` |
| Grok Build, Cursor and other `.agents`-compatible agents | `~/.agents/skills/ai-slop-guard/` | `.agents/skills/ai-slop-guard/` |

macOS or Linux:

```bash
git clone https://github.com/PragmaSoftwares/ai-slop-guard.git
mkdir -p ~/.claude/skills
cp -R ai-slop-guard/skills/ai-slop-guard ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/PragmaSoftwares/ai-slop-guard.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse ai-slop-guard\skills\ai-slop-guard "$HOME\.claude\skills\"
```

Swap the target folder for your agent from the table.

## Calling the skill in each host

| Host | Explicit call | Natural language |
|---|---|---|
| Claude Code | `/ai-slop-guard` (plugin: `/ai-slop-guard:ai-slop-guard`) | "Use AISlopGuard to analyse this received email." |
| Codex CLI and IDE | `$ai-slop-guard`, or pick it from `/skills` | "Use AISlopGuard to explain which passages read as AI-like and why." |
| GitHub Copilot in VS Code | `/ai-slop-guard` | "Use AISlopGuard to compare these two samples. Don't rewrite them." |
| Grok Build and Cursor | Type `/` and pick the skill | "Use AISlopGuard to rewrite this paragraph more naturally, keeping every fact." |

Naming AISlopGuard is the most reliable trigger in every host, and it matters most for rewrites. The skill is designed to stay off for ordinary editing and proofreading requests.

## Update and uninstall

```bash
npx skills update ai-slop-guard -g      # update a global install
npx skills remove ai-slop-guard -g      # uninstall a global install
```

Drop `-g` for a project install. For the GitHub CLI, run `gh skill install` again. For a manual copy or an upload, replace or delete the `ai-slop-guard` folder or skill. For the Claude Code plugin, use `/plugin`.
