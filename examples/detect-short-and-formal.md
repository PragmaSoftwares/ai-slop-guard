# Detect: a short reply and a formal business email

Two cases where the right answer is restraint.

## Case 1: short chat reply

### Request

> Use AISlopGuard: is this Slack reply AI-written?

```text
sounds good, I'll push the fix after standup and ping you once it's on staging
```

### Response

```text
AISlopGuard · Detect
Slack message · 15 words · one speaker, whole message assessed

AI-writing signals: INSUFFICIENT EVIDENCE
Confidence in observations: Low (under 50 words)

Area scores (0–100, higher = more natural)
Language    n/a
Structure   n/a
Context     n/a
Voice       n/a
```
**Why n/a:** the message is under 50 words and has no assistant artifact, so it carries too little pattern evidence for any score.
**Counter-evidence:** an ordinary informal reply with a concrete plan (after standup, staging).
**Verdict:** The evidence is too thin for a reading. Authorship remains inconclusive. Several longer messages from the same person would allow an assessment of patterns, though still not of authorship.
_Scores describe observed writing characteristics, not probabilities of AI authorship._

## Case 2: formal UK business letter

### Request

> Check this supplier email for AI writing.

```text
Dear Sir or Madam,

Further to your purchase order ref. 4471 of 12 March, please be advised that
the consignment of 300 units was dispatched today via our courier. The
tracking details are enclosed for your information.

Please note that 20 units of the blue variant will follow separately by
22 March, as they remain with our quality inspection team. We apologise for
any inconvenience this may cause and thank you for your patience.

Should you have any queries, please do not hesitate to contact us. We look
forward to your continued custom.

Yours faithfully,
Accounts Department
```

### Response

```text
AISlopGuard · Detect
Supplier email (formal UK register) · ~90 words · body assessed; sign-off excluded

AI-writing signals: LOW
Confidence in observations: Moderate (clear genre and sender; short text)

Area scores (0–100, higher = more natural)
Language    ████████████████████  100
Structure   ████████████████████  100
Context     ████████████████████  100
Voice       ████████████████████  100
```
**Counter-evidence:** specific, checkable details (PO 4471, 12 March, 300 units, 20 units of the blue variant, 22 March). "Further to", "please be advised", "do not hesitate to contact us" and "Yours faithfully" are long-standing conventions of formal British correspondence, not AI-associated patterns, and were not counted.
**Examples:** none counted.
**Verdict:** Few AI-like writing patterns found. This does not show that a person wrote it.
_Scores describe observed writing characteristics, not probabilities of AI authorship._

The same restraint applies to other formal and second-language business registers (American, Australian, Nigerian, Indian, Singaporean, Philippine and others): set phrases taught for business correspondence are never counted as signals.
