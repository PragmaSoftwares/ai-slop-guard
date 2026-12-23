# Detection framework

What to look for, how strong each pattern is, and when it does not count. Use it with the genre file and `scoring-and-reporting.md`.

A **candidate** matches a description below. A **finding** is a candidate that survives its keep rule and the genre notes. Only findings are reported or scored. Cards name a finding by its bold plain name only; Explain adds the ID in brackets. Count each family (one signal ID) once per segment; recurrence is handled by the rubric. Patterns are tendencies seen in model output, not validated detectors, and they drift as models change; prefer clusters across families. Word lists and phrasings are English (see `languages.md` for other languages).

## Segmentation

- **Exclude:** quoted replies, forwarded history, signatures, footers, auto headers, pasted briefs or questions, attributed quotes, code, commands, configuration, URLs, boilerplate the author did not write. Say what you excluded.
- **Separate:** each speaker, each author the user names, sections from clearly different sources. Unclear authorship: assess as "unattributed".
- **Newest message:** in top-posted email, the authored block above the first quote or forward marker ("On ... wrote:", "Forwarded message", a From/Date/Subject block, ">" lines), even a two-line forwarding note. In chat and bottom-posted threads, the last message in time order. Assess it as its own segment; under 50 words it is Insufficient evidence. Never substitute an older segment.
- **Segment contrast** (localised, adds no points): one segment or block differs sharply in register, polish, length or formatting from the same sender's other text (a formal paragraph or numbered steps inside a casual note). Name the segment, quote both sides briefly, and list ordinary explanations (another reader, a colleague's draft, a template, pasted help text).

## Signal groups

### A. Assistant and tool artifacts (Strong)

The strongest pattern evidence, still not proof: a copied draft, an old template or a quoted example can carry them. Write "the text contains a chat-assistant artifact, consistent with AI tool use".

| ID | Plain name: pattern | Does not count |
|---|---|---|
| A1 | **Chatbot leftover** in standalone text: an opening acknowledgement ("Certainly! Here's a polished version") or a closing offer to the requester ("Let me know if you'd like me to expand", "Want me to adjust the tone?") | A question the sender actually needs answered ("let me know if Tuesday works"); an organisation's service greeting |
| A2 | **Unfilled placeholder**: descriptive placeholders or drafting notes in text presented as finished: "[Client Name]", "[new launch date]", "{insert date}", "Add a personal touch here" | The user or the text says it is a template or form. Machine merge codes ("{{first_name}}", "%FNAME%") are not descriptive placeholders; never excuse descriptive brackets as a possible mail merge unless the user says so |
| A3 | **AI talking about itself**: model self-reference or knowledge-limit lines: "As an AI language model", "my training data only goes up to" | Text about AI quoting such lines |
| A4 | **AI tool traces**: links with tracking parameters naming an AI tool, leftover citation tokens from a chat interface, literal Markdown (`**bold**`, `#`, `###`) in a channel that shows it literally | Markdown in a Markdown document or a channel that renders it |

**Literal Markdown (A4):** count it when the text is a social post (the user or the text names LinkedIn, X, Facebook, Instagram or similar, or it has a hashtag block or a "tell me in the comments" call), an SMS, or an email the user says is plain text, because these show `**` and `#` literally. Do not count it in chat tools, documents, READMEs, forums, or when the channel is unknown. Literal Markdown is a Strong family but never unambiguous.

**Unambiguous artifacts:** an A1, A2 or A3 finding, or an A4 fingerprint naming an AI tool or chat interface. They set the artifact floor (see the rubric).

### B. Rhetorical set-ups (Moderate)

| ID | Plain name: pattern | Does not count |
|---|---|---|
| B1 | **'Not X, it's Y' framing**, unprompted: "It's not just a tool, it's a mindset" | A correction of something the reader actually believed ("it wasn't the server, it was the DNS record") |
| B2 | **Drumroll lead-in**, a teaser that delays the point: "Here's where it gets interesting:", "The result?", "The best part?" | Spoken transcripts; a safety notice or caution placed first on purpose |
| B3 | **Spelled-out moral**, a closer naming its own lesson: "And that's what real teamwork looks like." | A conclusion the reader would not reach alone |
| B4 | **Grand one-liner**: "Clarity is the new productivity." | A comparison that makes a new idea easier to grasp |
| B5 | **Phantom objection**, a doubt nobody voiced: "Now, you might be thinking this is overkill." | An objection someone in the thread made, or a cost the reader really faces |
| B6 | **Run of short fragments**: three or more parallel fragments ("Fast. Simple. Reliable.") | Creative writing, speeches, angry reviews, chat |

### C. Overstatement and vague substance (Moderate)

| ID | Plain name: pattern | Does not count |
|---|---|---|
| C1 | **Overstated importance**: "a new era for our team", "a landmark achievement" for an ordinary event | Milestones the text substantiates |
| C2 | **Tacked-on benefit phrase**, an unsupported interpretation: ", proving once again how much we care about our customers" | A stated, supported consequence |
| C3 | **Vague sources**: "studies show", "many in the industry believe" | A named source, or one that follows |
| C4 | **Sales talk out of place**: "seamless", "world-class", "unrivalled" in a report or email | Marketing copy, listings, pitches |
| C5 | **Fancy verbs for 'is'**, repeatedly: "acts as the backbone of", "plays host to" | A single use; real roles |
| C6 | **Slogan-style ending**: "With the right mindset, the possibilities are endless." | Real risks and plans with specifics |
| C7 | **Claims that fit anywhere**: three or more sentences or list items that could move unchanged into any text of the type (capability lists that fit any job of the kind, "I communicate clearly and respond quickly", "we value your business") | A single stock line; learned business or second-language formulas; messages under ~100 words of a few plain stock lines (a quality note instead); in marketing, only when nearly every benefit line is interchangeable |

