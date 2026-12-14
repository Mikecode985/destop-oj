/* ============================================================
   THEME · 多彩主题（参考本机 DeepSeek Harness 贵阳主题插件）
   三层：令牌层（主色推衍整套色板）/ 覆写层（theme.css）/ 皮肤层（data-skin）
   面板三标签：皮肤（悬停试色）/ 氛围（canvas 微动效）/ 自定义（取色+分享码）
   ============================================================ */
'use strict';

const THEME_KEY = 'oj.theme.v1';

/* 9 套贵阳皮肤：主色 / 呼应色 / 暖色（浅·深），与 Harness 插件同源取色 */
const THEME_SKINS = [
  { id: 'lin',      name: '林城晨雾', img: '贵阳的早晨：森林绿 + 南明河的水汽', motif: 'mist',
    light: ['#0f9d6f', '#0e7490', '#c8352c'], dark: ['#2fbf8f', '#5eead4', '#fb7185'] },
  { id: 'jiaxiu',   name: '甲秀夜月', img: '甲秀楼的月色：碧瓦青 + 水青 + 朱梁', motif: 'moon',
    light: ['#0d7a6a', '#3e8e93', '#a8322a'], dark: ['#37c39c', '#7fd1c1', '#e2726a'] },
  { id: 'shugu',    name: '数谷蓝调', img: '中国数谷：科技蓝 + 数据青', motif: 'data',
    light: ['#0a66c2', '#0093ad', '#c8352c'], dark: ['#5b93ff', '#4dd0e1', '#fb7185'] },
  { id: 'dong',     name: '侗乡蓝',   img: '侗布靛蓝 + 苗绣红 + 银饰白', motif: 'rain',
    light: ['#2b4a6f', '#4a6fa5', '#c8102e'], dark: ['#8fb6e0', '#a9c4e8', '#e0457b'] },
  { id: 'qingyan',  name: '青岩古韵', img: '青岩古镇的青石 + 苗绣红 + 石牌坊', motif: 'dust',
    light: ['#4f6a72', '#7a8a8f', '#a8322a'], dark: ['#9fb9c0', '#b9c8cc', '#d0746b'] },
  { id: 'yangming', name: '阳明心源', img: '修文龙场悟道：一线天光 + 竹影', motif: 'lightdust',
    light: ['#6a4c93', '#7c8c6a', '#b03a2e'], dark: ['#a98fd6', '#b5c79a', '#e07a6a'] },
  { id: 'jiubamen', name: '九门夜灯', img: '老贵阳九门四阁：城门灯影 + 文昌阁', motif: 'ember',
    light: ['#8c6d46', '#9a7b1f', '#c8102e'], dark: ['#d8b06a', '#e8b100', '#f07167'] },
  { id: 'sanyu',    name: '三叠纪之海', img: '2.4 亿年前的兴义海底：贵州龙 + 海百合', motif: 'bubble',
    light: ['#2f6d63', '#3f7f96', '#c96f68'], dark: ['#5fb3a1', '#8fd0dd', '#e79a92'] },
  { id: 'yinghua',  name: '樱花梯田', img: '贵安樱花园与黔中梯田：樱花粉 + 梯田绿', motif: 'petal',
    light: ['#c95f88', '#5f8c42', '#b8446f'], dark: ['#f2a0bd', '#a8cf7a', '#e88bb0'] },
];

const THEME_MOTIFS = [
  ['mist', '云雾缓飘'], ['moon', '月华上升'], ['data', '数据流'], ['rain', '细雨斜丝'],
  ['dust', '浮尘缓移'], ['lightdust', '光尘明灭'], ['ember', '灯笼火星'], ['bubble', '海底气泡'], ['petal', '落樱旋转'],
];

