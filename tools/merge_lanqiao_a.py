#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 data/extra/lanqiao_a.json 的题目并入现有 problems.json（保留经典题/趣味赛/AI 题等直接写入的条目）。

不整体重跑 build_data.py：那会丢掉 build_classics.py 等脚本直接追加的条目。
"""
import json
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
PROBLEMS = os.path.join(DATA, "problems.json")
EXTRA = os.path.join(DATA, "extra", "lanqiao_a.json")
TOOLS = os.path.join(BASE, "tools")


def main():
    doc = json.load(open(PROBLEMS, encoding="utf-8"))
    old = doc["problems"]
    new = json.load(open(EXTRA, encoding="utf-8"))
    have = {p["id"] for p in old}
    new = [p for p in new if p["id"] not in have]

    try:
        sys.path.insert(0, TOOLS)
        from evaluate_difficulty import enrich
        enrich(new)
        enriched = True
    except Exception as exc:  # 难度评估是附加信息，失败不影响入库
        enriched = False
        print("难度评估跳过：%r" % (exc,))

    for p in new:
        p.setdefault("solution_name", p["id"] + ".cpp")
    merged = old + new
    kind_order = {"example": 0, "exercise": 1, "think": 2, "reading": 3, "appendix": 4, "local": 5}
    merged.sort(key=lambda p: (p.get("chapter") or 99, kind_order.get(p.get("kind"), 9), p.get("id", "")))

    meta = doc.get("meta") or {}
    meta["count"] = len(merged)
    counts = {}
    for p in merged:
        counts[p.get("kind", "exercise")] = counts.get(p.get("kind", "exercise"), 0) + 1
    meta["counts"] = counts
    meta["chapters"] = sorted({p.get("chapter") for p in merged if p.get("chapter")})
    meta["lanqiao_a"] = {
        "book": "《蓝桥杯 A 组定制教程》（第一至第三册）",
        "count": len(new),
        "chapter_range": "101 – 130（书内第 0 – 29 章）",
    }
    doc["meta"] = meta
    doc["problems"] = merged
    json.dump(doc, open(PROBLEMS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("原有 %d 道，新增 %d 道，合计 %d 道%s" % (len(old), len(new), len(merged), "（含难度评估）" if enriched else ""))
    print("分类：", counts)


if __name__ == "__main__":
    main()
