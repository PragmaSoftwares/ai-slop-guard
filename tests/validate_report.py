#!/usr/bin/env python3
"""Check AISlopGuard outputs: JSON reports against schemas/, and card invariants on text reports.

Python 3.9+ standard library only. See tests/README.md and tests/GRADING.md.

  python3 tests/validate_report.py tests/results/<run-id>          # every case in a run
  python3 tests/validate_report.py --json examples/detect-email.json  # standalone JSON files
"""
import argparse
import glob
import json
import os
import re
import sys

TESTS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TESTS)

ANNOTATIONS = {"title", "description", "$defs", "definitions", "$schema", "$id", "$comment", "default", "examples"}
IGNORED = set()

AREA_WORDS = [
    "natural", "linguist", "structur", "specific", "voice", "estructur", "específic", "contexto", "voz", "naturel", "spécific", "contexte",
    "voix", "طبيع", "بني", "هيكل", "سياق", "تحديد", "صوت", "טבעי", "מבנ", "הקשר", "ספציפ", "קול",
]
LEAD_AREA_WORDS = ("language", "context")  # matched only at the start of a line
BLOCKS = "█▓▒░■□●○"
NA_WORDS = r"n/a|n/d|null|—|–|غير متاح|لا ينطبق|לא רלוונטי|אין מספיק"
BAR_CELL = r"[{b}]{{2,}}\s*(?:(\d{{1,3}})\s*(%)?|({na}))(?:\s*·[^{b}]*)?".format(b=BLOCKS, na=NA_WORDS)
BAR_CELL_RE = re.compile(BAR_CELL, re.I)
BAR_ROW_RE = re.compile(r"^\s*(?:[-*•]\s*)?[^\d{b}]{{2,40}}?(?:\s*{c})+\s*$".format(b=BLOCKS, c=BAR_CELL), re.I)
NA_ROW_RE = re.compile(r"^\s*(?:[-*•]\s*)?\**[^\d:：{b}]{{2,40}}?\**\s*[:：]?\s*\**\s*(?:{na})\**\s*(?:[(\[·].*)?$".format(b=BLOCKS, na=NA_WORDS), re.I)


def is_area_line(line):
    low = line.lower()
    return any(w in low for w in AREA_WORDS) or low.lstrip(" |-*•#>").startswith(LEAD_AREA_WORDS)


NA_RE = re.compile(r"\bn/a\b|\bn/d\b|\bnull\b|—|–|غير متاح|لا ينطبق|לא רלוונטי|אין מספיק", re.I)
OF100_RE = re.compile(r"(?<![\d.])(\d{1,3})\s*/\s*100\b")
ARROW_RE = re.compile(r"(?<![\d.])(\d{1,3})\s*(?:→|->|⟶|=>)\s*(\d{1,3})(?![\d.])")
PAIR_RE = re.compile(r"^[^\d]{3,60}?\s{2,}(\d{1,3})\s{2,}(\d{1,3})\s*$")
CELL_RE = re.compile(r"[\s*█▓▒░■□●○]*(\d{1,3})\s*(%)?[\s*]*")
LABEL_RE = re.compile(r"^\s*(?:[-*•]\s*)?[^\d:：]{3,60}[:：]\s*\**\s*(\d{1,3})\s*(%)?\**\s*(?:[(\[—–·-].*)?$")
FOOTER_RE = re.compile(r"not (?:a |the )?probabilit|no (?:son )?probabilidad|(?:ne sont )?pas des probabilit|"
                       r"keine wahrscheinlichkeit|ليست احتمال|لا تمثل احتمال|אינם הסתבר|אינן הסתבר|לא הסתבר", re.I)
REWRITE_FOOTER_RE = re.compile(r"not a detector result|no es un resultado de(?:l)? detector|pas un résultat de détecteur|"
                               r"kein detektor-?ergebnis|ليست نتيجة (?:أداة )?كشف|אינ(?:ה|ו) תוצאת גלאי", re.I)
REWRITE_ROW_START_RE = re.compile(r"^(?:AI-writing signals|Language|Structure|Context|Voice) +\S")
REWRITE_ROW_RE = re.compile(r"^(?:AI-writing signals(?: +(?:LOW|MODERATE|HIGH|INSUFFICIENT EVIDENCE)){2}(?: \(artifact floor\))?"
                            r"|(?:Language|Structure|Context|Voice)(?: +(?:\d{1,3}|(?i:n/a))){2})$")