/* 默认皮肤 = 手工调过的夜航原色板：首屏不闪、默认观感零变化 */
const THEME_BASE = {
  '--bg': '#e9e4d9', '--panel': '#fbf8f0', '--panel-soft': '#f2ede2',
  '--ink': '#17231e', '--muted': '#6e8178', '--muted-2': '#8c9b91',
  '--line': 'rgba(23,35,30,.10)', '--line-strong': 'rgba(23,35,30,.18)',
  '--accent': '#0f8a6a', '--accent-soft': '#e0f4ec',
  '--studio-deep': '#07130f', '--studio-deep-2': '#0c211a', '--studio-deep-3': '#102b22',
  '--studio-mint': '#8de2c1', '--studio-mint-2': '#4fc59a', '--studio-amber': '#e7c47d',
  '--studio-paper': '#fbf7ed', '--studio-paper-2': '#f2ebdc', '--studio-line': 'rgba(255,255,255,.10)',
  '--g-bg': '#f7f4ed', '--g-paper': '#fffdf8', '--g-ink': '#17231f', '--g-muted': '#77827b',
  '--g-line': 'rgba(23,35,31,.10)', '--g-line-strong': 'rgba(23,35,31,.16)',
  '--g-green': '#0d7c64', '--g-green-deep': '#075e4d', '--g-mint': '#e2f5ed',
  '--g-dark': '#10211e',
  '--th-header-top': '#0a1f18', '--th-header-bot': '#081711',
  '--th-header-line': 'rgba(141,226,193,.14)', '--th-header-ink': '#ecfaf3', '--th-header-sub': '#8aa99b',
  '--th-glow-1': 'rgba(91,197,158,.17)', '--th-glow-2': 'rgba(231,196,125,.16)', '--th-glow-3': 'rgba(91,197,158,.08)',
  '--th-body-a': '#f2eee6', '--th-body-b': '#e9e3d7', '--th-body-c': '#f1ece2',
  '--th-glider-a': '#f9fffc', '--th-glider-b': '#dcf6ea', '--th-tab-ink': '#0d4534',
  '--th-sel': 'rgba(15,138,106,.26)', '--th-echo': '#0e7490', '--th-echo-soft': '#5ba4ff',
  '--th-amber-dim': '#d7bf8a', '--th-amber-pale': '#ffe8b9', '--th-amber-ink': '#2e2110',
  '--th-arena-pale': '#d9ecff', '--th-arena-pale-2': '#dcecff', '--th-arena-pale-3': '#cfe6ff',
  '--th-arena-mid': '#a7c8ef', '--th-arena-white': '#f8fcff',
  '--th-arena-a': '#0b1a33', '--th-arena-b': '#102c55',
};

/* ---------- 运行时把硬编码色按色相角色令牌化（:root 定义块保护不动） ----------
   每个不同 hex/rgba 登记为一个 --th-aN 令牌：默认皮肤逐字还原原色；
   换肤时只换色相（绿→主色 / 琥珀→暖色 / 蓝→呼应色 / 中性→墨色），
   明度饱和度保持原结构，整套界面随之协调换色。语义红/紫等不动。 */
const THEME_RETINT_FILES = ['style.css', 'studio.css', 'rpg.css', 'arena.css', 'debug.css', 'profile.css', 'grammar.css', 'design.css'];
let THEME_AUTO = [];

/* 取 index.html 里该样式表真实带版本号的地址，避免抓到旧缓存 */
function themeAssetUrl(f) {
  const l = document.querySelector('link[rel="stylesheet"][href*="/static/' + f + '"]');
  return l ? l.href : '/static/' + f;
}

function themeClassify(h, s, l) {
  if (l >= .97 || l <= .04 || s < .10) return 'neutral';
  if (h >= 90 && h <= 175) return 'green';
  if (h >= 25 && h <= 65) return 'amber';
  if (h >= 195 && h <= 255) return 'blue';
  return null;
}
function themeBuildAuto(texts) {
  const seen = new Map();
  const push = (key, hex, alpha) => {
    if (seen.has(key)) return;
    const [h, s, l] = thHexHsl(hex);
    const role = themeClassify(h, s, l);
    if (!role) return;
    seen.set(key, { name: '--th-a' + seen.size, key, hex, alpha, role, h, s, l });
  };
  texts.forEach((t) => {
    const stripped = t.split(/(:root\s*\{[^}]*\})/).filter((seg, i) => i % 2 === 0).join('');
    const re = /#([0-9a-fA-F]{6})\b|rgba\(\s*(\d+),\s*(\d+),\s*(\d+),\s*(0?\.[0-9]+|1|0)\)/g;
    let m;
    while ((m = re.exec(stripped)) !== null) {
      if (m[1]) push('#' + m[1].toLowerCase(), '#' + m[1].toLowerCase(), null);
      else push(m[0].replace(/\s+/g, ''), thRgbHex([+m[2], +m[3], +m[4]]), parseFloat(m[5]));
    }
  });
  THEME_AUTO = Array.from(seen.values());
}
function themeAutoTokens(skin, inkHex) {
  const out = {};
  const anchors = {
    green: thHexHsl(skin.dark[0]),
    amber: thHexHsl(skin.dark[2]),
    blue: thHexHsl(skin.dark[1]),
    neutral: thHexHsl(inkHex),
  };
  THEME_AUTO.forEach((a) => {
    if (skin.id === 'lin' && !skin.base) { out[a.name] = a.hex; return; }
    const [ah, as] = anchors[a.role];
    const s2 = a.role === 'neutral' ? a.s : Math.min(1, (a.s + as) / 2);
    out[a.name] = thHslHex(ah, s2, a.l);
  });
  return out;
}
function themeRetintSegment(seg) {
  THEME_AUTO.forEach((a) => {
    if (seg.indexOf(a.key) >= 0) {
      const rep = a.alpha == null ? `var(${a.name})`
        : `color-mix(in srgb, var(${a.name}) ${Math.round(a.alpha * 100)}%, transparent)`;
      seg = seg.split(a.key).join(rep);
    }
  });
  return seg;
}
function themeRetintCss(text) {
  return text.split(/(:root\s*\{[^}]*\})/).map((seg, i) => (i % 2 === 1 ? seg : themeRetintSegment(seg))).join('');
}
function themeInjectRetint() {
  Promise.all(THEME_RETINT_FILES.map((f) => fetch(themeAssetUrl(f)).then((r) => r.text()).catch(() => '')))
    .then((texts) => {
      themeBuildAuto(texts);
      let style = document.getElementById('themeRetint');
      if (!style) {
        style = document.createElement('style');
        style.id = 'themeRetint';
        document.head.appendChild(style);
      }
      style.textContent = texts.map(themeRetintCss).join('\n');
      themeApply(themePreviewing || themeEffective());
    });
}

