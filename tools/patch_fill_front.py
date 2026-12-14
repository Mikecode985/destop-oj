# -*- coding: utf-8 -*-
"""前端补丁：结果填空独立分区 + 答案判定面板。"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(ROOT, 'web', 'app.js')
HTML = os.path.join(ROOT, 'web', 'index.html')
CSS = os.path.join(ROOT, 'web', 'style.css')

s = io.open(APP, encoding='utf-8').read()

# 1) filters: fill 分区
old = "  if (state.filter === 'star' && !state.stars.has(p.id)) return false;"
new = ("  if (state.filter === 'star' && !state.stars.has(p.id)) return false;\n"
       "  if (state.filter === 'fill' && p.mode !== 'fill') return false;")
assert old in s
s = s.replace(old, new, 1)

# 2) 随机一题排除填空
old = "  const pool = state.problems.filter((p) => p.has_judge && p.kind !== 'think' && p.kind !== 'reading');"
new = "  const pool = state.problems.filter((p) => p.has_judge && p.mode !== 'fill' && p.kind !== 'think' && p.kind !== 'reading');"
assert old in s
s = s.replace(old, new, 1)

# 3) renderProblem：识别填空 + 头部信息 + 调用面板
old = "  const pr = state.progress[p.id] || {};\n  head.innerHTML = `"
new = ("  const pr = state.progress[p.id] || {};\n"
       "  const isFill = p.mode === 'fill';\n"
       "  const workPane = document.querySelector('.work-pane');\n"
       "  if (workPane) workPane.classList.toggle('fill-mode', isFill);\n"
       "  head.innerHTML = `")
assert old in s
s = s.replace(old, new, 1)

old = """      <span>${p.test_count ? `${p.test_count} 组测试数据` : '无判题数据'}</span>
      <span>时间限制 ${p.time_limit || 1} 秒</span>"""
new = """      <span>${isFill ? '结果填空 · 按答案判定' : (p.test_count ? `${p.test_count} 组测试数据` : '无判题数据')}</span>
      <span>${isFill ? '不用写代码' : `时间限制 ${p.time_limit || 1} 秒`}</span>"""
assert old in s
s = s.replace(old, new, 1)

old = """  if (p.has_solution) {
    const btnA = document.getElementById('btnAnswer');"""
new = """  renderFillBox(p, isFill);
  if (p.has_solution) {
    const btnA = document.getElementById('btnAnswer');"""
assert old in s
s = s.replace(old, new, 1)

# 4) 填空面板与提交逻辑，插在 templateFor 前
anchor = "function templateFor(p) {"
block = r'''function fillNormClient(s) {
  return String(s || '').normalize('NFKC').toLowerCase().replace(/[,，_\s]+/g, '').replace(/^\.+|\.+$/g, '');
}

function renderFillBox(p, isFill) {
  const box = $('fillBox');
  if (!box) return;
  if (!isFill) { box.innerHTML = ''; return; }
  const pr = state.progress[p.id] || {};
  box.innerHTML = `
    <div class="fill-card">
      <div class="fill-kicker">结果填空 · 只交答案</div>
      <h3>这道题不用写代码</h3>
      <p class="fill-lead">在纸上或草稿里把结果算出来，填到下面。答案通常是整数或一行文本；不要带单位、千分位或计算过程。</p>
      <label class="fill-label" for="fillInput">你的答案</label>
      <textarea id="fillInput" spellcheck="false" placeholder="把答案填在这里…"></textarea>
      <div class="fill-actions">
        <button class="fill-submit" id="fillSubmit">提交答案</button>
        <button class="fill-ghost" id="fillReveal">看答案与思路</button>
        <span class="fill-state" id="fillState">${pr.status === 'AC' ? '已通过 · 可再练一次' : '等待作答'}</span>
      </div>
      <div class="fill-feedback" id="fillFeedback" hidden></div>
      <p class="fill-tip">判分只看答案：忽略空格与千分位，大小写不敏感。答错不扣分，可以反复提交。</p>
    </div>`;
  const input = $('fillInput');
  if (input) {
    input.addEventListener('keydown', (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); submitFill(false); }
    });
    setTimeout(() => input.focus(), 60);
  }
  $('fillSubmit').onclick = () => submitFill(false);
  $('fillReveal').onclick = () => submitFill(true);
}

function fillIdeaHtml(p) {
  let hints = Array.isArray(p.hints) ? p.hints.slice() : [];
  if (!hints.length && p.hint_md) hints = String(p.hint_md).split('\n');
  hints = hints.map((x) => String(x).trim()).filter(Boolean);
  const note = p.note_md ? `<div class="fill-idea-note">${mdToHtml(p.note_md)}</div>` : '';
  if (!hints.length && !note) return '';
  return `<div class="fill-idea"><b>思路</b><ol>${hints.map((h) => `<li>${mdToHtml(h)}</li>`).join('')}</ol>${note}</div>`;
}

async function submitFill(reveal) {
  const p = state.current;
  if (!p || p.mode !== 'fill' || state.busy) return;
  const input = $('fillInput');
  const raw = input ? input.value : '';
  if (!reveal && !fillNormClient(raw)) { toast('先填一个答案'); if (input) input.focus(); return; }
  const fb = $('fillFeedback');
  const st = $('fillState');
  state.busy = true;
  if (st) st.textContent = '比对中…';
  try {
    const r = await fetch('/api/fill', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ id: p.id, answer: raw, reveal: !!reveal }),
    });
    const res = await r.json();
    if (res.error) { toast(res.error); return; }
    if (!fb) return;
    fb.hidden = false;
    if (res.verdict === 'AC') {
      fb.className = 'fill-feedback ok';
      fb.innerHTML = `<b>对了</b><div class="fill-answer">标准答案：<code>${esc(res.expected || '')}</code></div>` + fillIdeaHtml(p);
      if (st) st.textContent = '已通过 · 第 ' + res.attempts + ' 次提交';
      toast('答案正确');
      await refreshProgress();
    } else if (reveal) {
      fb.className = 'fill-feedback show';
      fb.innerHTML = `<b>标准答案</b><div class="fill-answer"><code>${esc(res.expected || '')}</code></div>` + fillIdeaHtml(p);
      if (st) st.textContent = '已看答案 · 不计通过';
    } else {
      fb.className = 'fill-feedback bad';
      fb.innerHTML = `<b>还不对</b><div class="fill-hintline">已提交 ${res.attempts} 次。回题面核对：数字有没有漏、单位或千分位有没有多写、多问的答案顺序对不对。</div>`;
      if (st) st.textContent = '未通过 · 可再提交';
    }
  } catch (e) {
    toast('提交失败：' + e.message);
  } finally {
    state.busy = false;
  }
}

'''
assert anchor in s
s = s.replace(anchor, block + anchor, 1)

# 5) Ctrl+Enter：填空走填空提交
old = "    if (e.ctrlKey && e.key === 'Enter') { e.preventDefault(); submit(); }"
new = ("    if (e.ctrlKey && e.key === 'Enter') {\n"
       "      e.preventDefault();\n"
       "      if (state.current && state.current.mode === 'fill') submitFill(false); else submit();\n"
       "    }")
assert old in s
s = s.replace(old, new, 1)

io.open(APP, 'w', encoding='utf-8').write(s)

# --- index.html ---
h = io.open(HTML, encoding='utf-8').read()
old = '        <button class="chip" data-filter="think">思考题</button>'
new = ('        <button class="chip" data-filter="think">思考题</button>\n'
       '        <button class="chip" data-filter="fill">结果填空</button>')
assert old in h
h = h.replace(old, new, 1)

old = '      <div class="editor-toolbar">'
new = ('      <div class="fill-box" id="fillBox"></div>\n'
       '      <div class="editor-toolbar">')
assert old in h
h = h.replace(old, new, 1)
h = h.replace('app.js?v=20261203bk4', 'app.js?v=20261203fill1')
h = h.replace('style.css?v=20261203bk1', 'style.css?v=20261203fill1')
io.open(HTML, 'w', encoding='utf-8').write(h)

# --- style.css ---
c = io.open(CSS, encoding='utf-8').read()
c += '''

/* ===== 结果填空面板 ===== */
.fill-box { display: none; }
.work-pane.fill-mode > :not(.fill-box) { display: none !important; }
.work-pane.fill-mode > .fill-box { display: block; padding: 20px 22px; overflow: auto; }
.fill-card { max-width: 560px; margin: 0 auto; }
.fill-kicker { font: 600 10.5px/1 var(--mono, monospace); letter-spacing: .18em; text-transform: uppercase; color: #7d8a83; }
.fill-card h3 { margin: 10px 0 8px; font-size: 20px; color: #22302a; }
.fill-lead { margin: 0 0 18px; font-size: 13px; line-height: 1.75; color: #5d6b63; }
.fill-label { display: block; font-size: 12px; color: #6d7a72; margin-bottom: 6px; }
#fillInput { width: 100%; min-height: 96px; box-sizing: border-box; padding: 10px 12px; border: 1px solid #d8e0da; border-radius: 10px; font: 14px/1.6 var(--mono, monospace); background: #fbfdfb; color: #1f2a24; resize: vertical; }
#fillInput:focus { outline: none; border-color: #4f9a72; box-shadow: 0 0 0 3px rgba(79,154,114,.14); }
.fill-actions { display: flex; align-items: center; gap: 10px; margin-top: 12px; flex-wrap: wrap; }
.fill-submit { padding: 7px 16px; border: 0; border-radius: 8px; background: #2f7f57; color: #fff; font-size: 13px; cursor: pointer; }
.fill-submit:hover { background: #276a49; }
.fill-ghost { padding: 6px 12px; border: 1px solid #d5ddd7; border-radius: 8px; background: #fff; color: #4e5f56; font-size: 12.5px; cursor: pointer; }
.fill-ghost:hover { border-color: #b9c8be; }
.fill-state { font-size: 12px; color: #8b978f; }
.fill-feedback { margin-top: 16px; padding: 12px 14px; border-radius: 10px; font-size: 13px; line-height: 1.7; }
.fill-feedback.ok { background: #edf8f1; border: 1px solid #bfe3cc; color: #1f5c3c; }
.fill-feedback.bad { background: #fdf2f1; border: 1px solid #f0cfca; color: #8a3b32; }
.fill-feedback.show { background: #f4f7fb; border: 1px solid #d3dfec; color: #33475c; }
.fill-answer { margin-top: 6px; }
.fill-answer code { padding: 2px 6px; border-radius: 5px; background: rgba(0,0,0,.06); font: 14px/1.5 var(--mono, monospace); }
.fill-idea { margin-top: 10px; }
.fill-idea ol { margin: 4px 0 0 18px; padding: 0; }
.fill-idea li { margin: 2px 0; }
.fill-idea-note { margin-top: 6px; opacity: .9; }
.fill-tip { margin-top: 14px; font-size: 11.5px; color: #99a49d; }
'''
io.open(CSS, 'w', encoding='utf-8').write(c)
print('frontend patched')
