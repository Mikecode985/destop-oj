#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""程序填空：按空判分后，允许「等价写法」——把填好的整段程序拼回原框架编译，跑通全部样例也给满分。

可重复执行，已改过则跳过。
"""
import io
import os
import sys

APP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web", "exam.js")

OLD = """function examGradeCodeFill(q, a) {
  const cur = a && typeof a === 'object' ? a : {};
  const per = q.score / q.blanks.length;
  let got = 0;
  const wrong = [];
  q.blanks.forEach((b) => {
    const v = examNorm(cur[b.no]);
    const ok = v && (b.accept || []).some((x) => examNorm(x) === v);
    if (ok) got += per; else wrong.push('(' + b.no + ')');
  });
  const note = wrong.length ? ('空 ' + wrong.join('、') + ' 与参考答案不一致') : '全部空与参考答案一致';
  return { got: Math.round(got), note: note };
}"""

NEW = """async function examGradeCodeFill(q, a) {
  const cur = a && typeof a === 'object' ? a : {};
  const per = q.score / q.blanks.length;
  let got = 0;
  const wrong = [];
  q.blanks.forEach((b) => {
    const v = examNorm(cur[b.no]);
    const ok = v && (b.accept || []).some((x) => examNorm(x) === v);
    if (ok) got += per; else wrong.push('(' + b.no + ')');
  });
  let note = wrong.length ? ('空 ' + wrong.join('、') + ' 与参考答案不一致') : '全部空与参考答案一致';
  // 写法不同但等价：把填好的整段程序拼回原框架编译，跑通全部样例就给满分
  if (got < q.score && (q.tests || []).length && Object.keys(cur).length) {
    const code = examSplice(q.template, cur);
    let pass = 0;
    let ce = '';
    for (const t of q.tests) {
      let r;
      try { r = await examRunOnce(code, t.in); } catch (e) { ce = String(e.message || e); break; }
      if (r.verdict === 'CE') { ce = String(r.message || '').slice(0, 120); break; }
      if (r.status !== 'TLE' && r.status !== 'RE' && examNormOut(r.out) === examNormOut(t.out)) pass++;
    }
    if (!ce && pass === q.tests.length) {
      got = q.score;
      note = '按参考答案逐空不完全一致，但拼回原框架后编译通过并跑通全部样例（等价写法）';
    } else if (ce) {
      note += '；拼回框架后编译失败：' + ce.replace(/\\n/g, ' ');
    } else if (pass === 0) {
      note += '；拼回框架后未能跑通样例';
    }
  }
  return { got: Math.round(got), note: note };
}"""


def main():
    s = io.open(APP, encoding="utf-8").read()
    if "examSplice(q.template, cur)" in s:
        print("exam.js 已包含等价写法判分，跳过")
        return
    if OLD not in s:
        sys.exit("未找到 examGradeCodeFill 原文，未修改")
    s = s.replace(OLD, NEW)
    s = s.replace("        const r = examGradeCodeFill(q, a);", "        const r = await examGradeCodeFill(q, a);")
    io.open(APP, "w", encoding="utf-8", newline="").write(s)
    print("exam.js：程序填空判分已支持等价写法")


if __name__ == "__main__":
    main()