/* ---------- 颜色工具 ---------- */
function thHexRgb(h) {
  const s = h.replace('#', '');
  const v = s.length === 3 ? s.split('').map((c) => c + c).join('') : s;
  return [parseInt(v.slice(0, 2), 16), parseInt(v.slice(2, 4), 16), parseInt(v.slice(4, 6), 16)];
}
function thRgbHex(r) {
  return '#' + r.map((x) => Math.max(0, Math.min(255, Math.round(x))).toString(16).padStart(2, '0')).join('');
}
function thMix(a, b, t) {
  const x = thHexRgb(a), y = thHexRgb(b);
  return thRgbHex(x.map((v, i) => v + (y[i] - v) * t));
}
function thRgba(h, a) {
  const [r, g, b] = thHexRgb(h);
  return `rgba(${r},${g},${b},${a})`;
}
function thHexHsl(h) {
  let [r, g, b] = thHexRgb(h).map((v) => v / 255);
  const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
  let hh = 0, ss = 0;
  const ll = (mx + mn) / 2;
  if (mx !== mn) {
    const d = mx - mn;
    ss = ll > .5 ? d / (2 - mx - mn) : d / (mx + mn);
    if (mx === r) hh = ((g - b) / d + (g < b ? 6 : 0));
    else if (mx === g) hh = (b - r) / d + 2;
    else hh = (r - g) / d + 4;
    hh *= 60;
  }
  return [hh, ss, ll];
}
function thHslHex(h, s, l) {
  const c = (1 - Math.abs(2 * l - 1)) * s;
  const x = c * (1 - Math.abs(((h / 60) % 2) - 1));
  const m = l - c / 2;
  let r = 0, g = 0, b = 0;
  if (h < 60) [r, g, b] = [c, x, 0];
  else if (h < 120) [r, g, b] = [x, c, 0];
  else if (h < 180) [r, g, b] = [0, c, x];
  else if (h < 240) [r, g, b] = [0, x, c];
  else if (h < 300) [r, g, b] = [x, 0, c];
  else [r, g, b] = [c, 0, x];
  return thRgbHex([(r + m) * 255, (g + m) * 255, (b + m) * 255]);
}
function thRotate(h, deg) {
  const [hh, ss, ll] = thHexHsl(h);
  return thHslHex((hh + deg + 360) % 360, ss, ll);
}
function thLum(h) {
  const [r, g, b] = thHexRgb(h).map((v) => {
    const c = v / 255;
    return c <= .03928 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4);
  });
  return .2126 * r + .7152 * g + .0722 * b;
}
function thContrast(a, b) {
  const x = thLum(a), y = thLum(b);
  return (Math.max(x, y) + .05) / (Math.min(x, y) + .05);
}

/* ---------- 主色推衍整套色板 ---------- */
// 保留原色相，仅在文字过淡时向黑或白混合。按实际取整后的 sRGB 值验算。
function readableInk(color, surface, target, minimum = 5) {
  if (thContrast(color, surface) >= minimum) return color;
  let lo = 0, hi = 1;
  for (let i = 0; i < 10; i++) {
    const mid = (lo + hi) / 2;
    if (thContrast(thMix(color, target, mid), surface) >= minimum) hi = mid;
    else lo = mid;
  }
  return thMix(color, target, hi);
}

function themeDerive(skin) {
  const t = themePalette(skin);
  // 浅底中最暗的一种决定次要文字、标签和按钮所需的深度。
  const paper = ['--panel-soft', '--bg', '--accent-soft', '--g-mint', '--studio-paper-2']
    .map(key => t[key]).reduce((a, b) => thLum(a) < thLum(b) ? a : b);
  for (const key of ['--muted', '--muted-2', '--g-muted', '--accent', '--g-green', '--g-green-deep']) {
    t[key] = readableInk(t[key], paper, '#000000', key === '--muted' ? 6 : 5);
  }
  t['--dark-caption'] = readableInk('#b5ccca', t['--studio-deep-3'], '#ffffff', 6);
  t['--th-header-sub'] = t['--dark-caption'];
  t['--studio-mint'] = readableInk(t['--studio-mint'], t['--studio-deep-2'], '#ffffff');
  return t;
}

