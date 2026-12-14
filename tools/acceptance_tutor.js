// Run with node oj/tools/acceptance_tutor.js. No credentials, network or progress writes.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const read = name => fs.readFileSync(path.join(__dirname, '../web', name), 'utf8');
const html = read('index.html');
class Element {
  constructor(tag) {
    this.tag = tag;
    this.children = [];
    this.attrs = {};
    this.style = { setProperty() {} };
    this.value = '';
    this.classList = {toggle(){}, contains(){return false;}};
  }
  append(...nodes) { this.children.push(...nodes); }
  replaceChildren(...nodes) { this.children = nodes; }
  setAttribute(k,v) { this.attrs[k] = String(v); }
  focus() {}
  scrollIntoView() {}
  click() { if (!this.disabled) this.onclick(); }
  all() { return [this,...this.children.flatMap(child=>child.all())]; }
  querySelector(selector) {
    return this.all().find(child=>child.className?.split(' ').includes(selector.slice(1)));
  }
}
const els = Object.fromEntries(Array.from(html.matchAll(/ id="([^"]+)"/g), m=>[m[1],new Element(m[1])]));
const sent=[];
const ctx = {
  document: {getElementById:id=>els[id], createElement:tag=>new Element(tag),createElementNS:(_,tag)=>new Element(tag)},
  Option:Element, matchMedia:()=>({matches:false}), aiTranscript:[], aiMode:'guide', aiBusy:false,
  aiConfig:{key:'mock',base:'mock',model:'mock'}, state:{current:{title:'测试题'}}, aiBookQuote:null,
  aiSetMode(mode){ctx.aiMode=mode;}, aiSend(...args){sent.push(args);},
  aiEnhanceAnswer(){}, aiParseGenerated:JSON.parse,mdToHtml:s=>s
};
const tutor=vm.runInNewContext(read('tutor.js')+'\ntutor',ctx);
tutor.bind();
const surface=els.tutorSurface;
const find=cls=>surface.querySelector('.'+cls);
const check=()=>find('tb-form').onsubmit({preventDefault(){}});
const pick=i=>find('tb-options').children[i].click();
const tap=label=>surface.all().find(el=>el.tag==='button'&&el.textContent===label).click();
assert.equal(tutor.readFigure({rows:[[]]}),null);
assert.equal(tutor.readFigure({rows:[Array(13).fill(1)]}),null);
assert.equal(tutor.readFigure({nodes:['x'],edges:[[0,4],null]}).edges.length,0);
const grid=tutor.figure(tutor.readFigure({rows:[['<img onerror=x>']]}));
assert.equal(grid.querySelector('.tb-cell').textContent,'<img onerror=x>');
assert.equal(grid.querySelector('.tb-cell').innerHTML,undefined);
const graph=tutor.figure(tutor.readFigure({nodes:['a','b'],edges:[[0,1]],directed:true}));
assert.equal(graph.all().filter(el=>el.tag==='path').length,1);
els.aiInput.value='测试';
tutor.submit();
assert.equal(sent[0][2],'lesson');
assert.throws(()=>tutor.answer(new Element(), '{"steps":[{}]}','lesson'),/引导题/);
tap('BFS · 巡查岛屿  ↗');
pick(0); check();
assert.ok(find('tb-steps').children[1].disabled);
assert.match(find('tb-feedback').textContent,/再想/);
pick(1); check();
assert.equal(find('tb-steps').children[1].disabled,false);
tap('下一步 →');
pick(2); check(); tap('下一步 →');
assert.match(tutor.instructions('','guide',''),/周长/);
assert.doesNotMatch(tutor.instructions('','guide',''),/"answer"/);
let input=find('tb-fill');
input.value='８'; input.oninput(); check();
assert.match(find('tb-done').textContent,/重试过 1 步/);
tutor.answer(new Element(),'提示内容','',false);
assert.ok(find('tb-done'));
tutor.reset();
assert.equal(find('tb-done'),undefined);
assert.equal(els.tutorPages.children.length,1);
assert.throws(()=>tutor.answer(new Element(),'{}','draw'),/图形数据/);
tutor.answer(new Element(),JSON.stringify({title:'样例',frames:[{rows:[[1,2]]},{rows:[[3,4]]}]}),'draw');
tap('下一步');
assert.equal(find('tb-cell').textContent,'3');
console.log('PASS: figures, guide, feedback, follow-up, reset, malformed responses and frame navigation');
