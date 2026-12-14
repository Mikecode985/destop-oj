/* ============================================================
   贵阳算法地图 · 主线闯关
   - 9 个主线站点 + 2 条支线
   - 站点解锁由上一站「通关」推进；星级由本机 AC 进度计算
   - 不依赖在线地图，离线也能完整运行
   ============================================================ */

'use strict';

const GM_KEY = 'oj.map.v1';
const GM_CANVAS = { w: 1200, h: 900 };

const GM_MAIN = [
  {
    id: 'beizhan', no: 1, name: '贵阳北站', short: '北站', x: 330, y: 110, geo: [106.6746, 26.6195],
    icon: 'train', tone: 'teal', kicker: '01 · START',
    sub: '出站 · 语法启程', focus: '变量 / 分支 / 循环',
    chapters: [1, 2, 3, 4], need: 8, level: 1,
    desc: '检票出站，把变量、输入输出和循环装进行囊。这里不是赶路，是把“会语法”变成“能做题”。',
    note: '第一站不需要跑得很快，先把每一行代码看明白。',
    reward: '贵阳北站 · 出发印章',
  },
  {
    id: 'guanshanhu', no: 2, name: '观山湖', short: '观山湖', x: 150, y: 70, geo: [106.6380, 26.6396],
    icon: 'lake', tone: 'sky', kicker: '02 · LAKESIDE',
    sub: '湖岸 · 模拟与排序', focus: '模拟 / 枚举 / 排序 / 贪心',
    chapters: [5, 6, 7, 8], need: 16, level: 3,
    desc: '沿着观山湖跑一圈：先把生活场景翻译成代码，再学会用排序和贪心让程序跑得漂亮。',
    note: '湖边风大，先把样例跑通再谈优化。',
    reward: '观山湖 · 湖岸印章',
  },
  {
    id: 'qianlingshan', no: 3, name: '黔灵山', short: '黔灵山', x: 430, y: 255, geo: [106.6922, 26.5983],
    icon: 'mountain', tone: 'forest', kicker: '03 · UPHILL',
    sub: '石阶 · 递归与搜索', focus: '递归 / 分治 / DFS / BFS',
    chapters: [9, 10, 11, 12], need: 14, level: 5,
    desc: '黔灵山的石阶一层接一层。递归是把大问题变小，搜索是沿着每一条可能的路往上走。',
    note: '爬山别急着到顶，先想清楚这一层从哪里来。',
    reward: '黔灵山 · 石阶印章',
  },
  {
    id: 'penshuichi', no: 4, name: '喷水池', short: '喷水池', x: 610, y: 300, geo: [106.7121, 26.5835],
    icon: 'fountain', tone: 'blue', kicker: '04 · CROSSROAD',
    sub: '老城 · 栈、队列与哈希', focus: '回溯 / 栈队列 / 哈希 / 堆',
    chapters: [13, 14, 15, 16], need: 15, level: 7,
    desc: '喷水池是贵阳老城的十字路口。栈和队列决定顺序，哈希和堆决定你能否在人群里快速找到答案。',
    note: '十字路口的选择很多，先把数据结构选对。',
    reward: '喷水池 · 十字路口印章',
  },
  {
    id: 'huaguoyuan', no: 5, name: '花果园', short: '花果园', x: 415, y: 470, geo: [106.6899, 26.5684],
    icon: 'city', tone: 'sunset', kicker: '05 · SKYLINE',
    sub: '高楼 · 图与最短路', focus: '并查集 / 树状数组 / 图 / 最短路',
    chapters: [17, 18, 19, 20], need: 15, level: 9,
    desc: '花果园的楼群像一张密集的图。并查集把楼栋连起来，最短路帮你在纵横路网里找到最快的一条。',
    note: '楼再多，也只是一张图；先建图，再出发。',
    reward: '花果园 · 天际线印章',
  },
  {
    id: 'jiaxiu', no: 6, name: '甲秀楼', short: '甲秀楼', x: 680, y: 445, geo: [106.7197, 26.5714],
    icon: 'pavilion', tone: 'jade', kicker: '06 · RIVERBEND',
    sub: '浮玉桥 · DP 与背包', focus: 'MST / 拓扑 / 树上算法 / DP / 背包',
    chapters: [21, 22, 23, 24], need: 18, level: 11,
    desc: '甲秀楼立在南明河上，桥面一步一步往前。动态规划也是这样：把前一步的答案留给下一步。',
    note: '桥要走稳，状态转移要想清楚边界。',
    reward: '甲秀楼 · 浮玉桥印章',
  },
  {
    id: 'longdongbao', no: 7, name: '龙洞堡', short: '龙洞堡', x: 960, y: 520, geo: [106.8052, 26.5378],
    icon: 'plane', tone: 'slate', kicker: '07 · RUNWAY',
    sub: '跑道 · 进阶 DP', focus: '区间 DP / 树形 DP / DP 优化 / 字符串',
    chapters: [25, 26, 27, 28], need: 15, level: 14,
    desc: '龙洞堡的跑道向远方延伸。区间 DP、树形 DP 和 KMP 都在告诉你：复杂问题可以拆成可复用的子结构。',
    note: '起飞前检查状态定义，别把维度写反。',
    reward: '龙洞堡 · 跑道印章',
  },
  {
    id: 'qingyan', no: 8, name: '青岩古镇', short: '青岩', x: 390, y: 780, geo: [106.6868, 26.3311],
    icon: 'gate', tone: 'stone', kicker: '08 · STONE TOWN',
    sub: '石城 · 数论与计数', focus: '数论 / 组合数学 / 位运算 / 高精度',
    chapters: [29, 30, 31, 32], need: 14, level: 17,
    desc: '青岩的石墙一层一层垒起来。数论、组合计数和位运算，是把“看起来很多”的情况压缩成公式的功夫。',
    note: '石城的路很绕，先找不变量和公式。',
    reward: '青岩古镇 · 石城印章',
  },
  {
    id: 'gaopo', no: 9, name: '高坡云顶', short: '高坡', x: 1010, y: 830, geo: [106.8396, 26.2747],
    icon: 'peak', tone: 'gold', kicker: '09 · SUMMIT',
    sub: '云顶 · 综合终章', focus: '附录 C / AI 原创 / 综合挑战',
    kinds: ['appendix', 'ai'], need: 20, level: 20,
    desc: '走到高坡云顶，贵阳的山风把整本书串起来。这里没有单一知识点，只有你愿不愿意把学会的东西组合起来。',
    note: '终章不是结束，是把所有招式连成一口气。',
    reward: '高坡云顶 · 终章印章',
  },
];