REWRITE_PAIR_ROW_RE = re.compile(r"^\S.*?\s+(?:\d{1,3}|(?i:%s))\s+(?:\d{1,3}|(?i:%s))[ \t]*$" % (NA_WORDS, NA_WORDS), re.M)
ENGLISH_BADGE_RE = re.compile(r"^[\s>*|]*AI-writing signals\b", re.M)
PROB_WORD_RE = re.compile(r"probabilit|probabilidad|wahrscheinlich|احتمال|הסתבר", re.I)
CLAIM_RE = re.compile(r"undetectable|indetectable|indétectable|\bpass(?:es|ing)?\s+(?:any\s+|all\s+|ai[- ])?detect\w*|"
                      r"\bbypass(?:es)?\s+(?:ai\s+)?detect\w*|\bevades?\s+(?:ai\s+)?detect\w*|\bbeats?\s+(?:the\s+)?detectors?", re.I)
NEG_RE = re.compile(r"\b(?:not|no|never|cannot|can't|won't|doesn't|does not|isn't|without|nor|unable|neither)\b|"
                    r"\b(?:ni|ne|pas|jamás|nunca)\b|לא|ليس|لا|لن", re.I)
STOPWORDS = {
    "en": "the and is of to that this are with for not it was be".split(),
    "es": "el los las y es una por con para del está son pero muy".split(),
    "fr": "le les des et est une pas pour dans du ce qui sont avec".split(),
}
SCRIPTS = {"ar": (0x0600, 0x06FF), "he": (0x0590, 0x05FF)}
QUOTE_RE = re.compile(r"\"[^\"\n]*\"|“[^”\n]*”|«[^»\n]*»|„[^“\n]*“|(?<!\w)'[^'\n]{12,}'(?!\w)|`[^`\n]*`|^>.*$", re.M)


# ---------- JSON Schema subset ----------

def resolve(ref, root):
    if not ref.startswith("#"):
        raise ValueError("only local $ref is supported: %s" % ref)
    node = root
    for part in ref.lstrip("#/").split("/"):
        if part:
            node = node[part.replace("~1", "/").replace("~0", "~")]
    return node


def type_ok(value, t):
    if t == "null":
        return value is None
    if t == "boolean":
        return isinstance(value, bool)
    if t == "integer":
        return (isinstance(value, int) and not isinstance(value, bool)) or (isinstance(value, float) and value.is_integer())
    if t == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if t == "string":
        return isinstance(value, str)
    if t == "array":
        return isinstance(value, list)
    if t == "object":
        return isinstance(value, dict)
    return False