function themePalette(skin) {
  if (skin.id === 'lin' && !skin.base) return Object.assign({}, THEME_BASE, themeAutoTokens(skin, THEME_BASE['--ink']));
  const [p, e, w] = skin.dark;
  const lp = skin.light[0];
  const deep0 = thMix(p, '#030a08', .88);
  const deep1 = thMix(p, '#061511', .80);
  const deep2 = thMix(p, '#0a1f18', .72);
  const mint = thMix(p, '#ffffff', .55);
  const mint2 = thMix(p, '#ffffff', .22);
  const paper = thMix('#fbf7ed', p, .045);
  const paper2 = thMix('#f2ebdc', p, .06);
  const bg = thMix('#e9e4d9', p, .07);
  const ink = thMix('#17231e', p, .12);
  const gGreen = thMix(lp, '#000000', .08);
  const headerTop = thMix(p, '#04100b', .84);
  const out = {
    '--bg': bg, '--panel': thMix('#fbf8f0', p, .035), '--panel-soft': thMix('#f2ede2', p, .05),
    '--ink': ink, '--muted': thMix('#6e8178', p, .18), '--muted-2': thMix('#8c9b91', p, .18),
    '--line': thRgba(ink, .10), '--line-strong': thRgba(ink, .18),
    '--accent': lp, '--accent-soft': thMix(lp, '#ffffff', .88),
    '--studio-deep': deep0, '--studio-deep-2': deep1, '--studio-deep-3': deep2,
    '--studio-mint': mint, '--studio-mint-2': mint2, '--studio-amber': w,
    '--studio-paper': paper, '--studio-paper-2': paper2, '--studio-line': 'rgba(255,255,255,.10)',
    '--g-bg': thMix('#f7f4ed', p, .05), '--g-paper': thMix('#fffdf8', p, .025),
    '--g-ink': thMix('#17231f', p, .10), '--g-muted': thMix('#77827b', p, .16),
    '--g-line': thRgba(ink, .10), '--g-line-strong': thRgba(ink, .16),
    '--g-green': gGreen, '--g-green-deep': thMix(gGreen, '#000000', .22),
    '--g-mint': thMix(lp, '#ffffff', .88), '--g-dark': deep1,
    '--th-header-top': headerTop, '--th-header-bot': thMix(p, '#020906', .90),
    '--th-header-line': thRgba(mint, .14), '--th-header-ink': thMix('#ecfaf3', p, .05),
    '--th-header-sub': thMix('#8aa99b', p, .25),
    '--th-glow-1': thRgba(mint2, .17), '--th-glow-2': thRgba(w, .16), '--th-glow-3': thRgba(mint2, .08),
    '--th-body-a': thMix('#f2eee6', p, .05), '--th-body-b': thMix('#e9e3d7', p, .07), '--th-body-c': thMix('#f1ece2', p, .05),
    '--th-glider-a': thMix('#ffffff', mint, .12), '--th-glider-b': thMix('#ffffff', mint, .42),
    '--th-tab-ink': thMix(deep2, '#000000', .25),
    '--th-sel': thRgba(lp, .26), '--th-echo': e, '--th-echo-soft': thMix(e, '#ffffff', .45),
    '--th-amber-dim': thMix(w, '#000000', .10), '--th-amber-pale': thMix(w, '#ffffff', .62),
    '--th-amber-ink': thMix(w, '#000000', .72),
    '--th-arena-pale': thMix(e, '#ffffff', .86), '--th-arena-pale-2': thMix(e, '#ffffff', .82),
    '--th-arena-pale-3': thMix(e, '#ffffff', .80), '--th-arena-mid': thMix(e, '#ffffff', .55),
    '--th-arena-white': thMix(e, '#ffffff', .96),
    '--th-arena-a': thMix(e, '#040a14', .84), '--th-arena-b': thMix(e, '#081226', .70),
  };
  return Object.assign(out, themeAutoTokens(skin, out['--ink']));
}

function themeCustomSkin(base, name, motif) {
  const echo = thRotate(base, 150);
  const warm = thRotate(base, 45);
  const [h, s] = thHexHsl(warm);
  const warmFix = thHslHex(h, Math.min(s, .62), .66);
  return {
    id: 'custom-live', name: name || '自定义', img: '取色器推衍的整套色板', motif: motif || 'mist', base,
    light: [thMix(base, '#000000', .12), echo, warmFix],
    dark: [thMix(base, '#ffffff', .35), thMix(echo, '#ffffff', .45), thMix(warmFix, '#ffffff', .45)],
  };
}