### D. Structure and rhythm (Moderate when it runs through the piece, otherwise Weak)

| ID | Plain name: pattern | Does not count |
|---|---|---|
| D1 | **Every section built alike**: successive paragraphs, sections or items follow one template (the same steps in the same sequence) at a similar length | The skeleton a fixed-format genre requires, unless the sameness goes below it, inside every entry |
| D2 | **Filler list of three**: non-distinct items ("growth, progress and development") | Three distinct items |
| D3 | **Same sentence rhythm** over eight or more sentences, similar openings | Procedures, legal text, learner English |
| D4 | **Too much formatting**: headings, bold-label bullets or emoji markers in a short email or chat reply | Documents, status updates, platforms where it is the norm |
| D5 | **Text describing itself** or echoing its heading: "This section explores..." | Method notes the reader needs; academic signposting |
| D6 | **Always both sides**: every claim balanced, no position where one is expected | Contested questions; neutral reference writing |
| D7 | **Stack of stock habits**: see the test below | |

### D7 test (stack of stock habits)

Excusing one convention because the genre expects it is correct. Excusing a whole stack one item at a time is not. Count D7 (once, Moderate) when all three hold:

1. The segment has **150 or more authored words**, and the user has not said it comes from an organisation template or generator.
2. **At least 3 of these 9 conventions** are present:
   - a. decorative emoji or icons on at least half the headings or section labels
   - b. headings or bold lead-in labels on every section or list block (three or more)
   - c. a stock opener that would fit any text of this type
   - d. a stock closer: thanks to all, "looking forward", a call to action or an offer that would fit any text of this type (a question the writer needs answered is not stock)
   - e. a recap section ("Best practices", "Key takeaways", "The biggest lesson", a summary) restating earlier content
   - f. even depth: three or more sections or list blocks within about 2 to 1 of each other in items or sentences
   - g. parallel items: three or more consecutive items or steps with the same opening and shape
   - h. a lead-in line before each list, step block or code block ("Here's how I'd approach it:", "Apply a limiter to all routes:")
   - i. a stock credential or reassurance line ("With 7 years of experience, I can comfortably deliver", "I communicate clearly")
3. **No breaker** appears anywhere: informal shorthand ("thx", "wk", "ETA Wed", "re the"), a personal aside or joke, a self-correction or open doubt in the writer's voice, an opinion with a personal stake, a loose end ("shout if I missed anything"), a typo or grammar slip, or one section at least three times deeper or clearly rougher than the rest.

Specific facts, figures, names, real questions and a named thank-you or shout-out are not breakers, because a prompt can supply them. Features already counted as their own family do not also count as conventions. List the letters found (for example "D7: a, b, d, f; no breaker") in Explain. The individual conventions never score on their own.

### E. Word choice (Weak; only with a Strong or Moderate family)

| ID | Plain name: pattern | Does not count |
|---|---|---|
| E1 | **AI-favourite words** in clusters. Inflated verbs: elevate, empower, foster, harness, leverage, navigate, streamline, unlock. Abstract nouns: journey, landscape, realm, tapestry. Stock adjectives: comprehensive, crucial, intricate, multifaceted, pivotal, robust, seamless, transformative | Literal or technical uses; a field's normal vocabulary |
| E2 | **Repeated linking words** opening sentences, such as Moreover, Furthermore, In addition, Notably | Essays, academic text, second-language writing |
| E3 | **Hedge on hedge**: "may possibly", "might perhaps" | Necessary, safety or legal qualifiers |
| E4 | **Piled-on emphasis**: intensifiers or bold on many phrases | Speech; enthusiasm in personal messages |

### F. Context fit (F1 only when the context is known)

| ID | Plain name: pattern | Does not count |
|---|---|---|
| F1 | **Ignores the situation**, generic for a known context: the user supplied the brief or thread, or the request or text states the situation, and the text ignores its specific questions, names or constraints | Short acknowledgements; messages under ~100 words; second-language formulas |
| F2 | **Repeats the reader back** (quality note, never scored) | Contracts, tickets, handovers |
| F3 | **Story with no details**, nothing checkable (quality note; never call it fabricated) | Anecdotes with specific detail |

### G. Comparison only (never scored)

G1 **Style shift from past samples**: a marked shift against known samples of the same writer, unless genre, audience, topic, language, translation, editing help or time explains it.

## Non-signals: never count

- Correct grammar, polish, formal or academic tone.
- Regional and second-language English and learned business phrases ("kindly do the needful", "please revert", "I hope this email finds you well"); literal translations.
- Dashes, semicolons, curly quotes, the Oxford comma; passive voice; long words; legitimate jargon.
- Lists and headings in documentation or status updates; emoji, fragments, lowercase chat.
- Brevity; unsourced claims alone; mixed register; templates the user identifies; a single matching word.

## Counterevidence

Note, without treating as proof: checkable details tied to the context, a consistent personal voice, in-jokes, self-corrections, opinions with a stake, errors matching the writer's other samples, genre structure, template or translation signs. Specifics can come from a prompt, so they never cancel C7 or D7.
