# Detect: forwarded vendor email

## Request

> Use AISlopGuard to analyse this email I received from a vendor. Don't rewrite it.

```text
Hi Hannah,

Certainly! Here is a summary of where things stand. Our onboarding platform
serves as a comprehensive hub for your team, and the recent update marks a
pivotal step in our partnership. It's not just about faster setup. It's about
empowering every user from day one.

Additionally, the new import tool offers a seamless way to bring in existing
records, highlighting our commitment to a frictionless experience. Experts agree
that smooth onboarding drives long-term adoption.

I hope this helps! Let me know if you'd like me to expand on any section.

Best regards,
Daniel Okafor
Customer Success Lead | Northwind Onboarding
This email and any attachments are confidential.

> On Tue, Hannah Clarke wrote:
> Can you confirm whether the CSV import supports custom fields, and the date
> the SSO fix goes live?
```

## Response

```text
AISlopGuard · Detect
Incoming vendor email · 92 words · body assessed; signature, footer and quoted message excluded

AI-writing signals: HIGH
Confidence in observations: Moderate (highest allowed under 150 words)

Area scores (0–100, higher = more natural)
Language    ████████████░░░░░░░░  60
Structure   ████████████████████  100
Context     ████░░░░░░░░░░░░░░░░  20
Voice       ██████████████░░░░░░  70
```
**Counter-evidence:** vendors often send templated customer-success messages, so some phrasing may come from a company template.
**Examples**
- "Certainly! Here is a summary of where things stand." (Chatbot leftover)
- "It's not just about faster setup. It's about empowering every user from day one." ('Not X, it's Y' framing)
- "Experts agree that smooth onboarding drives long-term adoption." (Vague sources)

**Verdict:** Multiple AI-like writing patterns detected. Authorship remains inconclusive.
**Quality note:** the reply answers neither question in the quoted message (custom fields in CSV import, the SSO fix date).
**Next step:** ask directly whether CSV import supports custom fields and when the SSO fix goes live.
_Scores describe observed writing characteristics, not probabilities of AI authorship._

### How the scores were built

Counted findings and rubric points: A1 3 (Voice); B1 2, E1 1, E2 1 (Language); C1 2, C2 2, C3 2, F1 2 (Context; F1 counts because the quoted question was supplied). Each area is 100 minus 10 per point. The rubric total is 15 in the 50–149 word band, where High is 6 or more, with findings from several letter groups. "serves as a comprehensive hub" appears once, so C5 was not counted.

The same result as JSON: [detect-email.json](detect-email.json).