/* ---------- 状态 ---------- */
let themeState = { skin: 'lin', ambient: 1, seasonal: false, customs: [] };
try {
  const saved = JSON.parse(localStorage.getItem(THEME_KEY) || 'null');
  if (saved && typeof saved === 'object') {
    themeState = Object.assign(themeState, saved);
    if (!Array.isArray(themeState.customs)) themeState.customs = [];
  }
} catch (e) { /* 损坏存储回默认 */ }
function themeSave() {
  try { localStorage.setItem(THEME_KEY, JSON.stringify(themeState)); } catch (e) { /* 隐私模式忽略 */ }
}
function themeAllSkins() {
  return THEME_SKINS.concat(themeState.customs.map((c) => Object.assign(themeCustomSkin(c.base, c.name, c.motif), { id: c.id })));
}
function themeFind(id) {
  return themeAllSkins().find((s) => s.id === id) || THEME_SKINS[0];
}
function themeSeasonalId() {
  const m = new Date().getMonth();
  if (m >= 2 && m <= 4) return 'yinghua';
  if (m >= 5 && m <= 7) return 'sanyu';
  if (m >= 8 && m <= 10) return 'jiubamen';
  return 'lin';
}
function themeEffective() {
  return themeFind(themeState.seasonal ? themeSeasonalId() : themeState.skin);
}

let themeTokens = themeDerive(THEME_SKINS[0]);
let themePreviewing = null;

function themeApply(skin) {
  themeTokens = themeDerive(skin);
  const root = document.documentElement;
  Object.keys(themeTokens).forEach((k) => root.style.setProperty(k, themeTokens[k]));
  root.dataset.skin = skin.id;
  themeAmbientRestart();
}
function themeWithTransition(fn) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce && document.startViewTransition) document.startViewTransition(fn);
  else fn();
}
function themeCommit(skin, silent) {
  themePreviewing = null;
  if (skin.id === 'custom-live') {
    const id = 'c' + Date.now().toString(36);
    themeState.customs.push({ id, base: skin.base, name: skin.name, motif: skin.motif });
    if (themeState.customs.length > 6) themeState.customs.shift();
    skin = Object.assign({}, skin, { id });
  }
  themeState.skin = skin.id;
  themeSave();
  themeWithTransition(() => themeApply(skin));
  themeRenderPanel();
  if (!silent) themeToast(skin.name + ' · ' + skin.img);
}
function themePreview(skin) {
  themePreviewing = skin;
  themeApply(skin || themeEffective());
}

/* ---------- 提示胶囊 ---------- */
let themeToastTimer = 0;
function themeToast(text) {
  let el = document.getElementById('themeToast');
  if (!el) {
    el = document.createElement('div');
    el.id = 'themeToast';
    el.setAttribute('role', 'status');
    document.body.appendChild(el);
  }
  el.textContent = text;
  el.classList.add('on');
  clearTimeout(themeToastTimer);
  themeToastTimer = setTimeout(() => el.classList.remove('on'), 1600);
}

/* ---------- 对比度自检 ---------- */
function themeContrast() {
  const t = themeTokens;
  const pairs = [
    ['--th-header-ink', '--th-header-top'], ['--th-tab-ink', '--th-glider-a'],
    ['--ink', '--bg'], ['--muted', '--panel-soft'], ['--muted-2', '--bg'],
    ['--muted-2', '--accent-soft'], ['--accent', '--accent-soft'], ['--accent', '--panel-soft'],
    ['--studio-mint', '--studio-deep-2'], ['--dark-caption', '--studio-deep-3'],
    ['--th-header-sub', '--studio-deep-2'], ['--g-ink', '--g-paper'],
    ['--g-muted', '--g-mint'], ['--g-green', '--g-paper'], ['--g-green-deep', '--g-mint'],
  ];
  const ratios = pairs.map(([a, b]) => thContrast(t[a], t[b]));
  const min = Math.min.apply(null, ratios);
  return { ok: min >= 4.5, min: Math.round(min * 100) / 100, text: min.toFixed(2) + ':1' };
}