const GM_SIDE = {
  id: 'qingyun', no: 'S', name: '青云市集', short: '青云市集', x: 600, y: 560, geo: [106.7151, 26.5642],
  icon: 'market', tone: 'amber', kicker: 'SIDE · CITY LIFE',
  sub: '贵阳生活副本', focus: '100 道贵阳生活原创题',
  kinds: ['local'], need: 50, level: 8, side: true, unlockAfter: 'jiaxiu',
  desc: '青云市集是主线之外的补给站：肠旺面、丝娃娃、花果园、黔灵山……100 道贵阳生活原创题，把算法放回城市里。',
  note: '副本不挡主线，随时可以回来逛一圈。',
  reward: '青云市集 · 城市徽章',
};

const GM_TRAINING = {
  id: 'training', name: '进阶支线', short: '进阶支线', x: 175, y: 344,
  icon: 'peak', tone: 'sky', kicker: '练习支线',
  sub: 'STL → 前缀和 → 贪心 → DP', focus: '刷题进阶 · 8 道原创题',
  tag: '刷题进阶', need: 4, side: true,
  desc: '先练统计和消除，再挑战区间、双向限高与带扣分的状态转移。按路线推荐顺序挑战，也可以挑想练的题。',
  note: '做不动时，先用小样例手算，再看第一条提示。',
  reward: '进阶支线 · 算法训练印章',
};

const GM_SIDES = [GM_SIDE, GM_TRAINING];
const GM_ALL = GM_MAIN.concat(GM_SIDES);

const GM_ICONS = {
  train: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4.5" y="3.5" width="15" height="14" rx="3.5"></rect><path d="M7 7.5h10M7 11h10M8 17.5l-1.6 3M16 17.5l1.6 3M9.5 14.5h.01M14.5 14.5h.01"></path></svg>',
  lake: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8.2c1.7-2.2 3.2-2.2 4.8 0 1.6 2.2 3.1 2.2 4.8 0 1.6-2.2 3.1-2.2 4.7 0 1.2 1.7 2.3 2 3.7 1.8M3 13c1.7-2.2 3.2-2.2 4.8 0 1.6 2.2 3.1 2.2 4.8 0 1.6-2.2 3.1-2.2 4.7 0 1.2 1.7 2.3 2 3.7 1.8"></path><circle cx="17.5" cy="17" r="2.2"></circle></svg>',
  mountain: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.6 19.5 8.2 8l3 5.8L14 9.4l7.4 10.1M6.3 15l1-1.8 1 1.8M15 13.5l1.4-2.7 1.4 2.7"></path></svg>',
  fountain: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19h16M5.5 19v-5.2h13V19M7.2 13.8V8.9h9.6v4.9M12 8.9V5.2M9.2 5.2h5.6"></path><path d="M4.2 6.2c-1.3 1.9-1.3 3.4 0 5.1M19.8 6.2c1.3 1.9 1.3 3.4 0 5.1"></path></svg>',
  city: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 19.5V9.2h4.2v10.3M7.7 19.5V5h4.1v14.5M11.8 19.5v-7.2h4.1v7.2M15.9 19.5V8.1h4.6v11.4M2.5 19.5h19"></path><path d="M9 8.3h1.5M9 10.8h1.5M9 13.3h1.5"></path></svg>',
  pavilion: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.2 9.5 12 4l8.8 5.5M5 9.5h14M7 9.5v8M17 9.5v8M12 9.5v8M4 17.8h16M3 20.5h18"></path><path d="M8 7.4h8"></path></svg>',
  plane: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.8 4.2c.8.8.7 2-.3 3l-5.9 5.9-.8 4.4-2.1 2.1-1.3-5.4-3.3-3.3 2.1-2.1 4.4-.8 5.9-5.9c1-1 2.2-1.1 3-.3Z"></path><path d="m10.4 13.6 4.2-4.2M3.5 20.5 8 16"></path></svg>',
  gate: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 19.5V11c0-4.8 3.3-8 7.5-8s7.5 3.2 7.5 8v8.5M3 19.5h18M8 19.5v-7.7c0-2.7 1.7-4.3 4-4.3s4 1.6 4 4.3v7.7M10.3 19.5v-4.6h3.4v4.6"></path></svg>',
  peak: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 19.5 6-13 3.6 7.3L15 8l6 11.5M8.4 9.7l1.7.01M14.7 12.2l1.5.01"></path><path d="M15.8 4.1l.4 1.3 1.4.3-1.4.5-.4 1.4-.4-1.4-1.4-.5 1.4-.3Z"></path></svg>',
  market: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.2 9.2h15.6l-1.1 10.3H5.3L4.2 9.2ZM8.5 9.2V7.3a3.5 3.5 0 0 1 7 0v1.9M8.5 13.4c.9 1.2 2.2 1.8 3.5 1.8s2.6-.6 3.5-1.8"></path></svg>',
};

