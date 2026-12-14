// Reading state belongs to each book, independently of the active problem.
const bookReader = (() => {
  const el = id => document.getElementById(id);
  const media = matchMedia('(max-width: 980px)');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let section, scroll, content, outline, blocks = [], headings = [], undo = null;
  let frame = 0, saving, size, mounted = false;
  const key = name => 'oj.read.v2.' + name;
  function get(name) {
    try { return JSON.parse(localStorage.getItem(key(name))); } catch { return null; }
  }
  function put(name, value) {
    try { localStorage.setItem(key(name), JSON.stringify(value)); } catch { /* session only */ }
  }
  function animate(node, frames, duration = 250) {
    if (!motion.matches && node?.animate) node.animate(frames, { duration, easing: 'ease-out' });
  }
  function last(book) { return get('last.' + book); }
  function top(node) {
    return node.getBoundingClientRect().top - scroll.getBoundingClientRect().top + scroll.scrollTop;
  }
  function preceding(nodes) {
    let lo = 0, hi = nodes.length;
    while (lo < hi) {
      const mid = (lo + hi) >> 1;
      if (top(nodes[mid]) <= scroll.scrollTop + 25) lo = mid + 1;
      else hi = mid;
    }
    return lo - 1;
  }
  // Saving a block and the fraction read inside it survives changes in font and window width.
  function position() {
    if (!section || !scroll.clientHeight) return null;
    const index = preceding(blocks);
    const node = blocks[index];
    return {
      id: section.id, index, y: scroll.scrollTop,
      fraction: node ? (scroll.scrollTop - top(node)) / Math.max(1, node.offsetHeight) : 0
    };
  }
  function restore(pos) {
    if (!pos || pos.id !== section?.id) return;
    const node = blocks[pos.index];
    scroll.scrollTop = node ? top(node) + pos.fraction * node.offsetHeight : pos.y;
    refresh();
  }
  function save() {
    const p = position();
    if (p) put('pos.' + p.id, p);
  }
  function refresh() {
    frame = 0;
    if (!section || !scroll.clientHeight) return;
    const idx = preceding(headings) + 1;
    if (outline.selectedIndex !== idx) outline.selectedIndex = idx;
    updateBookProgress();
  }
  function suspend() {
    clearTimeout(saving);
    save();
    section = null;
    blocks = headings = [];
    outline.replaceChildren();
    el('readerDemo').hidden = true;
    el('readerDemo').onclick = null;
    undo = null;
    el('readerUndo').hidden = true;
    for (const id of ['readerMark','readerRecall','readerOutline']) el(id).disabled = true;
  }
  function jump(node) {
    if (!node || !section) return;
    undo = position();
    el('readerUndo').hidden = false;
    scroll.scrollTo({ top: Math.max(0, top(node) - 16), behavior: motion.matches ? 'instant' : 'smooth' });
    animate(node, [{ backgroundColor: 'transparent' }, { backgroundColor: '#ffe6a1' }, { backgroundColor: 'transparent' }], 1250);
  }
  function shelf(open) {
    el('bookWorkspace').classList.toggle('reader-shelf', open);
    el('readerMenu').setAttribute('aria-expanded', String(open));
    if (media.matches) el('bookWorkspace').querySelector('.book-stage').inert = open;
    else el('bookWorkspace').querySelector('.book-stage').inert = false;
    if (open) {
      animate(el('readerShelf'), [{ opacity: .55, transform: 'translateX(-10px)' }, { opacity: 1, transform: 'none' }]);
      if (media.matches) el('readerClose').focus();
    }
    requestAnimationFrame(drawBookMindmap);
  }
  function closeShelf() {
    if (media.matches) shelf(false);
  }
  function changeSize(next) {
    const p = position();
    size = Math.max(15, Math.min(23, next));
    el('bookWorkspace').style.setProperty('--read-size', size + 'px');
    el('readerSmaller').disabled = size <= 15;
    el('readerLarger').disabled = size >= 23;
    put('size', size);
    restore(p);
    drawBookMindmap();
  }
  function bookmarkLabel() {
    const mark = get('mark.' + section.book);
    el('readerRecall').hidden = !mark;
    el('readerRecall').title = mark?.title || '';
    el('readerMark').title = mark ? '更新本书书签，当前在' + mark.title : '在本书留一个书签';
  }
  function init() {
    if (mounted) return;
    mounted = true;
    scroll = el('bookScroll');
    content = el('bookContent');
    outline = el('readerOutline');
    changeSize(Number(get('size')) || 17);
    shelf(!media.matches);
    media.addEventListener('change', () => shelf(!media.matches));
    el('readerMenu').onclick = () => shelf(!el('bookWorkspace').classList.contains('reader-shelf'));
    el('readerClose').onclick = () => { shelf(false); el('readerMenu').focus(); };
    el('readerSmaller').onclick = () => changeSize(size - 1);
    el('readerLarger').onclick = () => changeSize(size + 1);
    outline.onchange = () => jump(headings[outline.selectedIndex - 1] || el('bookHero'));
    el('readerUndo').onclick = async () => {
      const previous = undo;
      if (!previous) return;
      if (previous.id !== section?.id) await openBook(previous.id);
      if (previous.id !== section?.id) return;
      restore(previous);
      undo = null;
      el('readerUndo').hidden = true;
      scroll.focus({ preventScroll: true });
    };
    el('readerMark').onclick = () => {
      if (!section) return;
      const title = headings[preceding(headings)]?.textContent || section.title;
      put('mark.' + section.book, { ...position(), title });
      bookmarkLabel();
      toast(get('mark.' + section.book) ? '书签已更新 · ' + title : '无法保存书签');
    };
    el('readerRecall').onclick = async () => {
      const p = section && get('mark.' + section.book);
      if (!p || !bookFindSection(p.id)) return;
      const previous = position();
      if (p.id !== section.id) await openBook(p.id);
      if (section?.id !== p.id) return;
      undo = previous;
      el('readerUndo').hidden = false;
      restore(p);
      animate(blocks[p.index] || el('bookHero'), [{ backgroundColor: '#fff0c3' }, { backgroundColor: 'transparent' }], 900);
    };
    scroll.addEventListener('scroll', () => {
      if (!section || !scroll.clientHeight) return;
      if (!frame) frame = requestAnimationFrame(refresh);
      clearTimeout(saving);
      saving = setTimeout(save, 200);
    }, { passive: true });
    window.addEventListener('pagehide', save);
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && currentView === 'book' && media.matches && el('bookWorkspace').classList.contains('reader-shelf')) {
        el('readerClose').click();
      }
    });
    const dialog = el('readerZoom');
    el('readerDismiss').onclick = () => dialog.close();
    el('readerScale').onclick = () => {
      const zoomed = dialog.classList.toggle('enlarged');
      el('readerScale').textContent = zoomed ? '适应窗口' : '放大';
    };
    el('readerImage').onclick = () => el('readerScale').click();
    dialog.onclick = e => { if (e.target === dialog) dialog.close(); };
    content.addEventListener('click', e => {
      const img = e.target.closest('.book-figure img');
      if (!img) return;
      el('readerImage').src = img.src;
      el('readerImage').alt = el('readerCaption').textContent = img.alt;
      dialog.classList.remove('enlarged');
      el('readerScale').textContent = '放大';
      dialog.showModal();
      dialog.querySelector('section').scrollTo(0, 0);
      animate(dialog, [{ opacity: .3, transform: 'scale(.97)' }, { opacity: 1, transform: 'none' }]);
    });
    content.addEventListener('keydown', e => {
      if (e.target.matches('.book-figure img') && (e.key === 'Enter' || e.key === ' ')) {
        e.preventDefault();
        e.target.click();
      }
    });
  }
  function mount(next, anchored) {
    section = next;
    closeShelf();
    put('last.' + section.book, section.id);
    try { localStorage.setItem('oj.book.v1', section.book); } catch {}
    for (const id of ['readerMark','readerRecall','readerOutline']) el(id).disabled = false;
    bookmarkLabel();
    headings = Array.from(content.querySelectorAll('.book-h2,.book-h3'));
    outline.replaceChildren(new Option('本章开头', ''));
    for (const h of headings) {
      outline.add(new Option((h.tagName === 'H3' ? '　· ' : '') + h.textContent, h.id));
      const demo = demos[section.id + '/' + h.textContent.trim().split(/\s+/)[0]];
      if (demo && h.tagName === 'H2') h.after(buildDemo(demo));
    }
    const firstDemo = content.querySelector('.reader-demo');
    el('readerDemo').hidden = !firstDemo;
    el('readerDemo').onclick = firstDemo ? () => jump(firstDemo) : null;
    for (const image of content.querySelectorAll('.book-figure img')) {
      image.tabIndex = 0;
      image.setAttribute('role', 'button');
      image.setAttribute('aria-label', '查看大图 ' + image.alt);
      image.title = '点击放大，Esc 关闭';
      const dims = figureSizes[image.getAttribute('src')];
      if (dims) image.style.aspectRatio = dims;
    }
    for (const pre of content.querySelectorAll('.book-code pre')) {
      const lines = pre.textContent.split('\n').length;
      if (lines < 16) continue;
      const toggle = document.createElement('button');
      toggle.className = 'reader-fold';
      toggle.type = 'button';
      toggle.textContent = '折叠 · ' + lines + ' 行';
      toggle.setAttribute('aria-expanded', 'true');
      toggle.onclick = () => {
        pre.hidden = !pre.hidden;
        toggle.setAttribute('aria-expanded', String(!pre.hidden));
        toggle.textContent = (pre.hidden ? '展开' : '折叠') + ' · ' + lines + ' 行';
        if (!pre.hidden) animate(pre, [{ opacity: .4 }, { opacity: 1 }]);
        refresh();
      };
      pre.previousElementSibling.querySelector('.book-code-copy').before(toggle);
    }
    blocks = Array.from(content.children);
    if (!anchored) restore(get('pos.' + section.id));
    refresh();
    animate(scroll.querySelector('.book-paper'), [{ opacity: .68, transform: 'translateX(6px)' }, { opacity: 1, transform: 'none' }]);
  }

  // Each frame is derived from the preceding algorithm state, including the sentinel.
  function traceBinary(target) {
    const a = [2, 4, 4, 7, 9, 12];
    const frames = [];
    let l = 0, r = a.length - 1, ans = a.length;
    while (l <= r) {
      const m = Math.floor((l + r) / 2);
      const ok = a[m] >= target;
      frames.push({
        values: a, active: [m], dim: a.map((_, i) => i < l || i > r), label: 'mid',
        note: '区间 [' + l + ', ' + r + ']，a[' + m + '] = ' + a[m] +
          (ok ? ' ≥ ' + target + '。记下 ' + m + '，再往左找。' : ' < ' + target + '。左端移到 ' + (m + 1) + '。')
      });
      if (ok) { ans = m; r = m - 1; } else l = m + 1;
    }
    frames.push({ values: a, active: [ans], label: 'ans',
      note: ans === a.length ? '没有符合条件的数。返回 6，等于数组长度，不能解引用。' : '区间已空。第一个不小于 ' + target + ' 的数在下标 ' + ans + '。' });
    return frames;
  }
  function traceSet(x) {
    const a = [3, 8, 12, 20, 25];
    const i = a.findIndex(y => y >= x);
    const left = i < 0 ? a.length - 1 : i - 1;
    const choices = [i, left].filter(j => j >= 0);
    const dist = Math.min(...choices.map(j => Math.abs(a[j] - x)));
    return [
      { values: a, active: i < 0 ? [] : [i], note: i < 0 ? 'lower_bound 返回 end()，不能解引用。' : 'lower_bound 指向第一个不小于 ' + x + ' 的元素 ' + a[i] + '。' },
      { values: a, active: choices, note: left < 0 ? '已经在 begin()，没有前驱。' : '再检查前驱 ' + a[left] + '。其余元素只会更远。' },
      { values: a, active: choices.filter(j => Math.abs(a[j] - x) === dist), note: '离 ' + x + ' 最近的距离为 ' + dist + '。最后再把 ' + x + ' 插入集合。' }
    ];
  }
  function traceDiff(delta) {
    const d = [2, 1, 2, -1, 2, 0];
    const frames = [{ values: d.slice(), active: [], note: '原数组 [2, 3, 5, 4, 6]。前五格是相邻差，最后留一格作哨兵。' }];
    d[1] += delta;
    frames.push({ values: d.slice(), active: [1], note: '给闭区间 [1, 3] 加 ' + delta + '。先在下标 1 记录增量。' });
    d[4] -= delta;
    frames.push({ values: d.slice(), active: [4], note: '下标 4 处减去 ' + delta + '，从这里起抵消增量。' });
    for (let i = 1; i < 5; i++) {
      d[i] += d[i - 1];
      frames.push({ values: d.slice(), active: [i], note: '累加到下标 ' + i + '，还原值为 ' + d[i] + (i === 4 ? '。区间之外仍是 6，哨兵不输出。' : '。右边还没有还原。') });
    }
    return frames;
  }
  function traceDP(last) {
    const dp = [1, 1, null, null, null, null, null];
    const frames = [{ values: dp.slice(), active: [0, 1], note: '每步走 1 或 2 级。dp[i] 表示走到第 i 级的走法数。留在起点也算一种。' }];
    for (let i = 2; i <= last; i++) {
      dp[i] = dp[i - 1] + dp[i - 2];
      frames.push({ values: dp.slice(), active: [i], source: [i - 2, i - 1],
        note: '最后一步从 ' + (i - 1) + ' 或 ' + (i - 2) + ' 级迈出。dp[' + i + '] = ' + dp[i - 1] + ' + ' + dp[i - 2] + ' = ' + dp[i] + '。' });
    }
    return frames;
  }
  const binary = ['二分找左边界', '目标', [4, 1, 15], traceBinary];
  const ordered = ['set 查最近值', '查询', [10, 1, 30], traceSet];
  const diff = ['区间加与差分还原', '增量', [3, 5], traceDiff];
  const dp = ['爬楼梯的状态转移', '台阶', [6, 4], traceDP];
  const demos = {
    'ch03/3.5': ordered, 'lqa-ch01/1.4': ordered,
    'ch07/7.2': binary, 'lqa-ch08/8.5': binary,
    'ch18/18.3': diff, 'lqa-ch09/9.4': diff,
    'ch23/23.3': dp, 'lqa-ch12/12.3': dp
  };
  function buildDemo([title, label, inputs, trace]) {
    const box = document.createElement('section');
    box.className = 'reader-demo';
    box.innerHTML = '<header><strong>补充演示 · ' + title + '</strong><label>' + label +
      ' <select></select></label></header><div class="trace-cells"></div><div class="trace-note" aria-live="polite"></div>' +
      '<footer><button type="button">上一步</button><span></span><button type="button">下一步</button></footer>';
    const select = box.querySelector('select');
    for (const value of inputs) select.add(new Option(String(value), value));
    const [prev, next] = box.querySelectorAll('button');
    const cells = box.querySelector('.trace-cells');
    let step = 0, frames = trace(inputs[0]);
    function show() {
      const f = frames[step];
      cells.replaceChildren();
      f.values.forEach((value, i) => {
        const cell = document.createElement('span');
        const on = f.active.includes(i);
        cell.className = on ? 'active' : f.source?.includes(i) ? 'source' : f.dim?.[i] ? 'excluded' : '';
        cell.innerHTML = '<small>' + (on && f.label ? f.label + ' ' : '') + i + '</small><b>' + (value ?? '·') + '</b>';
        cells.appendChild(cell);
        if (on) animate(cell, [{ transform: 'translateY(4px)', opacity: .6 }, { transform: 'none', opacity: 1 }]);
      });
      box.querySelector('.trace-note').textContent = f.note;
      box.querySelector('footer span').textContent = (step + 1) + ' / ' + frames.length;
      prev.disabled = step === 0;
      next.textContent = step === frames.length - 1 ? '再看一遍' : '下一步';
    }
    select.onchange = () => { step = 0; frames = trace(Number(select.value)); show(); };
    prev.onclick = () => { step = Math.max(0, step - 1); show(); };
    next.onclick = () => { step = (step + 1) % frames.length; show(); };
    show();
    return box;
  }
  return { init, mount, jump, last, suspend, closeShelf, save };
})();


