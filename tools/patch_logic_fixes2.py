# -*- coding: utf-8 -*-
"""第二批小修：
1. 学习报告的题库分母与顶部进度条口径不一致（顶部排除思考/阅读题，报告用全库）→ 统一。
2. 测评卷超时自动交卷在报告里看不出来 → 报告标注「超时自动交卷」，并在开卷时复位标记。
"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = lambda *a: os.path.join(ROOT, 'web', *a)

s = io.open(W('app.js'), encoding='utf-8').read()
old = "'| 已通过题目 | ' + solvedIds.size + ' / ' + (state.problems.length || 0) + ' |',"
new = ("'| 已通过题目 | ' + solvedIds.size + ' / ' + "
       "(state.problems.filter((p) => p.kind !== 'think' && p.kind !== 'reading').length || 0) + '（不含思考/阅读题） |',")
assert old in s, 'report denominator'
s = s.replace(old, new, 1)
io.open(W('app.js'), 'w', encoding='utf-8').write(s)

e = io.open(W('exam.js'), encoding='utf-8').read()
old = """  examState.exam = exam;
  examState.result = null;
  examState.view = 'paper';"""
new = """  examState.exam = exam;
  examState.result = null;
  examState.view = 'paper';
  examState.autoSubmitted = false;"""
assert old in e, 'examOpen reset'
e = e.replace(old, new, 1)

old = """    '<div class="rh-line">' + esc(res.when) + ' 交卷 · 得分率 ' + Math.round(rate * 100) + '%' +"""
new = """    '<div class="rh-line">' + esc(res.when) + (res.auto ? ' 超时自动交卷' : ' 交卷') + ' · 得分率 ' + Math.round(rate * 100) + '%' +"""
assert old in e, 'hero auto'
e = e.replace(old, new, 1)
io.open(W('exam.js'), 'w', encoding='utf-8').write(e)
print('patch2 ok')
