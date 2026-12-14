// Offline sRGB regression checks. Run with node oj/tools/acceptance_contrast.js.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const read = file => fs.readFileSync(path.join(__dirname, '../web', file), 'utf8');
const context = vm.createContext({
  document: { readyState: 'loading', addEventListener() {} },
  window: {}
});
vm.runInContext(read('theme.js'), context);
const { skins, derive, custom, ratio, mix, check } = vm.runInContext(
  '({ skins: THEME_SKINS, derive: themeDerive, custom: themeCustomSkin, ratio: thContrast, mix: thMix, ' +
  'check: t => { themeTokens = t; return themeContrast(); } })', context);

const css = read('workspace.css');
const levels = [...css.matchAll(/\.lv([1-7]) \{ color: (#[a-f0-9]+); background: (#[a-f0-9]+);/g)];
assert.equal(levels.length, 7);
function verify(label, fg, bg) {
  const contrast = ratio(fg, bg);
  assert(contrast >= 4.5, [label, fg, bg, contrast].join(' '));
  return contrast;
}
for (const [,number,fg,bg] of levels) {
  verify('level ' + number, fg, bg);
}
const tests = [...skins];
for (const r of ['00','40','80','c0','ff']) {
  for (const g of ['00','40','80','c0','ff']) {
    for (const b of ['00','40','80','c0','ff']) tests.push(custom('#' + r + g + b));
  }
}
let min = Infinity;
for (const skin of tests) {
  const t = derive(skin);
  const key = skin.base || skin.id;
  const diagnostic = check(t);
  assert(diagnostic.ok, key + ' ' + diagnostic.text);
  const minimum = Math.min(diagnostic.min,
    verify(key, t['--accent'], '#ffffff'),
    verify(key, t['--accent'], '#edf1f4'),
    verify(key, t['--muted'], '#eef1f4'),
    verify(key, t['--muted'], '#f5f7f8'),
    verify(key, t['--accent'], mix(t['--accent'], '#ffffff', .94)),
    verify(key, t['--dark-caption'], t['--studio-deep-2']),
    verify(key, t['--dark-caption'], t['--studio-deep']),
    verify(key, t['--studio-mint'], t['--studio-deep']),
    verify(key, t['--ink'], t['--panel']),
    verify(key, t['--muted-2'], t['--studio-paper-2']),
    verify(key, '#a6c5b1', '#07110d'),
    verify(key, '#a1bab4', '#06100c')
  );
  if (!skin.base) console.log(skin.name, minimum.toFixed(2));
  min = Math.min(min, minimum);
}
console.log('PASS: ' + tests.length + ' palettes, minimum ' + min.toFixed(2) + ':1, all 7 difficulty labels');