// Reserve space before lazy images load to avoid moving the current paragraph.
const figureSizes = {
  "/book/assets/fig-01-roadmap.png": "2400 / 1400",
  "/book/assets/fig-02-memory.png": "2400 / 1444",
  "/book/assets/fig-03-stl.png": "2400 / 1240",
  "/book/assets/fig-04-growth.png": "2400 / 1480",
  "/book/assets/fig-05-metro.png": "2400 / 1380",
  "/book/assets/fig-07-binary.png": "2400 / 1490",
  "/book/assets/fig-09-recursion.png": "2400 / 1420",
  "/book/assets/fig-10-merge.png": "2400 / 1360",
  "/book/assets/fig-11-dfs.png": "2400 / 1420",
  "/book/assets/fig-12-bfs.png": "2400 / 1440",
  "/book/assets/fig-13-backtrack.png": "2400 / 1460",
  "/book/assets/fig-14-stack.png": "2400 / 1320",
  "/book/assets/fig-16-heap.png": "2400 / 1300",
  "/book/assets/fig-17-dsu.png": "2400 / 1400",
  "/book/assets/fig-18-fenwick.png": "2400 / 1500",
  "/book/assets/fig-18-segtree.png": "2400 / 1400",
  "/book/assets/fig-19-graph.png": "2400 / 1200",
  "/book/assets/fig-20-dijkstra.png": "2400 / 1320",
  "/book/assets/fig-21-mst.png": "2400 / 1280",
  "/book/assets/fig-22-lca.png": "2400 / 1280",
  "/book/assets/fig-23-dp-table.png": "2400 / 1440",
  "/book/assets/fig-24-knapsack.png": "2400 / 1400",
  "/book/assets/fig-27-monotone.png": "2400 / 1360",
  "/book/assets/fig-28-kmp.png": "2400 / 1440",
  "/book/assets/fig-32-contest.png": "2400 / 1400",
  "/book/assets/lanqiao/ch00-fig01.svg": "487.649764 / 153.161575",
  "/book/assets/lanqiao/ch00-fig02.svg": "487.649764 / 113.476535",
  "/book/assets/lanqiao/ch01-fig01.svg": "487.649764 / 141.822992",
  "/book/assets/lanqiao/ch01-fig02.svg": "487.649764 / 124.815118",
  "/book/assets/lanqiao/ch01-fig03.svg": "487.649764 / 158.830866",
  "/book/assets/lanqiao/ch01-fig04.svg": "487.649764 / 147.492283",
  "/book/assets/lanqiao/ch02-fig01.svg": "493.319055 / 232.531654",
  "/book/assets/lanqiao/ch02-fig02.svg": "493.319055 / 192.846614",
  "/book/assets/lanqiao/ch02-fig03.svg": "493.319055 / 192.846614",
  "/book/assets/lanqiao/ch02-fig04.svg": "430.95685 / 215.52378",
  "/book/assets/lanqiao/ch02-fig05.svg": "493.319055 / 164.500157",
  "/book/assets/lanqiao/ch02-fig06.svg": "493.319055 / 249.539528",
  "/book/assets/lanqiao/ch02-fig07.svg": "345.91748 / 283.555276",
  "/book/assets/lanqiao/ch02-fig08.svg": "493.319055 / 187.177323",
  "/book/assets/lanqiao/ch03-fig01.svg": "459.303307 / 175.83874",
  "/book/assets/lanqiao/ch03-fig02.svg": "459.303307 / 153.161575",
  "/book/assets/lanqiao/ch03-fig03.svg": "459.303307 / 164.500157",
  "/book/assets/lanqiao/ch03-fig04.svg": "459.303307 / 164.500157",
  "/book/assets/lanqiao/ch03-fig05.svg": "459.303307 / 147.492283",
  "/book/assets/lanqiao/ch04-fig01.svg": "459.303307 / 147.492283",
  "/book/assets/lanqiao/ch05-fig01.svg": "459.303307 / 204.185197",
  "/book/assets/lanqiao/ch05-fig02.svg": "459.303307 / 170.169449",
  "/book/assets/lanqiao/ch06-fig01.svg": "459.303307 / 153.161575",
  "/book/assets/lanqiao/ch06-fig02.svg": "459.303307 / 164.500157",
  "/book/assets/lanqiao/ch06-fig03.svg": "459.303307 / 147.492283",
  "/book/assets/lanqiao/ch07-fig01.svg": "487.649764 / 192.846614",
  "/book/assets/lanqiao/ch07-fig02.svg": "487.649764 / 170.169449",
  "/book/assets/lanqiao/ch07-fig03.svg": "487.649764 / 187.177323",
  "/book/assets/lanqiao/ch08-fig05.svg": "490.566394 / 153.161575",
  "/book/assets/lanqiao/ch08-fig02.svg": "487.649764 / 141.822992",
  "/book/assets/lanqiao/ch08-fig03.svg": "487.649764 / 158.830866",
  "/book/assets/lanqiao/ch08-fig06.svg": "487.649764 / 147.492283",
  "/book/assets/lanqiao/ch09-fig01.svg": "820 / 250",
  "/book/assets/lanqiao/ch09-fig02.svg": "820 / 290",
  "/book/assets/lanqiao/ch09-fig03.svg": "820 / 270",
  "/book/assets/lanqiao/ch09-fig04.svg": "820 / 285",
  "/book/assets/lanqiao/ch09-fig05.svg": "820 / 240",
  "/book/assets/lanqiao/ch10-fig02.svg": "820 / 250",
  "/book/assets/lanqiao/ch10-fig03.svg": "820 / 250",
  "/book/assets/lanqiao/ch11-fig01.svg": "520 / 196",
  "/book/assets/lanqiao/ch11-fig02.svg": "520 / 196",
  "/book/assets/lanqiao/ch11-fig03.svg": "520 / 184",
  "/book/assets/lanqiao/ch11-fig04.svg": "520 / 200",
  "/book/assets/lanqiao/ch11-fig05.svg": "520 / 150",
  "/book/assets/lanqiao/ch12n-fig01.svg": "520 / 252",
  "/book/assets/lanqiao/ch12n-fig02.svg": "460 / 178",
  "/book/assets/lanqiao/ch12n-fig04.svg": "520 / 236",
  "/book/assets/lanqiao/ch13-fig01.svg": "520 / 232",
  "/book/assets/lanqiao/ch13-fig03.svg": "520 / 246",
  "/book/assets/lanqiao/ch13-fig04.svg": "560 / 202",
  "/book/assets/lanqiao/ch14-fig01.svg": "520 / 236",
  "/book/assets/lanqiao/ch14-fig02.svg": "520 / 250",
  "/book/assets/lanqiao/ch14-fig03.svg": "520 / 248",
  "/book/assets/lanqiao/ch15-fig02.svg": "520 / 232",
  "/book/assets/lanqiao/ch15-fig03.svg": "520 / 216",
  "/book/assets/lanqiao/ch16-fig01.svg": "520 / 236",
  "/book/assets/lanqiao/ch16-fig02.svg": "520 / 250",
  "/book/assets/lanqiao/ch16-fig03.svg": "520 / 228",
  "/book/assets/lanqiao/ch17-fig01.svg": "520 / 252",
  "/book/assets/lanqiao/ch17-fig02.svg": "520 / 244",
  "/book/assets/lanqiao/ch17-fig03.svg": "520 / 236",
  "/book/assets/lanqiao/ch17-fig04.svg": "520 / 236",
  "/book/assets/lanqiao/ch18-fig01.svg": "520 / 252",
  "/book/assets/lanqiao/ch18-fig02.svg": "520 / 232",
  "/book/assets/lanqiao/ch18-fig03.svg": "520 / 252",
  "/book/assets/lanqiao/ch18-fig04.svg": "520 / 252",
  "/book/assets/lanqiao/ch19-fig01.svg": "520 / 272",
  "/book/assets/lanqiao/ch19-fig02.svg": "520 / 214",
  "/book/assets/lanqiao/ch19-fig03.svg": "520 / 214",
  "/book/assets/lanqiao/ch19-fig04.svg": "520 / 236",
  "/book/assets/lanqiao/ch20-fig01.svg": "520 / 300",
  "/book/assets/lanqiao/ch20-fig02.svg": "520 / 268",
  "/book/assets/lanqiao/ch20-fig03.svg": "520 / 236",
  "/book/assets/lanqiao/ch21-fig01.svg": "520 / 322",
  "/book/assets/lanqiao/ch21-fig02.svg": "520 / 282",
  "/book/assets/lanqiao/ch21-fig03.svg": "520 / 296",
  "/book/assets/lanqiao/ch21-fig04.svg": "520 / 316",
  "/book/assets/lanqiao/ch22-fig01.svg": "520 / 300",
  "/book/assets/lanqiao/ch22-fig02.svg": "520 / 318",
  "/book/assets/lanqiao/ch22-fig03.svg": "520 / 306",
  "/book/assets/lanqiao/ch23-fig01.svg": "520 / 272",
  "/book/assets/lanqiao/ch23-fig02.svg": "520 / 300",
  "/book/assets/lanqiao/ch23-fig03.svg": "520 / 252",
  "/book/assets/lanqiao/ch23-fig04.svg": "520 / 256",
  "/book/assets/lanqiao/ch23-fig05.svg": "520 / 278",
  "/book/assets/lanqiao/ch24-fig01.svg": "520 / 292",
  "/book/assets/lanqiao/ch24-fig02.svg": "520 / 292",
  "/book/assets/lanqiao/ch24-fig03.svg": "520 / 292",
  "/book/assets/lanqiao/ch25-fig01.svg": "520 / 320",
  "/book/assets/lanqiao/ch25-fig02.svg": "520 / 286",
  "/book/assets/lanqiao/ch25-fig03.svg": "520 / 320",
  "/book/assets/lanqiao/ch26-fig02.svg": "430.95685 / 215.52378",
  "/book/assets/lanqiao/ch26-fig01.svg": "459.303307 / 192.846614",
  "/book/assets/lanqiao/ch26-fig03.svg": "459.303307 / 306.232441",
  "/book/assets/lanqiao/ch27-fig01.svg": "459.303307 / 215.52378",
  "/book/assets/lanqiao/ch27-fig02.svg": "459.303307 / 277.885984",
  "/book/assets/lanqiao/ch28-fig01.svg": "520 / 296",
  "/book/assets/lanqiao/ch28-fig02.svg": "520 / 296",
  "/book/assets/lanqiao/ch28-fig05.svg": "520 / 296",
  "/book/assets/lanqiao/ch28-fig03.svg": "520 / 296",
  "/book/assets/lanqiao/ch28-fig06.svg": "520 / 296",
  "/book/assets/lanqiao/ch28-fig04.svg": "520 / 296",
  "/book/assets/lanqiao/ch29-fig01.svg": "520 / 296",
  "/book/assets/lanqiao/ch29-fig02.svg": "520 / 214",
  "/book/assets/lanqiao/ch29-fig03.svg": "520 / 278"
};
