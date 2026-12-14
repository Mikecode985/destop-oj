// Run with node oj/tools/acceptance_reader.js. Uses the actual renderer and both books.
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('fs'),vm=require('vm');
const read=name=>fs.readFileSync(path.join(__dirname,'../web',name),'utf8');
const ctx=vm.createContext({document:{addEventListener(){}},matchMedia:()=>({matches:false})});
const run=s=>vm.runInContext(s,ctx);
run(read('reader.js').replace('return { init, mount,', 'return { demos, init, mount,'));
const reader = run('bookReader');
const sizes = run('figureSizes');
run(read('app.js').replace(/\bboot\(\);\s*$/,''));
const render=run('bookMdToHtml');
const manifest=JSON.parse(read('book/manifest.json'));
let code=0,figs=0,tables=0,issues=[],hooks=0;
for(const sec of manifest.sections){
 const md=read('book/'+sec.file);
 const html=render(md);
 const text=html.replace(/<[^>]+>/g,'');
 code+=(html.match(/<pre data-lang/g)||[]).length;
 figs+=(html.match(/<figure/g)||[]).length;
 for(const t of html.matchAll(/<table>.*?<\/table>/gs)){
   tables++;
   const widths=Array.from(t[0].matchAll(/<tr>(.*?)<\/tr>/gs),m=>m[1].match(/<t[dh]>/g)?.length);
   if(new Set(widths).size!==1) issues.push([sec.id,'table',widths,t[0].slice(0,110)]);
 }
 if(text.includes('```')||text.includes('{.code-long}'))issues.push([sec.id,'code labels']);
 for (const l of md.matchAll(/^##\s+(\S+)/gm)) if (reader.demos[sec.id + '/' + l[1]]) hooks++;
 for (const [,src] of html.matchAll(/<figure[^>]*><img src="([^"]+)"/g)) {
   assert.ok(sizes[src], src);
   assert.ok(fs.existsSync(path.join(__dirname, '../web', src)), src);
 }
}

assert.deepEqual(issues, []);
assert.equal(hooks, Object.keys(reader.demos).length);
assert.equal(figs, Object.keys(sizes).length);
const last = (id,x) => reader.demos[id][3](x).at(-1);
for (const [target, answer] of [[1,0],[4,1],[15,6]]) {
  assert.equal(last('ch07/7.2',target).active[0],answer);
}
for (const [x, nearest] of [[1,[0]], [10,[1,2]], [30,[4]]]) {
  assert.deepEqual(Array.from(last('ch03/3.5',x).active).sort(),nearest);
}
assert.deepEqual(Array.from(last('ch18/18.3',3).values), [2,6,8,7,6,0]);
assert.equal(last('ch23/23.3',6).values[6],13);
const snippet = 'vector<int> a; if (i < n && x > 0) x |= 3;';
const codeHTML = render('```cpp {.code-long}\n' + snippet + '\n```');
const plain = codeHTML.match(/<pre[^>]*>(.*?)<\/pre>/s)[1].replace(/<[^>]*>/g,'')
  .replaceAll('&lt;','<').replaceAll('&gt;','>').replaceAll('&amp;','&');
assert.equal(plain.trim(),snippet);
console.log('Reader OK', {sections: manifest.sections.length, code, figs, tables, hooks});

// Exercise the reader independently of network and layout, with deterministic block heights.
async function exerciseNavigation() {
  const elements = {};
  const storage = new Map();
  const documentSource = read('index.html');
  const appScript = documentSource.indexOf('<script src="/static/app.js');
  assert.ok(appScript > 0, 'app.js entry missing');
  const index = documentSource.slice(0, appScript);
  assert.ok(index.includes('<script src="/static/reader.js'), 'reader script must precede app.js');
  for (const [,id] of read('reader.js').matchAll(/el\('([^']+)'\)/g)) {
    assert.ok(index.includes('id="' + id + '"'), 'Reader element missing before boot: ' + id);
  }
  function el(id) {
    assert.ok(index.includes('id="' + id + '"'), id);
    return elements[id] ||= {
      addEventListener() {}, setAttribute() {}, replaceChildren() {}, focus() {},
      style: {setProperty() {}}, classList: {toggle() {}},
      querySelector: () => null, querySelectorAll: () => []
    };
  }
  const scroll = el('bookScroll');
  scroll.scrollTop = 0;
  scroll.clientHeight = 400;
  scroll.getBoundingClientRect = () => ({top: 0});
  scroll.scrollTo = options => { scroll.scrollTop = options.top; };
  el('bookWorkspace').querySelector = () => ({});
  let height = 100;
  const content = el('bookContent');
  content.children = Array.from({length: 30}, (_,i) => ({
    get offsetHeight() { return height; },
    getBoundingClientRect: () => ({top: height * i - scroll.scrollTop})
  }));
  el('bookWorkspace').style.setProperty = (_,size) => { height = parseInt(size) === 18 ? 120 : 100; };
  const find = id => manifest.sections.find(s => s.id === id);
  const open = async id => {
    nav.suspend();
    scroll.scrollTop = 0;
    nav.mount(find(id), false);
  };
  const env = vm.createContext({
    document: {getElementById: el, addEventListener() {}},
    window: {addEventListener() {}}, Option: class {},
    matchMedia: () => ({matches: false, addEventListener() {}}),
    localStorage: {getItem: k => storage.get(k), setItem: (k,v) => storage.set(k,v)},
    bookFindSection: find, openBook: open, toast() {}, clearTimeout,
    requestAnimationFrame: fn => fn(), drawBookMindmap() {}, updateBookProgress() {}
  });
  const nav = vm.runInContext(read('reader.js') + '\nbookReader', env);
  nav.init();
  await open('ch07');
  scroll.scrollTop = 335;
  el('readerMark').onclick();
  el('readerLarger').onclick();
  assert.equal(scroll.scrollTop,402);
  nav.jump(content.children[12]);
  assert.equal(scroll.scrollTop,1424);
  await el('readerUndo').onclick();
  assert.equal(scroll.scrollTop,402);
  scroll.scrollTop = 844;
  await open('ch03');
  scroll.scrollTop = 510;
  await el('readerRecall').onclick();
  assert.equal(nav.last('grammar'),'ch07');
  assert.equal(scroll.scrollTop,402);
  await el('readerUndo').onclick();
  assert.equal(nav.last('grammar'),'ch03');
  assert.equal(scroll.scrollTop,510);
  await open('lqa-ch08');
  assert.equal(el('readerRecall').hidden,true);
  assert.equal(nav.last('grammar'),'ch03');
  await open('ch03');
  assert.equal(scroll.scrollTop,510);
  console.log('Reader navigation OK');
}
exerciseNavigation().catch(e => { console.error(e); process.exitCode = 1; });
