# -*- coding: utf-8 -*-
"""动效层补丁：给判题结果、填空反馈、题目切换、进度条、测评卷报告加克制的动画。

改动文件：web/style.css（追加）、web/exam.css（追加）、web/app.js、web/exam.js、web/index.html（版本号）
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = lambda *a: os.path.join(ROOT, 'web', *a)

# ============ 1. style.css ============
css = io.open(W('style.css'), encoding='utf-8').read()
if '动效层（2026-12-05）' in css:
    print('style.css 已有动效层，跳过')
else:
    css += '''

/* ===== 动效层（2026-12-05） ===== */
:root {
  --fx-out: cubic-bezier(.22, 1, .36, 1);
  --fx-spring: cubic-bezier(.34, 1.56, .64, 1);
}

@keyframes fxIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
@keyframes fxPop { 0% { transform: scale(.55); opacity: 0; } 60% { transform: scale(1.12); opacity: 1; } 100% { transform: scale(1); } }
@keyframes fxShake {
  0%, 100% { transform: translateX(0); }
  15% { transform: translateX(-7px); }
  30% { transform: translateX(6px); }
  45% { transform: translateX(-5px); }
  60% { transform: translateX(4px); }
  75% { transform: translateX(-2px); }
}
@keyframes fxGlowOk { 0% { box-shadow: 0 0 0 0 rgba(52, 199, 89, .55); } 70% { box-shadow: 0 0 0 14px rgba(52, 199, 89, 0); } 100% { box-shadow: 0 0 0 0 rgba(52, 199, 89, 0); } }
@keyframes fxGlowBad { 0% { box-shadow: 0 0 0 0 rgba(255, 69, 58, .5); } 70% { box-shadow: 0 0 0 14px rgba(255, 69, 58, 0); } 100% { box-shadow: 0 0 0 0 rgba(255, 69, 58, 0); } }
@keyframes fxRipple { from { transform: translate(-50%, -50%) scale(0); opacity: .34; } to { transform: translate(-50%, -50%) scale(2.6); opacity: 0; } }
@keyframes fxFlash { 0% { filter: brightness(1); } 35% { filter: brightness(1.75); } 100% { filter: brightness(1); } }
@keyframes fxSheen { from { transform: translateX(-120%); } to { transform: translateX(240%); } }

.fx-in { animation: fxIn .28s var(--fx-out) both; }
.fx-pop { animation: fxPop .34s var(--fx-spring) both; }
.fx-shake { animation: fxShake .42s ease both; }
.fx-glow-ok { animation: fxGlowOk .9s ease-out 1; }
.fx-glow-bad { animation: fxGlowBad .7s ease-out 1; }
.fx-flash { animation: fxFlash .6s ease 1; }
.pill-pop { animation: fxPop .42s var(--fx-spring) both; }

/* 判题结果 */
.verdict { transition: background .2s, color .2s; }
.result-panel { transition: box-shadow .25s; }
.case-pill { animation: fxIn .26s var(--fx-out) both; animation-delay: calc(var(--i, 0) * 28ms); }

/* 进度条：填充条高光扫过 */
.progress-bar > i { position: relative; overflow: hidden; }
.progress-bar > i::after {
  content: ""; position: absolute; top: 0; bottom: 0; left: 0; width: 45%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, .6), transparent);
  transform: translateX(-120%);
  animation: fxSheen 2.8s ease-in-out infinite;
}

/* 按钮点击涟漪（点击瞬间临时加 host 类，播完移除） */
.fx-ripple-host { position: relative; overflow: hidden; }
.fx-ripple {
  position: absolute; width: 120px; height: 120px; border-radius: 50%;
  background: currentColor; opacity: .3; pointer-events: none;
  animation: fxRipple .55s ease-out forwards;
}

/* 填空面板反馈 */
.fill-feedback { animation: fxIn .26s var(--fx-out) both; }
.fill-card.fx-glow-ok { animation: fxGlowOk .9s ease-out 1; }
#fillInput.fx-shake { animation: fxShake .42s ease both; }

/* 题目切换 */
#problemHead.fx-in { animation-duration: .24s; }
#statement.fx-in { animation-duration: .3s; }

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: .001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .001ms !important;
  }
  .progress-bar > i::after { display: none; }
}
'''
    io.open(W('style.css'), 'w', encoding='utf-8').write(css)
    print('style.css 动效层已追加')

# ============ 2. exam.css ============
ecss = io.open(W('exam.css'), encoding='utf-8').read()
if '动效层（2026-12-05）' not in ecss:
    ecss += '''

/* ===== 动效层（2026-12-05） ===== */
.exam-score-ring .fx-ring { transition: stroke-dashoffset 1.1s cubic-bezier(.22, 1, .36, 1); }
.exam-part .pbar i { transition: width .9s cubic-bezier(.22, 1, .36, 1); }
.exam-qitem { animation: fxIn .3s cubic-bezier(.22, 1, .36, 1) both; animation-delay: calc(var(--i, 0) * 30ms); }
.exam-result-hero { animation: fxIn .32s cubic-bezier(.22, 1, .36, 1) both; }
.exam-opt { transition: background .16s, border-color .16s, transform .12s; }
.exam-opt:active { transform: scale(.985); }
'''
    io.open(W('exam.css'), 'w', encoding='utf-8').write(ecss)
    print('exam.css 动效层已追加')

# ============ 3. app.js ============
s = io.open(W('app.js'), encoding='utf-8').read()

if 'function fxReplay(' not in s:
    fx_block = '''/* ================= 动效 ================= */
function fxReplay(el, cls) {
  if (!el) return;
  el.classList.remove(cls);
  void el.offsetWidth;
  el.classList.add(cls);
}

function fxCount(el, to, dur) {
  if (!el) return;
  const from = parseInt(el.textContent, 10);
  if (!isFinite(from)) { el.textContent = String(to); return; }
  if (from === to) return;
  const start = performance.now();
  const total = dur || 420;
  const step = (now) => {
    const t = Math.min(1, (now - start) / total);
    const eased = 1 - Math.pow(1 - t, 3);
    el.textContent = String(Math.round(from + (to - from) * eased));
    if (t < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}

function fxRipple(e) {
  const host = e.target && e.target.closest
    ? e.target.closest('.btn, .action-btn, .fill-submit, .fill-ghost, .exam-opt, .exam-btn')
    : null;
  if (!host || host.disabled) return;
  const rect = host.getBoundingClientRect();
  if (!rect.width || !rect.height) return;
  host.classList.add('fx-ripple-host');
  const dot = document.createElement('i');
  dot.className = 'fx-ripple';
  dot.style.left = (e.clientX - rect.left) + 'px';
  dot.style.top = (e.clientY - rect.top) + 'px';
  host.appendChild(dot);
  setTimeout(() => { dot.remove(); host.classList.remove('fx-ripple-host'); }, 600);
}
document.addEventListener('click', fxRipple);

'''
    anchor = 'function syncHeadStatus(p) {'
    assert anchor in s
    s = s.replace(anchor, fx_block + anchor, 1)

    # 题目切换淡入
    old = """  body.innerHTML = html;
  body.scrollTop = 0;"""
    new = """  body.innerHTML = html;
  body.scrollTop = 0;
  fxReplay(head, 'fx-in');
  fxReplay(body, 'fx-in');"""
    assert old in s, 'renderProblem tail'
    s = s.replace(old, new, 1)

    # 填空面板淡入
    old = """  $('fillSubmit').onclick = () => submitFill(false);
  $('fillReveal').onclick = () => submitFill(true);"""
    new = """  $('fillSubmit').onclick = () => submitFill(false);
  $('fillReveal').onclick = () => submitFill(true);
  fxReplay(box, 'fx-in');"""
    assert old in s, 'fillbox tail'
    s = s.replace(old, new, 1)

    # 填空反馈动效
    old = """    if (res.verdict === 'AC') {
      fb.className = 'fill-feedback ok';"""
    new = """    if (res.verdict === 'AC') {
      fb.className = 'fill-feedback ok';
      fxReplay(fb, 'fx-in');
      fxReplay(document.querySelector('.fill-card'), 'fx-glow-ok');"""
    assert old in s, 'fill ok'
    s = s.replace(old, new, 1)

    old = """    } else if (reveal) {
      fb.className = 'fill-feedback show';"""
    new = """    } else if (reveal) {
      fb.className = 'fill-feedback show';
      fxReplay(fb, 'fx-in');"""
    assert old in s, 'fill reveal'
    s = s.replace(old, new, 1)

    old = """      fb.className = 'fill-feedback bad';"""
    new = """      fb.className = 'fill-feedback bad';
      fxReplay(fb, 'fx-in');
      fxReplay(input, 'fx-shake');"""
    assert old in s, 'fill bad'
    s = s.replace(old, new, 1)

    # 判题结果动效
    old = """  const v = res.verdict || 'none';
  $('verdict').textContent = verdictText(v);
  $('verdict').className = 'verdict ' + verdictClass(v);"""
    new = """  const v = res.verdict || 'none';
  const vEl = $('verdict');
  vEl.textContent = verdictText(v);
  vEl.className = 'verdict ' + verdictClass(v);
  fxReplay(vEl, 'fx-pop');
  const rp = $('resultPanel');
  if (rp) {
    rp.classList.remove('fx-glow-ok', 'fx-glow-bad');
    void rp.offsetWidth;
    if (v === 'AC') rp.classList.add('fx-glow-ok');
    else if (v !== 'none' && v !== 'OK' && v !== 'NO_TEST') rp.classList.add('fx-glow-bad');
  }"""
    assert old in s, 'verdict'
    s = s.replace(old, new, 1)

    old = """  html += '</div><div id="caseDetail"></div>';
  $('resultBody').innerHTML = html;"""
    new = """  html += '</div><div id="caseDetail"></div>';
  $('resultBody').innerHTML = html;
  $('resultBody').querySelectorAll('.case-pill').forEach((el, i) => {
    if (i < 24) el.style.setProperty('--i', i);
  });"""
    assert old in s, 'case pills'
    s = s.replace(old, new, 1)

    # 进度条数字滚动
    old = """  $('acCount').textContent = ac;
  $('totalCount').textContent = total;
  $('progressFill').style.width = total ? (ac / total * 100).toFixed(1) + '%' : '0';"""
    new = """  const acEl = $('acCount');
  const prevAc = parseInt(acEl.textContent, 10);
  fxCount(acEl, ac, 520);
  fxCount($('totalCount'), total, 320);
  $('progressFill').style.width = total ? (ac / total * 100).toFixed(1) + '%' : '0';
  if (isFinite(prevAc) && ac > prevAc) fxReplay($('progressFill'), 'fx-flash');"""
    assert old in s, 'progress'
    s = s.replace(old, new, 1)

    io.open(W('app.js'), 'w', encoding='utf-8').write(s)
    print('app.js 动效已接入')

# ============ 4. exam.js ============
e = io.open(W('exam.js'), encoding='utf-8').read()
if 'fx-ring' not in e:
    old = """    '<circle cx="66" cy="66" r="58" fill="none" stroke="' + tone + '" stroke-width="12" stroke-linecap="round" ' +
    'stroke-dasharray="' + (C * Math.min(1, rate)).toFixed(1) + ' ' + C.toFixed(1) + '"></circle></svg>' +
    '<div class="sr-txt"><div><div class="sr-num" style="color:' + tone + '">' + res.score + '</div>' +"""
    new = """    '<circle class="fx-ring" cx="66" cy="66" r="58" fill="none" stroke="' + tone + '" stroke-width="12" stroke-linecap="round" ' +
    'stroke-dasharray="' + C.toFixed(1) + ' ' + C.toFixed(1) + '" stroke-dashoffset="' + C.toFixed(1) + '" ' +
    'data-off="' + (C * (1 - Math.min(1, rate))).toFixed(1) + '"></circle></svg>' +
    '<div class="sr-txt"><div><div class="sr-num" id="examScoreNum" style="color:' + tone + '">0</div>' +"""
    assert old in e, 'ring'
    e = e.replace(old, new, 1)

    old = """      '<div class="pbar"><i style="width:' + pct + '%;background:' + (pct >= 85 ? 'var(--green)' : pct >= 60 ? 'var(--accent)' : 'var(--amber)') + '"></i></div>' +"""
    new = """      '<div class="pbar"><i data-w="' + pct + '" style="width:0;background:' + (pct >= 85 ? 'var(--green)' : pct >= 60 ? 'var(--accent)' : 'var(--amber)') + '"></i></div>' +"""
    assert old in e, 'pbar'
    e = e.replace(old, new, 1)

    old = """  root.querySelectorAll('#examQList .qi-head').forEach((h) => {
    h.onclick = () => h.parentNode.classList.toggle('open');
  });"""
    new = """  root.querySelectorAll('#examQList .qi-head').forEach((h) => {
    h.onclick = () => h.parentNode.classList.toggle('open');
  });
  root.querySelectorAll('#examQList .exam-qitem').forEach((el, i) => {
    if (i < 20) el.style.setProperty('--i', i);
  });
  requestAnimationFrame(() => {
    root.querySelectorAll('.fx-ring').forEach((c) => c.setAttribute('stroke-dashoffset', c.dataset.off));
    root.querySelectorAll('.pbar i[data-w]').forEach((b) => { b.style.width = b.dataset.w + '%'; });
    if (typeof fxCount === 'function') fxCount($('examScoreNum'), res.score, 900);
    else $('examScoreNum').textContent = String(res.score);
  });"""
    assert old in e, 'exam tail'
    e = e.replace(old, new, 1)
    io.open(W('exam.js'), 'w', encoding='utf-8').write(e)
    print('exam.js 动效已接入')

# ============ 5. 版本号 ============
h = io.open(W('index.html'), encoding='utf-8').read()
h2 = h.replace('style.css?v=20261203fill3', 'style.css?v=20261205fx1')
h2 = h2.replace('exam.css?v=20261203e5', 'exam.css?v=20261205fx1')
h2 = h2.replace('app.js?v=20261203fill3', 'app.js?v=20261205fx1')
h2 = h2.replace('exam.js?v=20261203fill1', 'exam.js?v=20261205fx1')
if h2 != h:
    io.open(W('index.html'), 'w', encoding='utf-8').write(h2)
    print('index.html 版本号已升')
else:
    print('index.html 版本号未变（可能已升过）')
