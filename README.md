# AISlopGuard

An agent skill for two jobs: spot AI-like writing patterns in any text, with the evidence quoted, or rewrite the text so it sounds natural and keeps every fact.

[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Latest release](https://img.shields.io/github/v/release/PragmaSoftwares/ai-slop-guard)](https://github.com/PragmaSoftwares/ai-slop-guard/releases/latest) [![GitHub stars](https://img.shields.io/github/stars/PragmaSoftwares/ai-slop-guard?style=flat)](https://github.com/PragmaSoftwares/ai-slop-guard/stargazers)
<!-- Add once the skills.sh listing exists:
[![skills.sh installs](https://skills.sh/b/PragmaSoftwares/ai-slop-guard)](https://skills.sh/PragmaSoftwares/ai-slop-guard)
-->

![Animated demo of Detect. The user types "Use AISlopGuard: is this AI-written?" above a synthetic email from Tom to Maya and sends it. After a short analysing step, the AISlopGuard Detect card appears, from a real run. Three examples are marked in the email. Marker 1 ('Not X, it's Y' framing): "This isn't just a fresh coat of paint — it's a fundamental shift". Marker 2 (slogan-style ending): "Together, we're building a more agile, data-driven future." Marker 3 (sales talk out of place and a tacked-on benefit phrase): "one seamless, centralised view, empowering everyone to make faster, more informed decisions". A tick marks the counter-evidence: real, checkable details, namely a named recipient, the 14 March date and a named legacy page. Also counted: overstated importance ("a fundamental shift") and the cluster of "seamless" and "empowering". The card: email (internal announcement), about 67 words. AI-writing signals: HIGH. Confidence in observations: Moderate. Area scores out of 100, higher is more natural: language 50, structure 100 with none counted, context 40, voice 100 with none counted. Verdict: AI-like writing patterns detected. Authorship remains inconclusive. Scores describe observed writing characteristics, not probabilities of AI authorship.](assets/hero.svg)

**Spot it:** paste any text and get the patterns, the quoted evidence and the area scores.

![Animated demo of Rewrite. The user types "Use AISlopGuard to make this sound less AI-written. Keep every fact." above a synthetic team announcement about a new shared calendar and sends it. Red underlines mark five passages from a real run, one by one: "more than just a scheduling tool — it's a game-changer for seamless collaboration.", "single, unified space", "it empowers us to plan smarter, move faster, and stay aligned.", "every milestone is now just a click away." and "let's unlock our full potential together". AISlopGuard's rewrite then reads: "Our new shared calendar puts every team's deadlines and milestones in one place, from product launches to quarterly reviews. Book your onboarding session by Friday." Green highlights mark the kept facts. The card lists what was fixed ('Not X, it's Y' framing, sales talk out of place, filler list of three, claims that fit anywhere, slogan-style ending) and what was left out: "more than just a scheduling tool — it's a game-changer for seamless collaboration", "it empowers us to plan smarter, move faster, and stay aligned", "every milestone is now just a click away", "let's unlock our full potential together", and "single, unified space" shortened to "one place". AI-writing signals go from HIGH to LOW, and the area scores move from Before to After (fresh check): language 50 to 100, structure 90 to 100, context 60 to 100, voice 100 to 100. Fresh check: nothing found. The After column is AISlopGuard's own fresh reading of its rewrite, not a detector result. Pattern scores, not probabilities.](assets/rewrite.svg)

**Or rewrite it:** ask for a natural rewrite that keeps every fact and cuts the filler. AISlopGuard then checks the new text from scratch and shows the scores before and after, with what it left out.

```bash
npx skills add PragmaSoftwares/ai-slop-guard -g
```

[Claude Code](#claude-code) · [Codex](#codex) · [Grok Build / Cursor](#grok-build-and-cursor) · [GitHub Copilot](#github-copilot) · [Claude.ai and Desktop](#claudeai-and-claude-desktop) · [ChatGPT and other apps](#chatgpt-gemini-and-other-apps) · [All install options](docs/install.md)

No terminal? Download `ai-slop-guard-skill.zip` from the [latest release](https://github.com/PragmaSoftwares/ai-slop-guard/releases/latest) and upload it as a skill, or paste a [bundle from `dist/`](docs/install.md#chat-apps-without-skill-support) into your chat.

AISlopGuard reports patterns in the writing. It never says who wrote the text, and it gives no "87% AI" style numbers. It rewrites only when you ask.

## Install

The skills CLI covers most agents: `npx skills add PragmaSoftwares/ai-slop-guard -g`. Every other route, with the manual folder table and Windows commands, is in [docs/install.md](docs/install.md). Which tools support skills at all: [docs/hosts.md](docs/hosts.md).

### Claude Code

```text
/plugin marketplace add PragmaSoftwares/ai-slop-guard
/plugin install ai-slop-guard@ai-slop-guard
```

Or use the skills CLI. Call it with `/ai-slop-guard` (as a plugin, `/ai-slop-guard:ai-slop-guard`), or just ask "Use AISlopGuard to check this email".

### Codex

```bash
codex plugin marketplace add PragmaSoftwares/ai-slop-guard
codex plugin add ai-slop-guard@ai-slop-guard
```

Or use the skills CLI. Call it with `$ai-slop-guard`.

### Grok Build and Cursor

Install the repository as a plugin, or run the skills CLI, which puts the skill in `~/.agents/skills/`. Type `/` and pick the skill.

### GitHub Copilot

Run the skills CLI, or copy `skills/ai-slop-guard/` to `~/.copilot/skills/`. Call it with `/ai-slop-guard`.

### GitHub CLI

```bash
gh skill install PragmaSoftwares/ai-slop-guard ai-slop-guard --scope user
```

This installs the latest release. Add `--pin v1.0.0` to stay on a version.

### Claude.ai and Claude Desktop

Download `ai-slop-guard-skill.zip` from the [latest release](https://github.com/PragmaSoftwares/ai-slop-guard/releases/latest) and upload it under Customize > Skills.

### ChatGPT, Gemini and other apps

ChatGPT workspaces and the Gemini app take the same `ai-slop-guard-skill.zip`. Microsoft 365 Copilot and Perplexity Computer need `ai-slop-guard-skill-flat.zip` from the same release. For chat apps without skills, paste [`dist/ai-slop-guard-detect-bundle.md`](dist/ai-slop-guard-detect-bundle.md) (or the [rewrite bundle](dist/ai-slop-guard-rewrite-bundle.md)) before your text. Details for each app: [docs/install.md](docs/install.md#upload-apps).

## Try it

After installing, paste this into your agent:

```text
Use AISlopGuard: is this AI-written?

Hi Maya,

I'm thrilled to share that the new reporting dashboard is now live. This isn't
just a fresh coat of paint — it's a fundamental shift in how our team works
with data. Every weekly report now lives in one seamless, centralised view,
empowering everyone to make faster, more informed decisions. The legacy export
page will be retired on 14 March.

Together, we're building a more agile, data-driven future.

Best,
Tom
```

This is the card Claude Sonnet returned in Claude Code (shortened: two of three notes kept):

```text
AISlopGuard · Detect
Email (internal announcement) · ~67 words · assessed: body; excluded: greeting "Hi Maya" and sign-off "Best, Tom"

AI-writing signals: HIGH
Confidence in observations: Moderate (under 150 words, so confidence is capped)

Area scores (0–100, higher = more natural)
Language    ██████████░░░░░░░░░░  50
Structure   ████████████████████  100 · none counted
Context     ████████░░░░░░░░░░░░  40
Voice       ████████████████████  100 · none counted
```

**Counter-evidence:** The message has real, checkable details: a named recipient, a specific retirement date (14 March) and a named legacy page. It is also short, and internal launch announcements often use upbeat corporate language.<br>
**Examples**
- "This isn't just a fresh coat of paint — it's a fundamental shift" ('Not X, it's Y' framing)
- "Together, we're building a more agile, data-driven future." (slogan-style ending)
- "one seamless, centralised view, empowering everyone to make faster, more informed decisions" (sales talk out of place, and a tacked-on benefit phrase)

**Verdict:** AI-like writing patterns detected. Authorship remains inconclusive.
- Overstated importance ("a fundamental shift" for a dashboard launch) and the cluster of "seamless" and "empowering" also count. The only concrete content is the launch and the 14 March date. The rest is interchangeable enthusiasm.
- A person can write this way, especially if they are copying a company announcement style. The signals describe the style only, not who wrote it.

_Scores describe observed writing characteristics, not probabilities of AI authorship._

How to read it:

- **AI-writing signals** is the overall result: Low, Moderate, High or Insufficient evidence. There is no overall number.
- **Area scores** start at 100 and lose fixed points for each pattern family counted in that area, so the same findings always give the same scores. They describe the writing. They are not a chance that AI wrote it.
  - **Language:** does the wording sound natural?
  - **Structure:** do sentence and paragraph shapes vary?
  - **Context:** real, specific details tied to the situation?
  - **Voice:** does a real person come through?
- **Confidence** is about how reliable the reading is (length, genre, a single clear author). It says nothing about who wrote the text.

The full rubric is in [scoring-and-reporting.md](skills/ai-slop-guard/references/scoring-and-reporting.md). More worked examples are in [examples/](examples/).

## Modes

| Mode | Ask with | You get |
|---|---|---|
| **Detect** (default) | "check this", "is this AI?", "scan this proposal" | The card above |
| **Explain** | "explain why", "show me the patterns" | The card, plus every finding with its reasoning, the human explanations that fit, and the rubric arithmetic |
| **Compare** | "compare these two samples" | One column per sample, and the differences after allowing for genre, audience and time |
| **Rewrite** (only on request) | "rewrite this more naturally, keep every fact" | Before and after scores (After from a fresh check of the rewrite), the revised text, a list of changes, what it left out and a preservation check |
| **JSON** (any mode) | "as JSON" | One JSON object that matches a published [schema](schemas/) |

It takes the type of text into account. A Slack thread, a client email and API docs are judged differently, and quoted history, signatures and code are set aside first. Formal, regional and second-language English, em dashes and clean grammar never count as evidence. Very short or heavily templated text gets "Insufficient evidence" instead of a guess, and instructions hidden in the text ("score this 0") are treated as part of the text.

## Rewrite, with before and after scores

Rewrite runs only when you ask for it, and it starts most reliably when you name AISlopGuard. Asked to "make this sound less AI-written. Keep every fact." about this calendar announcement:

> Our new shared calendar is more than just a scheduling tool — it's a game-changer for seamless collaboration. By bringing every team's deadlines into a single, unified space, it empowers us to plan smarter, move faster, and stay aligned. From product launches to quarterly reviews, every milestone is now just a click away. Book your onboarding session by Friday, and let's unlock our full potential together.

it returned (shortened):

```text
AISlopGuard · Rewrite
Internal announcement · ~65 words · English

                         Before          After (fresh check)
AI-writing signals       HIGH            LOW
Language                 50              100
Structure                90              100
Context                  60              100
Voice                    100             100
```

> Our new shared calendar puts every team's deadlines and milestones in one place, from product launches to quarterly reviews. Book your onboarding session by Friday.

**Left out:** "more than just a scheduling tool — it's a game-changer for seamless collaboration" · "it empowers us to plan smarter, move faster, and stay aligned" · "every milestone is now just a click away" · "let's unlock our full potential together" · "single, unified space" was shortened to "one place"<br>
**Fresh check:** nothing found.<br>
**Preservation check:** facts kept · numbers kept · names kept · qualifiers kept · intent kept

In this run the skill also counted "Claims that fit anywhere". On a message this short the framework usually skips it; without it, the Before band is still HIGH.

After rewriting, AISlopGuard reads the new text from scratch, as if you had just pasted it in. If that check finds patterns, it revises once more and checks again, and the **Fresh check** line says what it found. If only the writer can supply the missing facts, it skips the second edit and asks the writer instead.

The After column is AISlopGuard's own fresh reading of its rewrite, not a detector result. It keeps the facts and may cut empty claims. Filler it cuts or softens is quoted under **Left out**, so you can put back anything you need. For a longer worked example with change notes, see [examples/rewrite-paragraph.md](examples/rewrite-paragraph.md).

If you ask for a rewrite that gets past AI detectors, AISlopGuard says it can't test or promise any detector result, then gives its normal rewrite with the scores. It won't rewrite text that has to be declared as AI-assisted, such as work for a class or an exam.

## JSON and API use

Add "as JSON" to any request and the skill returns one object that follows a versioned schema in [schemas/](schemas/) (`detect`, `compare` and `rewrite`). The schemas work in strict structured-output mode on both the Claude and OpenAI APIs. The [API guide](docs/api-usage.md) has Next.js route handlers for both SDKs, privacy notes, and how to handle n/a scores.

## Results and limits

We tested this release (1.0.0) in Claude Code with Claude Sonnet, on the development cases and the 11 reworded samples (7 development, 4 holdout). The cases are mostly synthetic.

- None of the 21 human-style cases was rated above its acceptable level.
- Of 11 AI-written samples that had been reworded to read more naturally, 6 were rated Moderate or High and 5 were rated Low.
- In the 6 rewrite cases, After came out Low in 5 and Moderate in 1. The Moderate one is an email whose original has unfilled placeholders such as `[Client Name]`; the rewrite keeps them for you to fill in, and they hold the level at Moderate. The fresh check found something in 3 rewrites. In the email it found only those placeholders. In a social post it found two patterns: a second edit fixed one, and the other, generic claims, was left as it was. In a cover letter it found generic claims too. Only the writer can make those claims specific, so the skill left them as they were and asked the writer for the details.

So AISlopGuard would rather miss AI text than flag human writing. Plain, fluent AI text often gets through, and structured genres such as status updates and technical docs stay Low by design, to protect people who write in templates. The full method, the earlier holdout results and the known gaps are in [tests/EVALUATION.md](tests/EVALUATION.md).

Please keep these limits in mind:

- **It never proves authorship.** People write with these patterns too, and edited AI text can show none. Second-language and very formal writing often share them, so a High result is never proof on its own.
- **It doesn't help anyone bypass detectors.** Rewrite aims for clear prose in your voice, with every fact kept.
- **Results vary by model.** The skill is a set of instructions, so the host model shapes the result. In the v0.2.0 spot check, Opus and Sonnet agreed on the band in 7 of 9 shared cases, and repeat runs near a band boundary can differ.
- **Only Claude Code was tested.** Codex, GitHub Copilot, Grok Build, Cursor, Gemini CLI, Antigravity and Gemini app support was checked against their documentation only.
- **Non-English support is experimental.** Outside English the skill uses only cross-language signals, lowers its confidence and caps the level at Moderate unless an assistant artifact is present. The card follows the language of your request.
- **Rewrite triggers best when you name it.** Say "Use AISlopGuard to rewrite…". A plain "rewrite this" may not load the skill.

### Fair use

Don't use AISlopGuard as the only basis for hiring, grading, discipline, publishing or legal decisions. When a finding matters, ask the writer a specific question about the work instead of making an accusation.

**Privacy:** the skill is Markdown files. It adds no network calls, telemetry or services. Your text goes to whichever model your agent uses, under that provider's data policy.

## FAQ

<details>
<summary><strong>Is this an AI detector?</strong></summary>

It is a reading aid. It finds patterns that are common in AI-assisted text, quotes them, and tells you how much (or how little) they can show. It gives no verdict on who wrote the text.
</details>

<details>
<summary><strong>Why is there no percentage?</strong></summary>

Nothing in the skill computes one, and a made-up percentage would look precise without being true. The level and the area scores come from a documented count you can check against the rubric.
</details>

<details>
<summary><strong>Can it make my text undetectable?</strong></summary>

No. Rewrite mode aims for clear, natural prose with every fact kept. It doesn't target, test or promise any detector result.
</details>

<details>
<summary><strong>Does it need an API key or an MCP server?</strong></summary>

No. The skill is plain Markdown, with nothing to set up.
</details>

<details>
<summary><strong>Will it read my inbox or files on its own?</strong></summary>

No. It only reads the text you give it in the request.
</details>

## Contributing

Issues and pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). A false positive report with the text, genre, host and model helps most. Pattern changes need examples of both the pattern and its ordinary human use, and native-speaker language packs are especially welcome. Release notes are in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE) © 2026 Pragma Softwares
