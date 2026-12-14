// Offline interaction checks. Uses the production scripts and problem catalog,
// with only the DOM operations required by the workspace stubbed out.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const read = file => fs.readFileSync(path.join(__dirname, '..', file), 'utf8');
const html = read('web/index.html');
const catalog = JSON.parse(read('data/problems.json')).problems;

function element() {
  const classes = new Set();
  return {
    dataset: {}, attributes: {}, style: {}, value: '', children: [],
    classList: {
      add: name => classes.add(name), remove: name => classes.delete(name),
      contains: name => classes.has(name),
      toggle(name, on) { if (on) classes.add(name); else classes.delete(name); }
    },
    addEventListener() {}, focus() {}, contains() { return false; },
    setAttribute(k, v) { this.attributes[k] = v; },
    getAttribute(k) { return this.attributes[k]; },
    getBoundingClientRect() { return { top: 0 }; },
    querySelector() { return null; }, querySelectorAll() { return []; },
    replaceChildren(...items) { this.children = items; },
    append(item) { this.children.push(item); }
  };
}
function run(width) {
  const nodes = new Map();
  for (const [,id] of html.matchAll(/\sid="([^"]+)"/g)) {
    assert(!nodes.has(id), 'duplicate id: ' + id);
    nodes.set(id, element());
  }
  const get = id => { assert(nodes.has(id), id); return nodes.get(id); };
  const body = element(), main = element(), store = new Map();
  body.dataset.module = 'oj';
  const scope = vm.createContext({
    innerWidth: width,
    document: {
      body, getElementById: get, createElement: element, addEventListener() {},
      querySelector: selector => selector === '.layout .main' ? main : null
    },
    localStorage: { getItem: k => store.get(k), setItem: (k,v) => store.set(k,v) },
    matchMedia: q => ({
      matches: q.includes('min-width') ? width >= 1260 : width <= 940, addEventListener() {}
    }),
    MutationObserver: class { observe() {} },
    ResizeObserver: class { observe() {} },
    Option: class { constructor(text, value) { Object.assign(this, {text, value}); } },
    requestAnimationFrame() {}
  });
  const evaluate = source => vm.runInContext(source, scope);
  evaluate(read('web/workspace.js'));
  evaluate(read('web/app.js').replace(/\bboot\(\);\s*$/, ''));
  const workspace = evaluate('workspace'), state = evaluate('state');
  state.problems = catalog;
  state.byId = Object.fromEntries(catalog.map(p => [p.id,p]));
  const p = catalog.find(item => item.samples?.length > 1 && item.mode !== 'fill');
  state.current = p;
  workspace.selected(p);
  assert.equal(workspace.lastProblem(), p.id);
  assert.equal(get('samplePick').children.length, p.samples.length);
  get('selfInput').value = 'custom';
  workspace.inputChanged();
  assert.equal(workspace.restoreInput(p), 'custom');
  assert.equal(workspace.restoreInput({id:'unseen'}), '');
  const input = p.samples[0].in.replace(/\r\n?/g, '\n');
  get('selfInput').value = input;
  workspace.checkSample(p, input, p.samples[0].out);
  assert.equal(get('sampleCheck').dataset.status, 'same');
  workspace.checkSample(p, input, p.samples[0].out + '0');
  assert.equal(get('sampleCheck').dataset.status, 'diff');
  get('selfInput').value = 'changed while running';
  workspace.checkSample(p, input, p.samples[0].out);
  assert(get('sampleCheck').hidden);
  evaluate('expandResult(true)');
  assert(get('consoleBox').classList.contains('hide'));
  assert(get('resultPanel').classList.contains('expanded'));
  get('dockToggle').onclick();
  assert(!get('resultPanel').classList.contains('expanded'));
  get('dockToggle').onclick();
  assert(get('resultPanel').classList.contains('expanded'));
  evaluate('showConsole(true)');
  assert(!get('consoleBox').classList.contains('hide'));
  assert(!get('resultPanel').classList.contains('expanded'));
  assert.equal(main.dataset.pane, 'write');
  get('paneRead').onclick();
  assert.equal(main.dataset.pane, 'read');

  const pinned = width >= 1260;
  assert.equal(body.classList.contains('bank-open'), width >= 1440);
  if (width >= 1440) get('bankClose').onclick();
  get('bankToggle').onclick();
  assert.equal(main.inert, !pinned);
  workspace.view('map');
  assert(!main.inert);
  assert(!body.classList.contains('bank-open'));
  workspace.view('oj');
  assert.equal(body.classList.contains('bank-open'), pinned);
  evaluate('selectProblem = id => { state.testTarget = id; }');
  for (const [,filter] of html.matchAll(/data-filter="([^"]+)"/g)) {
    state.filter = filter;
    for (const sort of ['asc','desc','chapter']) {
      state.sort = sort;
      evaluate('renderSidebar()');
      const ids = [...get('sideList').innerHTML.matchAll(/data-id="([^"]+)"/g)].map(m => m[1]);
      assert.equal(ids.length, evaluate('state.problems.filter(matches).length'));
      const i = ids.indexOf(p.id);
      for (const [id,step] of [['nextProblem',1],['prevProblem',-1]]) {
        const button = get(id), target = ids[i+step];
        assert.equal(button.disabled, !target);
        if (target) { button.onclick(); assert.equal(state.testTarget, target); }
      }
    }
  }
  workspace.selected(catalog.find(item => item.mode === 'fill'));
  assert.equal(get('paneWrite').textContent, '答题');
  console.log('PASS', width, 'px /', catalog.length, 'problems');
}
[390, 1024, 1366, 1600].forEach(run);

