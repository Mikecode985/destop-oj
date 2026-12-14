# -*- coding: utf-8 -*-
"""前端逻辑修复补丁（第一批）。

1. 学习报告里题库总数写死 348，实际已 759 → 改成实时题量。
2. 填空题判对后，题目头部「已通过」标记不会刷新（renderProblem 不重跑）→ 补一个同步函数。
3. submit()/selfRun() 对填空题没有前端拦截（服务端已拒，但会弹出误导性提示）→ 加拦截。
4. exam.js 单选高亮里用了不存在的 q.key（应为 q.answer）→ 修正。
5. exam.js 交卷函数签名 examSubmit() 忽略 auto 参数，超时自动交卷与手动交卷无法区分 → 补参数。
"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(ROOT, 'web', 'app.js')
EXAM = os.path.join(ROOT, 'web', 'exam.js')

s = io.open(APP, encoding='utf-8').read()

# 1) 报告题量
old = "'| 已通过题目 | ' + solvedIds.size + ' / 348 |',"
new = "'| 已通过题目 | ' + solvedIds.size + ' / ' + (state.problems.length || 0) + ' |',"
assert old in s, 'report total'
s = s.replace(old, new, 1)

# 2) 头部状态同步
anchor = 'function renderFillBox(p, isFill) {'
helper = '''function syncHeadStatus(p) {
  const row = document.querySelector('#problemHead .meta-row');
  if (!row || !p) return;
  const pr = state.progress[p.id] || {};
  const has = row.querySelector('.pill.ac');
  if (pr.status === 'AC' && !has) {
    const span = document.createElement('span');
    span.className = 'pill ac pill-pop';
    span.textContent = '已通过';
    row.appendChild(span);
  } else if (pr.status !== 'AC' && has) {
    has.remove();
  }
}

'''
assert anchor in s, 'fillbox anchor'
s = s.replace(anchor, helper + anchor, 1)

# 3) submitFill 里 AC 后同步头部
old = """      if (st) st.textContent = '已通过 · 第 ' + res.attempts + ' 次提交';
      toast('答案正确');
      await refreshProgress();"""
new = """      if (st) st.textContent = '已通过 · 第 ' + res.attempts + ' 次提交';
      toast('答案正确');
      await refreshProgress();
      syncHeadStatus(p);
      if (typeof rpgAfterFill === 'function') rpgAfterFill(p, true);"""
assert old in s, 'fill ac'
s = s.replace(old, new, 1)

old = """      if (st) st.textContent = '未通过 · 可再提交';"""
new = """      if (st) st.textContent = '未通过 · 可再提交';
      if (typeof rpgAfterFill === 'function') rpgAfterFill(p, false);"""
assert old in s, 'fill wa'
s = s.replace(old, new, 1)

# 4) 填空题通过也给 RPG 经验（原来只有代码提交才发经验）
old = "function rpgAfterSubmit(p, result, wasAC) {"
new = """function rpgAfterFill(p, ac) {
  if (!ac) return;
  rpgAfterSubmit(p, { verdict: 'AC' }, false);
}

function rpgAfterSubmit(p, result, wasAC) {"""
assert old in s, 'rpg hook'
s = s.replace(old, new, 1)

# 5) submit / selfRun 前端拦截填空题
old = """async function submit() {
  if (state.busy || !state.current) return;
  const p = state.current;
  if (!(p.test_count > 0)) {"""
new = """async function submit() {
  if (state.busy || !state.current) return;
  const p = state.current;
  if (p.mode === 'fill') { toast('本题是结果填空题，请直接提交答案'); submitFill(false); return; }
  if (!(p.test_count > 0)) {"""
assert old in s, 'submit guard'
s = s.replace(old, new, 1)

old = """async function selfRun() {
  if (state.busy || !state.current) return;
  const p = state.current;
  const code = $('code').value;"""
new = """async function selfRun() {
  if (state.busy || !state.current) return;
  const p = state.current;
  if (p.mode === 'fill') { toast('本题是结果填空题，不需要运行代码'); return; }
  const code = $('code').value;"""
assert old in s, 'selfrun guard'
s = s.replace(old, new, 1)

io.open(APP, 'w', encoding='utf-8').write(s)

# ---- exam.js ----
e = io.open(EXAM, encoding='utf-8').read()

old = """      wrap.querySelectorAll('.exam-opt').forEach((x) => {
        const k = x.getAttribute('data-exam-opt');
        const on = q.type === 'single' ? k === q.key : (examState.answers[q.no] || []).indexOf(k) >= 0;
        x.classList.toggle('on', q.type === 'single' ? k === examState.answers[q.no] : on);
      });"""
new = """      wrap.querySelectorAll('.exam-opt').forEach((x) => {
        const k = x.getAttribute('data-exam-opt');
        const on = q.type === 'single' ? k === examState.answers[q.no] : (examState.answers[q.no] || []).indexOf(k) >= 0;
        x.classList.toggle('on', on);
      });"""
assert old in e, 'exam opt'
e = e.replace(old, new, 1)

old = """async function examSubmit() {
  if (examState.grading) return;"""
new = """async function examSubmit(auto) {
  if (examState.grading) return;
  examState.autoSubmitted = !!auto;"""
assert old in e, 'exam submit sig'
e = e.replace(old, new, 1)

old = """    answers: JSON.parse(JSON.stringify(answers || {})),
  };"""
new = """    answers: JSON.parse(JSON.stringify(answers || {})),
    auto: !!examState.autoSubmitted,
  };"""
assert old in e, 'exam result auto'
e = e.replace(old, new, 1)

io.open(EXAM, 'w', encoding='utf-8').write(e)
print('frontend logic patched')