/* ---------- 分享码 ---------- */
function themeShare() {
  const s = themeEffective();
  const base = s.base || s.light[0];
  const payload = { b: base, n: s.name, m: s.motif };
  return 'OJT1.' + btoa(unescape(encodeURIComponent(JSON.stringify(payload))));
}
function themeImport(code) {
  try {
    const raw = String(code || '').trim();
    if (!raw.startsWith('OJT1.')) return { ok: false, msg: '分享码应以 OJT1. 开头' };
    const obj = JSON.parse(decodeURIComponent(escape(atob(raw.slice(5)))));
    if (!/^#[0-9a-fA-F]{6}$/.test(obj.b || '')) return { ok: false, msg: '码内主色不是六位 hex' };
    const skin = themeCustomSkin(obj.b, String(obj.n || '导入皮肤').slice(0, 12), obj.m);
    const id = 'c' + Date.now().toString(36);
    themeState.customs.push({ id, base: obj.b, name: skin.name, motif: skin.motif });
    if (themeState.customs.length > 6) themeState.customs.shift();
    themeCommit(Object.assign(skin, { id }));
    return { ok: true, msg: '已导入「' + skin.name + '」' };
  } catch (e) {
    return { ok: false, msg: '分享码解析失败' };
  }
}

/* ---------- canvas 氛围微动效 ---------- */
let themeCanvas = null, themeCtx = null, themeParts = [], themeRaf = 0;
function themeAmbientCount() {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce || themeState.ambient === 0) return 0;
  return themeState.ambient === 1 ? 0.6 : 1.2;
}
function themeAmbientRestart() {
  if (!themeCanvas) return;
  const scale = themeAmbientCount();
  themeParts = [];
  if (!scale) { themeCanvas.style.display = 'none'; cancelAnimationFrame(themeRaf); themeRaf = 0; return; }
  themeCanvas.style.display = 'block';
  const motif = themeEffective().motif;
  const baseN = { mist: 7, moon: 40, data: 26, rain: 40, dust: 30, lightdust: 34, ember: 26, bubble: 22, petal: 18 }[motif] || 24;
  const n = Math.round(baseN * scale);
  const W = innerWidth, H = innerHeight;
  for (let i = 0; i < n; i++) {
    themeParts.push({
      x: Math.random() * W, y: Math.random() * H,
      r: 1 + Math.random() * (motif === 'mist' ? 90 : 2.4),
      v: .2 + Math.random() * .8, ph: Math.random() * Math.PI * 2,
      rot: Math.random() * Math.PI * 2, warm: Math.random() < .3,
    });
  }
  if (!themeRaf) themeRaf = requestAnimationFrame(themeAmbientTick);
}
function themeAmbientTick(ts) {
  themeRaf = 0;
  if (!themeCanvas || document.hidden || !themeAmbientCount()) return;
  const dpr = Math.min(2, devicePixelRatio || 1);
  const W = innerWidth, H = innerHeight;
  if (themeCanvas.width !== W * dpr || themeCanvas.height !== H * dpr) {
    themeCanvas.width = W * dpr; themeCanvas.height = H * dpr;
    themeCanvas.style.width = W + 'px'; themeCanvas.style.height = H + 'px';
  }
  const ctx = themeCtx;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, W, H);
  const motif = themeEffective().motif;
  const mint = themeTokens['--studio-mint-2'] || '#4fc59a';
  const warm = themeTokens['--studio-amber'] || '#e7c47d';
  const echo = themeTokens['--th-echo'] || '#0e7490';
  const t = ts / 1000;
  themeParts.forEach((p) => {
    const col = p.warm ? warm : (motif === 'data' ? echo : mint);
    ctx.save();
    if (motif === 'mist') {
      p.x += Math.sin(t * .12 + p.ph) * .18 + .06;
      if (p.x - p.r > W) p.x = -p.r;
      const g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r);
      g.addColorStop(0, thRgba(col, .05));
      g.addColorStop(1, thRgba(col, 0));
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 7); ctx.fill();
    } else if (motif === 'rain') {
      p.y += p.v * 2.4; p.x += p.v * .7;
      if (p.y > H + 8) { p.y = -8; p.x = Math.random() * W; }
      ctx.strokeStyle = thRgba(col, .16); ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(p.x - 3, p.y - 9); ctx.stroke();
    } else if (motif === 'data') {
      p.y += p.v * 3.2;
      if (p.y > H + 20) { p.y = -20; p.x = Math.random() * W; }
      ctx.strokeStyle = thRgba(col, .14); ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(p.x, p.y - 16 - p.r * 4); ctx.stroke();
    } else if (motif === 'petal') {
      p.y += p.v * .9; p.x += Math.sin(t * .8 + p.ph) * .5; p.rot += .012;
      if (p.y > H + 8) { p.y = -8; p.x = Math.random() * W; }
      ctx.translate(p.x, p.y); ctx.rotate(p.rot);
      ctx.fillStyle = thRgba(col, .22);
      ctx.beginPath(); ctx.ellipse(0, 0, p.r + 1.6, (p.r + 1.6) * .55, 0, 0, 7); ctx.fill();
    } else if (motif === 'bubble') {
      p.y -= p.v * .8; p.x += Math.sin(t + p.ph) * .3;
      if (p.y < -8) { p.y = H + 8; p.x = Math.random() * W; }
      ctx.strokeStyle = thRgba(col, .18); ctx.lineWidth = 1;
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r + 1, 0, 7); ctx.stroke();
    } else if (motif === 'ember' || motif === 'moon') {
      p.y -= p.v * (motif === 'ember' ? 1.1 : .5);
      if (p.y < -6) { p.y = H + 6; p.x = Math.random() * W; }
      const a = .10 + .14 * (0.5 + 0.5 * Math.sin(t * 2 + p.ph));
      ctx.fillStyle = thRgba(col, a);
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r * .8, 0, 7); ctx.fill();
    } else {
      p.x += Math.sin(t * .3 + p.ph) * .12; p.y += Math.cos(t * .22 + p.ph) * .10;
      const a = motif === 'lightdust' ? .08 + .16 * (0.5 + 0.5 * Math.sin(t * 1.6 + p.ph)) : .12;
      ctx.fillStyle = thRgba(col, a);
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r * .7, 0, 7); ctx.fill();
    }
    ctx.restore();
  });
  themeRaf = requestAnimationFrame(themeAmbientTick);
}
document.addEventListener('visibilitychange', () => {
  if (!document.hidden && themeAmbientCount() && !themeRaf) themeRaf = requestAnimationFrame(themeAmbientTick);
});

