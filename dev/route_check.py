#!/usr/bin/env python3
"""量入口路由：给模型看 SKILL.md 和一句用户原话，问它会读哪些分册，对照用例算漏读和多读。

只测入口这一跳，不测分册之间的接力，也不测技能会不会被加载。
每条用例单独调用一次 `claude -p`，提示里不带期望答案。
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PROMPT = """你已经加载了技能 workflow。下面是它的入口文件 SKILL.md 全文。分册在 references/ 下，你看不到分册内容，只能按入口的指路决定读不读。

<SKILL.md>
{skill}
</SKILL.md>

用户刚发来这条消息。这是会话的第一条消息，没有别的上下文：

<用户消息>
{text}
</用户消息>

处理这条请求的整个过程中，按技能的指路，你会读哪些分册？只列你真的会去读的，一份都不用读就给空数组。
只输出一行 JSON，不要别的文字：{{"reads": ["references/xxx.md"]}}"""

NAME = re.compile(r"([A-Za-z0-9-]+)(?:\.md)?$")


def normalize(paths: list[str]) -> list[str]:
    out = []
    for p in paths:
        if "web-mandarin" in p:
            out.append("web-mandarin")
            continue
        m = NAME.search(p.strip())
        if m and m.group(1) != "SKILL":
            out.append(m.group(1))
    return sorted(set(out))


def ask(skill: str, text: str, model: str) -> list[str] | None:
    prompt = PROMPT.format(skill=skill, text=text)
    with tempfile.TemporaryDirectory() as cwd:
        proc = subprocess.run(
            ["claude", "-p", "--model", model, "--tools", ""],
            input=prompt, capture_output=True, text=True, cwd=cwd, timeout=300,
        )
    m = re.search(r"\{.*\}", proc.stdout, re.S)
    if not m:
        return None
    try:
        return normalize(json.loads(m.group(0)).get("reads", []))
    except json.JSONDecodeError:
        return None


def score(case: dict, reads: list[str]) -> dict:
    expect, ok = set(case["expect"]), set(case["ok"])
    got = set(reads)
    return {
        "missed": sorted(expect - got),
        "extra": sorted(got - expect - ok),
    }


def run(args: argparse.Namespace) -> int:
    cases = json.loads(Path(args.cases).read_text(encoding="utf-8"))["cases"]
    if args.rescore:
        by_id = {c["id"]: c for c in cases}
        results = json.loads(Path(args.rescore).read_text(encoding="utf-8"))
        results = [r for r in results if r["id"] in by_id]
        for r in results:
            if r["reads"] is not None:
                r.update(score(by_id[r["id"]], r["reads"]))
        summarize(cases, results)
        return 0
    skill = Path(args.skill).read_text(encoding="utf-8")
    if args.only:
        wanted = set(args.only.split(","))
        cases = [c for c in cases if c["id"] in wanted]
    jobs = [(c, r) for c in cases for r in range(args.reps)]
    with ThreadPoolExecutor(args.jobs) as pool:
        answers = list(pool.map(lambda j: ask(skill, j[0]["text"], args.model), jobs))
    results = []
    for (case, rep), reads in zip(jobs, answers):
        row = {"id": case["id"], "rep": rep, "reads": reads}
        if reads is not None:
            row.update(score(case, reads))
        results.append(row)
    Path(args.output).write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    summarize(cases, results)
    return 0


def summarize(cases: list[dict], results: list[dict]) -> None:
    by_id = {c["id"]: c for c in cases}
    valid = [r for r in results if r["reads"] is not None]
    need = sum(len(by_id[r["id"]]["expect"]) for r in valid)
    missed = sum(len(r["missed"]) for r in valid)
    extra = sum(len(r["extra"]) for r in valid)
    clean = sum(1 for r in valid if not r["missed"] and not r["extra"])
    print(f"回答 {len(valid)}/{len(results)}；全对 {clean}；"
          f"该读 {need} 次，漏读 {missed}（命中率 {1 - missed / need:.0%}）；多读 {extra} 次" if need else "无有效回答")
    for r in valid:
        if r["missed"] or r["extra"]:
            print(f"  {r['id']}#{r['rep']} 漏 {','.join(r['missed']) or '-'} 多 {','.join(r['extra']) or '-'}  读了 {','.join(r['reads']) or '无'}")
    for r in results:
        if r["reads"] is None:
            print(f"  {r['id']}#{r['rep']} 没有可解析的回答")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--skill", default=str(ROOT / "SKILL.md"))
    p.add_argument("--cases", default=str(ROOT / "dev" / "route_cases.json"))
    p.add_argument("--model", default="claude-opus-5-5")
    p.add_argument("--reps", type=int, default=1)
    p.add_argument("--jobs", type=int, default=6)
    p.add_argument("--only", help="只跑这些编号，逗号分隔")
    p.add_argument("--output", help="逐条结果 JSON")
    p.add_argument("--rescore", help="不调用模型，按当前用例给一份已有结果重新打分")
    args = p.parse_args()
    if not args.rescore and not args.output:
        p.error("要给 --output 或 --rescore")
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
