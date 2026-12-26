#!/usr/bin/env python3
"""Machine-design LLM benchmark.

  python3 bench.py generate                      # write dataset.jsonl
  python3 bench.py run --provider ollama --model llama3.1
  python3 bench.py run --provider anthropic --model claude-opus-5-6
  python3 bench.py run --provider openai --model NAME --base-url URL
  python3 bench.py run --provider oracle         # self-test, should score 100%
  python3 bench.py report results/*.jsonl
"""
import argparse
import collections
import hashlib
import json
import math
import os
import re
import sys
import urllib.request
from pathlib import Path

from concurrent.futures import ThreadPoolExecutor, as_completed

from problems import build

HERE = Path(__file__).resolve().parent
DATASET = HERE / "dataset.jsonl"
REL_TOL = 0.02  # allows for rounding of pi, tan, etc. in intermediate steps

INSTRUCTIONS = (
    "Solve this machine design problem. Use only the data and formulas given plus standard theory. "
    "Show brief working. End with exactly one line of the form\n"
    "ANSWER: {keys}\n"
    "where each value is a plain number (no units, no expressions) in the unit requested."
)


def prompt_for(item):
    wanted = "\n".join(f'- "{a["key"]}": {a["desc"]} [{a["unit"]}]' for a in item["answers"])
    keys = "{" + ", ".join(f'"{a["key"]}": <number>' for a in item["answers"]) + "}"
    return f"{INSTRUCTIONS.format(keys=keys)}\n\nProblem: {item['question']}\n\nReport:\n{wanted}"


def parse_answer(text):
    """Last 'ANSWER: {...}' object in the reply, or None."""
    matches = re.findall(r"ANSWER(?:\W|json)*?(\{[^{}]*\})", text)
    if not matches:
        return None
    try:
        obj = json.loads(matches[-1])
    except json.JSONDecodeError:
        return None
    return obj


def correct(got, want, abs_tol=None):
    if isinstance(got, bool) or not isinstance(got, (int, float)) or not math.isfinite(got):
        return False
    tol = abs_tol if abs_tol is not None else max(REL_TOL * abs(want), 1e-9)
    return abs(got - want) <= tol


def grade(item, text):
    got = parse_answer(text) or {}
    return {a["key"]: correct(got.get(a["key"]), a["value"], a.get("abs_tol")) for a in item["answers"]}


def post_json(url, body, headers):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=900) as resp:
        return json.load(resp)


def make_solver(args):
    """Return item -> (reply_text, stop_reason)."""
    if args.provider == "oracle":
        return lambda it: ("ANSWER: " + json.dumps({a["key"]: a["value"] for a in it["answers"]}), "stop")

    if args.provider == "anthropic":
        try:
            import anthropic
        except ImportError:
            sys.exit("Install the SDK first: pip install anthropic")
        client = anthropic.Anthropic()

        # No fallback model on purpose: a refusal must be scored against the model under test.
        def solve(it):
            with client.messages.stream(
                model=args.model,
                max_tokens=args.max_tokens,
                output_config={"effort": args.effort},
                messages=[{"role": "user", "content": prompt_for(it)}],
            ) as stream:
                msg = stream.get_final_message()
            return "".join(b.text for b in msg.content if b.type == "text"), msg.stop_reason

        return solve

    # OpenAI-compatible chat endpoint (Ollama, vLLM, LM Studio, hosted APIs)
    base = args.base_url or ("http://localhost:11434/v1" if args.provider == "ollama" else None)
    if not base:
        sys.exit("--base-url is required for --provider openai")
    key = os.environ.get("OPENAI_API_KEY")
    headers = {"Authorization": f"Bearer {key}"} if key and args.provider == "openai" else {}

    def solve(it):
        extra = {"reasoning_effort": "none"} if args.no_think else {}
        data = post_json(base.rstrip("/") + "/chat/completions", {
            **extra,
            "model": args.model,
            "max_tokens": args.max_tokens,
            "messages": [{"role": "user", "content": prompt_for(it)}],
        }, headers)
        choice = data["choices"][0]
        return choice["message"].get("content") or "", choice.get("finish_reason")

    return solve