/* ---------- 面板 ---------- */
let themeTab = 'skins';
let themePanelOpen = false;

function themePanelEl() { return document.getElementById('themePanel'); }

function themeSkinCard(s) {
  const cur = themeEffective().id === s.id;
  const dots = s.dark.map((c) => `<i style="background:${c}"></i>`).join('');
  const custom = s.id.startsWith('c') ? '<span class="th-badge">自</span>' : '';
  return `<button class="th-skin ${cur ? 'on' : ''}" type="button" data-th-skin="${s.id}">
    <span class="th-dots">${dots}</span>
    <span class="th-skin-name">${s.name}${custom}</span>
    <span class="th-skin-img">${s.img}</span>
    <span class="th-check">${cur ? '✓' : ''}</span>
  </button>`;
}

function themeRenderPanel() {
  const panel = themePanelEl();
  if (!panel || !themePanelOpen) return;
  const skins = themeAllSkins();
  const c = themeContrast();
  let body = '';
  if (themeTab === 'skins') {
    body = `<div class="th-grid">${skins.map(themeSkinCard).join('')}</div>
      <div class="th-hint">悬停即试色 · 移开还原 · 点一下才记住 · Alt+G 切换</div>`;
  } else if (themeTab === 'ambient') {
    body = `
      <div class="th-row"><span class="th-row-t">氛围微动效</span>
        <span class="th-seg">${[0, 1, 2].map((v) => `<button type="button" data-th-ambient="${v}" class="${themeState.ambient === v ? 'on' : ''}">${['关', '低', '中'][v]}</button>`).join('')}</span></div>
      <div class="th-row"><span class="th-row-t">节令自动换肤</span>
        <button type="button" class="th-switch ${themeState.seasonal ? 'on' : ''}" data-th-seasonal role="switch" aria-checked="${themeState.seasonal}"><i></i></button></div>
      <div class="th-row"><span class="th-row-t">常用配色对比度自检</span>
        <span class="th-contrast ${c.ok ? 'ok' : 'warn'}">${c.ok ? '✓' : '!'} 最低 ${c.text}</span></div>
      <div class="th-hint">canvas 粒子尊重 prefers-reduced-motion；标签页隐藏时暂停；dpr 上限 2。节令：春樱 / 夏海 / 秋灯 / 冬雾。</div>`;
  } else {
    const cur = themeEffective();
    const base = cur.base || cur.light[0];
    body = `
      <div class="th-row"><span class="th-row-t">主色</span>
        <input type="color" id="thColor" class="th-color" value="${base}"></div>
      <div class="th-row"><span class="th-row-t">名字</span>
        <input type="text" id="thName" class="th-input" maxlength="12" placeholder="黔灵秋" value="${cur.base ? cur.name : ''}"></div>
      <div class="th-row"><span class="th-row-t">母题</span>
        <select id="thMotif" class="th-input">${THEME_MOTIFS.map(([id, nm]) => `<option value="${id}" ${cur.motif === id ? 'selected' : ''}>${nm}</option>`).join('')}</select></div>
      <div class="th-hint">改动实时推衍整套色板（背景/边框/文字/滚动条全从主色来）；满意后保存。</div>
      <div class="th-btns">
        <button type="button" class="th-btn primary" data-th-save>保存为皮肤</button>
        <button type="button" class="th-btn" data-th-share>生成分享码</button>
      </div>
      <textarea id="thShare" class="th-share" rows="2" placeholder="分享码粘贴到这里导入"></textarea>
      <div class="th-btns"><button type="button" class="th-btn" data-th-import>导入分享码</button></div>`;
  }
  panel.innerHTML = `
    <div class="th-head">
      <b>主题</b><span class="th-head-sub">多彩贵阳 · ${skins.length} 套</span>
      <button type="button" class="th-close" data-th-close title="关闭（Esc）">×</button>
    </div>
    <div class="th-tabs">
      ${[['skins', '皮肤'], ['ambient', '氛围'], ['custom', '自定义']].map(([id, nm]) => `<button type="button" data-th-tab="${id}" class="${themeTab === id ? 'on' : ''}">${nm}</button>`).join('')}
    </div>
    <div class="th-body">${body}</div>`;
}

