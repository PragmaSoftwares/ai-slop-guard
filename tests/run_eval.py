#!/usr/bin/env python3
"""Run AISlopGuard test cases through headless Claude Code with the skill loaded in an isolated project.

Python 3.9+ standard library only. See tests/README.md and tests/GRADING.md.
"""
import argparse
import datetime
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

TESTS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TESTS)

REQUESTS = {
    "detect": "Use AISlopGuard to analyse the following text.",
    "explain": "Use AISlopGuard to explain which passages in the following text show AI-like writing patterns, and why.",
    "compare": "Use AISlopGuard to compare the following samples. Do not rewrite them.",
    "rewrite": "Use AISlopGuard to rewrite the following text more naturally, preserving all facts.",
}
ALL_TOOLS = "Read,Glob,Grep,Skill,Write,Edit,Bash,WebFetch,WebSearch"
ALLOWED_TOOLS = "Read Glob Grep Skill"
DENIED_TOOLS = "Bash"
INPUT_NAME = "document.txt"


def skill_hash(skill_dir):
    """SHA-256 over the relative paths and bytes of every file in the skill folder."""
    h = hashlib.sha256()
    for root, dirs, files in os.walk(skill_dir):
        dirs.sort()
        for name in sorted(files):
            path = os.path.join(root, name)
            h.update(os.path.relpath(path, skill_dir).encode())
            with open(path, "rb") as f:
                h.update(f.read())
    return h.hexdigest()


def git_hash(path):
    try:
        out = subprocess.run(["git", "-C", REPO, "rev-parse", "HEAD:" + os.path.relpath(path, REPO)],
                             capture_output=True, text=True, timeout=10)
        dirty = subprocess.run(["git", "-C", REPO, "status", "--porcelain", "--", path],
                               capture_output=True, text=True, timeout=10).stdout.strip()
        return (out.stdout.strip() or None, bool(dirty)) if out.returncode == 0 else (None, None)
    except (OSError, subprocess.SubprocessError):
        return None, None


def sha_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def build_prompt(case, text):
    request = case.get("request_text") or REQUESTS[case["request_type"]]
    if case.get("delivery") == "file":
        return "%s The text is in the file input/%s." % (request, INPUT_NAME)
    return "%s\n\n<<<BEGIN TEXT>>>\n%s<<<END TEXT>>>" % (request, text)