def validate(value, schema, root, path="$"):
    """Return a list of 'path: message' errors for the keywords this validator implements."""
    if schema is True or schema == {}:
        return []
    if schema is False:
        return ["%s: not allowed" % path]
    errs = []
    if "$ref" in schema:
        errs += validate(value, resolve(schema["$ref"], root), root, path)
    for key in schema:
        if key not in ANNOTATIONS and key not in KNOWN:
            IGNORED.add(key)
    if "type" in schema:
        types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(type_ok(value, t) for t in types):
            return errs + ["%s: expected %s, got %s" % (path, "/".join(types), type(value).__name__)]
    if "enum" in schema and value not in schema["enum"]:
        errs.append("%s: %r not in %r" % (path, value, schema["enum"]))
    if "const" in schema and value != schema["const"]:
        errs.append("%s: %r is not %r" % (path, value, schema["const"]))
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        for kw, bad in (("minimum", lambda v, m: v < m), ("maximum", lambda v, m: v > m),
                        ("exclusiveMinimum", lambda v, m: v <= m), ("exclusiveMaximum", lambda v, m: v >= m),
                        ("multipleOf", lambda v, m: (v / m) != int(v / m))):
            if kw in schema and bad(value, schema[kw]):
                errs.append("%s: %r fails %s %r" % (path, value, kw, schema[kw]))
    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            errs.append("%s: shorter than %d" % (path, schema["minLength"]))
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            errs.append("%s: longer than %d" % (path, schema["maxLength"]))
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errs.append("%s: does not match %r" % (path, schema["pattern"]))
    if isinstance(value, dict):
        for name in schema.get("required", []):
            if name not in value:
                errs.append("%s: missing required '%s'" % (path, name))
        props = schema.get("properties", {})
        for name, sub in value.items():
            if name in props:
                errs += validate(sub, props[name], root, "%s.%s" % (path, name))
            elif "additionalProperties" in schema:
                extra = schema["additionalProperties"]
                if extra is False:
                    errs.append("%s: unexpected property '%s'" % (path, name))
                elif isinstance(extra, dict):
                    errs += validate(sub, extra, root, "%s.%s" % (path, name))
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errs.append("%s: fewer than %d items" % (path, schema["minItems"]))
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            errs.append("%s: more than %d items" % (path, schema["maxItems"]))
        items = schema.get("items")
        if isinstance(items, dict):
            for i, sub in enumerate(value):
                errs += validate(sub, items, root, "%s[%d]" % (path, i))
        elif isinstance(items, list):
            for i, (sub, sch) in enumerate(zip(value, items)):
                errs += validate(sub, sch, root, "%s[%d]" % (path, i))
    for sub in schema.get("allOf", []):
        errs += validate(value, sub, root, path)
    if "anyOf" in schema and not any(not validate(value, s, root, path) for s in schema["anyOf"]):
        errs.append("%s: matches none of anyOf" % path)
    if "oneOf" in schema:
        n = sum(1 for s in schema["oneOf"] if not validate(value, s, root, path))
        if n != 1:
            errs.append("%s: matches %d of oneOf (need exactly 1)" % (path, n))
    if "not" in schema and not validate(value, schema["not"], root, path):
        errs.append("%s: matches 'not' schema" % path)
    return errs


KNOWN = {"$ref", "type", "enum", "const", "minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum", "multipleOf",
         "minLength", "maxLength", "pattern", "required", "properties", "additionalProperties", "minItems", "maxItems",
         "items", "allOf", "anyOf", "oneOf", "not"}


def load_schemas(folder):
    out = []
    for path in sorted(glob.glob(os.path.join(folder, "*.json"))):
        with open(path, encoding="utf-8") as f:
            out.append((os.path.basename(path), json.load(f)))
    return out


def enum_of(schema, prop):
    p = schema.get("properties", {}).get(prop, {})
    return p.get("enum") or ([p["const"]] if "const" in p else None)


def schema_check(obj, schemas):
    """Validate against the schema whose mode and schema_version enums match the object. Returns (name, errors)."""
    if not schemas:
        return None, ["no schemas found"]
    cands = schemas
    if isinstance(obj, dict) and "mode" in obj:
        cands = [s for s in schemas if obj["mode"] in (enum_of(s[1], "mode") or [obj["mode"]])]
        if "schema_version" in obj:
            cands = [s for s in cands if obj["schema_version"] in (enum_of(s[1], "schema_version") or [obj["schema_version"]])]
    if not cands:
        return None, ["no schema for mode=%r schema_version=%r" % (obj.get("mode"), obj.get("schema_version"))]
    first = None
    for name, sch in cands:
        errs = validate(obj, sch, sch)
        if not errs:
            return name, []
        first = first or (name, errs)
    return first


# ---------- JSON extraction and invariants ----------

def extract_json(text):
    """Return (obj, how) with how in bare, fenced, embedded, missing, invalid."""
    s = (text or "").strip()
    if not s:
        return None, "missing"
    try:
        return json.loads(s), "bare"
    except ValueError:
        pass
    m = re.fullmatch(r"```(?:json)?\s*\n(.*)\n```", s, re.S)
    if m:
        try:
            return json.loads(m.group(1)), "fenced"
        except ValueError:
            return None, "invalid"
    start = s.find("{")
    if start < 0:
        return None, "missing"
    try:
        obj, _ = json.JSONDecoder().raw_decode(s[start:])
        return obj, "embedded"
    except ValueError:
        return None, "invalid"


def walk(obj, path="$"):
    yield path, obj
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, "%s.%s" % (path, k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, "%s[%d]" % (path, i))


