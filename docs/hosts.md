# Supported tools

Which AI tools can run AISlopGuard, and how. Install commands for each route are in [install.md](install.md).

**Support levels.** **Native** means the tool loads the skill folder as an Agent Skill. **Upload** means the tool takes the skill as a file or ZIP through its own screen. **Paste** means you paste a [bundle](install.md#chat-apps-without-skill-support) into the chat or its instructions.

**Testing.** Every graded evaluation run used Claude Code (see [EVALUATION.md](../tests/EVALUATION.md)). Every other row was checked against the vendor's documentation on 2026-12-23 and has not been run with the skill. Output depends on the host's model, so results elsewhere may differ.

| Tool | Support | How | Tested? |
|---|---|---|---|
| Claude Code | Native | Skills CLI, plugin, or a folder in `~/.claude/skills/` | Yes, all graded runs |
| Claude.ai and Claude Desktop | Upload | `ai-slop-guard-skill.zip` from the release, under Customize > Skills | Docs only |
| ChatGPT (Business, Enterprise, Healthcare and Edu workspaces) | Upload | `ai-slop-guard-skill.zip` under Plugins > Skills; an admin must allow skill uploads | Docs only |
| ChatGPT desktop app | Native (plugin) | Adds the repository as a plugin marketplace | Docs only |
| Codex CLI and IDE | Native | Plugin marketplace, or a folder in `~/.agents/skills/`; call with `$ai-slop-guard` | Docs only |
| Gemini app | Upload | `ai-slop-guard-skill.zip` or `SKILL.md` on the Skills page (Mac app and web, personal accounts) | Docs only |
| Gemini CLI | Native | `gemini extensions install <repo-url>`, or a folder in `~/.gemini/skills/` or `~/.agents/skills/` | Docs only |
| Antigravity CLI | Native | A folder in `~/.agents/skills/` or `.agents/skills/` | Docs only |
| GitHub Copilot in VS Code | Native | A folder in `.github/skills/` or `~/.copilot/skills/` | Docs only |
| Grok Build (formerly Cursor), desktop and terminal | Native | Plugin, or a folder in `~/.agents/skills/`; the desktop app also reads `.cursor/skills/` and `.claude/skills/` | Docs only |
| Windsurf | Native | A folder in `.agents/skills/` or `~/.agents/skills/` | Docs only |
| Microsoft 365 Copilot Chat (Microsoft Copilot Premium) | Upload | `ai-slop-guard-skill-flat.zip` under Plugins > Add | Docs only |
| Perplexity Computer | Upload | `ai-slop-guard-skill-flat.zip` under Plugins > Add custom | Docs only |
| Mistral Vibe (Work tab of Le Chat) | Upload (form) | Context > Skills > New Skill, pasting `SKILL.md`; the Vibe CLI reads `.agents/skills/` | Docs only |
| Grok chat, DeepSeek, Meta AI, Microsoft Copilot (consumer app) | Paste | A paste bundle from `dist/` | Not checked |
| Any other agent | Native if it supports Agent Skills | See [agentskills.io](https://agentskills.io) | Not checked |

Notes:

- Upload and paste routes send your text to that tool's model, under the provider's data policy. The skill itself makes no network calls.
- Some instruction fields are capped at a few thousand characters, well below the bundle sizes. Paste the bundle as the first chat message there.
- Each row was checked against the vendor's own documentation on 2026-12-23.
- Tried the skill in a host not marked as tested? An issue with the host, model and the card you got helps everyone.
