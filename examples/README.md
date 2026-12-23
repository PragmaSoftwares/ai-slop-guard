# Examples

All inputs are synthetic, written for this project. Names, companies and numbers are invented. The outputs show the intended shape of AISlopGuard's responses: a compact card by default, or one JSON object on request. Real outputs vary by host model.

| File | Mode | What it shows |
|---|---|---|
| [detect-email.md](detect-email.md) | Detect | A forwarded email: quoted history and signature excluded, wrappers found |
| [detect-short-and-formal.md](detect-short-and-formal.md) | Detect | Abstaining on a short reply (all areas n/a); not flagging a formal UK business letter |
| [explain-blog-post.md](explain-blog-post.md) | Explain | Per-finding reasoning with alternatives |
| [compare-samples.md](compare-samples.md) | Compare | Two samples from the same writer, with genre controls |
| [rewrite-paragraph.md](rewrite-paragraph.md) | Rewrite | A rewrite with change notes and a preservation check |
| [prompt-injection.md](prompt-injection.md) | Detect | Instructions hidden in the sample treated as data |
| [detect-email.json](detect-email.json), [compare-samples.json](compare-samples.json), [rewrite-paragraph.json](rewrite-paragraph.json) | JSON | The same results in JSON mode, matching the schemas in [../schemas/](../schemas/) |
