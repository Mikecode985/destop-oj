#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""填空题判分：把全角字符归一成半角（全角数字/字母/标点），避免「２０２６」被判错。"""
import io
import os
import sys

APP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web", "exam.js")

OLD = """function examNorm(v) {
  return String(v == null ? '' : v)
    .replace(/\\u3000/g, ' ')"""

NEW = """function examNorm(v) {
  return String(v == null ? '' : v)
    .replace(/[\\uFF01-\\uFF5E]/g, (ch) => String.fromCharCode(ch.charCodeAt(0) - 0xFEE0))
    .replace(/\\u3000/g, ' ')"""


def main():
    s = io.open(APP, encoding="utf-8").read()
    if "0xFEE0" in s:
        print("exam.js 已支持全角归一，跳过")
        return
    if OLD not in s:
        sys.exit("未找到 examNorm 原文，未修改")
    io.open(APP, "w", encoding="utf-8", newline="").write(s.replace(OLD, NEW))
    print("exam.js：examNorm 已支持全角转半角")


if __name__ == "__main__":
    main()
