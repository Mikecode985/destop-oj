#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""语法手册逐讲验证：g++ -O2 -std=c++17 编译每讲示例 -> 喂 input -> 与 output 逐行比对。"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "web" / "grammar_lib.json"
GPP = r"C:\Program Files (x86)\Embarcadero\Dev-Cpp\TDM-GCC-64\bin\g++.exe"
WORK = Path(r"C:\Users\Public\oj_grammar")


def norm(s):
    return "\n".join(line.rstrip() for line in (s or "").replace("\r\n", "\n").split("\n")).strip("\n")


def main():
    data = json.loads(LIB.read_text(encoding="utf-8"))
    topics = data["topics"]
    cats = {c["id"] for c in data["categories"]}
    WORK.mkdir(parents=True, exist_ok=True)
    fails = []
    seen = set()
    for t in topics:
        tid = t["id"]
        if tid in seen:
            fails.append((tid, "duplicate id"))
            continue
        seen.add(tid)
        if t["cat"] not in cats:
            fails.append((tid, "unknown category"))
            continue
        for field in ("title", "summary", "points", "code", "output", "pitfalls", "book"):
            if not t.get(field):
                fails.append((tid, "missing field " + field))
        d = WORK / tid
        d.mkdir(exist_ok=True)
        src = d / "main.cpp"
        exe = d / "main.exe"
        src.write_text(t["code"], encoding="utf-8")
        cp = subprocess.run([GPP, "-O2", "-std=c++17", "-o", str(exe), str(src)],
                            capture_output=True, text=True, timeout=120)
        if cp.returncode != 0:
            fails.append((tid, "compile: " + cp.stderr.strip().splitlines()[-1][:200]))
            continue
        try:
            rp = subprocess.run([str(exe)], input=t.get("input", ""), capture_output=True,
                                text=True, timeout=20)
        except subprocess.TimeoutExpired:
            fails.append((tid, "run timeout"))
            continue
        if rp.returncode != 0:
            fails.append((tid, "run exit %d: %s" % (rp.returncode, rp.stderr.strip()[:150])))
            continue
        if norm(rp.stdout) != norm(t["output"]):
            fails.append((tid, "output mismatch: got %r want %r" % (norm(rp.stdout)[:120], norm(t["output"])[:120])))
            continue
        print("OK  %-14s %s" % (tid, t["title"]))
    print()
    print("%d ok, %d fail / %d topics, %d categories" % (len(topics) - len(fails), len(fails), len(topics), len(cats)))
    for tid, msg in fails:
        print("FAIL", tid, msg)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
