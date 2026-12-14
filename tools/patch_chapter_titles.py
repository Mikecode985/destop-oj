#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""让章节分组标题认识「蓝桥 A 组」号段（chapter 101–130 显示为 蓝桥 A 组 · 第 N 章）。"""
import io
import os
import sys

APP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web", "app.js")

OLD = "  return { idx: String(n).padStart(2, '0'), name: `第 ${n} 章　${ps[0].chapter_title || ''}`, sub: '' };"

NEW = """  if (n >= 101 && n <= 130) {
    const b = n - 101;
    return { idx: 'A' + String(b).padStart(2, '0'), name: `蓝桥 A 组 · 第 ${b} 章　${ps[0].chapter_title || ''}`, sub: '' };
  }
  return { idx: String(n).padStart(2, '0'), name: `第 ${n} 章　${ps[0].chapter_title || ''}`, sub: '' };"""


def main():
    s = io.open(APP, encoding="utf-8").read()
    if "蓝桥 A 组 · 第" in s:
        print("app.js 已包含蓝桥分组标题，跳过")
        return
    if OLD not in s:
        sys.exit("没找到章节分组标题代码，未修改")
    io.open(APP, "w", encoding="utf-8", newline="").write(s.replace(OLD, NEW))
    print("app.js 分组标题已更新")


if __name__ == "__main__":
    main()
