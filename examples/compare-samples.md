# Compare: two samples from the same writer

## Request

> Use AISlopGuard to compare these two samples; do not rewrite them. Sample A is a status update my colleague Sam posted in our team channel last March. Sample B is a status update Sam posted this week.

```text
Sample A
quick update on the billing migration: moved 14 of 22 accounts yesterday,
the other 8 are blocked on the tax-ID field (finance is checking). no
customer-facing issues so far. I'll finish the rest Thursday if finance
answers by Wed, otherwise next Monday. shout if you see anything odd in
the invoices
```

```text
Sample B
Billing Migration Update

Progress: We've successfully migrated 19 of 22 accounts, marking significant
progress toward our goal.
Blockers: The remaining 3 accounts require clarification on the tax-ID field,
which Finance is actively reviewing.
Impact: No customer-facing issues have been identified, underscoring the
robustness of our migration approach.
Next steps: Completion is expected by Friday, pending Finance's input.

Please don't hesitate to reach out if you have any questions or concerns!
```

## Response

```text
AISlopGuard · Compare
                         Sample A (last March)        Sample B (this week)
Words                    51                           70
AI-writing signals       LOW                          MODERATE
Confidence               Moderate                     Moderate
Language                 ████████████████████ 100     ██████████████████░░ 90
Structure                ████████████████████ 100     ████████████████████ 100
Context                  ████████████████████ 100     ████████████░░░░░░░░ 60
Voice                    ████████████████████ 100     ████████████████████ 100
```
**Attribution basis:** your labels; I have not checked who wrote either sample.
**Examples (Sample B)**
- "marking significant progress toward our goal" (Overstated importance)
- "underscoring the robustness of our migration approach" (Tacked-on benefit phrase)
- "robustness", "underscoring", "actively" (AI-favourite words, weak)

**Differences**
- Register: A is lowercase and conversational; B has a title, labelled sections and formal phrasing, in the same genre, channel and audience.
- Content: both give counts, the blocker and a date. B adds interpretations the facts do not support (no issues so far does not show the approach is robust).
- Closing: A ends with a specific ask ("shout if you see anything odd in the invoices"); B ends with a generic offer to answer questions.

**Differences the controls explain:** a year has passed. Sam may have adopted a team template, been asked to write more formally, or started using a writing assistant. Labelled status updates are a common, legitimate format, so B's layout was not counted.

**Verdict:** Sample B is more formal and template-like and adds two inflation patterns. A change in style is not evidence of AI use on its own.
**Next step:** asking whether the team adopted a status template would explain most of the difference.
_Scores describe observed writing characteristics, not probabilities of AI authorship._

The same result as JSON: [compare-samples.json](compare-samples.json).