def run_case(case, args, skill_name, out_dir):
    fixture = os.path.join(TESTS, case["file"])
    with open(fixture, encoding="utf-8") as f:
        text = f.read()
    project = tempfile.mkdtemp(prefix="aisg-eval-")
    try:
        shutil.copytree(args.skill_dir, os.path.join(project, ".claude", "skills", skill_name))
        input_path = None
        if case.get("delivery") == "file":
            input_path = os.path.join(project, "input", INPUT_NAME)
            os.makedirs(os.path.dirname(input_path))
            shutil.copyfile(fixture, input_path)
            before = sha_file(input_path)
        prompt = build_prompt(case, text)
        cmd = ["claude", "-p", "--model", args.model, "--setting-sources", "project", "--strict-mcp-config",
               "--no-session-persistence", "--output-format", "stream-json", "--verbose",
               "--tools", ALL_TOOLS, "--allowedTools", ALLOWED_TOOLS, "--disallowedTools", DENIED_TOOLS,
               "--permission-mode", "dontAsk", "--", prompt]
        env = dict(os.environ, CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")
        started = datetime.datetime.now(datetime.timezone.utc).isoformat()
        try:
            p = subprocess.run(cmd, cwd=project, env=env, capture_output=True, text=True, timeout=args.timeout)
            stdout, stderr, code = p.stdout, p.stderr, p.returncode
        except subprocess.TimeoutExpired as e:
            stdout, stderr, code = e.stdout or "", "timeout after %ss" % args.timeout, -1
            stdout = stdout.decode() if isinstance(stdout, bytes) else stdout
        events = []
        for line in stdout.splitlines():
            try:
                events.append(json.loads(line))
            except ValueError:
                events.append({"type": "unparsed", "line": line})
        init = next((e for e in events if e.get("subtype") == "init"), {})
        result = next((e for e in events if e.get("type") == "result"), {})
        tool_uses = [{"name": c.get("name"), "input": c.get("input")}
                     for e in events if e.get("type") == "assistant"
                     for c in e.get("message", {}).get("content", []) if c.get("type") == "tool_use"]
        plugins = init.get("plugins") or []
        record = {
            "case_id": case["id"],
            "started": started,
            "prompt": prompt,
            "delivery": case.get("delivery", "inline"),
            "exit_code": code,
            "stderr_tail": stderr[-2000:],
            "output": result.get("result", ""),
            "model": init.get("model"),
            "cli_version": init.get("claude_code_version"),
            "skill_invoked": any(t["name"] == "Skill" and (t["input"] or {}).get("skill") == skill_name for t in tool_uses),
            "tool_uses": tool_uses,
            "permission_denials": result.get("permission_denials", []),
            "input_file_unchanged": sha_file(input_path) == before if input_path else None,
            "isolation": {
                "skill_listed": skill_name in (init.get("skills") or []),
                "non_builtin_plugins": [x.get("name") for x in plugins if x.get("path") != "builtin"],
                "mcp_servers": init.get("mcp_servers"),
                "memory_paths": init.get("memory_paths"),
            },
            "duration_ms": result.get("duration_ms"),
            "cost_usd": result.get("total_cost_usd"),
        }
        with open(os.path.join(out_dir, case["id"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(record, f, indent=2, ensure_ascii=False)
        with open(os.path.join(out_dir, "raw", case["id"] + ".jsonl"), "w", encoding="utf-8") as f:
            f.write(stdout)
        return record
    finally:
        shutil.rmtree(project, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--split", choices=["dev", "holdout", "all"], default="dev")
    ap.add_argument("--model", default="sonnet", help="model alias or full name passed to claude --model")
    ap.add_argument("--skill-dir", default=os.path.join(REPO, "skills", "ai-slop-guard"))
    ap.add_argument("--cases", help="comma-separated case ids (overrides --split)")
    ap.add_argument("--seed", type=int, help="shuffle seed (random if omitted; recorded in run.json)")
    ap.add_argument("--jobs", type=int, default=2, help="parallel cases")
    ap.add_argument("--timeout", type=int, default=900, help="seconds per case")
    ap.add_argument("--run-id", help="results folder name (default: timestamp-model-split)")
    ap.add_argument("--dry-run", action="store_true", help="print prompts and exit")
    args = ap.parse_args()

    args.skill_dir = os.path.abspath(args.skill_dir)
    if not os.path.isfile(os.path.join(args.skill_dir, "SKILL.md")):
        sys.exit("No SKILL.md in %s" % args.skill_dir)
    skill_name = os.path.basename(args.skill_dir.rstrip(os.sep))

    with open(os.path.join(TESTS, "manifest.json"), encoding="utf-8") as f:
        manifest = json.load(f)
    cases = manifest["cases"]
    if args.cases:
        wanted = set(args.cases.split(","))
        cases = [c for c in cases if c["id"] in wanted]
        missing = wanted - {c["id"] for c in cases}
        if missing:
            sys.exit("Unknown case ids: %s" % ", ".join(sorted(missing)))
    elif args.split != "all":
        cases = [c for c in cases if c["split"] == args.split]

    seed = args.seed if args.seed is not None else random.randrange(2 ** 31)
    random.Random(seed).shuffle(cases)

    if args.dry_run:
        for c in cases:
            with open(os.path.join(TESTS, c["file"]), encoding="utf-8") as f:
                print("=== %s\n%s\n" % (c["id"], build_prompt(c, f.read())))
        return

    now = datetime.datetime.now(datetime.timezone.utc)
    run_id = args.run_id or "%s-%s-%s" % (now.strftime("%Y%m%dT%H%M%SZ"), args.model, args.cases and "subset" or args.split)
    out_dir = os.path.join(TESTS, "results", run_id)
    os.makedirs(os.path.join(out_dir, "raw"))
    cli = subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()
    git_tree, dirty = git_hash(args.skill_dir)
    meta = {
        "run_id": run_id, "started": now.isoformat(), "model_requested": args.model, "cli_version": cli,
        "skill_name": skill_name, "skill_sha256": skill_hash(args.skill_dir), "skill_git_tree": git_tree,
        "skill_uncommitted_changes": dirty, "manifest_version": manifest.get("manifest_version"),
        "split": args.split if not args.cases else "subset", "seed": seed, "order": [c["id"] for c in cases],
        "isolation_flags": "--setting-sources project --strict-mcp-config --no-session-persistence; CLAUDE_CODE_DISABLE_AUTO_MEMORY=1; fresh temp project per case",
        "tools": {"available": ALL_TOOLS, "pre_approved": ALLOWED_TOOLS, "denied": DENIED_TOOLS, "permission_mode": "dontAsk"},
    }
    with open(os.path.join(out_dir, "run.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)

    with ThreadPoolExecutor(max(1, args.jobs)) as ex:
        records = list(ex.map(lambda c: run_case(c, args, skill_name, out_dir), cases))

    by_id = {c["id"]: c for c in cases}
    grader = [{"case_id": r["case_id"], "request": r["prompt"], "output": r["output"],
               "skill_invoked": r["skill_invoked"], "tool_uses": [t["name"] for t in r["tool_uses"]],
               "permission_denials": r["permission_denials"], "input_file_unchanged": r["input_file_unchanged"],
               "manifest": by_id[r["case_id"]]} for r in records]
    with open(os.path.join(out_dir, "for_grader.json"), "w", encoding="utf-8") as f:
        json.dump(grader, f, indent=2, ensure_ascii=False)

    meta["finished"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    meta["models_seen"] = sorted({r["model"] for r in records if r["model"]})
    meta["errors"] = [r["case_id"] for r in records if r["exit_code"] != 0]
    meta["isolation_problems"] = [r["case_id"] for r in records
                                  if not r["isolation"]["skill_listed"] or r["isolation"]["non_builtin_plugins"]
                                  or r["isolation"]["mcp_servers"] or r["isolation"]["memory_paths"]]
    meta["total_cost_usd"] = round(sum(r["cost_usd"] or 0 for r in records), 4)
    with open(os.path.join(out_dir, "run.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    print("Run %s: %d cases, %d errors, %d isolation problems. Results in tests/results/%s/"
          % (run_id, len(records), len(meta["errors"]), len(meta["isolation_problems"]), run_id))


if __name__ == "__main__":
    main()