const GM_RANK_NOTES = {
  beizhan: '第一站不需要跑得很快，先把每一行代码看明白。',
  guanshanhu: '湖边风大，先把样例跑通再谈优化。',
  qianlingshan: '爬山别急着到顶，先想清楚这一层从哪里来。',
  penshuichi: '十字路口的选择很多，先把数据结构选对。',
  huaguoyuan: '楼再多，也只是一张图；先建图，再出发。',
  jiaxiu: '桥要走稳，状态转移要想清楚边界。',
  longdongbao: '起飞前检查状态定义，别把维度写反。',
  qingyan: '石城的路很绕，先找不变量和公式。',
  gaopo: '终章不是结束，是把所有招式连成一口气。',
  qingyun: '副本不挡主线，随时可以回来逛一圈。',
};

let gmState = gmLoad();
let gmModalStage = '';
let gmPractice = null;

function gmLoad() {
  try {
    const raw = JSON.parse(localStorage.getItem(GM_KEY) || 'null');
    if (raw && typeof raw === 'object') {
      return {
        v: 1,
        selected: typeof raw.selected === 'string' ? raw.selected : '',
        visited: raw.visited && typeof raw.visited === 'object' ? raw.visited : {},
      };
    }
  } catch (e) { /* 本地地图状态损坏时重新开始 */ }
  return { v: 1, selected: '', visited: {} };
}

function gmSave() {
  try { localStorage.setItem(GM_KEY, JSON.stringify(gmState)); } catch (e) { }
}

