/* ============================================================
   DEBUG · 断点调试器前端
   行号槽点击设断点 / F5 继续 / F10 单步跳过 / F11 单步进入
   Shift+F11 跳出 / Shift+F5 停止 / 变量 / 调用栈 / 监视 / 输出
   ============================================================ */
(() => {
  'use strict';
  const doc = document;
  const $ = (id) => doc.getElementById(id);
  const esc = (v) => String(v == null ? '' : v)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');

  const S = {
    active: false,      // gdb 会话存活
    busy: false,
    shown: false,       // 面板可见（含错误态）
    bps: new Set(),
    watches: [],        // {expr, value, err}
    last: null,
    prevLocals: {},
    stale: false,
  };

  const REASON = {
    'breakpoint-hit': '断点命中',
    'end-stepping-range': '单步',
    'function-finished': '函数返回',
    'signal-received': '收到信号',
    'exited-normally': '正常退出',
    'exited': '退出',
    'exited-signalled': '异常终止',
  };

  async function api(path, body) {
    const r = await fetch(path, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body || {}),
    });
    return r.json();
  }
  const toastSafe = (m) => { try { if (typeof toast === 'function') toast(m); } catch (_) {} };

  /* ---------------- 行号槽标记 & 当前行 ---------------- */
  function gutterMarkers() {
    const g = $('gutter');
    if (!g) return;
    const cur = (S.last && S.last.status === 'stopped') ? S.last.line : null;
    g.querySelectorAll('.gl').forEach((el) => {
      const ln = +el.dataset.line;
      el.classList.toggle('bp', S.bps.has(ln));
      el.classList.toggle('dbg-cur', cur === ln);
    });
  }
  window.__ojRefreshGutterMarkers = gutterMarkers;

  function positionDebugLine() {
    const el = $('codeDebugLine');
    const code = $('code');
    if (!el || !code) return;
    const ln = (S.last && S.last.status === 'stopped') ? S.last.line : null;
    if (!ln) { el.style.opacity = '0'; return; }
    const m = editorMetrics();
    const top = m.pad + (ln - 1) * m.line - code.scrollTop;
    if (top < -m.line || top > code.clientHeight) { el.style.opacity = '0'; return; }
    el.style.top = top + 'px';
    el.style.height = m.line + 'px';
    el.style.opacity = '1';
  }

  function scrollCurrentIntoView() {
    const code = $('code');
    if (!code || !S.last || S.last.status !== 'stopped' || !S.last.line) return;
    const m = editorMetrics();
    const top = m.pad + (S.last.line - 1) * m.line;
    const view = code.scrollTop;
    if (top < view + m.line || top > view + code.clientHeight - 2 * m.line) {
      code.scrollTop = Math.max(0, top - code.clientHeight / 2);
    }
  }

  /* ---------------- 渲染 ---------------- */
  function setBusy(b) {
    S.busy = b;
    ['dbgContinue', 'dbgNext', 'dbgStep', 'dbgFinish'].forEach((id) => {
      const el = $(id);
      if (el) el.disabled = b || !S.last || S.last.status !== 'stopped';
    });
  }

  function renderState(st) {
    S.last = st;
    const stateEl = $('debugState');
    const note = $('debugNote');
    const out = $('dbgOut');
    const stopBtn = $('dbgStop');
    stateEl.classList.remove('err', 'ok');
    note.classList.add('hide');
    out.classList.remove('err');

    if (st.status === 'stopped') {
      const where = st.func ? `${st.func}:${st.line || '?'}` : `第 ${st.line || '?'} 行`;
      stateEl.textContent = `已暂停 · ${where} · ${REASON[st.reason] || st.reason}`;
      stateEl.classList.add('ok');
      stopBtn.textContent = '停止';
    } else if (st.status === 'exited') {
      stateEl.textContent = `已退出 · 退出码 ${st.exit_code == null ? 0 : st.exit_code}`;
      stateEl.classList.add(st.exit_code ? 'err' : 'ok');
      stopBtn.textContent = '关闭调试';
    } else if (st.status === 'error') {
      stateEl.textContent = '调试未启动';
      stateEl.classList.add('err');
      stopBtn.textContent = '关闭';
    } else if (st.status === 'starting') {
      stateEl.textContent = '正在编译并加载调试符号…';
      stopBtn.textContent = '取消';
    } else {
      stateEl.textContent = '运行中…';
      stopBtn.textContent = '停止';
    }
    if (st.note) { note.textContent = st.note; note.classList.remove('hide'); }
    if (S.stale && S.active) {
      note.textContent = '代码已修改，当前会话仍是旧代码；点工具栏「调试中」可重新调试。';
      note.classList.remove('hide');
    }

    // 变量
    const vars = $('dbgVars');
    const loc = st.locals || [];
    $('dbgLocCount').textContent = loc.length ? `${loc.length}` : '';
    if (!loc.length) {
      vars.innerHTML = '<div class="dbg-empty">（当前无局部变量）</div>';
    } else {
      vars.innerHTML = loc.map((v) => {
        const changed = S.prevLocals[v.name] !== undefined && S.prevLocals[v.name] !== v.value;
        return `<div class="dbg-var" title="${esc(v.type)}"><span class="n">${esc(v.name)}</span><span class="t">${esc(v.type)}</span><span class="v${changed ? ' changed' : ''}">${esc(v.value)}</span></div>`;
      }).join('');
    }
    S.prevLocals = {};
    loc.forEach((v) => { S.prevLocals[v.name] = v.value; });

    // 调用栈
    const stack = $('dbgStack');
    const fr = st.stack || [];
    stack.innerHTML = fr.length ? fr.map((f, i) =>
      `<div class="dbg-frame${i === 0 ? ' top' : ''}"><span class="lv">${esc(f.level)}</span><span class="fn">${esc(f.func)}</span><span class="loc">${esc(f.file)}:${esc(f.line)}</span></div>`
    ).join('') : '<div class="dbg-empty">（无调用栈）</div>';

    // 输出
    if (st.status === 'error') {
      out.textContent = st.error || '启动失败';
      out.classList.add('err');
    } else {
      out.textContent = st.output || '（暂无输出）';
    }

    setBusy(false);
    gutterMarkers();
    positionDebugLine();
    if (st.status === 'stopped') {
      scrollCurrentIntoView();
      refreshWatches();
    }
  }

  function renderWatches() {
    const box = $('dbgWatch');
    if (!S.watches.length) {
      box.innerHTML = '<div class="dbg-empty">（空）</div>';
      return;
    }
    box.innerHTML = S.watches.map((w, i) =>
      `<div class="dbg-watch-row"><span class="n" title="${esc(w.expr)}">${esc(w.expr)}</span><span class="v${w.err ? ' err' : ''}">${esc(w.err || w.value || '…')}</span><button class="rm" data-i="${i}" title="移除">×</button></div>`
    ).join('');
  }

  async function refreshWatches() {
    if (!S.watches.length || !S.active || !S.last || S.last.status !== 'stopped') return;
    for (const w of S.watches) {
      const r = await api('/api/debug/eval', { expr: w.expr });
      if (r.ok) { w.value = r.value; w.err = ''; }
      else { w.err = r.error || '无法求值'; }
    }
    renderWatches();
  }

  /* ---------------- 会话 ---------------- */
  function showPanel() {
    S.shown = true;
    $('debugBox').classList.remove('hide');
    doc.body.classList.add('debugging');
  }
  function hidePanel() {
    S.shown = false;
    S.active = false;
    S.stale = false;
    S.last = null;
    S.prevLocals = {};
    $('debugBox').classList.add('hide');
    doc.body.classList.remove('debugging');
    const btn = $('btnDebug');
    btn.classList.remove('on');
    btn.textContent = '调试';
    gutterMarkers();
    positionDebugLine();
  }

  function firstSampleInput() {
    const samples = doc.querySelectorAll('#statement .sample');
    for (const s of samples) {
      const cap = s.querySelector('.cap');
      if (cap && cap.textContent.includes('输入')) {
        const pre = s.querySelector('pre');
        if (pre) return pre.textContent;
      }
    }
    const pre = doc.querySelector('#statement .sample pre');
    return pre ? pre.textContent : '';
  }

  async function startDebug() {
    if (S.busy) return;
    const code = $('code').value;
    if (!code.trim()) { toastSafe('编辑器里没有代码，先写一点再调试'); return; }
    let input = $('selfInput').value;
    if (!input.trim()) input = firstSampleInput();
    S.busy = true;
    S.stale = false;
    const gen = S.gen = (S.gen || 0) + 1;
    showPanel();
    const btn = $('btnDebug');
    btn.classList.add('on');
    btn.textContent = '调试中';
    renderState({ status: 'starting', locals: [], stack: [], output: '' });
    $('dbgOut').textContent = '正在用 g++ -g -O0 编译，并加载调试符号…\n首次启动约需数秒。';
    const r = await api('/api/debug/start', { code, input, breakpoints: [...S.bps] });
    S.busy = false;
    if (gen !== S.gen) {           // 启动期间用户已取消
      try { await api('/api/debug/stop', {}); } catch (_) {}
      return;
    }
    if (!r.ok) {
      S.active = false;
      renderState({ status: 'error', error: r.error, locals: [], stack: [], output: '' });
      toastSafe(r.ce ? '编译失败，详见调试面板' : (r.error || '调试启动失败'));
      return;
    }
    S.active = true;
    renderState(r.state);
    toastSafe('调试已开始：点击行号设断点，F10 单步');
  }

  async function stopDebug() {
    S.gen = (S.gen || 0) + 1;
    try { await api('/api/debug/stop', {}); } catch (_) { /* 服务端不可达也要收起面板 */ }
    hidePanel();
  }

  async function doAction(act) {
    if (!S.active || S.busy) return;
    const gen = S.gen;
    setBusy(true);
    const r = await api('/api/debug/action', { action: act });
    if (gen !== S.gen) return;
    if (!r.ok) {
      toastSafe(r.error || '操作失败');
      if (r.state) renderState(r.state);
      else setBusy(false);
      return;
    }
    renderState(r.state);
  }

  async function syncBreakpoints(add, remove) {
    if (!S.active) return;
    const r = await api('/api/debug/action', { action: 'sync', add, remove });
    if (r.ok && r.state) { S.last = r.state; gutterMarkers(); }
  }

  /* ---------------- 事件 ---------------- */
  function init() {
    const btn = $('btnDebug');
    if (!btn) return;
    btn.addEventListener('click', () => {
      if (S.active || (S.shown && S.last && S.last.status === 'starting')) stopDebug();
      else if (S.shown) hidePanel();
      else startDebug();
    });

    $('gutter').addEventListener('click', (e) => {
      const el = e.target.closest('.gl');
      if (!el) return;
      const ln = +el.dataset.line;
      if (S.bps.has(ln)) { S.bps.delete(ln); syncBreakpoints([], [ln]); }
      else { S.bps.add(ln); syncBreakpoints([ln], []); }
      gutterMarkers();
    });

    $('dbgContinue').addEventListener('click', () => doAction('continue'));
    $('dbgNext').addEventListener('click', () => doAction('next'));
    $('dbgStep').addEventListener('click', () => doAction('step'));
    $('dbgFinish').addEventListener('click', () => doAction('finish'));
    $('dbgStop').addEventListener('click', () => stopDebug());

    const wi = $('dbgWatchInput');
    wi.addEventListener('keydown', (e) => {
      if (e.key !== 'Enter') return;
      e.preventDefault();
      const expr = wi.value.trim();
      if (!expr) return;
      wi.value = '';
      const w = { expr, value: '…', err: '' };
      S.watches.push(w);
      renderWatches();
      if (S.active && S.last && S.last.status === 'stopped') {
        api('/api/debug/eval', { expr }).then((r) => {
          if (r.ok) { w.value = r.value; w.err = ''; }
          else w.err = r.error || '无法求值';
          renderWatches();
        });
      }
    });
    $('dbgWatch').addEventListener('click', (e) => {
      const rm = e.target.closest('.rm');
      if (!rm) return;
      S.watches.splice(+rm.dataset.i, 1);
      renderWatches();
    });

    $('code').addEventListener('scroll', positionDebugLine, { passive: true });
    $('code').addEventListener('input', () => {
      if (S.active) {
        S.stale = true;
        const note = $('debugNote');
        note.textContent = '代码已修改，当前会话仍是旧代码；点工具栏「调试中」可重新调试。';
        note.classList.remove('hide');
      }
    });

    doc.addEventListener('keydown', (e) => {
      if (!S.shown || !S.active) return;
      if (e.key === 'F5' && !e.shiftKey) { e.preventDefault(); doAction('continue'); }
      else if (e.key === 'F5' && e.shiftKey) { e.preventDefault(); stopDebug(); }
      else if (e.key === 'F10') { e.preventDefault(); doAction('next'); }
      else if (e.key === 'F11' && !e.shiftKey) { e.preventDefault(); doAction('step'); }
      else if (e.key === 'F11' && e.shiftKey) { e.preventDefault(); doAction('finish'); }
    }, true);

    window.addEventListener('resize', positionDebugLine);
    renderWatches();
    gutterMarkers();
  }

  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', init);
  else init();
})();