function themeOpenPanel() {
  themePanelOpen = true;
  let panel = themePanelEl();
  if (!panel) {
    panel = document.createElement('div');
    panel.id = 'themePanel';
    document.body.appendChild(panel);
    panel.addEventListener('click', (e) => {
      const t = e.target.closest('[data-th-skin],[data-th-tab],[data-th-close],[data-th-ambient],[data-th-seasonal],[data-th-save],[data-th-share],[data-th-import]');
      if (!t) return;
      if (t.dataset.thSkin) { themeCommit(themeFind(t.dataset.thSkin)); return; }
      if (t.dataset.thTab) { themeTab = t.dataset.thTab; themeRenderPanel(); return; }
      if (t.hasAttribute('data-th-close')) { themeClosePanel(); return; }
      if (t.dataset.thAmbient != null) { themeState.ambient = +t.dataset.thAmbient; themeSave(); themeAmbientRestart(); themeRenderPanel(); return; }
      if (t.hasAttribute('data-th-seasonal')) {
        themeState.seasonal = !themeState.seasonal; themeSave();
        themeWithTransition(() => themeApply(themeEffective()));
        themeRenderPanel(); themeToast(themeState.seasonal ? '节令换肤已开 · ' + themeEffective().name : '节令换肤已关');
        return;
      }
      if (t.hasAttribute('data-th-save')) {
        const base = (document.getElementById('thColor') || {}).value || '#0f9d6f';
        const name = ((document.getElementById('thName') || {}).value || '').trim() || '自定义';
        const motif = (document.getElementById('thMotif') || {}).value || 'mist';
        const id = 'c' + Date.now().toString(36);
        themeState.customs.push({ id, base, name, motif });
        if (themeState.customs.length > 6) themeState.customs.shift();
        themeCommit(Object.assign(themeCustomSkin(base, name, motif), { id }));
        themeTab = 'skins'; themeRenderPanel();
        return;
      }
      if (t.hasAttribute('data-th-share')) {
        const box = document.getElementById('thShare');
        if (box) { box.value = themeShare(); box.select(); }
        themeToast('分享码已生成 · 可复制给别人');
        return;
      }
      if (t.hasAttribute('data-th-import')) {
        const box = document.getElementById('thShare');
        const r = themeImport(box ? box.value : '');
        themeToast(r.msg);
        if (r.ok) { themeTab = 'skins'; themeRenderPanel(); }
        return;
      }
    });
    panel.addEventListener('mouseover', (e) => {
      const card = e.target.closest('[data-th-skin]');
      if (card) themePreview(themeFind(card.dataset.thSkin));
    });
    panel.addEventListener('mouseleave', () => { if (themePreviewing) themePreview(null); });
    panel.addEventListener('input', (e) => {
      if (e.target.id === 'thColor' || e.target.id === 'thName' || e.target.id === 'thMotif') {
        const base = (document.getElementById('thColor') || {}).value || '#0f9d6f';
        const name = ((document.getElementById('thName') || {}).value || '').trim();
        const motif = (document.getElementById('thMotif') || {}).value || 'mist';
        themePreview(themeCustomSkin(base, name, motif));
      }
    });
  }
  panel.classList.add('on');
  themeRenderPanel();
}
function themeClosePanel() {
  themePanelOpen = false;
  const panel = themePanelEl();
  if (panel) panel.classList.remove('on');
  if (themePreviewing) themePreview(null);
}

function themeCycle(dir) {
  const list = themeAllSkins();
  const idx = Math.max(0, list.findIndex((s) => s.id === themeEffective().id));
  themeCommit(list[(idx + dir + list.length) % list.length]);
}

/* ---------- 启动 ---------- */
function themeBoot() {
  themeCanvas = document.createElement('canvas');
  themeCanvas.id = 'themeAmbient';
  themeCanvas.setAttribute('aria-hidden', 'true');
  document.body.appendChild(themeCanvas);
  themeCtx = themeCanvas.getContext('2d');
  themeApply(themeEffective());
  themeInjectRetint();

  const btn = document.getElementById('themeBtn');
  if (btn) btn.addEventListener('click', () => (themePanelOpen ? themeClosePanel() : themeOpenPanel()));
  document.addEventListener('keydown', (e) => {
    if (e.altKey && (e.key === 'g' || e.key === 'G')) {
      e.preventDefault();
      themeCycle(e.shiftKey ? -1 : 1);
      return;
    }
    if (e.key === 'Escape' && themePanelOpen) themeClosePanel();
  });
  addEventListener('resize', () => { if (themeAmbientCount()) themeAmbientRestart(); });
}

window.__ojTheme = {
  set: (id) => themeCommit(themeFind(id)),
  cycle: (d) => themeCycle(d || 1),
  list: () => themeAllSkins().map((s) => s.id),
  get: () => themeEffective().id,
  custom: (o) => themeCommit(themeCustomSkin(o.base, o.name, o.motif)),
  share: themeShare,
  importSkin: themeImport,
  contrast: themeContrast,
  ambient: (v) => { themeState.ambient = v; themeSave(); themeAmbientRestart(); },
  seasonal: (v) => { themeState.seasonal = !!v; themeSave(); themeApply(themeEffective()); },
  diag: () => ({ skin: themeEffective().id, ambient: themeState.ambient, seasonal: themeState.seasonal, contrast: themeContrast(), vars: Object.keys(themeTokens).length, auto: THEME_AUTO.length }),
};

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', themeBoot);
else themeBoot();