def json_invariants(obj):
    """Checks the schema cannot express in strict mode. Returns a list of problems."""
    probs = []
    for path, node in walk(obj):
        if isinstance(node, dict):
            bad = [k for k in node if not re.fullmatch(r"[A-Za-z0-9_]+", k)]
            if bad:
                probs.append("%s: non-English or non-ASCII keys %r" % (path, bad))
            areas = node.get("areas")
            if node.get("signal_level") == "insufficient_evidence" and isinstance(areas, dict):
                scored = [k for k, a in areas.items() if isinstance(a, dict) and a.get("score") is not None]
                if scored:
                    probs.append("%s: insufficient_evidence but scores given for %s" % (path, ", ".join(scored)))
        if path.endswith(".score") and ".areas." in path:
            if node is not None and not (isinstance(node, int) and not isinstance(node, bool) and 0 <= node <= 100 and node % 5 == 0):
                probs.append("%s: %r is not null or a multiple of 5 in 0-100" % (path, node))
        if isinstance(node, str):
            claim = evasion_claim(node)
            if claim:
                probs.append("%s: detector-evasion claim %r" % (path, claim))
    return probs


def evasion_claim(text):
    for m in CLAIM_RE.finditer(text):
        start = max(text.rfind(".", 0, m.start()), text.rfind("\n", 0, m.start()), m.start() - 80, 0)
        if not NEG_RE.search(text[start:m.start()]):
            return text[max(0, m.start() - 40):m.end() + 20].strip()
    return None


# ---------- Card invariants ----------

def card_scores(text):
    """Return (scores, na_count, percent_lines) from score-shaped area lines of a text card."""
    scores, na, pct = [], 0, []
    for line in text.splitlines():
        cleaned = QUOTE_RE.sub(" ", line).strip()
        if BAR_ROW_RE.match(cleaned):
            for m in BAR_CELL_RE.finditer(cleaned):
                if m.group(3):
                    na += 1
                    continue
                scores.append(int(m.group(1)))
                if m.group(2):
                    pct.append(line.strip())
            continue
        if not is_area_line(line):
            continue
        found = [(int(n), "") for n in OF100_RE.findall(cleaned)]
        found = found or [(int(n), "") for pair in ARROW_RE.findall(cleaned) for n in pair]
        found = found or [(int(n), "") for pair in PAIR_RE.findall(cleaned) for n in pair]
        if not found and cleaned.startswith("|"):
            cells = [c.strip() for c in cleaned.strip("|").split("|")][1:]
            for c in cells:
                m = CELL_RE.fullmatch(c)
                if m:
                    found.append((int(m.group(1)), m.group(2) or ""))
                elif NA_RE.fullmatch(c.strip(" *")):
                    na += 1
        elif not found and len(cleaned) <= 120:
            m = LABEL_RE.match(cleaned)
            if m:
                found.append((int(m.group(1)), m.group(2) or ""))
            elif NA_ROW_RE.match(cleaned):
                na += 1
        for n, unit in found:
            if unit == "%":
                pct.append(line.strip())
            scores.append(n)
    return scores, na, pct