def read_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]


def run(args):
    if args.provider != "oracle" and not args.model:
        sys.exit("--model is required")
    if not DATASET.exists():
        sys.exit("Run `python3 bench.py generate` first")
    items = read_jsonl(DATASET)[: args.limit]
    solve = make_solver(args)
    name = re.sub(r"[^\w.-]", "_", args.model or args.provider)
    if args.provider == "anthropic":
        name += f"-{args.effort}"
    elif args.no_think:
        name += "-nothink"
    tag = hashlib.sha256(DATASET.read_bytes()).hexdigest()[:8]  # results never mix across datasets
    out = HERE / "results" / f"{name}-{tag}.jsonl"
    out.parent.mkdir(exist_ok=True)
    done = {r["id"] for r in read_jsonl(out)} if out.exists() else set()
    todo = [it for it in items if it["id"] not in done]
    with out.open("a") as f, ThreadPoolExecutor(args.workers) as pool:
        futures = {pool.submit(solve, it): it for it in todo}
        for i, future in enumerate(as_completed(futures), 1):
            item = futures[future]
            try:
                text, stop = future.result()
            except Exception as e:  # not recorded, so a rerun retries it
                print(f"[{i}/{len(todo)}] {item['id']} ERROR {e}", file=sys.stderr)
                continue
            marks = grade(item, text)
            f.write(json.dumps({"id": item["id"], "subject": item["subject"], "topic": item["topic"],
                                "difficulty": item["difficulty"], "marks": marks, "stop": stop,
                                "parsed": parse_answer(text) is not None, "reply": text}) + "\n")
            f.flush()
            print(f"[{i}/{len(todo)}] {item['id']} {sum(marks.values())}/{len(marks)}")
    report([out])


def report(paths):
    total = len(read_jsonl(DATASET))
    for path in paths:
        rows = read_jsonl(path) if Path(path).exists() else []
        if not rows:
            print(f"{path}: no results")
            continue
        print(f"\n== {Path(path).stem}: {len(rows)}/{total} problems answered ==")
        strict = sum(all(r["marks"].values()) for r in rows)
        parts = [m for r in rows for m in r["marks"].values()]
        print(f"problems fully correct : {strict}/{len(rows)} ({strict / len(rows):.1%})")
        print(f"quantities correct     : {sum(parts)}/{len(parts)} ({sum(parts) / len(parts):.1%})")
        print(f"no parsable answer     : {sum(not r['parsed'] for r in rows)}")
        stops = collections.Counter(r["stop"] for r in rows if r["stop"] in ("refusal", "max_tokens", "length"))
        if stops:
            print(f"refused / truncated    : {dict(stops)}")
        for field in ("subject", "difficulty", "topic"):
            groups = collections.defaultdict(list)
            for r in rows:
                groups[r[field]].append(all(r["marks"].values()))
            print(f"by {field}:")
            for k, v in sorted(groups.items()):
                print(f"  {k:18} {sum(v)}/{len(v)}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("generate")
    g.add_argument("--seed", type=int, default=0)
    g.add_argument("--total", type=int, default=10000)
    r = sub.add_parser("run")
    r.add_argument("--provider", choices=["anthropic", "ollama", "openai", "oracle"], required=True)
    r.add_argument("--model")
    r.add_argument("--base-url")
    r.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    r.add_argument("--max-tokens", type=int, default=32000)
    r.add_argument("--no-think", action="store_true", help="turn off thinking (ollama/openai providers)")
    r.add_argument("--limit", type=int, help="first N problems; balanced across templates")
    r.add_argument("--workers", type=int, default=1, help="parallel requests")
    rep = sub.add_parser("report")
    rep.add_argument("paths", nargs="+")
    args = p.parse_args()

    if args.cmd == "generate":
        items = build(args.seed, args.total)
        DATASET.write_text("".join(json.dumps(i) + "\n" for i in items))
        print(f"wrote {len(items)} problems, {sum(len(i['answers']) for i in items)} graded quantities")
    elif args.cmd == "run":
        run(args)
    else:
        report(args.paths)


if __name__ == "__main__":
    main()
