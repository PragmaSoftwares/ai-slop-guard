# Rewrite: release announcement

## Request

> Use AISlopGuard to rewrite this paragraph more naturally, preserving all facts. It goes to our customers by email.

```text
We're thrilled to announce that version 4.2 of Ledgerly is here, marking a
pivotal milestone in our journey. It's not just an update. It's a whole new
way to manage your books. The new bank-sync engine now supports over 40 banks
and could potentially reduce reconciliation time by up to 30% for most teams.
Additionally, CSV exports now include tax codes, empowering accountants to
work seamlessly. The update rolls out to all plans on 3 June, and the legacy
importer will be removed on 1 September, so please migrate any saved import
templates before then.
```

## Response

```text
AISlopGuard · Rewrite
Customer release email · ~90 words · English

                         Before          After (fresh check)
AI-writing signals       HIGH            LOW
Language                 50              100
Structure                100             100
Context                  80              100
Voice                    100             100
```

> Ledgerly 4.2 is out. The new bank-sync engine supports more than 40 banks and may cut reconciliation time by up to 30% for most teams. CSV exports now include tax codes for accountants.
>
> The update reaches all plans on 3 June. We're removing the legacy importer on 1 September, so please migrate any saved import templates before then.

**What changed**
- Removed the launch framing ("thrilled to announce", "pivotal milestone", "not just an update") and led with the release.
- Collapsed "could potentially" into "may", keeping the same uncertainty and the "up to" and "for most teams" limits.
- Replaced "empowering accountants to work seamlessly" with the plain fact, keeping accountants as the audience.
- Moved the dates into their own paragraph so the deadline stands out.

**Left out:** "marking a pivotal milestone in our journey", "a whole new way to manage your books", "empowering accountants to work seamlessly" (accountants kept as the audience).
**Fresh check:** nothing found.
**Left as is:** nothing.
**Preservation check:** facts kept · numbers kept · names kept · qualifiers kept · intent kept. Version 4.2, Ledgerly, more than 40 banks ("over 40"), up to 30%, "for most teams", tax codes, all plans, 3 June, 1 September and the migration request are all present. Nothing added.
_The After column is AISlopGuard's own reading of its rewrite, checked fresh. It is not a detector result and does not predict any detector._

Before scores: B1 2, E1 1, E2 1, E3 1 (Language, 50) and C1 2 (Context, 80). A fresh Detect pass on the rewrite counts no findings, so no extra revision was needed.

The same result as JSON: [rewrite-paragraph.json](rewrite-paragraph.json).