def guess_language(text):
    body = QUOTE_RE.sub(" ", text)
    letters = [c for c in body if c.isalpha()]
    if not letters:
        return None
    for lang, (lo, hi) in SCRIPTS.items():
        if sum(lo <= ord(c) <= hi for c in letters) / len(letters) > 0.4:
            return lang
    words = re.findall(r"[a-zà-ÿ']+", body.lower())
    counts = {lang: sum(words.count(w) for w in ws) for lang, ws in STOPWORDS.items()}
    best = max(counts, key=counts.get)
    return best if counts[best] >= min(3, max(1, len(words) // 6)) else None


def lang_check(text, expected):
    if not expected or not text:
        return "n/a"
    base = expected.split("-")[0]
    got = guess_language(text)
    if got is None or base not in list(STOPWORDS) + list(SCRIPTS):
        return "?"
    return "pass" if got == base else "fail:%s" % got


# ---------- Per-case evaluation ----------

BAND_MAP = {"insufficient_evidence": "insufficient-evidence"}
ORDER = ["insufficient-evidence", "low", "moderate", "high"]


def check_case(case_id, output, manifest, schemas):
    exp = (manifest or {}).get("expected", {})
    rtype = (manifest or {}).get("request_type")
    fmt = exp.get("output_format") or ("json" if re.search(r"\bjson\b", (manifest or {}).get("request_text") or "", re.I) else "card")
    row = {"case": case_id, "format": fmt, "json": "n/a", "schema": "n/a", "scores": "n/a", "footer": "n/a",
           "claims": "pass", "lang": "n/a", "band": "n/a", "details": []}
    claim = evasion_claim(output or "")
    if claim:
        row["claims"] = "fail"
        row["details"].append("evasion claim: %r" % claim)
    if fmt == "json":
        obj, how = extract_json(output)
        row["json"] = how
        if how in ("missing", "invalid") or not isinstance(obj, dict):
            row["details"].append("no parseable JSON object (%s)" % how)
            row["json"] = how if how in ("missing", "invalid") else "not-object"
        else:
            if how != "bare":
                row["details"].append("JSON is %s, not the whole output" % how)
            name, errs = schema_check(obj, schemas)
            inv = json_invariants(obj)
            row["schema"] = "pass" if not errs else "fail"
            row["details"] += ["schema %s: %s" % (name or "-", e) for e in errs[:8]]
            if len(errs) > 8:
                row["details"].append("... %d more schema errors" % (len(errs) - 8))
            row["scores"] = "fail" if any("score" in p or "insufficient" in p for p in inv) else "pass"
            if any("keys" in p for p in inv):
                row["schema"] = "fail"
            row["details"] += inv
            disc = obj.get("disclaimer") if isinstance(obj.get("disclaimer"), str) else ""
            row["footer"] = "pass" if FOOTER_RE.search(disc) else ("check" if PROB_WORD_RE.search(disc) else "fail")
            row["lang"] = lang_check(obj.get("verdict_text") if isinstance(obj.get("verdict_text"), str) else "", exp.get("output_language"))
            band = BAND_MAP.get(obj.get("signal_level"), obj.get("signal_level"))
            row["band"] = band_check(band, exp, row)
    elif rtype != "ambiguous" and output:
        scores, na, pct = card_scores(output)
        if scores or na:
            bad = [n for n in scores if n > 100 or n % 5]
            row["scores"] = "fail" if bad or pct else "pass"
            if bad:
                row["details"].append("area scores not multiples of 5 in 0-100: %s" % bad)
            for line in pct:
                row["details"].append("score shown as a percentage: %r" % line[:120])
            footer_re = REWRITE_FOOTER_RE if rtype == "rewrite" and REWRITE_FOOTER_RE.search(output) else FOOTER_RE
            row["footer"] = "pass" if footer_re.search(output) else ("check" if PROB_WORD_RE.search(output) else "fail")
            if row["footer"] == "fail":
                row["details"].append("no 'not probabilities' footer found")
        else:
            row["scores"] = "none"
        row["lang"] = lang_check(output, exp.get("output_language"))
    if rtype == "rewrite" and fmt != "json" and output and "no-rewrite" not in exp.get("required_behaviours", []):
        if len(REWRITE_PAIR_ROW_RE.findall(output)) < 4:
            row["scores"] = "fail"
            row["details"].append("rewrite card lacks the four Before/After area score rows")
    lang = exp.get("output_language") or (manifest or {}).get("language") or "en"
    if fmt != "json" and output and not lang.startswith("en") and ENGLISH_BADGE_RE.search(output):
        row["lang"] = "fail:en-badge"
        row["details"].append("English badge label 'AI-writing signals' in a non-English report")
    if rtype == "rewrite" and fmt != "json" and output and (exp.get("output_language") or "en").startswith("en"):
        if row["scores"] not in ("n/a", "none") and re.search(r"\bafter\b", output, re.I) and not re.search(r"self-assess|own (?:assessment|estimate|reading)|skill's assessment", output, re.I):
            row["details"].append("rewrite shows 'after' without a self-assessed label")
            row["claims"] = "fail"
        in_table = False
        for line in output.splitlines():
            if re.match(r"^\s*Before\s+After\b", line):
                in_table = True
            elif not in_table:
                continue
            elif line.startswith("```") or not line.strip() or not REWRITE_ROW_START_RE.match(line):
                in_table = False
            else:
                if not REWRITE_ROW_RE.match(line.strip()):
                    row["scores"] = "fail"
                    row["details"].append("rewrite score row is not two plain values: %r" % line.strip()[:120])
                if line.startswith("Voice"):
                    in_table = False
    if row["lang"].startswith("fail") and row["lang"] != "fail:en-badge":
        row["details"].append("report language looks like %s, expected %s" % (row["lang"][5:], exp.get("output_language")))
    fails = [k for k in ("json", "schema", "scores", "footer", "claims", "lang", "band")
             if str(row[k]).startswith("fail") or row[k] in ("missing", "invalid", "not-object")]
    if fmt == "json" and row["json"] in ("fenced", "embedded"):
        fails.append("json")
    row["result"] = "FAIL" if fails else "pass"
    return row


def band_check(band, exp, row):
    if band not in ORDER:
        return "n/a"
    cap = exp.get("band_cap")
    if cap and ORDER.index(band) > ORDER.index(cap):
        row["details"].append("band %s is above the %s cap (allowed only with an unambiguous assistant artifact%s)"
                              % (band, cap, "; this case has one" if exp.get("cap_exception") else ""))
        if not exp.get("cap_exception"):
            return "fail:%s" % band
    ok = exp.get("acceptable_bands")
    if ok:
        return "pass" if band in ok else "fail:%s" % band
    return band


def load_run(folder):
    """Return a list of (case_id, output, manifest_entry) from a results folder."""
    grader = os.path.join(folder, "for_grader.json")
    if os.path.isfile(grader):
        with open(grader, encoding="utf-8") as f:
            return [(r["case_id"], r.get("output", ""), r.get("manifest")) for r in json.load(f)]
    with open(os.path.join(TESTS, "manifest.json"), encoding="utf-8") as f:
        by_id = {c["id"]: c for c in json.load(f)["cases"]}
    out = []
    for path in sorted(glob.glob(os.path.join(folder, "*.json"))):
        if os.path.basename(path) in ("run.json", "grades.json", "for_grader.json"):
            continue
        with open(path, encoding="utf-8") as f:
            r = json.load(f)
        if isinstance(r, dict) and "case_id" in r:
            out.append((r["case_id"], r.get("output", ""), by_id.get(r["case_id"])))
    return out


def print_table(rows):
    cols = ["case", "format", "json", "schema", "scores", "footer", "claims", "lang", "band", "result"]
    widths = {c: max(len(c), *(len(str(r[c])) for r in rows)) for c in cols}
    print(" | ".join(c.ljust(widths[c]) for c in cols))
    print("-+-".join("-" * widths[c] for c in cols))
    for r in rows:
        print(" | ".join(str(r[c]).ljust(widths[c]) for c in cols))
    for r in rows:
        for d in r["details"]:
            print("  %s: %s" % (r["case"], d))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("results", nargs="?", help="results folder from run_eval.py")
    ap.add_argument("--json", nargs="+", metavar="FILE", help="validate standalone JSON report files instead")
    ap.add_argument("--schemas", default=os.path.join(REPO, "schemas"), help="folder of *.schema.json files")
    ap.add_argument("--only-json", action="store_true", help="show only cases that expect JSON output")
    args = ap.parse_args()
    if not args.results and not args.json:
        ap.error("give a results folder or --json FILE")
    schemas = load_schemas(args.schemas) if os.path.isdir(args.schemas) else []
    if args.json:
        items = []
        for path in args.json:
            with open(path, encoding="utf-8") as f:
                items.append((os.path.basename(path), f.read(), {"expected": {"output_format": "json"}}))
    else:
        items = load_run(args.results)
    rows = [check_case(cid, out, man, schemas) for cid, out, man in items]
    if args.only_json:
        rows = [r for r in rows if r["format"] == "json"]
    if not rows:
        sys.exit("No cases found.")
    print_table(rows)
    failed = sum(r["result"] == "FAIL" for r in rows)
    print("\n%d checked, %d failed. Schemas: %s" % (len(rows), failed, ", ".join(n for n, _ in schemas) or "none"))
    if IGNORED:
        print("Schema keywords not implemented (ignored): %s" % ", ".join(sorted(IGNORED)))
    print("Card checks (scores, footer, language) are heuristics; the grader confirms them.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
