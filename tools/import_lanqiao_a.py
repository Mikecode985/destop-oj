#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把《蓝桥杯 A 组定制教程》的例题/练习/结果填空与四套测评卷导入本地 OJ。

- data/extra/lanqiao_a.json：章节题库（chapter = 101 + 书内章号）
- solutions/lqa*.cpp：每题的参考解
- web/exams.json：测评卷模块数据
"""
import json
import os
import shutil
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
EXTRA = os.path.join(DATA, "extra")
SOL = os.path.join(DATA, "solutions")
WEB = os.path.join(BASE, "web")
IN = os.path.join(BASE, "_import_tmp")


def main():
    src = os.path.join(IN, "problems_chapters.json")
    if not os.path.exists(src):
        sys.exit("缺少 _import_tmp/problems_chapters.json，先解压导入包")
    problems = json.load(open(src, encoding="utf-8"))

    filled = 0
    for p in problems:
        if p["tests"] and not p["samples"]:
            p["samples"] = [{"in": p["tests"][0]["in"], "out": p["tests"][0]["out"]}]
            filled += 1

    os.makedirs(EXTRA, exist_ok=True)
    dst = os.path.join(EXTRA, "lanqiao_a.json")
    json.dump(problems, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    n_sol = 0
    for f in os.listdir(os.path.join(IN, "solutions")):
        if f.endswith(".cpp"):
            shutil.copy2(os.path.join(IN, "solutions", f), os.path.join(SOL, f))
            n_sol += 1

    shutil.copy2(os.path.join(IN, "exams.json"), os.path.join(WEB, "exams.json"))

    print("题库条目 %d（其中填空型补样例 %d 道）" % (len(problems), filled))
    print("参考解 %d 份 → solutions/" % n_sol)
    print("试卷数据 → web/exams.json")
    print("下一步：python tools/build_data.py")


if __name__ == "__main__":
    main()