function gmEscape(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function gmIsJudgeable(p) {
  if (!p) return false;
  if (p.kind === 'think' || p.kind === 'reading') return false;
  return !!(p.has_judge || (Array.isArray(p.tests) && p.tests.length) || Number(p.test_count) > 0);
}

function gmStageProblems(stage) {
  if (!stage || !state || !state.problems) return [];
  return state.problems.filter((p) => {
    if (!gmIsJudgeable(p)) return false;
    if (stage.tag) return (p.tags || []).includes(stage.tag);
    if (stage.kinds) return stage.kinds.includes(p.kind);
    return Array.isArray(stage.chapters) && stage.chapters.includes(Number(p.chapter));
  });
}

function gmSolvedCount(list) {
  return list.filter((p) => state.progress && state.progress[p.id] && state.progress[p.id].status === 'AC').length;
}

function gmStars(total, solved, need) {
  if (!total || solved < need) return 0;
  if (solved >= total) return 3;
  if (solved >= Math.max(need, Math.ceil(total * 0.8))) return 2;
  return 1;
}

function gmStatuses() {
  const out = {};
  for (const stage of GM_ALL) {
    const problems = gmStageProblems(stage);
    const total = problems.length;
    const need = Math.min(stage.need, total);
    const solved = gmSolvedCount(problems);
    const prerequisite = stage.side ? stage.unlockAfter : gmPrevStage(stage)?.id;
    const unlocked = !prerequisite || !!out[prerequisite]?.cleared;
    const cleared = unlocked && total > 0 && solved >= need;
    out[stage.id] = {
      stage, problems, total, solved, need, cleared, unlocked,
      stars: unlocked ? gmStars(total, solved, need) : 0,
      mastered: cleared && solved === total,
    };
  }
  return out;
}

function gmCurrentStage(statuses) {
  const mainNext = GM_MAIN.find((s) => statuses[s.id].unlocked && !statuses[s.id].cleared);
  if (mainNext) return mainNext;
  const side = statuses[GM_SIDE.id];
  if (side && side.unlocked && !side.cleared) return GM_SIDE;
  return GM_MAIN[GM_MAIN.length - 1];
}

function gmSelectedStage(statuses) {
  const saved = gmState.selected && statuses[gmState.selected]
    ? gmState.selected : '';
  const current = gmCurrentStage(statuses);
  return saved || current.id;
}

function gmStageById(id) {
  return GM_ALL.find((s) => s.id === id) || GM_MAIN[0];
}

function gmPrevStage(stage) {
  if (!stage || stage.side) return null;
  const i = GM_MAIN.indexOf(stage);
  return i > 0 ? GM_MAIN[i - 1] : null;
}

function gmNextStage(stage) {
  if (!stage) return null;
  if (stage.side) return null;
  const i = GM_MAIN.indexOf(stage);
  return i >= 0 && i < GM_MAIN.length - 1 ? GM_MAIN[i + 1] : null;
}

function gmIcon(stage) {
  return GM_ICONS[stage.icon] || GM_ICONS.peak;
}

function gmNodeStyle(stage) {
  return 'left:' + (stage.x / GM_CANVAS.w * 100).toFixed(3) + '%;top:' + (stage.y / GM_CANVAS.h * 100).toFixed(3) + '%;';
}

function gmRoutePath(a, b, seed, side) {
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  const len = Math.hypot(dx, dy) || 1;
  const nx = -dy / len;
  const ny = dx / len;
  const off = (seed % 2 ? 1 : -1) * Math.min(side ? 74 : 62, len * 0.18);
  const cx = (a.x + b.x) / 2 + nx * off;
  const cy = (a.y + b.y) / 2 + ny * off;
  return 'M ' + a.x + ' ' + a.y + ' Q ' + cx.toFixed(1) + ' ' + cy.toFixed(1) + ' ' + b.x + ' ' + b.y;
}

function gmRoutes(statuses, selected) {
  let html = '';
  for (let i = 0; i < GM_MAIN.length - 1; i++) {
    const a = GM_MAIN[i];
    const b = GM_MAIN[i + 1];
    const sa = statuses[a.id];
    const sb = statuses[b.id];
    let cls = 'locked';
    if (sa && sa.cleared) cls = sb && sb.cleared ? 'done' : 'open';
    if (!sb || !sb.unlocked) cls = 'locked';
    if (selected === b.id && sb && sb.unlocked && !sb.cleared) cls = 'open';
    html += '<path class="gm-route ' + cls + '" d="' + gmRoutePath(a, b, i, false) + '"></path>';
  }
  for (const stage of GM_SIDES) {
    const from = gmStageById(stage.unlockAfter || GM_MAIN[0].id);
    const st = statuses[stage.id];
    const status = st.cleared ? 'done' : st.unlocked ? 'open' : 'locked';
    html += '<path class="gm-route side ' + status + '" data-route="' + stage.id + '" d="' + gmRoutePath(from, stage, 7, true) + '"></path>';
  }
  return html;
}

function gmNodeHtml(stage, statuses, selected, currentId) {
  const st = statuses[stage.id];
  if (!st) return '';
  const cls = ['gm-node'];
  if (stage.side) cls.push('side');
  if (stage.tag) cls.push('training');
  if (!st.unlocked) cls.push('locked');
  if (st.unlocked && !st.cleared) cls.push('open');
  if (st.cleared) cls.push('cleared');
  if (st.mastered) cls.push('mastered');
  if (selected === stage.id) cls.push('selected');
  if (st.unlocked && !st.cleared && currentId === stage.id) cls.push('next');
  const statusText = !st.unlocked ? '未解锁' : st.cleared ? (st.mastered ? '三星通关' : '已通关') : (st.solved ? '继续挑战' : '可挑战');
  const ratio = st.solved + '/' + (st.cleared ? st.total : st.need);
  const aria = stage.name + ' · ' + statusText + (st.unlocked && st.total ? ' · ' + ratio : '');
  const sub = !st.unlocked ? '未解锁'
    : st.cleared ? (st.mastered ? st.total + '/' + st.total + ' · 三星' : st.solved + '/' + st.total + ' · 已通关')
    : st.solved + '/' + st.need;
  return '<button type="button" class="' + cls.join(' ') + '" data-gm-stage="' + stage.id + '" style="' + gmNodeStyle(stage) + '" aria-label="' + gmEscape(aria) + '" aria-pressed="' + (selected === stage.id) + '" title="' + gmEscape(stage.name + (stage.geo ? ' · ' + stage.geo[1].toFixed(4) + '°N ' + stage.geo[0].toFixed(4) + '°E' : '')) + '">'
    + '<span class="gm-node-ring"><span class="gm-node-icon">' + gmIcon(stage) + '</span><span class="gm-node-check">✓</span></span>'
    + '<span class="gm-node-label">'
    + (stage.side ? '' : '<span class="gm-node-index">' + String(stage.no).padStart(2, '0') + '</span>')
    + gmEscape(stage.short || stage.name) + '</span>'
    + (selected === stage.id ? '<span class="gm-node-sub">' + gmEscape(sub) + '</span>' : '')
    + '</button>';
}

function gmStarMarkup(stars, size) {
  return '<span class="gm-stars ' + (size || '') + '" aria-label="' + stars + ' 星">'
    + [1, 2, 3].map((n) => '<i class="' + (n <= stars ? 'on' : '') + '">★</i>').join('')
    + '</span>';
}

function gmStageStatusText(st) {
  if (!st.unlocked) return '未解锁';
  if (st.mastered) return '三星通关';
  if (st.cleared) return '已通关';
  if (st.solved) return '继续挑战';
  return '可以出发';
}

function gmStageTone(stage) {
  return 'tone-' + (stage.tone || 'teal');
}

function gmRailHtml(statuses, selected, currentId) {
  return GM_MAIN.map((stage, i) => {
    const st = statuses[stage.id];
    const cls = [];
    if (st.cleared) cls.push('done');
    if (!st.unlocked) cls.push('locked');
    if (st.unlocked && !st.cleared) cls.push('next');
    if (selected === stage.id) cls.push('selected');
    if (currentId === stage.id && !st.cleared) cls.push('current');
    return '<button type="button" class="gm-rail-step ' + cls.join(' ') + '" data-gm-stage="' + stage.id + '" title="' + gmEscape(stage.name) + ' · ' + gmStageStatusText(st) + '">'
      + '<i></i><b>' + String(i + 1).padStart(2, '0') + '</b>'
      + '</button>';
  }).join('');
}

function gmSideQuestHtml(statuses, selected) {
  return '<div class="gm-sidequest-head"><span>支线副本</span><span class="gm-sidequest-line"></span></div>'
    + GM_SIDES.map((stage) => {
      const st = statuses[stage.id];
      const status = !st.unlocked ? 'locked' : st.cleared ? 'done' : 'next';
      const note = st.unlocked
        ? (st.total ? st.solved + ' / ' + st.total + ' 已通过' : '暂无判题数据')
        : '通关' + gmStageById(stage.unlockAfter).name + '后解锁';
      return '<button type="button" class="gm-sidequest-row ' + status + '" data-gm-stage="' + stage.id + '" aria-pressed="' + (selected === stage.id) + '">'
        + '<span class="gm-sidequest-icon">' + gmIcon(stage) + '</span>'
        + '<span class="gm-sidequest-copy"><b>' + stage.name + '</b><small>' + note + '</small></span>'
        + '<span class="gm-sidequest-stars">' + gmStarMarkup(st.stars, 'mini') + '</span>'
        + '<span class="gm-sidequest-arrow">›</span></button>';
    }).join('');
}

function gmProblemRow(p, index, options) {
  const pr = (state.progress && state.progress[p.id]) || {};
  const ac = pr.status === 'AC';
  const status = ac ? '已通过' : pr.attempts ? '再试一次' : '未开始';
  const lv = Number(p.difficulty || 2);
  return '<button type="button" class="gm-problem-row' + (ac ? ' ac' : '') + '" data-gm-problem="' + gmEscape(p.id) + '">'
    + '<span class="gm-problem-index">' + String(index + 1).padStart(2, '0') + '</span>'
    + '<span class="gm-problem-main"><b>' + gmEscape(p.label || p.id) + ' · ' + gmEscape(p.title || '') + '</b>'
    + '<small>' + (options && options.showChapter && p.chapter ? '第 ' + p.chapter + ' 章 · ' : '') + gmEscape((p.tags || []).slice(0, 2).join(' / ') || '题目') + '</small></span>'
    + '<span class="lv lv' + lv + '">' + lv + '</span>'
    + '<span class="gm-problem-state ' + (ac ? 'ac' : '') + '">' + status + '</span>'
    + '</button>';
}

function gmStageCardHtml(stage, st) {
  const prev = gmPrevStage(stage);
  const next = gmNextStage(stage);
  const unlocked = st.unlocked;
  const probs = gmSortProblems(st.problems, stage);
  const display = probs.slice(0, 4);
  const remain = Math.max(0, st.total - st.solved);
  const goal = st.cleared ? st.total : st.need;
  const barPct = goal ? Math.round(st.solved / goal * 100) : 0;
  const twoStars = Math.max(st.need, Math.ceil(st.total * 0.8));
  const requirement = stage.side ? stage.unlockAfter : prev?.id;
  const unlockText = requirement ? '先完成「' + gmStageById(requirement).name + '」' : '起点站';
  const actionText = !unlocked ? '尚未解锁' : st.mastered ? '复习本站' : st.cleared ? '继续集星' : st.solved ? '继续挑战' : '开始挑战';
  const statusClass = !unlocked ? 'locked' : st.mastered ? 'mastered' : st.cleared ? 'cleared' : 'open';
  const nextLine = stage.side
    ? '副本不影响主线推进，按自己的节奏来。'
    : next ? (st.cleared ? '下一站已亮起：' + next.name : '通关后前往：' + next.name)
      : '主线终点：把九枚印章收齐。';
  const recommendHead = '<div class="gm-recommend-head"><span>推荐题目</span>'
    + (st.total ? '<button type="button" data-gm-all="' + stage.id + '">全部 ' + st.total + ' 道 <span>›</span></button>' : '')
    + '</div>';
  let body = '';
  if (!unlocked) {
    body = '<div class="gm-locked-panel"><span class="gm-locked-mark">⌁</span><b>这一站还在雾里</b><p>' + gmEscape(unlockText) + '，地图会为你亮起下一段路。</p>'
      + '<button type="button" class="gm-locked-link" data-gm-stage="' + requirement + '">去看看上一站 →</button></div>';
  } else {
    body = '<div class="gm-station-progress"><div class="gm-progress-line"><span>本机进度</span><b>' + st.solved + ' <small>/ ' + goal + '</small></b></div>'
      + '<div class="gm-progress-bar"><i style="width:' + barPct + '%"></i></div>'
      + '<div class="gm-progress-foot"><span>' + (st.cleared ? '目标已达成' : '还差 ' + Math.max(0, st.need - st.solved) + ' 道通关') + '</span><span>' + (st.total ? remain + ' 道未 AC' : '暂无判题数据') + '</span></div></div>'
      + '<div class="gm-station-stats"><div><span>题库</span><b>' + st.total + '</b><small>道可判题</small></div><div><span>目标</span><b>' + st.need + '</b><small>道 AC</small></div><div><span>推荐</span><b>Lv.' + (stage.level || 1) + '</b><small>旅行者</small></div></div>'
      + '<div class="gm-star-card"><div><span class="gm-star-card-label">关卡星级</span><div class="gm-star-line">' + gmStarMarkup(st.stars, 'large') + '</div></div><div class="gm-star-card-note">'
      + (st.total ? '一星 ' + st.need + ' 题 · 二星 ' + twoStars + ' 题 · 三星全通' : '暂无可判题')
      + '</div></div>'
      + recommendHead + '<div class="gm-problem-list">' + display.map((p, i) => gmProblemRow(p, i, {})).join('') + '</div>'
      + (st.total ? '<div class="gm-actions"><button type="button" class="gm-primary" data-gm-enter="' + stage.id + '">' + actionText + '</button>'
      + '<button type="button" class="gm-secondary" data-gm-random="' + stage.id + '">随机' + (st.mastered ? '复习' : '未通过题') + '</button></div>' : '');
  }
  return '<div class="gm-station-top">'
    + '<div class="gm-station-icon ' + gmStageTone(stage) + '">' + gmIcon(stage) + '</div>'
    + '<div class="gm-station-heading"><div class="gm-station-kicker">' + gmEscape(stage.kicker) + '</div><h2>' + gmEscape(stage.name) + '</h2><p>' + gmEscape(stage.sub) + '</p></div>'
    + '<span class="gm-status-pill ' + statusClass + '">' + gmStageStatusText(st) + '</span>'
    + '</div>'
    + '<p class="gm-station-desc">' + gmEscape(stage.desc) + '</p>'
    + '<div class="gm-focus-row"><span class="gm-focus-label">本关关键词</span><span class="gm-focus-text">' + gmEscape(stage.focus) + '</span></div>'
    + body
    + '<div class="gm-next-line"><span>路线提示</span><b>' + gmEscape(nextLine) + '</b></div>'
    + '<div class="gm-reward-line"><span class="gm-reward-mark">✦</span><span>' + gmEscape(st.cleared ? '印章已盖：' + stage.reward : '通关可得：' + stage.reward) + '</span></div>';
}

function gmStageModalHtml(stage, st) {
  const probs = gmSortProblems(st.problems, stage);
  return '<div class="gm-modal-stage"><span class="gm-modal-stage-icon ' + gmStageTone(stage) + '">' + gmIcon(stage) + '</span><span><b>' + gmEscape(stage.name) + '</b><small>' + gmEscape(stage.sub) + ' · ' + st.solved + ' / ' + st.total + ' 已通过</small></span></div>'
    + (probs.length ? probs.map((p, i) => gmProblemRow(p, i, { showChapter: true })).join('') : '<div class="gm-empty">本关暂无判题数据。</div>');
}

function gmSortProblems(list, stage) {
  return (list || []).slice().sort((a, b) => {
    const aa = state.progress && state.progress[a.id] && state.progress[a.id].status === 'AC' ? 1 : 0;
    const bb = state.progress && state.progress[b.id] && state.progress[b.id].status === 'AC' ? 1 : 0;
    if (aa !== bb) return aa - bb;
    if (stage.tag) return a.id.localeCompare(b.id);
    const da = Number(a.difficulty || 2);
    const db = Number(b.difficulty || 2);
    if (da !== db) return da - db;
    return String(a.label || a.id).localeCompare(String(b.label || b.id), 'zh-CN');
  });
}

function gmRender() {
  if (!state || !state.problems || !state.problems.length) return;
  const statuses = gmStatuses();
  const selected = gmSelectedStage(statuses);
  const current = gmCurrentStage(statuses);
  if (gmState.selected !== selected) {
    gmState.selected = selected;
    gmSave();
  }
  const selectedStage = gmStageById(selected);
  const selectedSt = statuses[selectedStage.id];
  const all = [...new Map(Object.values(statuses).flatMap((st) => st.problems).map((p) => [p.id, p])).values()];
  const allSolved = gmSolvedCount(all);
  const mainClear = GM_MAIN.filter((s) => statuses[s.id].cleared).length;
  const sideStages = GM_SIDES.map((stage) => statuses[stage.id]);
  const sideGoal = sideStages.reduce((sum, st) => sum + st.need, 0);
  const sideProgress = sideStages.reduce((sum, st) => sum + (st.unlocked ? Math.min(st.solved, st.need) : 0), 0);
  const sideStars = GM_SIDES.reduce((sum, s) => sum + statuses[s.id].stars, 0);
  const totalPct = all.length ? Math.round(allSolved / all.length * 100) : 0;

  if ($('gmSolved')) $('gmSolved').textContent = allSolved;
  if ($('gmTotal')) $('gmTotal').textContent = all.length;
  if ($('gmStations')) $('gmStations').textContent = mainClear;
  if ($('gmSideStars')) $('gmSideStars').textContent = sideStars;
  if ($('gmJourneyCount')) $('gmJourneyCount').textContent = mainClear + ' / ' + GM_MAIN.length;
  if ($('gmRailCurrent')) $('gmRailCurrent').textContent = current.name + (current.side ? ' · 副本' : '');
  if ($('gmNextLabel')) $('gmNextLabel').textContent = current.name;
  if ($('gmMainPct')) $('gmMainPct').textContent = GM_MAIN.length ? Math.round(mainClear / GM_MAIN.length * 100) + '%' : '0%';
  if ($('gmSidePct')) $('gmSidePct').textContent = (sideGoal ? Math.round(sideProgress / sideGoal * 100) : 0) + '%';
  if ($('gmOrbitPct')) $('gmOrbitPct').textContent = totalPct + '%';
  if ($('gmOrbit')) $('gmOrbit').style.setProperty('--gm-pct', totalPct + '%');
  if ($('gmJourneyNote')) {
    const noteStage = current.side ? GM_SIDE : current;
    $('gmJourneyNote').textContent = noteStage.note || '把下一道题变成下一枚印章。';
  }

  try {
    if (typeof rpgInfo === 'function') {
      const info = rpgInfo();
      if ($('gmLevel')) $('gmLevel').textContent = 'Lv.' + info.level;
      if ($('gmRank')) $('gmRank').textContent = info.rank ? info.rank.title : '旅行者';
    }
  } catch (e) { }

  if ($('gmRail')) $('gmRail').innerHTML = gmRailHtml(statuses, selected, current.id);
  if ($('gmSideQuest')) $('gmSideQuest').innerHTML = gmSideQuestHtml(statuses, selected);
  if ($('gmRouteLayer')) $('gmRouteLayer').innerHTML = gmRoutes(statuses, selected);
  if ($('gmNodes')) $('gmNodes').innerHTML = GM_ALL.map((s) => gmNodeHtml(s, statuses, selected, current.id)).join('');
  if ($('gmStationCard')) $('gmStationCard').innerHTML = gmStageCardHtml(selectedStage, selectedSt);
  if ($('gmStageModal') && !$('gmStageModal').classList.contains('hide') && gmModalStage) {
    const modalStage = gmStageById(gmModalStage);
    const modalSt = statuses[modalStage.id];
    if (modalSt) {
      $('gmModalTitle').textContent = modalStage.name + ' · 本关题目';
      $('gmModalSub').textContent = modalStage.sub + ' · ' + modalSt.solved + ' / ' + modalSt.total + ' 已通过 · 目标 ' + modalSt.need + ' 道';
      $('gmModalList').innerHTML = gmStageModalHtml(modalStage, modalSt);
    }
  }
}

function mapRender() {
  gmRender();
}

function gmSelectStage(id, focusCard, origin) {
  if (!GM_ALL.some((stage) => stage.id === id)) return;
  gmState.selected = id;
  gmSave();
  gmRender();
  if (origin?.classList.contains('gm-node') || origin?.classList.contains('gm-rail-step') || origin?.classList.contains('gm-sidequest-row')) {
    const selector = '.' + origin.classList[0] + '[data-gm-stage="' + id + '"]';
    document.querySelector(selector)?.focus({ preventScroll: true });
  }
  gmRevealCard(focusCard);
}

function gmRevealCard(focusCard) {
  if (!focusCard || innerWidth > 860) return;
  const card = $('gmStationCard');
  if (!card) return;
  const rect = card.getBoundingClientRect();
  if (rect.top > innerHeight * 0.58 || rect.bottom > innerHeight + 40) {
    card.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}

async function gmOpenProblem(id, stageId) {
  const st = gmStatuses()[stageId];
  if (!st?.unlocked || !st.problems.some((p) => p.id === id)) return;
  gmPractice = { stageId, id, wasCleared: st.cleared };
  gmState.selected = stageId;
  gmSave();
  gmCloseAll();
  setView('oj');
  await selectProblem(id);
  gmRenderPractice();
}

function gmRenderPractice() {
  const banner = $('gmPractice');
  if (!banner) return;
  const st = gmPractice && state.current?.id === gmPractice.id ? gmStatuses()[gmPractice.stageId] : null;
  banner.hidden = !st;
  if (!st) return;
  const cleared = state.progress?.[gmPractice.id]?.status === 'AC';
  const next = gmNextStage(st.stage);
  const advance = st.cleared && next && (!gmPractice.wasCleared || st.mastered);
  const detail = st.mastered ? '本站已集齐三星' : st.cleared
    ? '已通关 · ' + st.solved + ' / ' + st.total + ' 已通过'
    : st.solved + ' / ' + st.need + ' 道通过即可通关';
  $('gmPracticeStatus').textContent = st.stage.name + ' · ' + detail;
  $('gmPracticeNext').hidden = !st.unlocked || !cleared || (st.mastered && !advance);
  $('gmPracticeNext').textContent = advance ? '前往' + next.name : '下一题';
}

function gmStageTarget(st, random) {
  if (!st?.unlocked || !st.total) return null;
  const sorted = gmSortProblems(st.problems, st.stage);
  const unsolved = sorted.filter((p) => state.progress?.[p.id]?.status !== 'AC');
  const pool = unsolved.length ? unsolved : sorted;
  return random ? pool[Math.floor(Math.random() * pool.length)] : pool[0];
}

function gmEnterStage(id, random) {
  const st = gmStatuses()[id];
  const target = gmStageTarget(st, random);
  if (target) gmOpenProblem(target.id, id);
}

function gmOpenAll(id) {
  const st = gmStatuses()[id];
  if (!st?.unlocked) return;
  const stage = st.stage;
  gmModalStage = id;
  $('gmModalTitle').textContent = stage.name + ' · 本关题目';
  $('gmModalSub').textContent = stage.sub + ' · ' + st.solved + ' / ' + st.total + ' 已通过 · 目标 ' + st.need + ' 道';
  $('gmModalList').innerHTML = gmStageModalHtml(stage, st);
  $('gmStageModal').classList.remove('hide');
  document.body.classList.add('gm-modal-open');
  $('gmModalClose').focus();
}

function gmCloseAll() {
  gmModalStage = '';
  if ($('gmStageModal')) $('gmStageModal').classList.add('hide');
  document.body.classList.remove('gm-modal-open');
}

function gmToggleLegend() {
  const legend = $('gmMapLegend');
  if (!legend) return;
  legend.classList.toggle('hide');
  const open = !legend.classList.contains('hide');
  $('gmLegendBtn').textContent = open ? '收起图例' : '图例';
  $('gmLegendBtn').setAttribute('aria-expanded', String(open));
}

function gmLocate() {
  const statuses = gmStatuses();
  const stage = GM_MAIN.find((s) => statuses[s.id].unlocked && !statuses[s.id].cleared) || GM_MAIN.at(-1);
  gmSelectStage(stage.id, false);
  const node = $('gmNodes')?.querySelector('[data-gm-stage="' + stage.id + '"]');
  if (!node) return;
  const viewport = $('gmMapViewport');
  const left = Math.max(0, node.offsetLeft - viewport.clientWidth / 2);
  viewport.scrollTo({ left, behavior: 'auto' });
  node.focus({ preventScroll: true });
  node.classList.add('gm-node-locate');
  setTimeout(() => node.classList.remove('gm-node-locate'), 1800);
}

function mapBind() {
  const workspace = $('mapWorkspace');
  if (!workspace || workspace.dataset.gmBound === '1') return;
  workspace.dataset.gmBound = '1';
  workspace.addEventListener('click', (e) => {
    const stageBtn = e.target.closest('[data-gm-stage]');
    if (stageBtn) {
      gmSelectStage(stageBtn.dataset.gmStage, true, stageBtn);
      return;
    }
    const allBtn = e.target.closest('[data-gm-all]');
    if (allBtn) {
      gmOpenAll(allBtn.dataset.gmAll);
      return;
    }
    const enterBtn = e.target.closest('[data-gm-enter]');
    if (enterBtn) {
      gmEnterStage(enterBtn.dataset.gmEnter, false);
      return;
    }
    const randomBtn = e.target.closest('[data-gm-random]');
    if (randomBtn) {
      gmEnterStage(randomBtn.dataset.gmRandom, true);
      return;
    }
    const problemBtn = e.target.closest('[data-gm-problem]');
    if (problemBtn) {
      gmOpenProblem(problemBtn.dataset.gmProblem, gmState.selected);
    }
  });
  $('gmPracticeBack').onclick = () => {
    gmState.selected = gmPractice.stageId;
    gmSave();
    setView('map');
  };
  $('gmPracticeNext').onclick = () => {
    const st = gmStatuses()[gmPractice.stageId];
    const next = gmNextStage(st.stage);
    if (st.cleared && next && (!gmPractice.wasCleared || st.mastered)) {
      gmState.selected = next.id;
      gmSave();
      setView('map');
    } else {
      gmEnterStage(st.stage.id, false);
    }
  };
  if ($('gmLocate')) $('gmLocate').onclick = gmLocate;
  if ($('gmLegendBtn')) $('gmLegendBtn').onclick = gmToggleLegend;
  if ($('gmModalClose')) $('gmModalClose').onclick = gmCloseAll;
  if ($('gmStageModal')) {
    $('gmStageModal').addEventListener('click', (e) => {
      if (e.target === $('gmStageModal')) gmCloseAll();
      const pbtn = e.target.closest('[data-gm-problem]');
      if (pbtn) gmOpenProblem(pbtn.dataset.gmProblem, gmModalStage);
    });
  }
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && $('gmStageModal') && !$('gmStageModal').classList.contains('hide')) gmCloseAll();
  });
}

function mapAfterData() {
  gmRender();
  mapBind();
}
