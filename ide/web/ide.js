/* 黔灵 IDE 前端 —— 文件、编辑器、编译运行、AI 助教 */
(() => {
  'use strict';

  const $ = (id) => document.getElementById(id);
  const apiBase = '';
  let cfg = { theme: 'lin', font_size: 13, tab_size: 4, word_wrap: false, std: 'c++17', opt: 'O2', timeout: 5 };
  let tree = [];
  let recent = [];
  let current = null;          // { path, content, mtime }
  let dirty = false;
  let lastCompileErr = '';
  let running = false;
  let suggest = { open: false, items: [], index: 0, start: 0, end: 0 };
  let find = { matches: [], index: 0 };
  let welcomeEl = null;
  const collapsed = new Set();
  const history = [];          // AI messages

  /* ───────── 基础 ───────── */
  function esc(s) {
    return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }
  async function api(path, body) {
    const opt = body === undefined ? {} : {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body)
    };
    const res = await fetch(apiBase + path, opt);
    let data = null;
    try { data = await res.json(); } catch (_) { data = { error: '返回不是 JSON（HTTP ' + res.status + '）' }; }
    if (!res.ok) throw Object.assign(new Error((data && data.error) || ('HTTP ' + res.status)), { data, status: res.status });
    return data;
  }
  function readAsDataURL(file) {
    return new Promise((resolve, reject) => {
      const fr = new FileReader();
      fr.onload = () => resolve(String(fr.result || ''));
      fr.onerror = () => reject(new Error('读取文件失败'));
      fr.readAsDataURL(file);
    });
  }
  async function uploadFile(file) {
    if (file.size > 3 * 1024 * 1024) throw new Error(file.name + ' 超过 3 MB');
    const url = await readAsDataURL(file);
    const b64 = url.slice(url.indexOf(',') + 1);
    return api('/api/file/upload', { name: file.name, data: b64 });
  }
  let toastTimer = 0;
  function toast(msg) {
    const el = $('toast');
    el.textContent = msg; el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { el.hidden = true; }, 2200);
  }
  function fmtSize(n) {
    if (!n) return '0 B';
    if (n < 1024) return n + ' B';
    if (n < 1024 * 1024) return (n / 1024).toFixed(1) + ' KB';
    return (n / 1024 / 1024).toFixed(1) + ' MB';
  }
  function fmtTime(sec) {
    if (!sec) return '—';
    const d = new Date(sec * 1000);
    const p = (v) => String(v).padStart(2, '0');
    return p(d.getMonth() + 1) + '-' + p(d.getDate()) + ' ' + p(d.getHours()) + ':' + p(d.getMinutes());
  }
  function extOf(name) { const i = name.lastIndexOf('.'); return i < 0 ? '' : name.slice(i + 1).toLowerCase(); }

  /* ───────── 主题：与 OJ 同一套贵州皮肤 ───────── */
  const OJ_SKINS = [
    { id: 'lin', name: '林城晨雾', light: ['#0f9d6f', '#0e7490', '#c8352c'], dark: ['#2fbf8f', '#5eead4', '#fb7185'] },
    { id: 'jiaxiu', name: '甲秀夜月', light: ['#0d7a6a', '#3e8e93', '#a8322a'], dark: ['#37c39c', '#7fd1c1', '#e2726a'] },
    { id: 'shugu', name: '数谷蓝调', light: ['#0a66c2', '#0093ad', '#c8352c'], dark: ['#5b93ff', '#4dd0e1', '#fb7185'] },
    { id: 'dong', name: '侗乡蓝', light: ['#2b4a6f', '#4a6fa5', '#c8102e'], dark: ['#8fb6e0', '#a9c4e8', '#e0457b'] },
    { id: 'qingyan', name: '青岩古韵', light: ['#4f6a72', '#7a8a8f', '#a8322a'], dark: ['#9fb9c0', '#b9c8cc', '#d0746b'] },
    { id: 'yangming', name: '阳明心源', light: ['#6a4c93', '#7c8c6a', '#b03a2e'], dark: ['#a98fd6', '#b5c79a', '#e07a6a'] },
    { id: 'jiubamen', name: '九门夜灯', light: ['#8c6d46', '#9a7b1f', '#c8102e'], dark: ['#d8b06a', '#e8b100', '#f07167'] },
    { id: 'sanyu', name: '三叠纪之海', light: ['#2f6d63', '#3f7f96', '#c96f68'], dark: ['#5fb3a1', '#8fd0dd', '#e79a92'] },
    { id: 'yinghua', name: '樱花梯田', light: ['#c95f88', '#5f8c42', '#b8446f'], dark: ['#f2a0bd', '#a8cf7a', '#e88bb0'] },
  ];
  function hexRgb(h) {
    const v = h.replace('#', '');
    return [0, 2, 4].map((i) => parseInt(v.substr(i, 2), 16));
  }
  function mix(h1, h2, t) {
    const a = hexRgb(h1), b = hexRgb(h2);
    return '#' + a.map((v, i) => Math.round(v + (b[i] - v) * t).toString(16).padStart(2, '0')).join('');
  }
  function rgba(h, alpha) {
    const c = hexRgb(h);
    return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + alpha + ')';
  }
  function skinTokens(skin) {
    const a = skin.light[0], a2 = skin.dark[0], warm = skin.dark[2], cool = skin.dark[1];
    return {
      '--bg': mix('#f2eee6', a, .05),
      '--bg-2': mix('#e9e3d7', a, .08),
      '--panel': mix('#fbf8f0', a, .03),
      '--panel-2': mix('#fffdf8', a, .02),
      '--panel-3': mix('#f2ede2', a, .07),
      '--line': 'rgba(23,35,30,.10)',
      '--line-strong': 'rgba(23,35,30,.18)',
      '--text': '#17231e',
      '--text-2': '#41544a',
      '--muted': '#6e8178',
      '--accent': a,
      '--accent-2': a2,
      '--accent-soft': mix('#eef7f2', a, .18),
      '--amber': warm,
      '--danger': '#c8352c',
      '--code-bg': mix('#07130f', a, .10),
      '--code-fg': '#e4f1e9',
      '--caret': a2,
      '--sel': rgba(a2, .28),
      '--line-hl': rgba(a2, .10),
      '--gutter-bg': mix('#06100c', a, .08),
      '--gutter-fg': mix('#4a6559', a2, .30),
      '--tok-key': cool,
      '--tok-type': a2,
      '--tok-fn': '#f4dc9b',
      '--tok-str': '#f1b28a',
      '--tok-num': '#c7e3a8',
      '--tok-com': '#5f7b6b',
      '--tok-pre': '#c4a7ff',
      '--tok-op': '#b9cfc4',
      '--ai-bg': mix('#f7f2e7', a, .03),
      '--topbar-a': mix('#0a1f18', a, .14),
      '--topbar-b': mix('#081711', a, .10),
      '--topbar-line': rgba(a2, .16),
      '--topbar-ink': '#ecfaf3',
      '--topbar-sub': '#8aa99b',
      '--topbar-hover': rgba(a2, .12),
    };
  }
  function applyTheme(name) {
    const skin = OJ_SKINS.find((s) => s.id === name) || OJ_SKINS[0];
    const tokens = skinTokens(skin);
    for (const k in tokens) document.body.style.setProperty(k, tokens[k]);
    document.body.dataset.skin = skin.id;
    document.querySelectorAll('.theme-card').forEach((c) => {
      c.classList.toggle('active', c.dataset.skin === skin.id);
    });
    return skin;
  }
  function applyFont() {
    const fs = Math.min(24, Math.max(10, Number(cfg.font_size) || 13));
    document.documentElement.style.setProperty('--code-size', fs + 'px');
    document.documentElement.style.setProperty('--code-line', Math.round(fs * 1.615) + 'px');
    document.documentElement.style.setProperty('--tab-size', String(cfg.tab_size || 4));
    $('sbIndent').textContent = '空格 ' + (cfg.tab_size || 4);
  }
  function cycleTheme() {
    const idx = OJ_SKINS.findIndex((s) => s.id === cfg.theme);
    const next = OJ_SKINS[(idx + 1) % OJ_SKINS.length];
    applyTheme(next.id);
    cfg.theme = next.id;
    saveSettings({ theme: next.id }).catch(() => {});
    toast('主题：' + next.name);
  }

  /* ───────── 文件树 ───────── */
  async function loadFiles() {
    const data = await api('/api/files');
    tree = data.tree || [];
    recent = data.recent || [];
    $('wsPath').textContent = data.workspace || '';
    $('wsPath').title = data.workspace || '';
    renderTree();
    renderRecent();
    renderFileCards();
    if (!current) {
      const last = localStorage.getItem('gyide.lastFile') || '';
      const fallback = findFile(tree, 'hello.cpp') ? 'hello.cpp' : firstFile(tree);
      const target = last || fallback;
      if (target) {
        openFile(target, { silent: true }).catch(() => {
          if (fallback && target !== fallback) {
            openFile(fallback, { silent: true }).catch(() => showEmpty());
          } else {
            showEmpty();
          }
        });
      } else {
        showEmpty();
      }
    }
  }
  function findFile(list, path) {
    for (const n of list) {
      if (!n.dir && n.path === path) return n;
      if (n.dir && n.children) { const r = findFile(n.children, path); if (r) return r; }
    }
    return null;
  }
  function firstFile(list) {
    for (const n of list) {
      if (!n.dir) return n.path;
      if (n.dir && n.children) { const r = firstFile(n.children); if (r) return r; }
    }
    return '';
  }
  function renderTree() {
    const root = $('tree');
    root.innerHTML = '';
    if (!tree.length) {
      root.innerHTML = '<div class="recent-empty">空工作区，点右上 ＋ 新建文件</div>';
      return;
    }
    root.appendChild(buildTreeNodes(tree, 0));
  }
  function buildTreeNodes(list, depth) {
    const box = document.createElement('div');
    if (depth > 0) box.className = 'tree-children';
    for (const node of list) {
      const row = document.createElement('div');
      row.className = 'tree-node' + (node.dir ? ' dir' : '') + (!node.dir && current && current.path === node.path ? ' active' : '');
      row.title = node.path;
      const tw = document.createElement('span'); tw.className = 'tw';
      const nm = document.createElement('span'); nm.className = 'nm';
      nm.textContent = node.name;
      if (node.dir) {
        const isOpen = !collapsed.has(node.path);
        tw.textContent = isOpen ? '▾' : '▸';
        row.append(tw, nm);
        row.onclick = () => {
          if (collapsed.has(node.path)) collapsed.delete(node.path); else collapsed.add(node.path);
          renderTree();
        };
        box.appendChild(row);
        if (isOpen && node.children && node.children.length) {
          box.appendChild(buildTreeNodes(node.children, depth + 1));
        }
      } else {
        tw.textContent = '·';
        row.append(tw, nm);
        if (!dirty && current && current.path === node.path) {
          const d = document.createElement('span'); d.className = 'badge'; d.textContent = 'OPEN'; row.appendChild(d);
        }
        row.onclick = () => openFile(node.path).catch((e) => toast(e.message));
        box.appendChild(row);
      }
    }
    return box;
  }
  function renderRecent() {
    const box = $('recentList');
    box.innerHTML = '';
    if (!recent.length) { box.innerHTML = '<div class="recent-empty">还没有打开过文件</div>'; return; }
    for (const p of recent.slice(0, 8)) {
      const b = document.createElement('button');
      b.className = 'recent-item'; b.textContent = p; b.title = p;
      b.onclick = () => openFile(p).catch((e) => toast(e.message));
      box.appendChild(b);
    }
  }
  function collectFiles(list, out = []) {
    for (const n of list) {
      if (n.dir) collectFiles(n.children || [], out);
      else out.push(n);
    }
    return out;
  }
  function countDirs(list) {
    let n = 0;
    for (const x of list) if (x.dir) { n += 1 + countDirs(x.children || []); }
    return n;
  }

  const TEMPLATES = [
    {
      id: 'aplusb', file: 'aplusb.cpp', tag: 'A+B', name: 'A+B Problem',
      desc: '最基础的输入输出，第一次运行先拿它验证环境。',
      code: ['// A+B Problem —— 验证编译环境是否就绪', '#include <cstdio>', '',
        'int main() {', '    int a, b;', '    scanf("%d %d", &a, &b);',
        '    printf("%d\\n", a + b);', '    return 0;', '}', ''].join('\n'),
    },
    {
      id: 'fastio', file: 'fastio.cpp', tag: 'IO', name: '快读 + 大数据求和',
      desc: 'getchar 手写快读，n 个数求和的稳妥写法。',
      code: ['// 快读模板：n 个数求和（数据量大也不虚）', '#include <cstdio>', '',
        'static char buf[1 << 20];', '',
        'inline int readInt() {', '    int x = 0, f = 1, c = getchar();',
        "    while (c < '0' || c > '9') { if (c == '-') f = -1; c = getchar(); }",
        "    while (c >= '0' && c <= '9') { x = x * 10 + (c - '0'); c = getchar(); }",
        '    return x * f;', '}', '',
        'int main() {', '    int n = readInt();', '    long long sum = 0;',
        '    for (int i = 0; i < n; i++) sum += readInt();',
        '    printf("%lld\\n", sum);', '    return 0;', '}', ''].join('\n'),
    },
    {
      id: 'sort', file: 'sort_unique.cpp', tag: 'STL', name: '排序 + 去重',
      desc: 'sort + unique，输入 n 个数输出升序去重结果。',
      code: ['// 排序 + 去重：输入 n 个数，输出去重后的升序序列', '#include <bits/stdc++.h>',
        'using namespace std;', '',
        'int main() {', '    int n;', '    if (scanf("%d", &n) != 1) return 0;',
        '    vector<int> a(n);', '    for (int &x : a) scanf("%d", &x);',
        '    sort(a.begin(), a.end());',
        '    a.erase(unique(a.begin(), a.end()), a.end());',
        '    for (size_t i = 0; i < a.size(); i++)',
        "        printf(\"%d%c\", a[i], i + 1 == a.size() ? '\\n' : ' ');",
        '    return 0;', '}', ''].join('\n'),
    },
    {
      id: 'bfs', file: 'bfs.cpp', tag: 'BFS', name: '邻接表 + BFS',
      desc: '无权图最短路，输出 1 号点到每个点的边数。',
      code: ['// 邻接表 + BFS：求 1 号点到各点的最短边数', '#include <bits/stdc++.h>',
        'using namespace std;', '',
        'int main() {', '    int n, m;', '    scanf("%d %d", &n, &m);',
        '    vector<vector<int>> g(n + 1);',
        '    for (int i = 0; i < m; i++) {',
        '        int u, v; scanf("%d %d", &u, &v);',
        '        g[u].push_back(v); g[v].push_back(u);', '    }',
        '    vector<int> d(n + 1, -1);', '    queue<int> q;',
        '    d[1] = 0; q.push(1);',
        '    while (!q.empty()) {', '        int u = q.front(); q.pop();',
        '        for (int v : g[u]) if (d[v] == -1) { d[v] = d[u] + 1; q.push(v); }',
        '    }',
        '    for (int i = 1; i <= n; i++) printf("%d%c", d[i], i == n ? \'\\n\' : \' \');',
        '    return 0;', '}', ''].join('\n'),
    },
    {
      id: 'knapsack', file: 'knapsack.cpp', tag: 'DP', name: '01 背包',
      desc: '滚动数组写法，n 件物品、容量 W 的最大价值。',
      code: ['// 01 背包：n 件物品，容量 W，求最大价值', '#include <bits/stdc++.h>',
        'using namespace std;', '',
        'int main() {', '    int n, W;', '    scanf("%d %d", &n, &W);',
        '    vector<int> w(n), v(n);',
        '    for (int i = 0; i < n; i++) scanf("%d %d", &w[i], &v[i]);',
        '    vector<long long> dp(W + 1, 0);',
        '    for (int i = 0; i < n; i++)',
        '        for (int j = W; j >= w[i]; j--)',
        '            dp[j] = max(dp[j], dp[j - w[i]] + v[i]);',
        '    printf("%lld\\n", dp[W]);', '    return 0;', '}', ''].join('\n'),
    },
    {
      id: 'dijkstra', file: 'dijkstra.cpp', tag: 'SP', name: '最短路 dijkstra',
      desc: '堆优化版本，非负边权图单源最短路。',
      code: ['// 最短路：堆优化 dijkstra（边权非负）', '#include <bits/stdc++.h>',
        'using namespace std;', '',
        'int main() {', '    int n, m, s;', '    scanf("%d %d %d", &n, &m, &s);',
        '    vector<vector<pair<int, int>>> g(n + 1);',
        '    for (int i = 0; i < m; i++) {',
        '        int u, v, w; scanf("%d %d %d", &u, &v, &w);',
        '        g[u].push_back({v, w});', '    }',
        '    const long long INF = 1e18;',
        '    vector<long long> d(n + 1, INF);', '    vector<int> done(n + 1, 0);',
        '    d[s] = 0;',
        '    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;',
        '    pq.push({0, s});',
        '    while (!pq.empty()) {', '        auto [du, u] = pq.top(); pq.pop();',
        '        if (done[u]) continue;', '        done[u] = 1;',
        '        for (auto [v, w] : g[u]) if (d[v] > du + w) { d[v] = du + w; pq.push({d[v], v}); }',
        '    }',
        '    for (int i = 1; i <= n; i++) printf("%lld%c", d[i] == INF ? -1 : d[i], i == n ? \'\\n\' : \' \');',
        '    return 0;', '}', ''].join('\n'),
    },
  ];

  function renderTplCards() {
    const box = $('tplGrid');
    if (!box) return;
    box.innerHTML = '';
    for (const t of TEMPLATES) {
      const b = document.createElement('button');
      b.className = 'tpl-card';
      b.title = '生成 ' + t.file;
      b.innerHTML = '<span class="tpl-badge">' + esc(t.tag) + '</span><span class="tpl-text"><b>' +
        esc(t.name) + '</b><span>' + esc(t.desc) + '</span><em>' + esc(t.file) + '</em></span>';
      b.onclick = () => createFromTpl(t);
      box.appendChild(b);
    }
  }

  async function createFromTpl(t) {
    let path = t.file;
    for (let i = 1; i < 40; i++) {
      try {
        const r = await api('/api/file/create', { path, content: t.code });
        await loadFiles();
        switchView('editor');
        await openFile(r.path);
        toast('已生成 ' + r.path);
        return;
      } catch (e) {
        if (e.status === 409) {
          path = t.file.replace(/(\.[a-z]+)$/i, '-' + i + '$1');
          continue;
        }
        toast('生成失败：' + e.message);
        return;
      }
    }
    toast('同名文件太多了，先清理一下工作区');
  }
  function renderFileCards() {
    const grid = $('filesGrid');
    grid.innerHTML = '';
    const files = collectFiles(tree);
    $('filesEmpty').hidden = files.length > 0;
    let total = 0;
    for (const f of files) total += (f.size || 0);
    const wsName = ($('wsPath').textContent || '').split(/[\\/]/).filter(Boolean).pop() || 'workspace';
    $('statFiles').textContent = files.length;
    $('statDirs').textContent = countDirs(tree);
    $('statSize').textContent = fmtSize(total);
    $('statWs').textContent = wsName;
    $('statWs').title = $('wsPath').textContent || '';
    $('filesCount').textContent = files.length + ' 个';
    for (const f of files) {
      const card = document.createElement('div');
      card.className = 'fcard';
      const type = extOf(f.name).toUpperCase() || 'TXT';
      card.innerHTML =
        '<div class="fc-top"><span class="fc-ico' + (type === 'PY' ? ' py' : '') + '">' + esc(type) + '</span>' +
        '<span class="fc-name">' + esc(f.name) + '</span></div>' +
        '<div class="fc-path">' + esc(f.path) + '</div>' +
        '<div class="fc-meta"><span>' + fmtSize(f.size) + '</span><span>' + fmtTime(f.mtime) + '</span></div>' +
        '<div class="fc-actions"><button class="fc-act" data-act="rename" title="重命名">✎</button>' +
        '<button class="fc-act" data-act="delete" title="删除">🗑</button></div>';
      card.onclick = (e) => {
        if (e.target.closest('.fc-act')) return;
        switchView('editor');
        openFile(f.path).catch((err) => toast(err.message));
      };
      card.querySelectorAll('.fc-act').forEach((btn) => {
        btn.onclick = (e) => {
          e.stopPropagation();
          const act = btn.dataset.act;
          if (act === 'rename') renameFile(f.path);
          else deleteFile(f.path);
        };
      });
      grid.appendChild(card);
    }
  }

  /* ───────── 开关视图 ───────── */
  function switchView(name) {
    document.querySelectorAll('.view-tab').forEach((b) => b.classList.toggle('active', b.dataset.view === name));
    $('editorView').classList.toggle('active', name === 'editor');
    $('filesView').classList.toggle('active', name === 'files');
    if (name === 'files') renderFileCards();
    else setTimeout(() => { syncEditorScroll(); updateActiveLine(); }, 30);
  }

  /* ───────── 编辑器 ───────── */
  function braceDelta(line) {
    let open = 0, close = 0, quote = '';
    for (let i = 0; i < line.length; i++) {
      const c = line[i];
      if (quote) {
        if (c === '\\') { i++; continue; }
        if (c === quote) quote = '';
        continue;
      }
      if (c === '"' || c === "'") { quote = c; continue; }
      if (c === '/' && line[i + 1] === '/') break;
      if (c === '{') open++;
      else if (c === '}') close++;
    }
    return { open, close };
    }
  function reindent() {
    const code = $('code');
    const unit = ' '.repeat(cfg.tab_size || 4);
    const lines = code.value.split('\n');
    let level = 0;
    const out = [];
    for (const raw of lines) {
      const text = raw.trim();
      if (!text) { out.push(''); continue; }
      const d = braceDelta(text);
      const leadingClose = text.startsWith('}') ? d.close : 0;
      const lv = Math.max(0, level - leadingClose);
      out.push(unit.repeat(lv) + text);
      level = Math.max(0, level + d.open - d.close);
    }
    const caretLine = code.value.slice(0, code.selectionStart).split('\n').length - 1;
    code.value = out.join('\n');
    const pos = out.slice(0, caretLine).join('\n').length + (caretLine > 0 ? 1 : 0);
    code.setSelectionRange(Math.min(pos, code.value.length), Math.min(pos, code.value.length));
    dirty = true;
    $('fileDirty').hidden = false;
    refreshEditor();
    syncEditorScroll();
  }
  const CPP_KEY = new Set(('alignas alignof and and_eq asm auto bitand bitor break case catch class compl concept const consteval constexpr constinit const_cast continue co_await co_return co_yield decltype default delete do dynamic_cast else enum explicit export extern false for friend goto if inline mutable namespace new noexcept not not_eq nullptr operator or or_eq private protected public register reinterpret_cast requires return sizeof static static_assert static_cast struct switch template this thread_local throw true try typedef typeid typename union using virtual volatile while xor xor_eq').split(' '));
  const CPP_TYPE = new Set(('bool char char8_t char16_t char32_t double float int long short signed unsigned void wchar_t size_t int8_t int16_t int32_t int64_t uint8_t uint16_t uint32_t uint64_t string vector map set pair queue stack deque priority_queue unordered_map unordered_set multimap multiset array list bitset iterator istream ostream ifstream ofstream stringstream auto ptrdiff_t').split(' '));

  function tok(cls, text) { return '<span class="tok-' + cls + '">' + esc(text) + '</span>'; }
  function highlightCpp(src) {
    const out = [];
    let i = 0, n = src.length;
    let lastClass = '';
    const pushPlain = (t) => { if (!t) return; out.push(esc(t)); };
    while (i < n) {
      const c = src[i];
      const c2 = src[i + 1];
      if (c === '/' && c2 === '/') {
        let j = src.indexOf('\n', i); if (j < 0) j = n;
        out.push(tok('com', src.slice(i, j))); i = j; continue;
      }
      if (c === '/' && c2 === '*') {
        let j = src.indexOf('*/', i + 2); j = j < 0 ? n : j + 2;
        out.push(tok('com', src.slice(i, j))); i = j; continue;
      }
      if (c === '#') {
        let j = src.indexOf('\n', i); if (j < 0) j = n;
        out.push(tok('pre', src.slice(i, j))); i = j; continue;
      }
      if (c === '"' || c === "'") {
        const q = c; let j = i + 1;
        while (j < n) {
          if (src[j] === '\\') { j += 2; continue; }
          if (src[j] === q) { j++; break; }
          if (src[j] === '\n') break;
          j++;
        }
        out.push(tok('str', src.slice(i, j))); i = j; continue;
      }
      if (/\d/.test(c)) {
        let j = i;
        if (c === '0' && /[xXbB]/.test(c2 || '')) {
          j += 2; while (j < n && /[0-9a-fA-F]/.test(src[j])) j++;
        } else {
          while (j < n && /[0-9.]/.test(src[j])) j++;
          if (/[eE]/.test(src[j] || '') && /[0-9+-]/.test(src[j + 1] || '')) { j += 2; while (j < n && /\d/.test(src[j])) j++; }
          while (j < n && /[uUlLfF]/.test(src[j])) j++;
        }
        out.push(tok('num', src.slice(i, j))); i = j; continue;
      }
      if (/[A-Za-z_]/.test(c)) {
        let j = i;
        while (j < n && /[A-Za-z0-9_]/.test(src[j])) j++;
        const word = src.slice(i, j);
        if (CPP_KEY.has(word)) out.push(tok('key', word));
        else if (CPP_TYPE.has(word)) out.push(tok('type', word));
        else if (src.slice(Math.max(0, i - 2), i) === '::') out.push(tok('std', word));
        else {
          let k = j; while (k < n && (src[k] === ' ' || src[k] === '\t')) k++;
          if (src[k] === '(') out.push(tok('fn', word)); else pushPlain(word);
        }
        i = j; continue;
      }
      if ('+-*/%=<>!&|^~?:'.includes(c)) { out.push(tok('op', c)); i++; continue; }
      if ('(){}[];,.#'.includes(c)) { out.push(tok('punc', c)); i++; continue; }
      let j = i;
      while (j < n && !/[A-Za-z0-9_+\-*/%=<>!&|^~?:(){}[\];,.#"'\/]/.test(src[j])) j++;
      if (j === i) j = i + 1;
      pushPlain(src.slice(i, j)); i = j;
    }
    return out.join('');
  }

  function refreshEditor() {
    const code = $('code');
    const inner = $('codeHighlightInner');
    inner.innerHTML = highlightCpp(code.value) + (code.value.endsWith('\n') ? '\n' : '');
    updateGutter();
    syncEditorScroll();
    updateActiveLine();
    updateStatus();
  }
  function updateGutter() {
    const code = $('code');
    const lines = code.value.split('\n').length;
    const gut = $('gutter');
    let text = '';
    for (let i = 1; i <= lines; i++) text += i + '\n';
    gut.textContent = text;
    gut.style.height = 'auto';
  }
  function syncEditorScroll() {
    const code = $('code');
    $('gutter').scrollTop = code.scrollTop;
    $('codeHighlight').scrollTop = code.scrollTop;
    $('codeHighlight').scrollLeft = code.scrollLeft;
  }
  function metrics() {
    const code = $('code');
    const cs = getComputedStyle(code);
    const line = parseFloat(cs.lineHeight) || 21;
    const pad = parseFloat(cs.paddingTop) || 12;
    const left = parseFloat(cs.paddingLeft) || 16;
    return { line, pad, left };
  }
  function updateActiveLine() {
    const code = $('code');
    const el = $('codeActiveLine');
    if (!el) return;
    const before = code.value.slice(0, code.selectionStart || 0);
    const idx = before.split('\n').length - 1;
    const m = metrics();
    const top = m.pad + idx * m.line - code.scrollTop;
    if (top < -m.line || top > code.clientHeight) { el.style.opacity = '0'; return; }
    el.style.top = Math.max(0, top) + 'px';
    el.style.height = m.line + 'px';
    el.style.opacity = '1';
  }
  function updateStatus() {
    const code = $('code');
    if (!current) { $('sbPos').textContent = 'Ln 1, Col 1'; $('sbChars').textContent = '0 字符'; $('sbLines').textContent = '0 行'; return; }
    const pos = code.selectionStart || 0;
    const before = code.value.slice(0, pos);
    const line = before.split('\n').length;
    const col = pos - (before.lastIndexOf('\n') + 1) + 1;
    $('sbPos').textContent = 'Ln ' + line + ', Col ' + col;
    $('sbChars').textContent = code.value.length + ' 字符';
    $('sbLines').textContent = code.value.split('\n').length + ' 行';
    const type = current ? extOf(current.path).toUpperCase() : 'CPP';
    $('sbLang').textContent = type === 'PY' ? 'Python' : ('C++ · ' + (cfg.std || 'c++17'));
    $('sbServer').className = 'sb-server ok';
    $('sbServer').innerHTML = '<i></i>本地';
  }
  function setDirty(v) {
    dirty = v;
    $('fileDirty').hidden = !v;
    if (current) {
      const active = document.querySelector('.tree-node.active');
      if (active && !active.querySelector('.dirty-dot') && v) {
        const d = document.createElement('span'); d.className = 'dirty-dot'; active.appendChild(d);
      }
    }
  }
  function showEmpty() {
    current = null; dirty = false;
    $('editorEmpty').classList.remove('hidden');
    $('fileName').textContent = '未打开文件';
    $('fileType').textContent = '—';
    $('crumbFile').textContent = '未打开文件';
    $('crumbFile').title = '';
    $('crumbRoot').textContent = 'workspace';
    $('extBadge').hidden = true;
    $('code').value = '';
    $('codeHighlightInner').innerHTML = '';
    $('gutter').textContent = '1';
    $('fileDirty').hidden = true;
    updateStatus();
  }
  function langOf(path) { return extOf(path) === 'py' ? 'py' : 'cpp'; }

  async function openFile(path, opt = {}) {
    if (!path) return;
    const norm = path.replace(/\\/g, '/');
    if (dirty && current) {
      if (opt.silent) { /* 启动时忽略 */ }
      else if (!confirm('「' + current.path + '」还有未保存的修改，放弃吗？')) return;
    }
    const data = await api('/api/file/read?path=' + encodeURIComponent(norm));
    current = { path: data.path, content: data.content, mtime: data.mtime, external: !!data.external };
    dirty = false;
    $('fileName').textContent = norm.split('/').pop();
    $('fileType').textContent = (extOf(norm) || 'txt').toUpperCase();
    $('crumbRoot').textContent = data.external ? '本地磁盘' : 'workspace';
    $('crumbFile').textContent = norm;
    $('crumbFile').title = norm;
    $('extBadge').hidden = !data.external;
    $('editorEmpty').classList.add('hidden');
    $('code').value = data.content;
    $('fileDirty').hidden = true;
    localStorage.setItem('gyide.lastFile', norm);
    refreshEditor();
    $('code').scrollTop = 0; $('code').scrollLeft = 0;
    syncEditorScroll();
    renderTree(); renderRecent();
    setTimeout(() => $('code').focus(), 40);
    hideSuggest();
  }

  async function openLocalFile() {
    try {
      const r = await api('/api/dialog/file', {});
      const picked = (r && r.path) ? r.path : '';
      if (!picked) return;
      await openFile(picked);
      switchView('editor');
      toast('已打开 · ' + picked.replace(/\\/g, '/').split('/').pop());
    } catch (e) { toast('打开失败：' + e.message); }
  }

  async function saveFile(silent) {
    if (!current) { toast('先打开或新建一个文件'); return false; }
    try {
      await api('/api/file/write', { path: current.path, content: $('code').value });
      current.content = $('code').value;
      current.mtime = Math.floor(Date.now() / 1000);
      setDirty(false);
      renderTree();
      if (!silent) toast('已保存 · ' + current.path);
      return true;
    } catch (e) {
      toast('保存失败：' + e.message);
      return false;
    }
  }

  async function newFile(prefill) {
    const name = await ask({ title: '新建文件', label: '相对工作区的文件名', hint: '例如 main.cpp 或 day1/a.cpp', value: prefill || 'untitled.cpp', ok: '创建' });
    if (!name) return;
    try {
      const data = await api('/api/file/create', {
        path: name,
        content: '// ' + name + '\n#include <cstdio>\n\nint main() {\n    \n    return 0;\n}\n'
      });
      await loadFiles();
      await openFile(data.path);
      toast('已创建 ' + data.path);
    } catch (e) { toast(e.message); }
  }
  async function newFolder() {
    const name = await ask({ title: '新建文件夹', label: '相对工作区的目录', hint: '例如 day2 / 模板', value: '', ok: '创建' });
    if (!name) return;
    try { await api('/api/file/mkdir', { path: name }); await loadFiles(); toast('目录已创建'); }
    catch (e) { toast(e.message); }
  }
  async function renameFile(path) {
    const base = path.split('/').pop();
    const val = await ask({ title: '重命名', label: '新路径', hint: '可移动到子目录，例如 arch/' + base, value: path, ok: '重命名' });
    if (!val || val === path) return;
    try {
      await api('/api/file/rename', { path, new_path: val });
      const wasCurrent = current && current.path === path;
      lastCompileErr = '';
      await loadFiles();
      if (wasCurrent) {
        current = { path: val, content: $('code').value };
        $('fileName').textContent = val.split('/').pop();
        $('crumbFile').textContent = val;
        localStorage.setItem('gyide.lastFile', val);
      }
      toast('已重命名');
    } catch (e) { toast(e.message); }
  }
  async function deleteFile(path) {
    if (!confirm('删除「' + path + '」？该操作不可撤销。')) return;
    try {
      await api('/api/file/delete', { path });
      if (current && current.path === path) showEmpty();
      await loadFiles();
      toast('已删除');
    } catch (e) { toast(e.message); }
  }

  /* ───────── 输入处理：缩进 / 配对 / 补全 ───────── */
  function indentUnit() { return ' '.repeat(cfg.tab_size || 4); }
  function lineStartPos(code, pos) { return code.value.lastIndexOf('\n', pos - 1) + 1; }

  function handleKeydown(e) {
    const code = $('code');
    if (e.isComposing) return;
    if (suggest.open) {
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        const n = suggest.items.length;
        suggest.index = (suggest.index + (e.key === 'ArrowDown' ? 1 : n - 1)) % n;
        renderSuggest();
        return;
      }
      if (e.key === 'Tab') {
        e.preventDefault();
        acceptSuggest();
        return;
      }
      if (e.key === 'Enter' || e.key === ' ') { hideSuggest(); }
      if (e.key === 'Escape') { e.preventDefault(); hideSuggest(); return; }
    }
    const mod = e.ctrlKey || e.metaKey;
    if (mod && e.key.toLowerCase() === 's') { e.preventDefault(); saveFile(); return; }
    if (mod && e.key === 'Enter') { e.preventDefault(); runCode(false); return; }
    if (mod && e.key.toLowerCase() === 'f') { e.preventDefault(); openFind(); return; }
    if (mod && e.key.toLowerCase() === 'n') { e.preventDefault(); newFile(); return; }
    if (mod && e.key.toLowerCase() === 'b') { e.preventDefault(); runCode(true); return; }

    if (e.key === 'Tab') {
      e.preventDefault();
      const start = code.selectionStart, end = code.selectionEnd;
      if (start === end) {
        insertText(indentUnit());
      } else {
        const sel = code.value.slice(start, end);
        const blockStart = lineStartPos(code, start);
        const blockEnd = end;
        const block = code.value.slice(blockStart, blockEnd);
        const replaced = e.shiftKey
          ? block.replace(new RegExp('^' + indentUnit(), 'gm'), '').replace(new RegExp('^' + indentUnit(), 'gm'), '')
          : block.replace(/^/gm, indentUnit());
        code.setSelectionRange(blockStart, blockEnd);
        insertText(replaced, blockStart, blockEnd);
        code.setSelectionRange(blockStart, blockStart + replaced.length);
      }
      return;
    }
    if (e.key === '}' ) {
      const start = code.selectionStart;
      if (start === code.selectionEnd) {
        const ls = lineStartPos(code, start);
        const prefix = code.value.slice(ls, start);
        if (/^\s*$/.test(prefix) && prefix.length >= (cfg.tab_size || 4)) {
          e.preventDefault();
          const removed = prefix.slice(0, prefix.length - (cfg.tab_size || 4));
          code.setSelectionRange(ls, start);
          insertText(removed + '}', ls, start);
          code.setSelectionRange(ls + removed.length + 1, ls + removed.length + 1);
          return;
        }
      }
    }
    if (e.key === 'Enter') {
      const start = code.selectionStart;
      const value = code.value;
      const ls = lineStartPos(code, start);
      const curLine = value.slice(ls, start);
      const indent = (curLine.match(/^\s*/) || [''])[0];
      const trimmed = curLine.trimEnd();
      const nextLine = value.slice(start).split('\n')[0];
      let newIndent = indent;
      if (trimmed.endsWith('{') || trimmed.endsWith('(')) newIndent = indent + indentUnit();
      if (/^\s*}/.test(nextLine)) {
        if (trimmed.endsWith('{')) {
          e.preventDefault();
          insertText('\n' + newIndent + '\n' + indent);
          const pos = start + 1 + newIndent.length;
          code.setSelectionRange(pos, pos);
          updateAfterInput();
          return;
        }
        newIndent = indent;
      }
      e.preventDefault();
      insertText('\n' + newIndent);
      return;
    }
    if ('([{'.includes(e.key)) {
      const start = code.selectionStart, end = code.selectionEnd;
      const pair = { '(': ')', '[': ']', '{': '}' }[e.key];
      if (start !== end) {
        e.preventDefault();
        const sel = code.value.slice(start, end);
        insertText(e.key + sel + pair, start, end);
        code.setSelectionRange(start + 1, start + 1 + sel.length);
        return;
      }
      if (code.value[start] !== pair) {
        e.preventDefault();
        insertText(e.key + pair);
        code.setSelectionRange(start + 1, start + 1);
        return;
      }
    }
    if (')]}'.includes(e.key)) {
      const start = code.selectionStart;
      if (start === code.selectionEnd && code.value[start] === e.key) {
        e.preventDefault();
        code.setSelectionRange(start + 1, start + 1);
        updateStatus(); updateActiveLine();
        return;
      }
    }
    if (e.key === '"' || e.key === "'") {
      const start = code.selectionStart, end = code.selectionEnd;
      if (start !== end) {
        e.preventDefault();
        const sel = code.value.slice(start, end);
        insertText(e.key + sel + e.key, start, end);
        code.setSelectionRange(start + 1, start + 1 + sel.length);
        return;
      }
      if (code.value[start] === e.key) {
        e.preventDefault();
        code.setSelectionRange(start + 1, start + 1);
        return;
      }
    }
    if (e.key === 'Backspace') {
      const start = code.selectionStart;
      if (start === code.selectionEnd && start > 0) {
        const a = code.value[start - 1], b = code.value[start];
        const pairs = { '(': ')', '[': ']', '{': '}', '"': '"', "'": "'" };
        if (pairs[a] && b === pairs[a]) {
          e.preventDefault();
          code.setSelectionRange(start - 1, start + 1);
          insertText('');
          return;
        }
      }
    }
  }

  function insertText(text, startOverride, endOverride) {
    const code = $('code');
    const start = startOverride === undefined ? code.selectionStart : startOverride;
    const end = endOverride === undefined ? code.selectionEnd : endOverride;
    if (start === null) return;
    code.value = code.value.slice(0, start) + text + code.value.slice(end);
    const caret = start + text.length;
    code.setSelectionRange(caret, caret);
    updateAfterInput();
  }
  function updateAfterInput() {
    setDirty(true);
    refreshEditor();
    updateSuggest(false);
  }

  function handleInput() {
    setDirty(true);
    refreshEditor();
    clearTimeout(handleInput._t);
    handleInput._t = setTimeout(() => updateSuggest(false), 40);
  }

  /* ───────── 补全 ───────── */
  const KEYWORDS_SUG = ['if', 'else', 'for', 'while', 'do', 'switch', 'case', 'break', 'continue', 'return', 'struct', 'class', 'template', 'typename', 'using', 'namespace', 'const', 'static', 'inline', 'auto', 'void', 'int', 'long', 'double', 'float', 'char', 'bool', 'true', 'false', 'nullptr', 'new', 'delete', 'sizeof', 'typedef', 'public', 'private', 'protected', 'virtual', 'override', 'const_cast', 'static_cast'];
  const STL_SUG = ['vector', 'string', 'map', 'set', 'queue', 'stack', 'deque', 'pair', 'priority_queue', 'unordered_map', 'unordered_set', 'sort', 'reverse', 'lower_bound', 'upper_bound', 'unique', 'printf', 'scanf', 'cout', 'cin', 'endl', 'size', 'push_back', 'pop_back', 'emplace_back', 'begin', 'end', 'first', 'second', 'min', 'max', 'abs', 'swap', 'memset', 'memcpy', 'INT_MAX', 'INT_MIN', 'LLONG_MAX', 'accumulate'];
  const SNIPPETS = [
    { label: 'fori', detail: '下标循环', text: 'for (int i = 0; i < n; i++) {\n    \n}' },
    { label: 'forr', detail: '逆序循环', text: 'for (int i = n - 1; i >= 0; i--) {\n    \n}' },
    { label: 'foreach', detail: '范围循环', text: 'for (auto &x : v) {\n    \n}' },
    { label: 'if', detail: '条件', text: 'if (cond) {\n    \n}' },
    { label: 'while', detail: '循环', text: 'while (cond) {\n    \n}' },
    { label: 'main', detail: '主函数', text: 'int main() {\n    \n    return 0;\n}' },
    { label: 'fastio', detail: '快速读入', text: 'static char buf[1 << 20];\nint readInt() {\n    int x = 0; char c = getchar();\n    while (c < \'0\' || c > \'9\') c = getchar();\n    while (c >= \'0\' && c <= \'9\') { x = x * 10 + (c - \'0\'); c = getchar(); }\n    return x;\n}' },
  ];
  function suggestContext() {
    const code = $('code');
    const pos = code.selectionStart;
    if (pos !== code.selectionEnd) return null;
    const before = code.value.slice(0, pos);
    const lineStart = before.lastIndexOf('\n') + 1;
    const lineText = before.slice(lineStart);
    if (lineText.includes('//')) return null;
    if ((lineText.match(/"/g) || []).length % 2 === 1) return null;
    const m = lineText.match(/[A-Za-z_][A-Za-z0-9_]*$/);
    if (!m) return null;
    return { word: m[0], start: pos - m[0].length, end: pos };
  }
  function updateSuggest(force) {
    const ctx = suggestContext();
    if (!ctx || ctx.word.length < 1) { hideSuggest(); return; }
    const w = ctx.word.toLowerCase();
    const pool = [];
    KEYWORDS_SUG.forEach((k) => { if (k.toLowerCase().startsWith(w)) pool.push({ label: k, detail: '关键字', kind: 'K' }); });
    STL_SUG.forEach((k) => { if (k.toLowerCase().startsWith(w)) pool.push({ label: k, detail: 'std / 库', kind: 'S' }); });
    SNIPPETS.forEach((k) => { if (k.label.startsWith(w)) pool.push({ label: k.label, detail: k.detail, kind: 'ƒ', snippet: k.text }); });
    const items = pool.slice(0, 8);
    if (!items.length) { hideSuggest(); return; }
    suggest.open = true; suggest.items = items; suggest.index = 0; suggest.start = ctx.start; suggest.end = ctx.end;
    renderSuggest();
  }
  function renderSuggest() {
    const box = $('suggest');
    if (!suggest.open) { box.hidden = true; return; }
    box.innerHTML = '<div class="suggest-head">补全建议 · ↑↓ 选择 · Tab 插入</div>' +
      suggest.items.map((it, i) =>
        '<div class="suggest-item' + (i === suggest.index ? ' active' : '') + '" data-i="' + i + '">' +
        '<span class="sg-ico">' + esc(it.kind) + '</span><span class="sg-label">' + esc(it.label) + '</span>' +
        '<span class="sg-detail">' + esc(it.detail) + '</span></div>').join('');
    const code = $('code');
    const pos = code.selectionStart;
    const m = metrics();
    const before = code.value.slice(0, pos);
    const ls = before.lastIndexOf('\n') + 1;
    const lineText = before.slice(ls);
    const rect = code.getBoundingClientRect();
    const probe = document.createElement('div');
    const cs = getComputedStyle(code);
    probe.style.cssText = 'position:fixed;left:-9999px;top:0;visibility:hidden;margin:0;border:0;padding:0;white-space:pre;' +
      'font-family:' + cs.fontFamily + ';font-size:' + cs.fontSize + ';font-weight:' + cs.fontWeight +
      ';letter-spacing:' + cs.letterSpacing + ';line-height:' + cs.lineHeight + ';tab-size:' + cs.tabSize +
      ';text-rendering:' + cs.textRendering + ';font-kerning:' + cs.fontKerning + ';font-variant-ligatures:' + cs.fontVariantLigatures;
    probe.textContent = lineText;
    document.body.appendChild(probe);
    const w = probe.getBoundingClientRect().width;
    probe.remove();
    let x = rect.left + m.left + w - code.scrollLeft;
    let y = rect.top + m.pad + (before.split('\n').length - 1) * m.line + m.line - code.scrollTop;
    const ww = 300;
    if (x + ww > window.innerWidth - 10) x = window.innerWidth - ww - 10;
    if (x < 8) x = 8;
    if (y + 240 > window.innerHeight - 8) {
      y = rect.top + m.pad + (before.split('\n').length - 1) * m.line + m.line - code.scrollTop - 250;
    }
    if (y < 8) y = 8;
    box.style.left = Math.round(x) + 'px';
    box.style.top = Math.round(y) + 'px';
    box.hidden = false;
    box.querySelectorAll('.suggest-item').forEach((el) => {
      el.onmousedown = (e) => { e.preventDefault(); suggest.index = Number(el.dataset.i); acceptSuggest(); };
    });
  }
  function hideSuggest() { suggest.open = false; $('suggest').hidden = true; }
  function acceptSuggest() {
    const item = suggest.items[suggest.index];
    if (!item) { hideSuggest(); return; }
    const code = $('code');
    const start = suggest.start, end = suggest.end;
    if (item.snippet) {
      code.value = code.value.slice(0, start) + item.snippet + code.value.slice(end);
      const caret = start + item.snippet.indexOf('\n');
      const target = start + item.snippet.length;
      code.setSelectionRange(target, target);
      if (caret >= 0 && /^\s*$/m.test(item.snippet)) {
        // 空行位置放光标：第一处只含空白的行
        const lines = item.snippet.split('\n');
        let pos = start;
        for (let li = 0; li < lines.length; li++) {
          if (li > 0 && /^\s{2,}$/.test(lines[li])) { pos = start + lines.slice(0, li).join('\n').length + 1 + (lines[li].length - lines[li].trimStart().length); break; }
        }
        code.setSelectionRange(pos, pos);
      }
    } else {
      code.value = code.value.slice(0, start) + item.label + code.value.slice(end);
      const pos = start + item.label.length;
      code.setSelectionRange(pos, pos);
    }
    hideSuggest();
    updateAfterInput();
    code.focus();
  }

  /* ───────── 查找 ───────── */
  function openFind() {
    $('findbar').hidden = false;
    $('findInput').value = '';
    $('findInput').focus();
    doFind('');
  }
  function closeFind() { $('findbar').hidden = true; $('code').focus(); }
  function doFind(q) {
    const code = $('code');
    find.matches = [];
    find.index = 0;
    if (q) {
      let i = code.value.indexOf(q);
      while (i >= 0 && find.matches.length < 500) {
        find.matches.push({ start: i, end: i + q.length });
        i = code.value.indexOf(q, i + Math.max(1, q.length));
      }
    }
    $('findCount').textContent = find.matches.length ? '1 / ' + find.matches.length : '0 / 0';
    if (find.matches.length) selectMatch(0);
  }
  function selectMatch(i) {
    const m = find.matches[i];
    if (!m) return;
    find.index = i;
    const code = $('code');
    code.focus();
    code.setSelectionRange(m.start, m.end);
    const m2 = metrics();
    const line = code.value.slice(0, m.start).split('\n').length - 1;
    const top = m2.pad + line * m2.line;
    if (top < code.scrollTop || top > code.scrollTop + code.clientHeight - m2.line * 2) {
      code.scrollTop = Math.max(0, top - code.clientHeight / 2);
    }
    syncEditorScroll();
    updateActiveLine();
    updateStatus();
    $('findCount').textContent = (i + 1) + ' / ' + find.matches.length;
  }

  /* ───────── 运行 / 编译 ───────── */
  function setBadge(kind, text) {    const b = $('runBadge');
    b.className = 'run-badge ' + (kind || '');
    b.textContent = text;
  }
  async function runCode(compileOnly) {
    if (running) { toast('已经在跑了'); return; }
    if (!current) { toast('先打开一个文件'); return; }
    if (dirty) {
      const ok = await saveFile(true);
      if (!ok) return;
    }
    running = true;
    setBadge('warn', compileOnly ? '编译中…' : '运行中…');
    $('timeMeta').textContent = '';
    $('errPre').innerHTML = '';
    $('errPre').hidden = true;
    if (!compileOnly) $('outPre').innerHTML = '<span class="out-hint">程序运行中…</span>';
    try {
      const res = await api(compileOnly ? '/api/build' : '/api/run', {
        code: $('code').value,
        filename: current.path.split('/').pop(),
        stdin: $('stdin').value,
      });
      const c = res.compile || {};
      const r = res.run;
      let diag = (c.stderr || '').trim();
      lastCompileErr = diag;
      if (diag) {
        $('errPre').innerHTML = diag.split('\n').map((line) =>
          '<span class="' + (/error/.test(line) ? 'err-line' : '') + '">' + esc(line) + '</span>').join('\n');
        $('errPre').hidden = false;
      }
      if (!c.ok) {
        setBadge('bad', res.lang === 'python' ? 'ERROR' : 'CE');
        $('timeMeta').textContent = '编译 ' + (c.ms || 0) + ' ms';
        expandConsole();
        $('errPre').hidden = false;
        $('outState').textContent = 'CE';
        if (!compileOnly) $('outPre').innerHTML = '<span class="out-hint">编译未通过，先修右侧诊断。</span>';
        toast('编译失败');
        return;
      }
      if (compileOnly) {
        setBadge('ok', 'BUILD OK');
        $('timeMeta').textContent = '编译 ' + (c.ms || 0) + ' ms';
        if (!diag) $('errPre').hidden = true;
        $('outState').textContent = 'BUILD OK';
        $('outPre').innerHTML = '<span class="out-hint">只编译、没有运行。编译通过。</span>';
        expandConsole();
        toast('编译通过');
        return;
      }
      if (!r) { setBadge('ok', '编译通过'); return; }
      const out = (r.stdout || '');
      $('outPre').innerHTML = out.trim()
        ? esc(out)
        : '<span class="out-hint">（无标准输出）</span>';
      if ((r.stderr || '').trim()) {
        $('errPre').innerHTML += '\n' + r.stderr.split('\n').map((line) => '<span class="err-line">' + esc(line) + '</span>').join('\n');
        $('errPre').hidden = false;
      }
      const extra = (c.stderr || '').trim() ? ' · 有警告' : '';
      if (r.timeout) {
        setBadge('bad', 'TLE');
        $('outState').textContent = 'TLE';
        toast('运行超时');
      } else if (r.code !== 0) {
        setBadge('bad', 'RE · exit ' + r.code);
        $('outState').textContent = 'RE';
        toast('程序异常退出');
      } else {
        setBadge('ok', 'OK · exit 0');
        $('outState').textContent = 'OK';
      }
      $('timeMeta').textContent = '编译 ' + (c.ms || 0) + ' ms · 运行 ' + (r.ms || 0) + ' ms' + extra;
      expandConsole();
    } catch (e) {
      setBadge('bad', 'ERROR');
      $('errPre').innerHTML = '<span class="err-line">' + esc(e.message) + '</span>';
      $('errPre').hidden = false;
      $('outState').textContent = 'ERROR';
      expandConsole();
      toast('运行失败：' + e.message);
    } finally {
      running = false;
      setTimeout(() => { if (!running) $('runBadge').classList.remove('warn'); }, 120);
    }
  }

  function expandConsole() {
    $('consolePanel').classList.remove('collapsed');
    const btn = $('toggleConsole'); if (btn) btn.textContent = '收起';
  }
  function updateInputLines() {
    const box = $('stdin');
    const n = box.value ? box.value.split('\n').length : 0;
    $('inputLines').textContent = n + ' 行';
  }

  /* ───────── 设置 ───────── */
  function fillSettings() {
    $('cfgCompiler').value = cfg.compiler || '';
    $('cfgStd').value = cfg.std || 'c++17';
    $('cfgOpt').value = cfg.opt || 'O2';
    $('cfgExtra').value = cfg.extra_flags || '';
    $('cfgTimeout').value = cfg.timeout || 5;
    $('cfgFont').value = cfg.font_size || 13;
    $('cfgTab').value = cfg.tab_size || 4;
    $('cfgWrap').checked = !!cfg.word_wrap;
    $('cfgWorkspace').value = cfg.workspace || '';
    const ai = cfg.ai || {};
    $('cfgAiBase').value = ai.base_url || '';
    $('cfgAiModel').value = ai.model || '';
    $('cfgAiKey').value = ai.api_key || '';
    $('settingsPath').textContent = '配置：ide/config.json';
    $('aiModelHint').textContent = ai.model ? (ai.model + ' · ' + (ai.api_key ? '已配置 Key' : '缺 Key')) : '未配置模型';
    $('themeGrid').innerHTML = OJ_SKINS.map((t) =>
      '<button class="theme-card" data-skin="' + t.id + '">' +
      '<span class="tc-swatch">' +
      '<i style="background:' + t.light[0] + '"></i>' +
      '<i style="background:' + t.dark[1] + '"></i>' +
      '<i style="background:' + t.dark[2] + '"></i>' +
      '<i style="background:' + mix('#07130f', t.light[0], .12) + '"></i>' +
      '</span><b>' + esc(t.name) + '</b></button>').join('');
    $('themeGrid').querySelectorAll('.theme-card').forEach((card) => {
      card.classList.toggle('active', card.dataset.skin === (document.body.dataset.skin || cfg.theme));
      card.onclick = () => {
        const skin = applyTheme(card.dataset.skin);
        cfg.theme = skin.id;
      };
    });
  }
  async function saveSettings(patch) {
    const data = await api('/api/settings', { patch: patch || collectSettings() });
    cfg = Object.assign(cfg, data.settings || {});
    applyTheme(cfg.theme); applyFont(); fillSettings();
    const saved = $('settingsSaved');
    if (saved && $('settingsModal').hidden === false) {
      saved.textContent = '已保存 ' + new Date().toLocaleTimeString();
      setTimeout(() => { saved.textContent = ''; }, 2200);
    }
    refreshCompilerPill();
  }
  function collectSettings() {
    return {
      compiler: $('cfgCompiler').value.trim(),
      std: $('cfgStd').value,
      opt: $('cfgOpt').value,
      extra_flags: $('cfgExtra').value.trim(),
      timeout: Math.min(60, Math.max(0.5, Number($('cfgTimeout').value) || 5)),
      font_size: Math.min(24, Math.max(10, Number($('cfgFont').value) || 13)),
      tab_size: Math.min(8, Math.max(2, Number($('cfgTab').value) || 4)),
      word_wrap: $('cfgWrap').checked,
      theme: cfg.theme,
      workspace: $('cfgWorkspace').value.trim(),
      ai: {
        base_url: $('cfgAiBase').value.trim(),
        model: $('cfgAiModel').value.trim(),
        api_key: $('cfgAiKey').value.trim(),
      },
    };
  }
  function refreshCompilerPill() {
    const pill = $('compilerPill');
    if (!cfg.compiler_detected) { pill.className = 'pill compiler-pill bad'; $('compilerName').textContent = '未找到 g++'; return; }
    pill.className = 'pill compiler-pill ok';
    $('compilerName').textContent = (cfg.std || 'c++17') + ' · ' + (cfg.opt || 'O2');
    pill.title = cfg.compiler_version || cfg.compiler_detected;
  }
  async function detectCompiler() {
    try {
      const d = await api('/api/compiler/detect');
      $('chBadge').className = 'ch-badge' + (d.found ? '' : ' bad');
      $('chBadge').textContent = d.found ? 'g++' : '×';
      $('chState').textContent = d.found ? '已找到编译器' : '未找到 g++';
      $('chVersion').textContent = d.version || '也可以手动指定路径';
      if (d.found) $('cfgCompiler').value = d.found;
      cfg.compiler = d.found || cfg.compiler;
      cfg.compiler_detected = d.found;
      cfg.compiler_version = d.version;
      refreshCompilerPill();
    } catch (e) { toast('检测失败：' + e.message); }
  }
  async function testCompiler() {
    const out = $('testOut');
    out.hidden = false;
    out.textContent = '测试中…';
    try {
      const r = await api('/api/compiler/test', { path: $('cfgCompiler').value.trim() });
      out.textContent = (r.ok ? '✔ 编译器可用\n' : '✘ 测试未通过\n') + (r.version || '') + '\n' + (r.stdout || '') + (r.detail ? '\n' + r.detail : '');
      $('chBadge').className = 'ch-badge' + (r.ok ? '' : ' bad');
      $('chState').textContent = r.ok ? '编译器可用' : '编译器不可用';
      $('chVersion').textContent = r.version || '';
      toast(r.ok ? '编译器可用' : '测试未通过');
    } catch (e) { out.textContent = '✘ ' + e.message; toast('测试失败'); }
  }

  /* ───────── AI 助教 ───────── */
  const SYS_PROMPT = '你是「黔灵 IDE」内置的 C++/算法助教。回答必须使用简体中文，直接、可执行。规则：先给结论，再给最小修改；代码放在 ```cpp 代码块中；不要编造不存在的 API；不确定就明确说明。用户环境：Windows + g++ C++17，本地算法练习。';
  function aiContext() {
    const parts = [];
    if (current) parts.push('当前文件：' + current.path);
    const code = $('code').value;
    if (code.trim()) parts.push('当前代码：\n```cpp\n' + code.slice(0, 8000) + '\n```');
    if (lastCompileErr) parts.push('最近一次编译/运行诊断：\n' + lastCompileErr.slice(0, 3000));
    const stdin = $('stdin').value.trim();
    if (stdin) parts.push('测试输入：\n' + stdin.slice(0, 600));
    return parts.join('\n\n');
  }
  function renderAi() {
    const body = $('aiBody');
    const welcome = welcomeEl || (welcomeEl = document.getElementById('aiWelcome'));
    body.innerHTML = '';
    if (!history.length) {
      if (welcome) { welcome.style.display = ''; body.appendChild(welcome); }
      return;
    }
    if (welcome) welcome.style.display = 'none';
    for (const msg of history) {
      const wrap = document.createElement('div');
      wrap.className = 'msg ' + msg.role;
      const who = document.createElement('div');
      who.className = 'who';
      who.textContent = msg.role === 'user' ? '你' : 'AI 助教';
      const bubble = document.createElement('div');
      bubble.className = 'bubble';
      bubble.innerHTML = formatAi(msg.content);
      wrap.append(who, bubble);
      if (msg.role === 'assistant') {
        const tools = document.createElement('div');
        tools.className = 'tools';
        const copy = document.createElement('button');
        copy.textContent = '复制代码';
        copy.onclick = () => {
          const blocks = [...bubble.querySelectorAll('pre')].map((p) => p.textContent).join('\n\n');
          navigator.clipboard.writeText(blocks || bubble.textContent).then(() => toast('已复制'));
        };
        const retry = document.createElement('button');
        retry.textContent = '追问';
        retry.onclick = () => { $('aiInput').value = '继续展开，给出更具体的步骤：'; $('aiInput').focus(); };
        tools.append(copy, retry);
        wrap.append(tools);
      }
      body.appendChild(wrap);
    }
    body.scrollTop = body.scrollHeight;
  }
  function formatAi(text) {
    const parts = [];
    const re = /```([a-zA-Z0-9_+-]*)\n([\s\S]*?)```/g;
    let last = 0, m;
    while ((m = re.exec(text))) {
      if (m.index > last) parts.push(esc(text.slice(last, m.index)).replace(/`([^`]+)`/g, '<code>$1</code>'));
      parts.push('<pre class="ai-code"><code>' + esc(m[2]) + '</code></pre>');
      last = m.index + m[0].length;
    }
    if (last < text.length) parts.push(esc(text.slice(last)).replace(/`([^`]+)`/g, '<code>$1</code>'));
    return parts.join('');
  }
  function pushAi(role, content) {
    history.push({ role, content });
    if (history.length > 20) history.splice(0, history.length - 20);
    renderAi();
  }
  async function sendAi(userText) {
    const text = (userText !== undefined ? userText : $('aiInput').value).trim();
    if (!text) return;
    if (!userText) $('aiInput').value = '';
    pushAi('user', text);
    const thinking = document.createElement('div');
    thinking.className = 'ai-thinking';
    thinking.innerHTML = '<i></i><i></i><i></i> AI 正在思考';
    $('aiBody').appendChild(thinking);
    $('aiBody').scrollTop = $('aiBody').scrollHeight;
    const msgs = [{ role: 'system', content: SYS_PROMPT }];
    if ($('aiCtx').checked) {
      const ctx = aiContext();
      if (ctx) msgs.push({ role: 'system', content: '以下是用户当前上下文，请据此回答：\n' + ctx });
    }
    history.slice(-8).forEach((h) => msgs.push({ role: h.role, content: h.content }));
    try {
      const r = await api('/api/ai', {
        messages: msgs,
        api_key: ($('cfgAiKey').value || (cfg.ai && cfg.ai.api_key) || '').trim(),
        base_url: ($('cfgAiBase').value || (cfg.ai && cfg.ai.base_url) || '').trim(),
        model: ($('cfgAiModel').value || (cfg.ai && cfg.ai.model) || '').trim(),
        temperature: 0.25,
      });
      pushAi('assistant', r.content);
    } catch (e) {
      pushAi('assistant', '⚠ 调用失败：' + e.message + '\n\n请打开设置 → AI 助教，检查 Base URL、模型名和 API Key。');
    } finally {
      thinking.remove();
    }
  }
  const AI_PROMPTS = {
    explain_error: () => '解释这段编译/运行诊断的根本原因，并给出最小修改。诊断如下：\n' + (lastCompileErr ? lastCompileErr.slice(0, 2500) : '（还没有诊断信息，先点一次运行或编译）'),
    review: () => '审阅当前代码：检查边界条件、整数溢出、数组越界、复杂度与 STL 误用，按「必须改 / 建议改」两栏给出。',
    optimize: () => '在不改变语义的前提下优化当前代码：时间/空间复杂度、常数、I/O。给出改写后的关键代码和收益说明。',
    testcase: () => '根据当前代码推断题意，生成 4 组更强的测试数据（含边界与反例），每组给出输入、期望输出、专门针对的风险点。',
  };

  /* ───────── 模态 / 提示 ───────── */
  function openModal(el) { el.hidden = false; }
  function closeModal(el) { el.hidden = true; }
  function ask(opts) {
    return new Promise((resolve) => {
      const modal = $('promptModal');
      $('promptTitle').textContent = opts.title || '输入';
      $('promptLabel').textContent = opts.label || '值';
      $('promptHint').textContent = opts.hint || '';
      $('promptInput').value = opts.value || '';
      $('promptOk').textContent = opts.ok || '确定';
      modal.hidden = false;
      setTimeout(() => { $('promptInput').focus(); $('promptInput').select(); }, 30);
      const done = (v) => {
        modal.hidden = true;
        $('promptOk').onclick = null;
        $('promptInput').onkeydown = null;
        resolve(v);
      };
      $('promptOk').onclick = () => done($('promptInput').value.trim());
      $('promptInput').onkeydown = (e) => {
        if (e.key === 'Enter') { e.preventDefault(); done($('promptInput').value.trim()); }
        if (e.key === 'Escape') { e.preventDefault(); done(null); }
      };
      modal.querySelectorAll('[data-close-modal]').forEach((b) => { b.onclick = () => done(null); });
    });
  }

  /* ───────── 初始化 ───────── */
  function bind() {
    $('code').addEventListener('input', handleInput);
    $('code').addEventListener('keydown', handleKeydown);
    $('code').addEventListener('scroll', () => { syncEditorScroll(); hideSuggest(); });
    $('code').addEventListener('click', () => { updateStatus(); updateActiveLine(); hideSuggest(); });
    $('code').addEventListener('keyup', () => { updateStatus(); updateActiveLine(); });
    $('code').addEventListener('compositionstart', () => { $('codeEditor').classList.add('composing'); hideSuggest(); });
    $('code').addEventListener('compositionend', () => { $('codeEditor').classList.remove('composing'); refreshEditor(); });
    $('code').addEventListener('blur', () => setTimeout(hideSuggest, 120));

    document.querySelectorAll('.view-tab').forEach((b) => b.onclick = () => switchView(b.dataset.view));
    $('saveBtn').onclick = () => saveFile();
    $('buildBtn').onclick = () => runCode(true);
    $('runBtn').onclick = () => runCode(false);
    $('findBtn').onclick = openFind;
    $('findInput').addEventListener('input', (e) => doFind(e.target.value));
    $('findNext').onclick = () => { if (find.matches.length) selectMatch((find.index + 1) % find.matches.length); };
    $('findPrev').onclick = () => { if (find.matches.length) selectMatch((find.index - 1 + find.matches.length) % find.matches.length); };
    $('findClose').onclick = closeFind;
    $('findbar').addEventListener('keydown', (e) => {
      if (e.key === 'Enter') { e.preventDefault(); if (find.matches.length) selectMatch((find.index + (e.shiftKey ? -1 + find.matches.length : 1)) % find.matches.length); }
      if (e.key === 'Escape') closeFind();
    });
    $('formatBtn').onclick = () => { reindent(); toast('已按大括号层级重新缩进'); };
    $('newFileBtn').onclick = () => newFile();
    $('newFolderBtn').onclick = newFolder;
    $('refreshBtn').onclick = () => loadFiles().then(() => toast('已刷新'));
    $('revealWs').onclick = () => api('/api/reveal', { path: '' }).catch((e) => toast(e.message));
    $('emptyNew').onclick = () => newFile();
    $('emptyOpen').onclick = () => switchView('files');
    $('emptyLocal').onclick = () => openLocalFile();
    const fmLocal = $('fmOpenLocal'); if (fmLocal) fmLocal.onclick = () => openLocalFile();

    $('clearOut').onclick = () => {
      $('outPre').innerHTML = '<span class="out-hint">点「运行」后，程序输出会显示在这里</span>';
      $('errPre').innerHTML = '';
      $('errPre').hidden = true;
      $('outState').textContent = '未运行';
      setBadge('', '未运行');
      $('timeMeta').textContent = '';
    };
    $('clearIn').onclick = () => {
      $('stdin').value = '';
      updateInputLines();
      toast('输入已清空');
    };
    $('copyOut').onclick = () => navigator.clipboard.writeText($('outPre').textContent).then(() => toast('输出已复制'));
    $('toggleConsole').onclick = () => {
      const p = $('consolePanel');
      p.classList.toggle('collapsed');
      $('toggleConsole').textContent = p.classList.contains('collapsed') ? '展开' : '收起';
      setTimeout(() => { syncEditorScroll(); updateActiveLine(); }, 220);
    };
    $('stdin').addEventListener('input', updateInputLines);
    updateInputLines();

    // 控制台高度拖动
    const resizer = $('ioResizer');
    resizer.addEventListener('mousedown', (e) => {
      e.preventDefault();
      const panel = $('consolePanel');
      const startY = e.clientY, startH = panel.getBoundingClientRect().height;
      const move = (ev) => {
        const h = Math.min(window.innerHeight * 0.62, Math.max(60, startH + (startY - ev.clientY)));
        panel.style.height = h + 'px';
      };
      const up = () => { document.removeEventListener('mousemove', move); document.removeEventListener('mouseup', up); syncEditorScroll(); updateActiveLine(); };
      document.addEventListener('mousemove', move); document.addEventListener('mouseup', up);
    });

    $('aiToggle').onclick = () => toggleAi();
    $('aiClose').onclick = () => toggleAi(false);
    $('aiSetup').onclick = () => openSettings('ai');
    $('aiSend').onclick = () => sendAi();
    $('aiInput').addEventListener('keydown', (e) => {
      if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); sendAi(); }
    });
    document.querySelectorAll('[data-ai]').forEach((b) => {
      b.onclick = () => {
        toggleAi(true);
        sendAi(AI_PROMPTS[b.dataset.ai]());
      };
    });

    $('themeBtn').onclick = cycleTheme;
    $('compilerPill').onclick = () => openSettings('compiler');
    $('settingsBtn').onclick = () => openSettings();

    document.querySelectorAll('#settingsModal [data-close-modal]').forEach((b) => b.onclick = () => closeModal($('settingsModal')));
    document.querySelectorAll('.sn-item').forEach((b) => b.onclick = () => selectSettingsSection(b.dataset.sec));
    document.querySelectorAll('[data-save-settings]').forEach((b) => b.onclick = () => saveSettings().then(() => toast('设置已保存')).catch((e) => toast(e.message)));
    $('autoDetect').onclick = detectCompiler;
    $('testCompiler').onclick = testCompiler;
    $('pickCompiler').onclick = async () => {
      try {
        const r = await api('/api/dialog/file', { filter: 'exe' });
        if (r.path) { $('cfgCompiler').value = r.path; }
      } catch (e) { toast(e.message); }
    };
    $('pickWorkspace').onclick = async () => {
      try {
        const r = await api('/api/dialog/folder');
        if (r.path) $('cfgWorkspace').value = r.path;
      } catch (e) { toast(e.message); }
    };
    $('applyWorkspace').onclick = async () => {
      try {
        await saveSettings();
        await loadFiles();
        toast('工作区已切换');
      } catch (e) { toast(e.message); }
    };

    $('fmNew').onclick = () => newFile();
    $('fmFolder').onclick = newFolder;
    $('fmImport').onclick = () => $('filePicker').click();
    $('fmReveal').onclick = () => api('/api/reveal', { path: '' }).catch((e) => toast(e.message));
    $('fmFirst').onclick = () => newFile();
    $('filePicker').onchange = async (e) => {
      const f = e.target.files && e.target.files[0];
      if (!f) return;
      try {
        const r = await uploadFile(f);
        await loadFiles();
        switchView('editor');
        await openFile(r.path);
        toast('已导入 ' + r.path);
      } catch (err) { toast('导入失败：' + err.message); }
      e.target.value = '';
    };

    // 拖入文件导入
    const shell = $('editorView');
    shell.addEventListener('dragover', (e) => { e.preventDefault(); });
    shell.addEventListener('drop', async (e) => {
      e.preventDefault();
      const files = [...(e.dataTransfer.files || [])];
      if (!files.length) return;
      for (const f of files.slice(0, 5)) {
        try {
          const r = await uploadFile(f);
          await loadFiles();
          await openFile(r.path);
          toast('已导入 ' + r.path);
        } catch (err) { toast('导入失败：' + err.message); }
      }
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        if (!$('settingsModal').hidden) closeModal($('settingsModal'));
        else if (!$('promptModal').hidden) { /* prompt 自己处理 */ }
        else if (!$('findbar').hidden) closeFind();
        else hideSuggest();
      }
    });
    window.addEventListener('resize', () => { updateActiveLine(); hideSuggest(); });
  }

  function toggleAi(open) {
    const wa = document.querySelector('.workarea');
    const want = open === undefined ? wa.classList.contains('ai-collapsed') : !!open;
    wa.classList.toggle('ai-collapsed', !want);
    wa.classList.toggle('ai-open', want);
  }
  function selectSettingsSection(sec) {
    document.querySelectorAll('.sn-item').forEach((b) => b.classList.toggle('active', b.dataset.sec === sec));
    document.querySelectorAll('.ssec').forEach((s) => s.classList.toggle('active', s.dataset.sec === sec));
    if (sec === 'compiler') detectCompiler();
  }
  function openSettings(sec) {
    fillSettings();
    openModal($('settingsModal'));
    selectSettingsSection(sec || 'compiler');
  }

  async function boot() {
    bind();
    renderTplCards();
    try {
      const s = await api('/api/settings');
      cfg = Object.assign(cfg, s);
      applyTheme(cfg.theme || 'lin');
      applyFont();
      fillSettings();
      refreshCompilerPill();
      $('sbServer').className = 'sb-server ok';
      $('sbServer').innerHTML = '<i></i>本地';
      $('chState').textContent = cfg.compiler_detected ? '已找到编译器' : '未找到编译器';
      $('chVersion').textContent = cfg.compiler_version || '打开设置可手动指定';
      $('chBadge').textContent = cfg.compiler_detected ? 'g++' : '×';
      await loadFiles();
    } catch (e) {
      $('sbServer').className = 'sb-server bad';
      $('sbServer').innerHTML = '<i></i>后端未连接';
      toast('后端连接失败：' + e.message);
      showEmpty();
    }
  }

  document.addEventListener('DOMContentLoaded', boot);
})();
