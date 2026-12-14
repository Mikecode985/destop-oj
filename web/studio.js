/* ============================================================
   STUDIO 2026 · 工作台交互层
   - 顶部导航滑动光条
   - Ctrl/Cmd + K 快速命令面板
   - Ctrl + Shift + F 专注模式
   - 题面 / 代码区可拖动分栏
   - 视图与题目切换的入场动画
   - 代码舱工具栏「更多」菜单
   ============================================================ */
(() => {
  'use strict';

  const doc = document;
  const $ = (id) => doc.getElementById(id);
  const esc = (value) => String(value == null ? '' : value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');

  const SPLIT_KEY = 'oj.studio.split.v1';
  let focusActive = false;
  let paletteOpen = false;
  let paletteIndex = 0;
  let paletteRows = [];
  let paletteReturnFocus = null;
  let navRaf = 0;

  const stateRef = () => {
    try { return typeof state !== 'undefined' ? state : null; } catch (_) { return null; }
  };
  const currentViewRef = () => {
    try { return typeof currentView !== 'undefined' ? currentView : 'oj'; } catch (_) { return 'oj'; }
  };
  const toastSafe = (msg) => {
    try { if (typeof toast === 'function') toast(msg); } catch (_) { /* noop */ }
  };

  /* ---------------------------------------------------------
     顶部导航：滑动光条
     --------------------------------------------------------- */
  function syncNavGlider() {
    const sw = $('viewSwitch');
    const glider = $('studioNavGlider');
    if (!sw || !glider) return;
    const active = sw.querySelector('.view-tab.on');
    if (!active) {
      glider.style.opacity = '0';
      return;
    }
    const swRect = sw.getBoundingClientRect();
    const aRect = active.getBoundingClientRect();
    if (!swRect.width || !aRect.width) return;
    glider.style.width = `${Math.round(aRect.width)}px`;
    glider.style.transform = `translateX(${Math.round(aRect.left - swRect.left)}px)`;
    glider.style.opacity = '1';
    sw.classList.add('studio-glider-ready');
  }

  function scheduleNavSync(delay = 0) {
    window.clearTimeout(navRaf);
    navRaf = window.setTimeout(() => requestAnimationFrame(syncNavGlider), delay);
  }

  function initNavGlider() {
    const sw = $('viewSwitch');
    if (!sw) return;
    const observer = new MutationObserver(() => scheduleNavSync(10));
    observer.observe(sw, { subtree: true, attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', () => scheduleNavSync(30), { passive: true });
    if (doc.fonts && doc.fonts.ready) {
      doc.fonts.ready.then(() => scheduleNavSync(20)).catch(() => {});
    }
    scheduleNavSync(30);
  }

  /* ---------------------------------------------------------
     视图切换
     --------------------------------------------------------- */
  function goView(view) {
    if (!view) return;
    if (focusActive && view !== 'oj') setFocus(false);
    const tab = doc.querySelector(`#viewSwitch .view-tab[data-view="${view}"]`);
    if (tab) tab.click();
  }

  function goOjThen(fn, delay = 60) {
    if (currentViewRef() !== 'oj') {
      goView('oj');
      window.setTimeout(fn, delay);
    } else {
      window.setTimeout(fn, 0);
    }
  }

  function animateWorkspace() {
    const candidates = [
      doc.querySelector('.layout'),
      $('bookWorkspace'),
      $('statsWorkspace'),
      $('mapWorkspace'),
      $('arenaWorkspace'),
      $('grammarWorkspace'),
    ];
    const target = candidates.find((el) => el && !el.classList.contains('hide') && el.offsetParent !== null);
    if (!target) return;
    target.classList.remove('studio-view-enter');
    void target.offsetWidth;
    target.classList.add('studio-view-enter');
    window.setTimeout(() => target.classList.remove('studio-view-enter'), 700);
  }

  function bindViewTransitions() {
    doc.addEventListener('click', (e) => {
      const tab = e.target.closest('#viewSwitch .view-tab');
      if (!tab) return;
      if (focusActive && tab.dataset.view !== 'oj') setFocus(false);
      window.setTimeout(animateWorkspace, 40);
      scheduleNavSync(30);
    }, true);
  }

  /* ---------------------------------------------------------
     专注模式
     --------------------------------------------------------- */
  function updateFocusButton() {
    const btn = $('studioFocus');
    if (!btn) return;
    btn.classList.toggle('on', focusActive);
    btn.setAttribute('aria-pressed', String(focusActive));
    btn.title = focusActive ? '退出专注模式（Ctrl+Shift+F）' : '专注模式（Ctrl+Shift+F）';
    const label = btn.querySelector('.studio-action-label');
    if (label) label.textContent = focusActive ? '退出专注' : '专注';
  }

  function setFocus(next) {
    const want = typeof next === 'boolean' ? next : !focusActive;
    if (want && doc.body.classList.contains('arena-live')) return;
    if (want === focusActive) return;
    if (want && currentViewRef() !== 'oj') {
      goView('oj');
      window.setTimeout(() => setFocus(true), 90);
      return;
    }
    focusActive = want;
    doc.body.classList.toggle('studio-focus', want);
    updateFocusButton();
    if (want) {
      toastSafe('专注模式已开启 · Ctrl+Shift+F 退出');
    } else {
      toastSafe('已回到完整工作台');
    }
  }

  /* ---------------------------------------------------------
     题面 / 代码区拖拽分栏
     --------------------------------------------------------- */
  function initSplitter() {
    const splitter = $('studioSplitter');
    const main = doc.querySelector('.main');
    const statement = doc.querySelector('.statement-pane');
    const work = doc.querySelector('.work-pane');
    if (!splitter || !main || !statement || !work) return;

    let ratio = parseFloat(localStorage.getItem(SPLIT_KEY));
    if (!Number.isFinite(ratio) || ratio < 0.3 || ratio > 0.7) ratio = 0.46;
    let dragging = false;
    let startX = 0;
    let startWidth = 0;
    let available = 0;

    const isWide = () => window.innerWidth > 940 && main.clientWidth >= 780;

    function apply() {
      if (!isWide()) {
        statement.style.flex = '';
        statement.style.maxWidth = '';
        work.style.flex = '';
        work.style.minWidth = '';
        return;
      }
      available = Math.max(640, main.clientWidth - 26);
      const px = Math.max(330, Math.min(available - 420, available * ratio));
      statement.style.flex = `0 0 ${Math.round(px)}px`;
      statement.style.maxWidth = 'none';
      work.style.flex = '1 1 0';
      work.style.minWidth = '0';
    }

    function save() {
      try { localStorage.setItem(SPLIT_KEY, String(ratio)); } catch (_) { /* noop */ }
    }

    function setFromPointer(clientX) {
      available = Math.max(640, main.clientWidth - 26);
      const delta = clientX - startX;
      const px = Math.max(330, Math.min(available - 420, startWidth + delta));
      statement.style.flex = `0 0 ${Math.round(px)}px`;
      statement.style.maxWidth = 'none';
      work.style.flex = '1 1 0';
      work.style.minWidth = '0';
      ratio = Math.max(0.3, Math.min(0.7, px / available));
    }

    function onDown(e) {
      if (!isWide() || e.button !== 0) return;
      e.preventDefault();
      dragging = true;
      startX = e.clientX;
      startWidth = statement.getBoundingClientRect().width;
      splitter.classList.add('dragging');
      doc.body.classList.add('studio-resizing');
      if (splitter.setPointerCapture) {
        try { splitter.setPointerCapture(e.pointerId); } catch (_) { /* noop */ }
      }
    }

    function onMove(e) {
      if (!dragging) return;
      e.preventDefault();
      setFromPointer(e.clientX);
    }

    function onUp() {
      if (!dragging) return;
      dragging = false;
      splitter.classList.remove('dragging');
      doc.body.classList.remove('studio-resizing');
      save();
    }

    function reset() {
      ratio = 0.46;
      apply();
      save();
      toastSafe('分栏已复位');
    }

    splitter.addEventListener('pointerdown', onDown);
    splitter.addEventListener('pointermove', onMove);
    splitter.addEventListener('pointerup', onUp);
    splitter.addEventListener('pointercancel', onUp);
    splitter.addEventListener('dblclick', reset);
    splitter.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
        e.preventDefault();
        ratio = Math.max(0.3, Math.min(0.7, ratio + (e.key === 'ArrowLeft' ? -0.02 : 0.02)));
        apply();
        save();
      } else if (e.key === 'Enter' || e.key === 'Backspace') {
        e.preventDefault();
        reset();
      }
    });
    window.addEventListener('resize', () => requestAnimationFrame(apply), { passive: true });
    new ResizeObserver(() => { if (!dragging) apply(); }).observe(main);
    apply();
  }

  /* ---------------------------------------------------------
     题目切换入场动画 + 题面幻影编号
     --------------------------------------------------------- */
  function initProblemMotion() {
    const head = $('problemHead');
    const statement = $('statement');
    const pane = doc.querySelector('.statement-pane');
    if (!head || !statement || !pane) return;

    const mark = doc.createElement('div');
    mark.className = 'studio-statement-mark';
    mark.setAttribute('aria-hidden', 'true');
    mark.innerHTML = '<b>01</b><span>BRIEFING</span>';
    pane.appendChild(mark);
    const markNo = mark.querySelector('b');
    const markLabel = mark.querySelector('span');

    function updateMark() {
      const st = stateRef();
      const p = st && st.current;
      let label = 'AI';
      if (p) {
        const source = String(p.label || p.id || '');
        const matched = source.match(/(\d+)\s*[-－]\s*(\d+)/);
        if (matched) label = `${matched[1]}-${matched[2]}`;
        else if (p.chapter) label = String(p.chapter).padStart(2, '0');
      }
      markNo.textContent = label;
      markLabel.textContent = p && p.chapter_title ? `CHAPTER ${p.chapter || ''}` : 'BRIEFING';
    }

    let lastRun = 0;
    function animateContent() {
      const now = Date.now();
      if (now - lastRun < 80) return;
      lastRun = now;
      if (head.style.display === 'none') return;
      head.classList.remove('studio-content-enter');
      statement.classList.remove('studio-content-enter');
      void head.offsetWidth;
      head.classList.add('studio-content-enter');
      statement.classList.add('studio-content-enter');
      window.setTimeout(() => {
        head.classList.remove('studio-content-enter');
        statement.classList.remove('studio-content-enter');
      }, 560);
      updateMark();
      scheduleNavSync(20);
    }

    new MutationObserver(animateContent).observe(head, { childList: true, subtree: false });
    updateMark();
  }

  /* ---------------------------------------------------------
     快速命令面板
     --------------------------------------------------------- */
  const VIEW_COMMANDS = [
    { view: 'oj', label: '做题工作台', meta: '题目 / 代码 / 控制台', icon: '◧', keys: '1' },
    { view: 'book', label: '原书阅读', meta: 'PDF 章节与题目联动', icon: '✦', keys: '2' },
    { view: 'stats', label: '学习看板', meta: '通过率 / 知识点 / 活跃度', icon: '◔', keys: '3' },
    { view: 'map', label: '贵阳算法地图', meta: '九站闯关 · 青云市集副本', icon: '◇', keys: '4' },
    { view: 'arena', label: '限时竞技场', meta: '45 分钟 / 3 道题 / 积分', icon: '◈', keys: '5' },
    { view: 'grammar', label: '语法加油站', meta: 'C++ 语法速查与练习', icon: '✎', keys: '6' },
  ];

  function baseCommands() {
    const viewRows = VIEW_COMMANDS.map((c) => ({
      type: 'command',
      section: '视图',
      icon: c.icon,
      label: c.label,
      meta: c.meta,
      side: '↵',
      search: `${c.label} ${c.meta} 视图 ${c.view}`,
      run: () => { closePalette(); goView(c.view); },
    }));
    return viewRows.concat([
      {
        type: 'command', section: '动作', icon: '⛶',
        label: focusActive ? '退出专注模式' : '进入专注模式',
        meta: focusActive ? '恢复题库与题面' : '隐藏题库和题面，放大代码舱',
        side: 'Ctrl ⇧ F',
        search: '专注 focus 模式 全屏 代码',
        run: () => { closePalette(); setFocus(); },
      },
      {
        type: 'command', section: '动作', icon: '◷',
        label: '每日一题', meta: '按日期挑一道固定题',
        side: 'TODAY',
        search: '每日 daily 一题 今天',
        run: () => { closePalette(); goOjThen(() => { const b = $('btnDaily'); if (b) b.click(); }); },
      },
      {
        type: 'command', section: '动作', icon: '↻',
        label: '随机一题', meta: '从可判题中抽一道',
        side: 'RANDOM',
        search: '随机 random 抽题',
        run: () => { closePalette(); goOjThen(() => { const b = $('btnRandom'); if (b) b.click(); }); },
      },
      {
        type: 'command', section: '动作', icon: '✦',
        label: '填写个人档案（可选）', meta: '本地存储 · 助教因材施教',
        side: 'PROFILE',
        search: '档案 个人 信息 profile 昵称 基础 目标',
        run: () => { closePalette(); if (window.__ojOpenProfile) window.__ojOpenProfile(); },
      },
      {
        type: 'command', section: '动作', icon: '⌕',
        label: '在代码中查找', meta: '实时匹配 / 上一个 / 下一个',
        side: 'Ctrl F',
        search: '查找 代码 find search 搜索',
        run: () => { closePalette(); goOjThen(() => { openFindBar(); }); },
      },
      {
        type: 'command', section: '动作', icon: '✦',
        label: '打开 AI 助教', meta: '讲思路 / 找错 / 复盘',
        side: 'AI',
        search: 'ai 助教 讲题 找错 debug',
        run: () => { closePalette(); goOjThen(() => { const b = $('btnAI'); if (b) b.click(); }, 90); },
      },
      {
        type: 'command', section: '动作', icon: '⇩',
        label: '导入本地代码', meta: '把代码文件载入编辑器',
        side: 'FILE',
        search: '本地 文件 提交 导入 import file',
        run: () => { closePalette(); goOjThen(() => { const b = $('btnImport'); if (b) b.click(); }); },
      },
      {
        type: 'command', section: '动作', icon: '↺',
        label: '清空做题进度', meta: '需要二次确认，谨慎操作',
        side: 'RESET',
        search: '重置 清空 进度 reset',
        run: () => {
          closePalette();
          const b = $('resetProgress');
          if (b) b.click();
        },
      },
    ]);
  }

  function problemKindMark(p) {
    if (!p) return '?';
    if (p.kind === 'guiyang') return '贵';
    if (p.kind === 'ai') return 'AI';
    if (p.kind === 'think') return '思';
    if (p.kind === 'example') return '例';
    return '习';
  }

  function problemBadge(p, st) {
    const progress = st && st.progress ? st.progress[p.id] : null;
    const status = progress && (progress.status || progress.verdict);
    if (String(status || '').toUpperCase() === 'AC') return '<span class="studio-result-badge ac">AC</span>';
    if (status) return '<span class="studio-result-badge try">尝试</span>';
    return '<span class="studio-result-badge">待做</span>';
  }

  function problemRows(query) {
    const st = stateRef();
    if (!st || !Array.isArray(st.problems)) return [];
    const q = String(query || '').trim().toLowerCase();
    let list;
    if (!q) {
      list = st.current ? [st.current] : [];
    } else {
      list = st.problems.filter((p) => {
        const hay = [p.title, p.label, p.id, p.chapter, p.chapter_title, p.kind].filter(Boolean).join(' ').toLowerCase();
        return hay.includes(q);
      }).slice(0, 9);
    }
    return list.map((p) => ({
      type: 'problem',
      section: q ? '题目' : '当前题目',
      icon: problemKindMark(p),
      label: p.title || p.id,
      meta: [p.label, p.chapter_title, p.think ? '思考题' : '可判题'].filter(Boolean).join(' · '),
      side: `${problemBadge(p, st)}`,
      search: '',
      run: () => { closePalette(); openProblem(p.id); },
    }));
  }

  function openProblem(id) {
    const go = () => {
      try {
        if (typeof selectProblem === 'function') selectProblem(id);
      } catch (_) { /* noop */ }
    };
    if (currentViewRef() !== 'oj') {
      goView('oj');
      window.setTimeout(go, 70);
    } else {
      go();
    }
  }

  function filterCommands(rows, query) {
    const q = String(query || '').trim().toLowerCase();
    if (!q) return rows;
    return rows.filter((row) => String(row.search || `${row.label} ${row.meta}`).toLowerCase().includes(q));
  }

  function renderPalette() {
    const input = $('studioPaletteInput');
    const results = $('studioPaletteResults');
    if (!input || !results) return;
    const query = input.value || '';
    const commands = filterCommands(baseCommands(), query);
    const problems = problemRows(query);
    const rows = commands.concat(problems);
    paletteRows = rows;
    paletteIndex = 0;

    if (!rows.length) {
      results.innerHTML = '<div class="studio-palette-empty">没有匹配的题目或命令<br><small>换一个关键词，或按 Esc 关闭</small></div>';
      return;
    }

    let i = 0;
    let html = '';
    const sectionHtml = (title, list) => {
      if (!list.length) return '';
      let part = `<div class="studio-result-label">${esc(title)}</div>`;
      list.forEach((row) => {
        const index = i++;
        part += `<button type="button" class="studio-result${index === 0 ? ' on' : ''}" data-studio-index="${index}">
          <span class="studio-result-icon">${esc(row.icon || '·')}</span>
          <span class="studio-result-copy"><b>${esc(row.label)}</b><small>${esc(row.meta)}</small></span>
          <span class="studio-result-side">${row.type === 'problem' ? row.side : `<span class="studio-result-badge">${esc(row.side || '')}</span>`}</span>
        </button>`;
      });
      return part;
    };
    const commandList = rows.filter((r) => r.type === 'command');
    const problemList = rows.filter((r) => r.type === 'problem');
    if (commandList.length) {
      const groups = new Map();
      commandList.forEach((row) => {
        const key = row.section || '命令';
        if (!groups.has(key)) groups.set(key, []);
        groups.get(key).push(row);
      });
      groups.forEach((list, title) => { html += sectionHtml(title, list); });
    }
    if (problemList.length) html += sectionHtml(query ? '题目' : '当前题目', problemList);
    results.innerHTML = html;
    const first = results.querySelector('.studio-result');
    if (first) first.classList.add('on');
  }

  function updatePaletteSelection() {
    const results = $('studioPaletteResults');
    if (!results) return;
    const nodes = Array.from(results.querySelectorAll('.studio-result'));
    nodes.forEach((node, index) => node.classList.toggle('on', index === paletteIndex));
    const active = nodes[paletteIndex];
    if (active && active.scrollIntoView) active.scrollIntoView({ block: 'nearest' });
  }

  function openPalette() {
    const panel = $('studioPalette');
    if (!panel) return;
    if (paletteOpen) {
      const input = $('studioPaletteInput');
      if (input) input.focus();
      return;
    }
    paletteReturnFocus = doc.activeElement;
    paletteOpen = true;
    panel.classList.remove('hide');
    panel.setAttribute('aria-hidden', 'false');
    doc.body.classList.add('studio-palette-open');
    const input = $('studioPaletteInput');
    if (input) input.value = '';
    renderPalette();
    window.setTimeout(() => { if (input) input.focus(); }, 20);
    scheduleNavSync(20);
  }

  function closePalette() {
    const panel = $('studioPalette');
    if (!panel || !paletteOpen) return;
    paletteOpen = false;
    panel.classList.add('hide');
    panel.setAttribute('aria-hidden', 'true');
    doc.body.classList.remove('studio-palette-open');
    if (paletteReturnFocus && typeof paletteReturnFocus.focus === 'function') {
      try { paletteReturnFocus.focus(); } catch (_) { /* noop */ }
    }
    paletteReturnFocus = null;
  }

  function initPalette() {
    const input = $('studioPaletteInput');
    const results = $('studioPaletteResults');
    const backdrop = $('studioPaletteBackdrop');
    if (!input || !results) return;

    input.addEventListener('input', renderPalette);
    backdrop && backdrop.addEventListener('click', closePalette);
    results.addEventListener('click', (e) => {
      const btn = e.target.closest('.studio-result');
      if (!btn) return;
      const index = Number(btn.dataset.studioIndex);
      const row = paletteRows[index];
      if (row && typeof row.run === 'function') row.run();
    });

    doc.addEventListener('keydown', (e) => {
      if (!paletteOpen) return;
      if (e.key === 'Escape') {
        e.preventDefault();
        e.stopPropagation();
        closePalette();
        return;
      }
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        e.stopPropagation();
        if (!paletteRows.length) return;
        paletteIndex = (paletteIndex + (e.key === 'ArrowDown' ? 1 : -1) + paletteRows.length) % paletteRows.length;
        updatePaletteSelection();
        return;
      }
      if (e.key === 'Enter') {
        e.preventDefault();
        e.stopPropagation();
        const row = paletteRows[paletteIndex];
        if (row && typeof row.run === 'function') row.run();
      }
    }, true);

    const searchBtn = $('studioSearchOpen');
    if (searchBtn) searchBtn.addEventListener('click', openPalette);
    const focusBtn = $('studioFocus');
    if (focusBtn) focusBtn.addEventListener('click', () => setFocus());
    const brand = doc.querySelector('.brand');
    if (brand) {
      brand.title = '打开快速搜索（Ctrl+K）';
      brand.addEventListener('click', (e) => {
        if (e.target.closest('a,button')) return;
        openPalette();
      });
    }

    doc.addEventListener('keydown', (e) => {
      const key = String(e.key || '').toLowerCase();
      if ((e.ctrlKey || e.metaKey) && key === 'k') {
        e.preventDefault();
        if (paletteOpen) closePalette();
        else openPalette();
        return;
      }
      if ((e.ctrlKey || e.metaKey) && e.shiftKey && key === 'f') {
        e.preventDefault();
        setFocus();
      }
    });
  }

  /* ---------------------------------------------------------
     代码舱：进阶编辑交互
     --------------------------------------------------------- */
  const findBar = {
    el: null,
    input: null,
    count: null,
    matches: [],
    index: 0,
    open: false,
  };

  function editorElement() {
    return $('code');
  }

  function editorViewActive() {
    const activeTab = doc.querySelector('#viewSwitch .view-tab.on');
    return (!activeTab || activeTab.dataset.view === 'oj') &&
      !!editorElement()?.getClientRects().length && !doc.querySelector('.layout .main').inert;
  }

  function dispatchEditorEdit(value, start, end) {
    const code = editorElement();
    if (!code) return;
    const x = code.scrollLeft, y = code.scrollTop;
    code.value = value;
    code.setSelectionRange(start, end);
    code.scrollLeft = x;
    code.scrollTop = y;
    code.dispatchEvent(new Event('input', { bubbles: true }));
    revealEditorCaret(code);
  }

  function editorLineRange() {
    const code = editorElement();
    const value = code.value;
    const start = code.selectionStart;
    const end = code.selectionEnd;
    const lines = value.split('\n');
    let startLine = value.slice(0, start).split('\n').length - 1;
    let endLine = value.slice(0, end).split('\n').length - 1;
    if (end > start && end > 0 && value[end - 1] === '\n') {
      endLine = Math.max(startLine, value.slice(0, end - 1).split('\n').length - 1);
    }
    return { lines, start, end, startLine, endLine: Math.min(endLine, lines.length - 1) };
  }

  function offsetOfLine(lines, index) {
    let offset = 0;
    for (let i = 0; i < index; i += 1) offset += lines[i].length + 1;
    return offset;
  }

  function moveEditorLines(direction) {
    const code = editorElement();
    const range = editorLineRange();
    const { lines, startLine, endLine } = range;
    if (direction < 0 && startLine === 0) return;
    if (direction > 0 && endLine >= lines.length - 1) return;
    if (direction > 0 && endLine + 1 === lines.length - 1 && lines[endLine + 1] === '') return;

    const block = lines.slice(startLine, endLine + 1);
    let newStartLine = startLine;
    if (direction < 0) {
      const previous = lines[startLine - 1];
      lines.splice(startLine - 1, block.length + 1, ...block, previous);
      newStartLine = startLine - 1;
    } else {
      const next = lines[endLine + 1];
      lines.splice(startLine, block.length + 1, next, ...block);
      newStartLine = startLine + 1;
    }
    const value = lines.join('\n');
    const newStart = offsetOfLine(lines, newStartLine);
    const newEnd = newStart + block.join('\n').length;
    dispatchEditorEdit(value, newStart, newEnd);
  }

  function duplicateEditorLines() {
    const code = editorElement();
    const range = editorLineRange();
    const { lines, startLine, endLine } = range;
    const block = lines.slice(startLine, endLine + 1);
    lines.splice(endLine + 1, 0, ...block);
    const value = lines.join('\n');
    const newStart = offsetOfLine(lines, endLine + 1);
    const newEnd = newStart + block.join('\n').length;
    dispatchEditorEdit(value, newStart, newEnd);
  }

  function toggleEditorComment() {
    const code = editorElement();
    const range = editorLineRange();
    const { lines, startLine, endLine } = range;
    const block = lines.slice(startLine, endLine + 1);
    const nonEmpty = block.filter((line) => line.trim());
    if (!nonEmpty.length) return;
    const allCommented = nonEmpty.every((line) => /^[ \t]*\/\//.test(line));
    const nextBlock = block.map((line) => {
      if (!line.trim()) return line;
      if (allCommented) return line.replace(/^([ \t]*)\/\/[ \t]?/, '$1');
      const indent = line.match(/^[ \t]*/)[0];
      return indent + '// ' + line.slice(indent.length);
    });
    const blockStart = offsetOfLine(lines, startLine);
    const oldBlock = block.join('\n');
    const newBlock = nextBlock.join('\n');
    dispatchEditorEdit(
      code.value.slice(0, blockStart) + newBlock + code.value.slice(blockStart + oldBlock.length),
      blockStart,
      blockStart + newBlock.length
    );
  }

  function quotePairEnabled(quote) {
    const code = editorElement();
    const start = code.selectionStart;
    const end = code.selectionEnd;
    if (end > start) {
      const value = code.value;
      dispatchEditorEdit(
        value.slice(0, start) + quote + value.slice(start, end) + quote + value.slice(end),
        start + 1,
        end + 1
      );
      return true;
    }

    const value = code.value;
    const pos = start;
    const next = value[pos] || '';
    if (next === quote) return false;
    if (pos > 0 && value[pos - 1] === '\\') return false;

    const lineStart = value.lastIndexOf('\n', Math.max(0, pos - 1)) + 1;
    const before = value.slice(lineStart, pos);
    if (before.includes('//')) return false;

    // 在字符串内部只补一个引号，避免把字符串继续翻倍。
    let quoteCount = 0;
    let escaped = false;
    for (const ch of before) {
      if (escaped) { escaped = false; continue; }
      if (ch === '\\') { escaped = true; continue; }
      if (ch === quote) quoteCount += 1;
    }
    if (quoteCount % 2 === 1) return false;

    if (next && !/[ \t\n,;:)\]}]/.test(next)) return false;
    dispatchEditorEdit(value.slice(0, pos) + quote + quote + value.slice(pos), pos + 1, pos + 1);
    return true;
  }

  function ensureFindBar() {
    if (findBar.el) return;
    const el = doc.createElement('div');
    el.id = 'studioFind';
    el.className = 'studio-find';
    el.setAttribute('role', 'search');
    el.setAttribute('aria-label', '在当前代码中查找');
    el.innerHTML =
      '<span class="studio-find-icon" aria-hidden="true">⌕</span>' +
      '<input id="studioFindInput" type="text" spellcheck="false" autocomplete="off" placeholder="在当前代码中查找…" aria-label="查找关键词">' +
      '<span class="studio-find-count" id="studioFindCount">0 / 0</span>' +
      '<button class="studio-find-btn" id="studioFindPrev" type="button" title="上一个匹配（Shift+Enter）" aria-label="上一个匹配">↑</button>' +
      '<button class="studio-find-btn" id="studioFindNext" type="button" title="下一个匹配（Enter）" aria-label="下一个匹配">↓</button>' +
      '<button class="studio-find-btn close" id="studioFindClose" type="button" title="关闭（Esc）" aria-label="关闭查找">×</button>';
    doc.body.appendChild(el);
    findBar.el = el;
    findBar.input = $('studioFindInput');
    findBar.count = $('studioFindCount');
    findBar.input.addEventListener('input', () => updateFindMatches());
    findBar.input.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        e.preventDefault();
        e.stopPropagation();
        closeFindBar();
        return;
      }
      if (e.key === 'Enter') {
        e.preventDefault();
        stepFind(e.shiftKey ? -1 : 1);
        return;
      }
      if ((e.ctrlKey || e.metaKey) && String(e.key).toLowerCase() === 'f') {
        e.preventDefault();
        findBar.input.select();
      }
    });
    $('studioFindPrev').addEventListener('click', () => stepFind(-1));
    $('studioFindNext').addEventListener('click', () => stepFind(1));
    $('studioFindClose').addEventListener('click', closeFindBar);
  }

  function updateFindMatches() {
    const code = editorElement();
    if (!code || !findBar.input) return;
    const query = findBar.input.value;
    findBar.matches = [];
    if (query) {
      const haystack = code.value.toLowerCase();
      const needle = query.toLowerCase();
      let from = 0;
      let guard = 0;
      while (from <= haystack.length && guard < 500) {
        const found = haystack.indexOf(needle, from);
        if (found < 0) break;
        findBar.matches.push({ start: found, end: found + query.length });
        from = found + Math.max(1, query.length);
        guard += 1;
      }
    }
    if (!findBar.matches.length) {
      findBar.index = 0;
      findBar.count.textContent = '0 / 0';
      findBar.count.classList.add('empty');
      findBar.el.classList.remove('no-hit');
      if (query) {
        void findBar.el.offsetWidth;
        findBar.el.classList.add('no-hit');
        window.setTimeout(() => findBar.el && findBar.el.classList.remove('no-hit'), 320);
      }
      return;
    }
    const caret = code.selectionStart;
    let index = findBar.matches.findIndex((match) => match.start >= caret);
    if (index < 0) index = 0;
    selectFindMatch(index);
  }

  function selectFindMatch(index) {
    const code = editorElement();
    if (!code || !findBar.matches.length) return;
    const n = findBar.matches.length;
    const safeIndex = (index + n) % n;
    findBar.index = safeIndex;
    const match = findBar.matches[safeIndex];
    code.setSelectionRange(match.start, match.end);
    const line = code.value.slice(0, match.start).split('\n').length - 1;
    code.scrollTop = Math.max(0, line * editorMetrics().line - code.clientHeight / 2);
    findBar.count.textContent = `${safeIndex + 1} / ${n}`;
    findBar.count.classList.remove('empty');
  }

  function stepFind(direction) {
    if (!findBar.open) return;
    if (!findBar.matches.length) {
      updateFindMatches();
      return;
    }
    selectFindMatch(findBar.index + direction);
  }

  function openFindBar() {
    if (!editorViewActive()) return;
    ensureFindBar();
    const code = editorElement();
    if (!code) return;
    const rect = code.getBoundingClientRect();
    const width = Math.min(560, Math.max(280, rect.width - 28));
    findBar.el.style.left = `${rect.left + rect.width / 2}px`;
    findBar.el.style.top = `${Math.max(12, rect.top + 10)}px`;
    findBar.el.style.width = `${width}px`;
    const selected = code.value.slice(code.selectionStart, code.selectionEnd);
    if (selected && !selected.includes('\n') && selected.length <= 80) findBar.input.value = selected;
    findBar.open = true;
    findBar.el.classList.add('show');
    findBar.input.focus();
    findBar.input.select();
    updateFindMatches();
  }

  function closeFindBar() {
    if (!findBar.el) return;
    findBar.open = false;
    findBar.el.classList.remove('show');
    const code = editorElement();
    if (code && editorViewActive()) code.focus();
  }

  function onEditorAdvancedKey(e) {
    if (e.defaultPrevented || e.isComposing || e.keyCode === 229) return;
    const code = editorElement();
    const target = e.target;
    if (!code || (target !== code && (!findBar.input || target !== findBar.input))) return;
    const mod = e.ctrlKey || e.metaKey;
    const key = String(e.key || '').toLowerCase();

    if (!paletteOpen && mod && !e.shiftKey && key === 'f' && editorViewActive()) {
      e.preventDefault();
      e.stopImmediatePropagation();
      openFindBar();
      return;
    }
    if (findBar.open && e.key === 'Escape') {
      e.preventDefault();
      e.stopImmediatePropagation();
      closeFindBar();
      return;
    }
    if (target !== code) return;

    if (e.altKey && !mod && (e.key === 'ArrowUp' || e.key === 'ArrowDown')) {
      e.preventDefault();
      e.stopImmediatePropagation();
      moveEditorLines(e.key === 'ArrowUp' ? -1 : 1);
      return;
    }
    if (mod && !e.shiftKey && key === '/') {
      e.preventDefault();
      e.stopImmediatePropagation();
      toggleEditorComment();
      return;
    }
    if (mod && !e.shiftKey && key === 'd') {
      e.preventDefault();
      e.stopImmediatePropagation();
      duplicateEditorLines();
      return;
    }
    if (!mod && !e.altKey && (e.key === '"' || e.key === "'")) {
      if (quotePairEnabled(e.key)) {
        e.preventDefault();
        e.stopImmediatePropagation();
      }
    }
  }

  function initCodeStudio() {
    const code = editorElement();
    if (!code) return;
    ensureFindBar();
    const findOpenButton = $('editorFindOpen');
    if (findOpenButton) findOpenButton.addEventListener('click', openFindBar);
    doc.addEventListener('keydown', onEditorAdvancedKey, true);
    doc.querySelectorAll('#viewSwitch .view-tab').forEach((tab) => {
      tab.addEventListener('click', () => { if (tab.dataset.view !== 'oj') closeFindBar(); });
    });
  }

  /* ---------------------------------------------------------
     代码舱工具栏：单行主操作 + 「更多」菜单
     --------------------------------------------------------- */
  const moreMenu = { el: null, btn: null, open: false };

  function closeMoreMenu() {
    if (!moreMenu.el || !moreMenu.open) return;
    moreMenu.open = false;
    moreMenu.el.classList.remove('show');
    if (moreMenu.btn) moreMenu.btn.setAttribute('aria-expanded', 'false');
  }

  function openMoreMenu() {
    if (!moreMenu.el || !moreMenu.btn) return;
    const rect = moreMenu.btn.getBoundingClientRect();
    const width = 232;
    const left = Math.min(Math.max(8, rect.left), window.innerWidth - width - 8);
    moreMenu.el.style.left = `${left}px`;
    moreMenu.el.style.top = `${rect.bottom + 6}px`;
    moreMenu.open = true;
    moreMenu.el.classList.add('show');
    moreMenu.btn.setAttribute('aria-expanded', 'true');
  }

  function initToolbarMenu() {
    const toolbar = doc.querySelector('.editor-toolbar');
    if (!toolbar || $('studioMoreBtn')) return;
    const secondaryIds = ['btnTemplate', 'btnImport', 'btnSaveCode', 'btnSelf', 'btnResetCode'];
    const nodes = secondaryIds.map((id) => $(id)).filter(Boolean);
    if (nodes.length < 3) return;

    const btn = doc.createElement('button');
    btn.type = 'button';
    btn.id = 'studioMoreBtn';
    btn.className = 'tool-btn studio-more-btn';
    btn.setAttribute('aria-haspopup', 'true');
    btn.setAttribute('aria-expanded', 'false');
    btn.title = '文件与编辑工具';
    btn.innerHTML = '更多<span class="caret" aria-hidden="true"></span>';
    const langPill = toolbar.querySelector('.lang-pill');
    if (langPill && langPill.nextSibling) toolbar.insertBefore(btn, langPill.nextSibling);
    else toolbar.prepend(btn);

    const menu = doc.createElement('div');
    menu.id = 'studioMoreMenu';
    menu.className = 'studio-more-menu';
    menu.setAttribute('role', 'menu');
    const label = doc.createElement('div');
    label.className = 'studio-more-label';
    label.textContent = '文件与编辑';
    menu.appendChild(label);
    nodes.forEach((node) => {
      if (node.id === 'btnResetCode') {
        const sep = doc.createElement('div');
        sep.className = 'studio-more-sep';
        menu.appendChild(sep);
        node.classList.add('danger');
      }
      menu.appendChild(node);
    });
    doc.body.appendChild(menu);
    moreMenu.el = menu;
    moreMenu.btn = btn;

    btn.addEventListener('click', (e) => {
      e.stopPropagation();
      if (moreMenu.open) closeMoreMenu();
      else openMoreMenu();
    });
    menu.addEventListener('click', (e) => {
      if (e.target.closest('.tool-btn')) window.setTimeout(closeMoreMenu, 60);
    });
    doc.addEventListener('click', (e) => {
      if (!moreMenu.open) return;
      if (e.target.closest('#studioMoreMenu') || e.target.closest('#studioMoreBtn')) return;
      closeMoreMenu();
    });
    doc.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && moreMenu.open) {
        e.stopPropagation();
        closeMoreMenu();
        btn.focus();
      }
    }, true);
    window.addEventListener('resize', closeMoreMenu);
    doc.addEventListener('scroll', closeMoreMenu, true);
    doc.querySelectorAll('#viewSwitch .view-tab').forEach((tab) => {
      tab.addEventListener('click', closeMoreMenu);
    });
  }

  /* ---------------------------------------------------------
     启动
     --------------------------------------------------------- */
  function boot() {
    initNavGlider();
    bindViewTransitions();
    initSplitter();
    initProblemMotion();
    initPalette();
    initCodeStudio();
    initToolbarMenu();
    updateFocusButton();
    scheduleNavSync(40);
    window.setTimeout(animateWorkspace, 160);
  }

  if (doc.readyState === 'loading') {
    doc.addEventListener('DOMContentLoaded', boot, { once: true });
  } else {
    boot();
  }
})();
