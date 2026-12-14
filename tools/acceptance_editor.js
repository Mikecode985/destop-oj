// node oj/tools/acceptance_editor.js (standalone, no user drafts)
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const read = file => fs.readFileSync(path.join(__dirname, '../web', file), 'utf8');
const page = read('index.html');
const app = read('app.js').replace(/\bboot\(\);\s*$/, '');
const listeners = {};
const code = {
  value: '', scrollTop: 0, scrollLeft: 0, clientWidth: 420, clientHeight: 240,
  addEventListener(type, fn) { listeners[type] = fn; },
  setSelectionRange(start,end) { this.selectionStart = start; this.selectionEnd = end; }
};
const classes = new Set();
const elements = {
  code, codeEditor: {classList: {add: c=>classes.add(c), remove: c=>classes.delete(c), contains:c=>classes.has(c)}},
  gutter: {style:{}, firstElementChild:{style:{}}},
  codeHighlight: {style:{}}, codeHighlightInner: {style:{}}, codeActiveLine: {style:{}},
  editorPos: {}, editorChars: {}
};
let resize;
const env = vm.createContext({
  document: {getElementById: id=>elements[id], addEventListener(){}},
  window: {addEventListener(){}}, setTimeout, clearTimeout,
  getComputedStyle: () => ({lineHeight:'21px',paddingTop:'13px',paddingLeft:'15px'}),
  ResizeObserver: class { constructor(cb) { resize = cb; } observe() {} }
});
const run = src => vm.runInContext(src,env);
run(app);
run('setupCodeEditor()');
const sample = ('\tint x = 1; // 中文\n').repeat(99) + 'x'.repeat(200);
code.value = sample;
code.setSelectionRange(sample.length, sample.length);
listeners.input({});
code.scrollLeft = 1200.5;
code.scrollTop = 1886;
listeners.scroll();
assert.equal(elements.codeHighlightInner.style.transform,'translate(-1200.5px, -1886px)');
assert.equal(elements.gutter.firstElementChild.style.transform,'translateY(-1886px)');
assert.equal(elements.codeActiveLine.style.top,'206px');
code.clientWidth = 310;
resize();
assert.equal(elements.codeHighlight.style.width,'310px');
const key = key => env.handleEditorKeydown({key,preventDefault(){throw Error('unexpected interception: '+key)}});
key('Backspace');
listeners.compositionstart();
key('Enter');
code.value='输入中';
listeners.input({isComposing:true});
assert.ok(classes.has('composing'));
listeners.compositionend();
assert.ok(!classes.has('composing'));
assert.equal(elements.codeHighlightInner.innerHTML,'输入中');
code.value='vec + x';
code.setSelectionRange(7,7);
run("Object.assign(editorUI.suggest,{wordStart:0,prefix:'vec',open:true,items:[{insert:'vector'}]})");
env.acceptCodeSuggest(0);
assert.equal(code.value,'vec + x');
assert.equal(run('editorUI.suggest.open'),false);
assert.match(page, /id="code" wrap="off"/);
console.log('PASS: fractional scroll, resize, line 100, IME, stale completion, end Backspace');

// Use deterministic glyph widths for the layout probe in this DOM stub.
env.document.createElement = () => ({
  style: {}, remove() {}, appendChild(marker) { marker.left = this.textContent.length * 8; },
  getBoundingClientRect() { return {left:this.left || 0}; }
});
env.document.body = {appendChild() {}};
code.value = '\t' + 'a'.repeat(160);
code.setSelectionRange(161,161);
code.scrollTop = 0;
code.scrollLeft = 1000;
env.handleEditorEnter();
assert.equal(code.value.slice(-2),'\n\t');
assert.equal(code.scrollLeft, 0);
env.handleEditorTab(false);
assert.equal(code.value.slice(-6),'\n\t    ');
assert.equal(code.selectionStart,code.value.length);
env.handleEditorPair('(');
assert.equal(code.value.at(code.selectionEnd),')');
code.value = '\nabc';
code.setSelectionRange(0,0);
env.handleEditorEnter();
assert.equal(code.value,'\n\nabc');
assert.equal(code.selectionStart,1);
console.log('PASS: Enter after horizontal scroll, Tab, pairs, empty first line');
