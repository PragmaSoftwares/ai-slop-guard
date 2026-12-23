# AISlopGuard JSON schemas

JSON Schemas for AISlopGuard's JSON mode, version `1.0`. The skill describes the same shapes in `skills/ai-slop-guard/references/json-output.md`, so it can produce them without these files; use the files when you call a model API with structured outputs.

| File | Modes | Top-level keys |
|---|---|---|
| [detect.v1.schema.json](detect.v1.schema.json) | `detect`, `explain` | `schema_version`, `mode`, `input`, `signal_level`, `confidence`, `areas`, `evidence`, `counter_evidence`, `verdict`, `verdict_text`, `suggested_next_step`, `disclaimer` |
| [compare.v1.schema.json](compare.v1.schema.json) | `compare` | `schema_version`, `mode`, `input`, `attribution_basis`, `samples`, `differences`, `explained_by_controls`, `verdict_text`, `suggested_next_step`, `disclaimer` |
| [rewrite.v1.schema.json](rewrite.v1.schema.json) | `rewrite` (also detect-then-rewrite) | `schema_version`, `mode`, `input`, `rewritten_text`, `scores` (`before`, `after`), `after_is_self_assessed`, `after_method`, `revision_passes`, `changes`, `left_out`, `left_as_is`, `needs_input`, `preservation_check`, `verdict_text`, `suggested_next_step`, `disclaimer` |

Examples that validate against them: [detect-email.json](../examples/detect-email.json), [compare-samples.json](../examples/compare-samples.json), [rewrite-paragraph.json](../examples/rewrite-paragraph.json).

## Why three schemas

One schema per mode keeps each response free of keys that never apply (a detect result has no `rewritten_text`) and keeps every key required. A single combined schema would need many nullable branches. Each file is self-contained, because neither provider's strict mode follows a `$ref` to another file.

## Strict-mode compatibility

The schemas use only the subset that both providers accept in strict mode, checked against their documentation on 2026-12-23:

- Claude structured outputs (`output_config.format` with `type: "json_schema"`): [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs), [schema rules](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules).
- OpenAI Structured Outputs (Responses API `text.format` with `type: "json_schema"` and `strict: true`): [structured outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs), section "Supported schemas".

| Rule | Why |
|---|---|
| Root is an object; every object lists all its properties in `required` and sets `additionalProperties: false` | OpenAI requires both; Claude requires `additionalProperties: false` and recommends required keys with `null` for missing values |
| Optional values are a type list with `null`, such as `"type": ["integer", "null"]` | Supported by both; OpenAI's way to express optional fields, and Claude's replacement for OpenAPI `nullable` |
| Only `type`, `properties`, `required`, `additionalProperties`, `items`, `enum`, `$defs`, `$ref`, `title` and `description` | Keywords both accept |
| No `minimum`, `maximum`, `multipleOf`, `maxItems` or `minItems` above 1 | Claude returns a 400 for numerical constraints and for array constraints beyond `minItems` 0 or 1 |
| No `oneOf`, `not`, `allOf`, `if`/`then`/`else`, `$schema` or `$id` | Unsupported by one or both, or not needed |
| `$ref` only to local `$defs`, with no sibling keywords, and no recursion | Claude rejects recursive `$defs` and some keywords next to `$ref` |

Because range limits cannot be expressed, check these in your own code after parsing:

- each area `score` is an integer from 0 to 100 in steps of 5, or `null`
- `examples` holds at most three quotes
- when `signal_level` is `insufficient_evidence`, every area `score` is `null`

## Versioning

`schema_version` is the version string inside every response. A change that removes or renames a key, or changes its meaning, gets a new major version and a new file name (`*.v2.schema.json`). Added descriptions do not change the version. Keep `json-output.md` in step with these files.

The v1 schemas were finalised before the first release: the area keys became `language`, `structure`, `context` and `voice`, evidence items gained `name`, and rewrite gained `left_out`, then `after_method` (`"fresh_check"`: the after scores come from a fresh Detect pass on the rewrite) and `revision_passes` (0 or 1). `1.0` is the first stable version.
