/* Shared navigation and practice workspace. Loaded before app.js. */
const workspace = (() => {
  const el = id => document.getElementById(id);
  const main = document.querySelector('.layout .main');
  const body = document.body;
  const bank = el('problemBank');
  const pinned = matchMedia('(min-width: 1260px)');
  const single = matchMedia('(max-width: 940px)');
  const live = () => body.classList.contains('arena-live');
  function read(key) {
    try { return localStorage.getItem('oj.workspace.' + key); } catch { return null; }
  }
  function remember(key, value) {
    try { localStorage.setItem('oj.workspace.' + key, value); } catch { /* session only */ }
  }

  // The drawer only covers the practice area. Navigation remains available.
  let pin = (read('bank') ?? (innerWidth >= 1440 ? '1' : '0')) === '1';
  let drawer = false;
  function refreshBank() {
    if (live() || body.classList.contains('studio-focus')) drawer = false;
    const active = body.dataset.module === 'oj' && !body.classList.contains('studio-focus');
    const open = active && !live() && (pinned.matches ? pin : drawer);
    if (body.classList.contains('bank-open') !== open) body.classList.toggle('bank-open', open);
    el('bankToggle').setAttribute('aria-expanded', String(open));
    el('bankShade').hidden = !open || pinned.matches;
    main.inert = !el('bankShade').hidden;
  }
  function setBank(open) {
    if (pinned.matches) {
      pin = open;
      remember('bank', open ? '1' : '0');
    } else drawer = open;
    refreshBank();
    if (!open) {
      if (bank.contains(document.activeElement)) el('bankToggle').focus();
      return;
    }
    locate();
    el('searchInput').focus({ preventScroll: true });
  }
  function locate() {
    const active = bank.querySelector('.problem-item.active');
    if (!active) return;
    active.closest('.chapter-group').classList.add('open');
    active.closest('.chapter-group').querySelector('.chapter-head').setAttribute('aria-expanded','true');
    active.scrollIntoView({ block: 'nearest' });
  }
  function dismiss() {
    if (drawer) setBank(false);
  }
  el('bankToggle').onclick = () => setBank(!body.classList.contains('bank-open'));
  el('bankShade').onclick = el('bankClose').onclick = () => setBank(false);
  el('bankLocate').onclick = () => {
    if (!bank.querySelector('.problem-item.active')) {
      clearProblemFilters();
      renderSidebar();
    }
    locate();
  };
  pinned.addEventListener('change', () => { drawer = false; refreshBank(); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && drawer && !e.defaultPrevented && !e.isComposing &&
        (bank.contains(e.target) || e.target === body || e.target === el('bankToggle'))) dismiss();
  });
  new MutationObserver(refreshBank).observe(body, { attributes: true, attributeFilter: ['class'] });
  refreshBank();

  function view(name) {
    body.dataset.module = name;
    drawer = false;
    const tab = document.querySelector('#viewSwitch [data-view="' + name + '"]');
    el('moduleName').hidden = name === 'oj';
    el('moduleName').textContent = tab?.textContent.trim() || '';
    refreshBank();
    if (tab && tab.getClientRects().length) tab.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  }

  // Reuse the exact ordering produced by the active filter and sort.
  function sequence(ids, current) {
    const i = ids.indexOf(current);
    el('bankSize').textContent = ids.length + ' 道';
    el('problemPosition').textContent = i < 0 ? ids.length + ' 道' : (i + 1) + ' / ' + ids.length;
    for (const [button, step] of [['prevProblem', -1], ['nextProblem', 1]]) {
      const target = ids[i + step];
      const b = el(button);
      b.disabled = !target;
      b.title = target ? (i < 0 ? '首个匹配项' : b.getAttribute('aria-label')) + ' · ' + state.byId[target].title : '没有更多题目';
      b.onclick = target ? () => selectProblem(target) : null;
    }
  }
  el('sideList').addEventListener('keydown', e => {
    if (e.key === ' ' || e.key === 'Enter') {
      e.preventDefault();
      e.target.closest('[role="button"]')?.click();
    }
  });
  el('searchInput').addEventListener('keydown', e => {
    if (e.key === 'Enter' && !e.isComposing && !e.ctrlKey && !e.metaKey) bank.querySelector('.problem-item')?.click();
  });

  function pane(write) {
    main.dataset.pane = write ? 'write' : 'read';
    el('paneRead').setAttribute('aria-pressed', String(!write));
    el('paneWrite').setAttribute('aria-pressed', String(write));
    if (write && single.matches) requestAnimationFrame(() => refreshCodeEditor());
    if (!write) requestAnimationFrame(markSection);
  }
  el('paneRead').onclick = () => pane(false);
  el('paneWrite').onclick = () => pane(true);

  // Section shortcuts are derived from the actual statement, including fill-in tasks.
  const reader = el('reader');
  const sections = el('sectionLinks');
  let stops = [];
  function markSection() {
    const y = reader.getBoundingClientRect().top + 12;
    let current = 0;
    stops.forEach(({ node }, i) => { if (node.getBoundingClientRect().top <= y) current = i; });
    if (reader.scrollTop > 1 && reader.scrollHeight - reader.clientHeight - reader.scrollTop < 2)
      current = stops.length - 1;
    stops.forEach(({ button }, i) => {
      const location = i === current ? 'location' : 'false';
      if (button.getAttribute('aria-current') !== location) button.setAttribute('aria-current', location);
    });
  }
  reader.addEventListener('scroll', markSection, { passive: true });
  new ResizeObserver(markSection).observe(reader);
  function outline() {
    sections.replaceChildren();
    stops = [];
    function link(label, node) {
      if (!node) return;
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = label;
      button.onclick = () => {
        const top = node.getBoundingClientRect().top - reader.getBoundingClientRect().top + reader.scrollTop;
        reader.scrollTo({ top: Math.max(0, top - 10), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
      };
      sections.append(button);
      stops.push({ button, node });
    }
    link('题目', el('problemHead'));
    const titles = [...el('statement').querySelectorAll(':scope > h3')];
    for (const [label, pattern] of [['输入输出', /输入格式|输出格式|输入输出说明/], ['范围', /数据范围/]])
      link(label, titles.find(h => pattern.test(h.textContent)));
    link('样例', el('statement').querySelector('.io-block'));
    sections.hidden = stops.length < 2;
    reader.scrollTop = 0;
    markSection();
  }

  let dockMode = 'console';
  let lastDock = 'console';
  function dock(mode) {
    dockMode = mode;
    if (mode) lastDock = mode;
    const consoleOpen = mode === 'console';
    const results = mode === 'result';
    el('consoleBox').classList.toggle('hide', !consoleOpen);
    el('resultPanel').classList.toggle('expanded', results);
    el('btnSelf').textContent = consoleOpen ? '收起控制台' : '控制台';
    for (const id of ['btnSelf', 'consoleTab']) el(id).setAttribute('aria-expanded', String(consoleOpen));
    el('resultHead').setAttribute('aria-expanded', String(results));
    el('dockToggle').setAttribute('aria-expanded', String(!!mode));
    el('dockToggle').setAttribute('aria-label', mode ? '收起面板' : '展开面板');
  }
  el('consoleTab').onclick = () => dock(dockMode === 'console' ? '' : 'console');
  el('dockToggle').onclick = () => dock(dockMode ? '' : lastDock);
  new MutationObserver(() => {
    if (!el('debugBox').classList.contains('hide')) dock('');
  }).observe(el('debugBox'), { attributes: true, attributeFilter: ['class'] });

  function selected(p) {
    dismiss();
    pane(false);
    if (!live()) remember('problem', p.id);
    el('paneWrite').textContent = p.mode === 'fill' ? '答题' : '代码';
    outline();
    const pick = el('samplePick');
    const samples = p.samples || [];
    pick.replaceChildren(...samples.map((_, i) => new Option('样例 ' + (i + 1), i)));
    pick.hidden = samples.length < 2;
    el('btnFillSample').hidden = !samples.length;
    clearCheck();
    lastDock = 'console';
    dock(dockMode ? 'console' : '');
  }
  el('samplePick').onchange = e => useSample(Number(e.target.value));
  function clearCheck() {
    el('sampleCheck').hidden = true;
    el('sampleCheck').onclick = null;
  }
  // Retain custom stdin during navigation, without writing test data to disk.
  const inputs = new Map();
  function inputChanged() {
    clearCheck();
    if (!state.current || state.current.mode === 'fill') return;
    const value = el('selfInput').value;
    const id = state.current.id;
    inputs.delete(id);
    if (value.length <= 100000) inputs.set(id, value);
    if (inputs.size > 30) inputs.delete(inputs.keys().next().value);
    const sample = state.current.samples?.findIndex(s => s.in === value);
    if (sample >= 0) el('samplePick').value = String(sample);
  }
  function restoreInput(p) {
    return inputs.get(p.id) ?? p.samples?.[0]?.in ?? '';
  }
  function checkSample(p, input, actual) {
    clearCheck();
    const samples = p.samples || [];
    const index = samples.findIndex(s => s.in?.replace(/\r\n?/g, '\n') === input && typeof s.out === 'string');
    if (index < 0 || el('selfInput').value !== input) return;
    const expected = samples[index].out;
    const status = compareOutputs(expected, actual, 'judge').status;
    const check = el('sampleCheck');
    check.hidden = false;
    check.dataset.status = status;
    check.textContent = '样例 ' + (index + 1) + (status === 'same' ? ' 一致' : status === 'PE' ? ' 格式差异' : ' 有差异');
    check.title = '打开输出对比';
    check.onclick = () => openOutputComparison({ expected, actual });
  }

  return { view, sequence, pane, dock, selected, dismiss, clearCheck, checkSample, inputChanged, restoreInput, lastProblem: () => read('problem') };
})();
