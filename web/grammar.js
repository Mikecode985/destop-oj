/* ============================================================
   语法加油站
   - 当前代码体检（本地规则，不把代码发到任何地方）
   - 编译 / 运行 / 逻辑错误的急救卡
   - C++ 语法货架、原书章节联动
   - 5 分钟小练习，记录保存在本机
   ============================================================ */
'use strict';

const GRAMMAR_KEY = 'oj.grammar.v1';

const GRAMMAR_SYMPTOMS = [
  {
    key: 'ce',
    tag: 'CE',
    label: '编译错误',
    short: '红色报错',
    title: '先让编译器把话说完',
    lead: '编译错误通常只看第一条。后面的报错常常是第一处错误的连锁反应。',
    checks: [
      '从上往下读第一条 error，先不管它下面的 note',
      '检查中文分号 `；`、中文括号和全角空格',
      '检查括号、引号、分号是否成对闭合',
      '对照报错行号，先看上一行是否漏了分号',
    ],
    bad: 'for (int i = 0; i < n; i++) {\n    cout << a[i]；\n}',
    good: 'for (int i = 0; i < n; i++) {\n    cout << a[i];\n}',
    book: 'ch02',
    bookLabel: 'C++ 基础补课',
    ask: '请按编译器第一条报错，帮我定位最可能的语法错误，不要直接重写整份代码。',
  },
  {
    key: 'wa',
    tag: 'WA',
    label: '答案错误',
    short: '样例过了',
    title: '样例是路标，不是终点',
    lead: '样例通过只说明最小路径正确。WA 要先怀疑边界、初始化和下标。',
    checks: [
      '用 n = 1、空输入、全相同值各跑一遍',
      '检查循环是否从 0 到 n - 1，而不是到 n',
      '检查变量是否在每组数据前重新初始化',
      '检查答案是否可能为负、溢出或需要取模',
    ],
    bad: 'int sum = 0;\nfor (int i = 0; i <= n; i++)\n    sum += a[i];',
    good: 'int sum = 0;\nfor (int i = 0; i < n; i++)\n    sum += a[i];',
    book: 'ch04',
    bookLabel: '复杂度与边界',
    ask: '我的代码样例通过但答案错误。请只检查边界、下标和初始化，指出最可能的 1 个原因。',
  },
  {
    key: 're',
    tag: 'RE',
    label: '运行错误',
    short: '程序崩了',
    title: '先找越界和除零',
    lead: 'RE 不是“结果不对”，而是程序在某个用例上没有办法继续运行。',
    checks: [
      '检查数组下标是否可能等于 n，或访问空 vector',
      '检查除数是否可能为 0，取模是否可能除以 0',
      '检查递归深度是否超过栈空间',
      '检查是否把局部大数组开在函数内部',
    ],
    bad: 'int a[10];\ncout << a[10] << endl;',
    good: 'vector<int> a(10);\ncout << a[9] << endl;',
    book: 'ch03',
    bookLabel: 'STL 与容器',
    ask: '程序出现运行错误。请优先检查数组越界、空容器、除零和递归深度，不要先改算法。',
  },
  {
    key: 'tle',
    tag: 'TLE',
    label: '超时',
    short: '跑得太慢',
    title: '先数复杂度，再优化常数',
    lead: 'TLE 先看循环层数和数据范围，再考虑 `endl`、频繁拷贝这类常数开销。',
    checks: [
      '把数据范围代进最大循环次数，估一下是不是 10^8 以上',
      '检查是否有 while 循环没有推进变量',
      '把 `endl` 换成 `\\n`，把同步流关闭',
      '能用前缀和、二分、排序或记忆化，就不要重复扫描',
    ],
    bad: 'for (int i = 0; i < n; i++)\n    for (int j = 0; j < n; j++)\n        // n = 1e5 时这里会跑 1e10 次',
    good: '// 先用前缀和 / 二分 / 排序把重复扫描降下来\n// 1e5 的数据通常要接近 O(n log n) 或 O(n)',
    book: 'ch04',
    bookLabel: '复杂度：为什么会超时',
    ask: '我遇到了超时。请根据数据范围估算复杂度，指出最该先改掉的一层循环或常数开销。',
  },
  {
    key: 'io',
    tag: 'I/O',
    label: '输入输出',
    short: '读不进来',
    title: '空格、换行和多组数据',
    lead: '`cin >>` 会跳过空格和换行，`getline` 不会；两者混用时最容易读错。',
    checks: [
      '读完整行前，先用 `cin.ignore()` 吃掉上一行换行',
      '多组数据用 `while (cin >> n)`，不要只读一组',
      '输出末尾空格通常没关系，但不要多输出一行解释',
      '本地自测时，把输入框里的换行也当作真实输入',
    ],
    bad: 'int n;\nstring s;\ncin >> n;\ngetline(cin, s); // 可能读到空串',
    good: 'int n;\nstring s;\ncin >> n;\ncin.ignore();\ngetline(cin, s);',
    book: 'ch02',
    bookLabel: 'C++ 基础补课',
    ask: '请检查我的输入读取方式，特别是 cin、getline、getchar 混用和多组数据的部分。',
  },
  {
    key: 'overflow',
    tag: 'LL',
    label: '整数溢出',
    short: '答案变负',
    title: '先转 long long，再相乘',
    lead: '两个 int 相乘会在 int 里先算完，再赋给 long long 已经来不及了。',
    checks: [
      '乘法前先写 `1LL * a * b`',
      '累加和可能超过 2 × 10^9 时用 long long',
      '输出 long long 用 `%lld` 或 `cout`',
      '取模时每一步都保持数值在范围内',
    ],
    bad: 'int a = 100000, b = 100000;\nlong long c = a * b;',
    good: 'int a = 100000, b = 100000;\nlong long c = 1LL * a * b;',
    book: 'ch04',
    bookLabel: '复杂度与数值范围',
    ask: '请检查我的整数溢出风险，重点看乘法、累加、取模和输出格式。',
  },
];

const GRAMMAR_CARDS = [
  {
    id: 'starter',
    tag: 'BASIC · 01',
    title: '一屏起手式',
    summary: '头文件、快读、main 一次写齐，开新题直接从这里开始。',
    code: `#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;

    return 0;
}`,
    book: 'ch02',
    bookLabel: '第 2 章 · C++ 基础补课',
    tip: '本机使用 g++ 17，`bits/stdc++.h` 可以直接用；不要忘了 `return 0;`。',
  },
  {
    id: 'input',
    tag: 'READ · 02',
    title: '多组输入',
    summary: '读到文件结束为止；比固定读一组更耐造。',
    code: `int n;
while (cin >> n) {
    // 处理这一组数据
    cout << n << '\\n';
}`,
    book: 'ch02',
    bookLabel: '第 2 章 · 输入与循环',
    tip: '题目说“多组数据”时，不要只读一组；while 的条件本身就是读取动作。',
  },
  {
    id: 'vector',
    tag: 'STL · 03',
    title: 'vector 先开好空间',
    summary: '下标访问前，先确认容器里真的有这个位置。',
    code: `int n;
cin >> n;
vector<int> a(n);
for (int i = 0; i < n; i++) {
    cin >> a[i];
}

// 追加元素用 push_back
vector<int> b;
b.push_back(10);`,
    book: 'ch03',
    bookLabel: '第 3 章 · STL 速成',
    tip: '`vector<int> a(n)` 已经有 n 个元素；空 vector 不能直接 `a[0]`。',
  },
  {
    id: 'sort',
    tag: 'STL · 04',
    title: '排序与 lambda',
    summary: '默认升序；自定义顺序时，比较器必须严格。',
    code: `sort(a.begin(), a.end());              // 升序
sort(a.begin(), a.end(), [](int x, int y) {
    return x > y;                       // 降序
});`,
    book: 'ch07',
    bookLabel: '第 7 章 · 排序与二分',
    tip: '比较器不要写 `<=` 或 `>=`；相等时返回 true 会破坏排序规则。',
  },
  {
    id: 'string',
    tag: 'STRING · 05',
    title: '读一整行字符串',
    summary: '`cin >>` 只读一个词，包含空格的整行要用 getline。',
    code: `int n;
string s;
cin >> n;
cin.ignore(numeric_limits<streamsize>::max(), '\\n');
getline(cin, s);`,
    book: 'ch28',
    bookLabel: '第 28 章 · 字符串算法',
    tip: '`cin >> n` 后面的换行还在缓冲区里；先 ignore 再 getline。',
  },
  {
    id: 'number',
    tag: 'NUMBER · 06',
    title: 'long long 防溢出',
    summary: '乘法前先转 1LL；大和也要用 long long 接。',
    code: `int a = 100000, b = 100000;
long long product = 1LL * a * b;

long long sum = 0;
for (int x : a) sum += x;
cout << sum << '\\n';`,
    book: 'ch04',
    bookLabel: '第 4 章 · 复杂度与数值范围',
    tip: '`1LL * a * b` 会先把 a 提升为 long long，再乘 b。',
  },
  {
    id: 'struct',
    tag: 'STRUCT · 07',
    title: '结构体排序',
    summary: '多关键字排序：先比较第一关键字，再比较第二关键字。',
    code: `struct Node { int x, y; };

sort(v.begin(), v.end(), [](const Node &a, const Node &b) {
    if (a.x != b.x) return a.x < b.x;
    return a.y < b.y;
});`,
    book: 'ch03',
    bookLabel: '第 3 章 · 结构体与 STL',
    tip: '先写清楚“谁在前”的规则，再写 lambda；相等时不要返回 true。',
  },
  {
    id: 'debug',
    tag: 'DEBUG · 08',
    title: '用 cerr 照亮路径',
    summary: '调试输出写 stderr，不污染 stdout，也不会影响判题输出。',
    code: `int mid = (l + r) / 2;
cerr << "l=" << l << " r=" << r
     << " mid=" << mid << '\\n';`,
    book: 'ch02',
    bookLabel: '第 2 章 · 本地调试',
    tip: '提交前把 cerr 全部删掉；它不会进入标准输出，但会拖慢程序。',
  },
];

const GRAMMAR_TRACKS = [
  { id: 'io', title: '输入与循环', focus: '整行读取、多组数据、循环边界' },
  { id: 'types', title: '类型与下标', focus: '整数除法、乘法溢出、区间长度' },
  { id: 'stl', title: 'STL 容器', focus: 'vector、map、stack' },
  { id: 'alg', title: 'STL 算法', focus: '排序、二分、去重' },
];

const GRAMMAR_QUIZ = [
  { id: 'line', track: 'io', topic: 'io-line', kind: 'output',
    q: '输入两行，第一行是 3，第二行是 hello world。屏幕上实际输出什么？',
    code: 'int n;\nstring s;\ncin >> n;\ngetline(cin, s);\ncout << "[" << s << "]";',
    answer: '[]', why: 'cin >> n 读到 3 就停，行尾换行仍在缓冲区。getline 读到这个换行，得到空串。要读下一整行，先用 cin.ignore(numeric_limits<streamsize>::max(), \'\\n\') 跳过第一行剩余内容。' },
  { id: 'eof', track: 'io', topic: 'io-multitest', kind: 'choice',
    q: '题目未给组数，每组两个整数，直到文件结束。如果最后只能读到一个整数，哪种循环能保证只处理完整的一组？',
    code: 'int a, b;\n// 补循环条件\nwhile (/* ? */) {\n    cout << a + b << "\\n";\n}',
    options: ['!cin.eof()', 'cin >> a', 'cin >> a >> b', 'a && b'],
    answer: 2, why: '先读 a，再尝试读 b。两个读取都成功，流才为真，循环体才执行。只检查 eof() 或只读 a，都可能处理到半组数据。' },
  { id: 'loop', track: 'io', topic: 'fl-for', kind: 'output',
    q: '循环实际打印哪几个数字？数字之间用空格隔开。',
    code: 'for (int i = 1; i < 4; ++i) {\n    cout << i << " ";\n}',
    answer: '1 2 3', why: 'i 等于 1、2、3 时条件为真。i 加到 4 时先检查 i < 4，条件失败，所以 4 不会进入循环体。' },
  { id: 'division', track: 'types', topic: 'ty-cast', kind: 'output',
    q: 'x 的值是多少？可以输入 2 或 2.0 这样的数值写法。',
    code: 'double x = 5 / 2;',
    answer: 2, numeric: true, why: '两个操作数都是 int，先得到整数 2，再转成 double。把表达式写成 5.0 / 2 才会在除法发生时保留小数。' },
  { id: 'multiply', track: 'types', topic: 'ty-ll', kind: 'choice',
    q: '在本地 OJ 的 32 位 int 环境下，怎样改写才能在乘法发生前提升类型？',
    code: 'int a = 100000, b = 100000;\nlong long total = a * b;',
    options: ['long long total = static_cast<long long>(a * b);', 'long long total = 1LL * a * b;', 'long long total = (a * b) * 1LL;'],
    answer: 1, why: '1LL * a 先得到 long long，接下来的乘法也按 long long 计算。乘完再转，已经来不及避免 int 溢出。' },
  { id: 'range', track: 'types', topic: 'ar-1d', kind: 'output',
    q: '要处理下标 2 到 5，两个端点都算，一共处理几个元素？',
    code: 'for (int i = 2; i <= 5; ++i) {\n    // 处理 a[i]\n}',
    answer: '4', why: '实际访问 2、3、4、5。闭区间 [l, r] 有 r - l + 1 项，左闭右开区间 [l, r) 有 r - l 项。' },
  { id: 'vector', track: 'stl', topic: 'ct-vector', kind: 'choice',
    q: '怎样在空 vector 的尾部添加一个值为 7 的元素？',
    code: 'vector<int> v;\n// 补一行',
    options: ['v.reserve(1); v[0] = 7;', 'v[0] = 7;', 'v.push_back(7);'],
    answer: 2, why: '空 vector 的 size 是 0。reserve 只预留容量，不创建元素。push_back 把 7 作为新元素加进去，size 才变成 1。' },
  { id: 'map', track: 'stl', topic: 'ct-map', kind: 'output',
    q: '最后输出的 size() 是多少？',
    code: 'map<int, int> cnt;\nint before = cnt[42];\ncout << cnt.size();',
    answer: '1', why: '对不存在的键使用 [] 会插入这个键，并将 int 值初始化为 0。只想查询键是否存在，用 find 或 count。' },
  { id: 'stack', track: 'stl', topic: 'ct-stack', kind: 'output',
    q: '最后一行会打印什么？',
    code: 'stack<int> s;\ns.push(3);\ns.push(8);\ns.pop();\ncout << s.top();',
    answer: '3', why: '栈后进先出。8 是最后压入的，所以先被 pop() 移除，3 成为新的栈顶。pop() 本身不返回被移除的值。' },
  { id: 'sort', track: 'alg', topic: 'al-sort', kind: 'choice',
    q: '想让 v 按从大到小排列，哪种写法对？',
    code: 'vector<int> v = {4, 1, 3};',
    options: ['sort(v.begin(), v.end());', 'sort(v.rbegin(), v.rend());', 'reverse(v.begin(), v.end());'],
    answer: 1, why: 'sort 默认在给定的迭代器方向上升序。反向迭代器从尾走向头，因此从 v 的头部看是降序。reverse 只反转原顺序。' },
  { id: 'bound', track: 'alg', topic: 'al-bound', kind: 'output',
    q: '最后输出的零基下标是多少？',
    code: 'vector<int> v = {1, 3, 3, 5};\nauto it = lower_bound(v.begin(), v.end(), 3);\ncout << it - v.begin();',
    answer: '1', why: 'lower_bound 找第一个大于等于目标的位置。下标 1 是第一个 3；若用 upper_bound，会找第一个严格大于 3 的值，下标为 3。' },
  { id: 'unique', track: 'alg', topic: 'al-unique', kind: 'output',
    q: '下面代码最后输出的 v.size() 是多少？',
    code: 'vector<int> v = {1, 1, 2, 2};\nauto last = unique(v.begin(), v.end());\ncout << v.size();',
    answer: '4', why: 'unique 把相邻重复项压到逻辑末尾之后，并返回新逻辑结尾。它不改变容器 size。再执行 v.erase(last, v.end()) 才会实际缩短容器。' },
];

let grammar = null;
let grammarLib = null;
let grammarState = {
  view: 'practice',
  track: 'io',
  symptom: 'ce',
  card: 'starter',
  libCat: 'io',
  libTopic: null,
  libQuery: '',
  libRun: {},
  libSearchFocus: null,
  quiz: null,
  quizIndex: 0,
  quizSelected: -1,
  quizInput: '',
  quizReview: false,
  quizDone: false,
  quizResult: [],
  scannedCode: null,
  diagnostics: [],
  focusLine: null,
};

/* ---------------- 基础工具 ---------------- */

function grammarEsc(value) {
  return String(value == null ? '' : value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function grammarToday() {
  const d = new Date();
  return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
}

function grammarLoad() {
  let saved = null;
  try { saved = JSON.parse(localStorage.getItem(GRAMMAR_KEY) || 'null'); } catch (e) { }
  const base = {
    v: 1,
    visits: 0,
    scans: 0,
    copies: 0,
    drills: { answered: 0, correct: 0, sets: 0, best: 0, streak: 0, lastDate: '' },
    daily: { date: '', answered: 0, correct: 0 },
    learned: {},
    practice: {},
    lib: { cat: '', topic: '' },
  };
  if (!saved || typeof saved !== 'object') return base;
  const result = Object.assign(base, saved);
  result.drills = Object.assign(base.drills, saved.drills || {});
  result.daily = Object.assign(base.daily, saved.daily || {});
  result.learned = Object.assign({}, saved.learned || {});
  result.practice = Object.assign({}, saved.practice || {});
  result.lib = Object.assign({ cat: '', topic: '' }, saved.lib || {});
  return result;
}

function grammarSave() {
  if (!grammar) return;
  try { localStorage.setItem(GRAMMAR_KEY, JSON.stringify(grammar)); } catch (e) { }
}

function grammarTodayStats() {
  if (!grammar || grammar.daily.date !== grammarToday()) {
    return { date: grammarToday(), answered: 0, correct: 0 };
  }
  return grammar.daily;
}

function grammarRecordAnswer(correct) {
  if (!grammar) return;
  const today = grammarToday();
  if (grammar.daily.date !== today) grammar.daily = { date: today, answered: 0, correct: 0 };
  grammar.drills.answered += 1;
  grammar.drills.correct += correct ? 1 : 0;
  grammar.drills.streak = correct ? (grammar.drills.streak || 0) + 1 : 0;
  grammar.drills.lastDate = today;
  grammar.daily.answered += 1;
  grammar.daily.correct += correct ? 1 : 0;
  grammarSave();
}

function grammarCurrentCode() {
  const editor = document.getElementById('code');
  return editor ? editor.value : '';
}

function grammarCurrentProblem() {
  try { return state && state.current ? state.current : null; } catch (e) { return null; }
}

function grammarIssueLine(code, index) {
  if (index == null || index < 0) return null;
  return code.slice(0, index).split('\n').length;
}

function grammarIssue(severity, title, message, fix, line) {
  return { severity, title, message, fix, line: line || null };
}

/* ---------------- 本地代码体检 ---------------- */

function grammarDiagnose(code) {
  const issues = [];
  if (!code || !code.trim()) return issues;
  const hasBits = /#include\s*<\s*bits\/stdc\+\+\.h\s*>/.test(code);
  const hasIostream = /#include\s*<\s*iostream\s*>/.test(code);
  const hasUsing = /using\s+namespace\s+std\s*;/.test(code);
  const hasStandardCall = /(?:cin|cout|vector|string|map|set|sort|pair|queue|priority_queue)\b/.test(code);
  const hasMain = /int\s+main\s*\(/.test(code);
  const hasReturn = /return\s+0\s*;/.test(code);
  const hasIos = /ios\s*::\s*sync_with_stdio/.test(code);
  const hasCin = /cin\s*>>/.test(code);
  const hasGetline = /getline\s*\(/.test(code);
  const hasIgnore = /cin\s*\.\s*ignore\s*\(/.test(code);
  const hasEndl = /endl/.test(code);
  const hasLoop = /(?:for|while)\s*\(/.test(code);

  if (!hasBits) {
    issues.push(grammarIssue(
      'tip', '还没有使用万能头',
      hasIostream ? '当前用的是 <iostream>，本机 g++17 支持更省事的 <bits/stdc++.h>。' : '代码里没有找到标准库头文件。',
      '#include <bits/stdc++.h>',
      null
    ));
  }
  if (hasStandardCall && !hasUsing && !/\bstd\s*::/.test(code)) {
    const idx = code.search(/(?:cin|cout|vector|string|map|set|sort|pair)\b/);
    issues.push(grammarIssue(
      'warn', '标准库名字没有来源',
      '用了 cin / cout / vector 等名字，但没有 `using namespace std;`，也没有写 `std::`。',
      '加一行 `using namespace std;`，或写成 `std::cin` / `std::vector`。',
      grammarIssueLine(code, idx)
    ));
  }
  if (!hasMain) {
    issues.push(grammarIssue(
      'error', '没有找到 main 函数',
      '判题程序需要从 `int main()` 开始执行；检查是否只写了函数或注释。',
      'int main() { ... return 0; }',
      null
    ));
  }
  if (hasMain && !hasReturn) {
    const idx = code.search(/int\s+main\s*\(/);
    issues.push(grammarIssue(
      'warn', 'main 没有 return 0',
      '本机 g++ 通常能容忍，但标准写法应在 main 末尾 `return 0;`。',
      '在 main 的最后一个 `}` 前补 `return 0;`。',
      grammarIssueLine(code, idx)
    ));
  }
  if (hasCin && !hasIos) {
    const idx = code.search(/cin\s*>>/);
    issues.push(grammarIssue(
      'tip', '可以关掉同步流',
      '数据量大时，`cin` 默认和 stdio 同步，可能拖慢输入。',
      '在 main 开头加 `ios::sync_with_stdio(false); cin.tie(nullptr);`。',
      grammarIssueLine(code, idx)
    ));
  }
  if (hasGetline && hasCin && !hasIgnore) {
    const idx = code.search(/getline\s*\(/);
    issues.push(grammarIssue(
      'warn', 'getline 前可能吃不到换行',
      '如果前面刚用 `cin >>` 读了数字，缓冲区里可能还有一个换行，getline 会先读到它。',
      '在 `getline` 前加 `cin.ignore();`，或统一使用一种读入方式。',
      grammarIssueLine(code, idx)
    ));
  }
  if (hasEndl && hasLoop) {
    const idx = code.search(/endl/);
    issues.push(grammarIssue(
      'tip', '循环里的 endl 会拖慢输出',
      '`endl` 每次都会刷新流；大量输出时通常只需换行 `\\n`。',
      '把循环里的 `endl` 换成 `\\n`。',
      grammarIssueLine(code, idx)
    ));
  }

  // 中文标点：排除 // 行注释和字符串中的内容，尽量少误报。
  const chineseMarks = /[；，（）｛｝【】“”]/g;
  let m;
  while ((m = chineseMarks.exec(code)) !== null) {
    const lineStart = code.lastIndexOf('\n', m.index - 1) + 1;
    const lineEnd = code.indexOf('\n', m.index);
    const lineText = code.slice(lineStart, lineEnd < 0 ? code.length : lineEnd);
    const commentAt = lineText.indexOf('//');
    if (commentAt >= 0 && commentAt < m.index - lineStart) continue;
    const quoteCount = (lineText.slice(0, m.index - lineStart).match(/"/g) || []).length;
    if (quoteCount % 2 === 1) continue;
    issues.push(grammarIssue(
      'error', '代码里出现了中文标点',
      '编译器会把中文全角标点当成未知字符，常见于复制题面或输入法未切回英文时。',
      '把中文标点改成英文半角 `; , ( ) { }`。',
      grammarIssueLine(code, m.index)
    ));
    break;
  }

  const emptyLoop = /for\s*\([^)]*\)\s*;/.exec(code);
  if (emptyLoop) {
    issues.push(grammarIssue(
      'warn', '循环体只有一个分号',
      '`for (...);` 表示循环体为空，后面的代码可能并不是循环的一部分。',
      '去掉分号，补上 `{ ... }` 循环体。',
      grammarIssueLine(code, emptyLoop.index)
    ));
  }

  const assignmentIf = /if\s*\([^)]*(?<![=!<>])=(?!=)[^)]*\)/.exec(code);
  if (assignmentIf) {
    issues.push(grammarIssue(
      'warn', 'if 条件里像是赋值',
      '`if (a = b)` 是赋值，不是比较；条件值会变成 b 的值。',
      '如果本意是比较，改成 `if (a == b)`。',
      grammarIssueLine(code, assignmentIf.index)
    ));
  }

  const largeArray = /\b(?:int|long\s+long|char|double)\s+\w+\s*\[\s*(\d{7,})\s*\]/.exec(code);
  if (largeArray) {
    issues.push(grammarIssue(
      'warn', '局部大数组可能爆栈',
      '函数内部的数组放在栈上， `' + largeArray[1] + '` 个元素可能超过栈空间。',
      '把大数组移到全局变量，或用 `vector` 动态分配。',
      grammarIssueLine(code, largeArray.index)
    ));
  }

  const intMul = /\bint\s+\w+\s*=\s*\w+\s*\*\s*\w+\s*;/.exec(code);
  if (intMul && !/1LL\s*\*/.test(code)) {
    issues.push(grammarIssue(
      'tip', '乘法前确认类型',
      '如果两个乘数都是 int，乘积会先按 int 计算，再赋给别的类型。',
      '需要大数时写成 `1LL * a * b`。',
      grammarIssueLine(code, intMul.index)
    ));
  }

  issues.sort((a, b) => {
    const order = { error: 0, warn: 1, tip: 2 };
    if (a.line == null && b.line != null) return 1;
    if (b.line == null && a.line != null) return -1;
    return (order[a.severity] - order[b.severity]) || ((a.line || 0) - (b.line || 0));
  });
  return issues.slice(0, 9);
}

function grammarScan() {
  const code = grammarCurrentCode();
  grammarState.scannedCode = code;
  grammarState.diagnostics = grammarDiagnose(code);
  grammarState.focusLine = null;
  if (grammar) {
    grammar.scans = (grammar.scans || 0) + 1;
    grammarSave();
  }
  grammarRender();
}

/* ---------------- 渲染 ---------------- */

function grammarCodePreview(code, diagnostics) {
  if (!code || !code.trim()) {
    return `<div class="grammar-code-empty"><b>waiting for code</b>编辑器里还没有代码。<br>先插入起手式，或写几行再回来体检。</div>`;
  }
  const lines = code.split('\n');
  const flags = new Set(diagnostics.map((d) => d.line).filter(Boolean));
  const show = lines.slice(0, 20);
  const rows = show.map((line, i) => {
    const no = i + 1;
    const flag = flags.has(no) ? ' flag' : '';
    return `<div class="grammar-code-line${flag}"><span class="num">${no}</span><span class="txt">${grammarEsc(line || ' ')}</span></div>`;
  }).join('');
  const more = lines.length > 20 ? `<div class="grammar-code-more">+ ${lines.length - 20} 行 · 在编辑器中查看完整代码</div>` : '';
  return `<div class="grammar-code-lines">${rows}${more}</div>`;
}

function grammarDiagnosticsHtml(diagnostics) {
  if (!diagnostics.length) {
    return `<div class="grammar-diag-empty"><b>体检通过</b>没有发现明显的语法风险。<br>继续写核心逻辑，赛后再回来体检一次。</div>`;
  }
  const sevLabel = { error: '错误', warn: '注意', tip: '提示' };
  const sevMark = { error: '!', warn: '!', tip: 'i' };
  return diagnostics.map((d, i) => `
    <button class="grammar-diagnostic ${d.severity}" type="button" data-g-line="${d.line || ''}" title="在编辑器中定位">
      <span class="grammar-diag-mark">${sevMark[d.severity] || 'i'}</span>
      <span class="grammar-diag-main">
        <span class="grammar-diag-title">${grammarEsc(d.title)}${d.line ? `<b>L${d.line}</b>` : ''}</span>
        <span class="grammar-diag-msg">${grammarEsc(d.message)}</span>
        <span class="grammar-diag-fix">→ ${grammarEsc(d.fix)}</span>
      </span>
    </button>`).join('') + `<div class="grammar-diags-foot"><span class="grammar-scan-status ${diagnostics.some((d) => d.severity === 'error') ? 'error' : 'warn'}">${sevLabel[diagnostics[0].severity] || '提示'}级问题 · ${diagnostics.length} 条</span></div>`;
}

function grammarHeroHtml() {
  const today = grammarTodayStats();
  const pending = GRAMMAR_QUIZ.filter((q) => grammar.practice[q.id] === 'retry').length;
  const views = [['practice','专项训练'], ['manual','语法手册'], ['diagnose','代码排错']];
  return `<div class="g-study-head">
    <div><h1>语法加油站</h1><p>C++17 · 读代码、写输出、查易错点</p></div>
    <div class="g-study-metrics"><span>今日答对 <b>${today.correct} / ${today.answered}</b></span><span>待复练 <b>${pending}</b></span></div>
  </div>
  <nav class="g-study-nav" aria-label="语法加油站">${views.map(([id,label]) =>
    `<button type="button" data-g-view="${id}" aria-pressed="${grammarState.view === id}">${label}</button>`).join('')}</nav>`;
}

function grammarScanHtml() {
  const code = grammarCurrentCode();
  const codeHash = code;
  if (grammarState.scannedCode !== codeHash) {
    grammarState.scannedCode = codeHash;
    grammarState.diagnostics = grammarDiagnose(code);
  }
  const issueCount = grammarState.diagnostics.length;
  const errorCount = grammarState.diagnostics.filter((d) => d.severity === 'error').length;
  const statusClass = !code.trim() ? '' : (errorCount ? 'error' : (issueCount ? 'warn' : ''));
  const statusText = !code.trim() ? '待检测' : (errorCount ? `${errorCount} 个错误` : (issueCount ? `${issueCount} 条提示` : '未发现常见问题'));
  return `
    <section class="grammar-scan" id="grammarScanner">
      <header class="grammar-scan-head">
        <div class="grammar-scan-title"><i></i>当前代码体检</div>
        <span class="grammar-scan-status ${statusClass}">${statusText}</span>
        <button class="grammar-btn subtle" type="button" data-g-scan>重新扫描</button>
      </header>
      <div class="grammar-scan-grid">
        <div class="grammar-codebox" aria-label="当前编辑器代码">${grammarCodePreview(code, grammarState.diagnostics)}</div>
        <div class="grammar-diags">
          <div class="grammar-diags-head"><span>静态检查线索</span><b>${issueCount ? issueCount + ' 条结果' : '0 条结果'}</b></div>
          ${grammarDiagnosticsHtml(grammarState.diagnostics)}
          ${code.trim() ? `<div class="grammar-diags-foot"><button class="grammar-btn subtle" type="button" data-g-ask>把体检结果交给 AI</button></div>` : ''}
        </div>
      </div>
    </section>`;
}

function grammarSymptomHtml() {
  const selected = grammarState.symptom;
  const symptom = GRAMMAR_SYMPTOMS.find((s) => s.key === selected);
  return `
    <section class="grammar-panel">
      <div class="grammar-panel-head"><div><span class="grammar-section-num">01 · TRIAGE</span><h3>对症下药</h3></div><span class="grammar-label">6 EMERGENCY CARDS</span></div>
      <div class="grammar-symptom-grid">
        ${GRAMMAR_SYMPTOMS.map((s) => `<button class="grammar-symptom ${selected === s.key ? 'on' : ''}" type="button" data-g-symptom="${s.key}"><span>${s.tag}</span><b>${grammarEsc(s.label)}</b><small>${grammarEsc(s.short)}</small></button>`).join('')}
      </div>
      ${symptom ? `
        <div class="grammar-triage-detail">
          <div class="grammar-triage-title"><span>${symptom.tag}</span>${grammarEsc(symptom.title)}</div>
          <p class="grammar-triage-lead">${grammarEsc(symptom.lead)}</p>
          <ul class="grammar-check-list">${symptom.checks.map((x) => `<li>${grammarEsc(x)}</li>`).join('')}</ul>
          <div class="grammar-triage-demo">
            <div class="grammar-demo bad"><span>坑 / BEFORE</span><pre>${grammarEsc(symptom.bad)}</pre></div>
            <div class="grammar-demo good"><span>修 / AFTER</span><pre>${grammarEsc(symptom.good)}</pre></div>
          </div>
          <div class="grammar-triage-actions">
            <button class="grammar-card-book" type="button" data-g-book="${symptom.book}" data-g-book-label="${grammarEsc(symptom.bookLabel)}">去原书 · ${grammarEsc(symptom.bookLabel)}</button>
            <button class="grammar-btn subtle" type="button" data-g-copy-symptom="${symptom.key}">复制修法</button>
            <button class="grammar-btn subtle" type="button" data-g-ask-symptom="${symptom.key}">请教 AI</button>
          </div>
        </div>` : ''}
    </section>`;
}

function grammarCardsHtml() {
  const selected = GRAMMAR_CARDS.find((c) => c.id === grammarState.card) || GRAMMAR_CARDS[0];
  return `
    <section class="grammar-panel" id="grammarCards">
      <div class="grammar-panel-head"><div><span class="grammar-section-num">02 · SHELF</span><h3>语法货架</h3></div><span class="grammar-label">8 QUICK CARDS</span></div>
      <div class="grammar-card-grid">
        ${GRAMMAR_CARDS.map((c) => `<button class="grammar-card ${selected.id === c.id ? 'on' : ''}" type="button" data-g-card="${c.id}"><span class="grammar-card-top"><span class="grammar-card-tag">${c.tag}</span><span class="grammar-card-icon">↗</span></span><b>${grammarEsc(c.title)}</b><small>${grammarEsc(c.summary)}</small></button>`).join('')}
      </div>
      ${selected ? `
        <div class="grammar-card-pre"><span>${selected.tag} · SNIPPET</span><pre>${grammarEsc(selected.code)}</pre></div>
        <p class="grammar-triage-lead">${grammarEsc(selected.tip)}</p>
        <div class="grammar-card-actions">
          <button class="grammar-card-book" type="button" data-g-book="${selected.book}" data-g-book-label="${grammarEsc(selected.bookLabel)}">去原书 · ${grammarEsc(selected.bookLabel)}</button>
          <button class="grammar-btn subtle" type="button" data-g-copy-card="${selected.id}">复制片段</button>
          <button class="grammar-btn subtle" type="button" data-g-ask-card="${selected.id}">请 AI 讲这张卡</button>
        </div>` : ''}
    </section>`;
}

/* ---------------- 语法手册（全常用语法讲解） ---------------- */

function grammarLoadLib() {
  fetch('/static/grammar_lib.json?v=20261119g3')
    .then((r) => (r.ok ? r.json() : Promise.reject(new Error('HTTP ' + r.status))))
    .then((data) => {
      grammarLib = data;
      const ids = new Set((data.topics || []).map((t) => t.id));
      const cats = new Set((data.categories || []).map((c) => c.id));
      if (grammar && grammar.lib) {
        if (cats.has(grammar.lib.cat)) grammarState.libCat = grammar.lib.cat;
        if (ids.has(grammar.lib.topic)) grammarState.libTopic = grammar.lib.topic;
      }
      if (!grammarState.libTopic && data.topics && data.topics.length) grammarState.libTopic = data.topics[0].id;
      grammarRender();
    })
    .catch(() => {
      grammarLib = { categories: [], topics: [], error: true };
      grammarRender();
    });
}

function grammarLibAll() {
  return (grammarLib && grammarLib.topics) || [];
}

function grammarLibFiltered() {
  const q = grammarState.libQuery.trim().toLowerCase();
  return grammarLibAll().filter((t) => {
    if (!q && t.cat !== grammarState.libCat) return false;
    if (!q) return true;
    const hay = (t.title + ' ' + t.summary + ' ' + t.id + ' ' + (t.points || []).join(' ')).toLowerCase();
    return hay.includes(q);
  });
}

function grammarLibCurrent() {
  const list = grammarLibFiltered();
  const found = list.find((t) => t.id === grammarState.libTopic);
  return found || list[0] || null;
}

function grammarLearnedCount() {
  if (!grammar || !grammar.learned) return 0;
  const ids = new Set(grammarLibAll().map((t) => t.id));
  return Object.keys(grammar.learned).filter((id) => ids.has(id)).length;
}

function grammarInline(text) {
  return grammarEsc(text).replace(/`([^`]+)`/g, '<code>$1</code>');
}

/* 轻量 C++ 高亮：注释 / 字符串 / 预处理 / 数字 / 关键字 / 类型与库名字 */
const GRAMMAR_HL_RE = /(\/\/[^\n]*|\/\*[^\n]*?\*\/)|("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|(#\s*[a-z_]+)|(\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?(?:LL|ll|ULL|ull|f|F)?\b)|(\b(?:if|else|for|while|do|switch|case|default|break|continue|return|struct|class|template|typename|namespace|using|typedef|const|constexpr|static|inline|auto|decltype|sizeof|operator|new|delete|try|catch|throw|public|private|protected|virtual|override|explicit|friend|enum|union|extern|goto|signed|unsigned|true|false|nullptr|this|and|or|not)\b)|(\b(?:int|long|short|char|bool|void|double|float|wchar_t|char16_t|char32_t|size_t|streamsize|vector|string|map|set|multiset|multimap|unordered_map|unordered_set|pair|tuple|stack|queue|deque|priority_queue|bitset|array|list|function|initializer_list|numeric_limits|mt19937|mt19937_64|random_device|uniform_int_distribution|chrono|steady_clock|system_clock|milliseconds|microseconds|duration_cast|__int128|cout|cin|cerr|endl|ios|sort|stable_sort|lower_bound|upper_bound|binary_search|unique|reverse|rotate|next_permutation|prev_permutation|min|max|min_element|max_element|minmax_element|accumulate|count|count_if|fill|fill_n|swap|move|make_pair|make_tuple|tie|get|begin|end|rbegin|rend|push_back|pop_back|emplace_back|push_front|pop_front|insert|erase|find|size|empty|clear|resize|reserve|capacity|back|front|top|push|pop|substr|npos|to_string|stoi|stoll|stod|strlen|strcpy|memcpy|memset|printf|scanf|sprintf|sscanf|snprintf|getchar|putchar|getline|ignore|fixed|setprecision|boolalpha|setw|setfill|left|right|scientific|abs|fabs|sqrt|pow|ceil|floor|round|llround|log|log2|log10|exp|sin|cos|tan|atan2|gcd|lcm|__gcd|__builtin_popcount|__builtin_popcountll|__builtin_ctz|__builtin_clz|assert|freopen|exit|isdigit|isalpha|isalnum|isspace|tolower|toupper|multiplies|greater|less|shuffle|ignore)\b)/g;

function grammarHighlightLine(line) {
  let out = '';
  let last = 0;
  let m;
  GRAMMAR_HL_RE.lastIndex = 0;
  while ((m = GRAMMAR_HL_RE.exec(line)) !== null) {
    out += grammarEsc(line.slice(last, m.index));
    const cls = m[1] ? 'c' : m[2] ? 's' : m[3] ? 'p' : m[4] ? 'n' : m[5] ? 'k' : 't';
    out += '<span class="tk-' + cls + '">' + grammarEsc(m[0]) + '</span>';
    last = m.index + m[0].length;
  }
  out += grammarEsc(line.slice(last));
  return out || ' ';
}

function grammarCodeLines(code) {
  return code.split('\n').map((ln, i) =>
    `<div class="gml-cl"><span class="gml-ln">${i + 1}</span><span class="gml-lc">${grammarHighlightLine(ln)}</span></div>`
  ).join('');
}

function grammarMark(text, q) {
  const safe = grammarEsc(text);
  if (!q) return safe;
  const eq = grammarEsc(q);
  const idx = safe.toLowerCase().indexOf(eq.toLowerCase());
  if (idx < 0) return safe;
  return safe.slice(0, idx) + '<mark>' + safe.slice(idx, idx + eq.length) + '</mark>' + safe.slice(idx + eq.length);
}

function grammarNormOut(s) {
  return String(s == null ? '' : s).replace(/\r\n/g, '\n').split('\n').map((l) => l.replace(/\s+$/, '')).join('\n').replace(/^\n+|\n+$/g, '');
}

function grammarManualHtml() {
  if (!grammarLib) {
    return `<section class="grammar-panel" id="grammarManual"><div class="grammar-panel-head"><div><span class="grammar-section-num">03 · MANUAL</span><h3>语法手册</h3></div><span class="grammar-label">LOADING…</span></div><p class="grammar-triage-lead">正在加载手册内容…</p></section>`;
  }
  if (grammarLib.error || !grammarLibAll().length) {
    return `<section class="grammar-panel" id="grammarManual"><div class="grammar-panel-head"><div><span class="grammar-section-num">03 · MANUAL</span><h3>语法手册</h3></div><span class="grammar-label">OFFLINE</span></div><p class="grammar-triage-lead">手册数据没有加载成功，刷新页面重试；体检与急救卡不受影响。</p></section>`;
  }
  const cats = grammarLib.categories || [];
  const all = grammarLibAll();
  const list = grammarLibFiltered();
  const cur = grammarLibCurrent();
  const learned = grammar.learned || {};
  const searching = !!grammarState.libQuery.trim();
  const rail = cats.map((c) => {
    const ts = all.filter((t) => t.cat === c.id);
    const done = ts.filter((t) => learned[t.id]).length;
    const on = !searching && grammarState.libCat === c.id;
    return `<button class="gml-cat ${on ? 'on' : ''}" type="button" data-g-lib-cat="${c.id}" title="${grammarEsc(c.desc)}">
      <span class="gml-cat-en">${grammarEsc(c.en)}</span><b>${grammarEsc(c.name)}</b>
      <span class="gml-cat-cnt">${done}/${ts.length}</span>
      <span class="gml-cat-bar"><i style="width:${ts.length ? Math.round((done / ts.length) * 100) : 0}%"></i></span></button>`;
  }).join('');
  const items = list.map((t, i) => {
    const on = cur && cur.id === t.id;
    const lv = t.level || 1;
    const catTag = searching ? `<span class="gml-item-cat">${grammarEsc((cats.find((c) => c.id === t.cat) || {}).en || t.cat)}</span>` : '';
    return `<button class="gml-item ${on ? 'on' : ''} ${learned[t.id] ? 'done' : ''}" type="button" data-g-lib-topic="${t.id}" style="--i:${Math.min(i, 12)}">
      <span class="gml-lv lv${lv}">${lv}</span><span class="gml-item-t">${grammarMark(t.title, grammarState.libQuery.trim())}</span>
      ${catTag}<span class="gml-item-mark">${learned[t.id] ? '✓' : ''}</span></button>`;
  }).join('') || '<div class="gml-empty">没有匹配的讲次，换个关键词试试。</div>';
  let detail = '<div class="gml-empty">这一类还没有讲次。</div>';
  if (cur) {
    const run = grammarState.libRun[cur.id];
    const lvName = { 1: '入门', 2: '进阶', 3: '高手' }[cur.level || 1];
    let runBox = '';
    if (run && run.status === 'running') {
      runBox = '<div class="gml-run running"><b>COMPILING…</b><span>本机 g++17 正在编译并运行示例</span></div>';
    } else if (run && run.status === 'ok') {
      runBox = `<div class="gml-run ok"><b>✓ 输出与期望一致${run.time != null ? ` · ${run.time} ms` : ''}</b><pre>${grammarEsc(run.actual)}</pre></div>`;
    } else if (run && run.status === 'bad') {
      runBox = `<div class="gml-run bad"><b>× ${grammarEsc(run.verdict || '输出不一致')}</b><span>实际输出</span><pre>${grammarEsc(run.actual || '(空)')}</pre><span>期望输出</span><pre>${grammarEsc(cur.output)}</pre>${run.stderr ? `<span>stderr</span><pre>${grammarEsc(run.stderr)}</pre>` : ''}</div>`;
    } else if (run && run.status === 'err') {
      runBox = `<div class="gml-run bad"><b>× 运行请求失败</b><pre>${grammarEsc(run.actual)}</pre></div>`;
    }
    detail = `
      <div class="gml-detail">
        <div class="gml-detail-head">
          <span class="gml-lv lv${cur.level || 1}">${cur.level || 1}</span>
          <div><h4 id="grammarLectureTitle" tabindex="-1">${grammarEsc(cur.title)}</h4><span class="gml-detail-sub">${grammarEsc(lvName)} · ${grammarEsc(cur.id)}</span></div>
          <button class="gml-learn ${learned[cur.id] ? 'on' : ''}" type="button" data-g-lib-learn="${cur.id}">${learned[cur.id] ? '✓ 已学' : '标记已学'}</button>
        </div>
        <p class="gml-summary">${grammarEsc(cur.summary)}</p>
        <ul class="gml-points">${(cur.points || []).map((p) => `<li>${grammarInline(p)}</li>`).join('')}</ul>
        <div class="gml-code">
          <div class="gml-code-head"><span>RUNNABLE EXAMPLE · C++17</span>
            <span class="gml-code-actions">
              <button class="grammar-btn subtle" type="button" data-g-lib-run="${cur.id}" ${run?.status === 'running' ? 'disabled' : ''}>运行示例</button>
              <button class="grammar-btn subtle" type="button" data-g-lib-copy="${cur.id}">复制</button>
            </span>
          </div>
          <div class="gml-code-pre">${grammarCodeLines(cur.code)}</div>
          ${cur.input ? `<div class="gml-io"><span>stdin</span><pre>${grammarEsc(cur.input)}</pre></div>` : ''}
          <div class="gml-io"><span>期望 stdout</span><pre>${grammarEsc(cur.output)}</pre></div>
          ${runBox}
        </div>
        <div class="gml-pits"><span class="gml-pits-title">PITFALLS · 易坑</span><ul>${(cur.pitfalls || []).map((p) => `<li>${grammarInline(p)}</li>`).join('')}</ul></div>
        <div class="gml-actions">
          <button class="grammar-card-book" type="button" data-g-book="${cur.book}" data-g-book-label="${grammarEsc(cur.bookLabel || '')}">去原书 · ${grammarEsc(cur.bookLabel || cur.book)}</button>
          <button class="grammar-btn subtle" type="button" data-g-lib-insert="${cur.id}">放入编辑器</button>
          <button class="grammar-btn subtle" type="button" data-g-lib-ask="${cur.id}">请 AI 讲这一讲</button>
          <button class="grammar-btn primary" type="button" data-g-lib-next="${cur.id}">下一讲 →</button>
        </div>
      </div>`;
  }
  return `
    <section class="grammar-panel" id="grammarManual">
      <div class="grammar-panel-head"><div><span class="grammar-section-num">03 · MANUAL</span><h3>语法手册 · 常用语法全讲解</h3></div><span class="grammar-label">${all.length} LECTURES · ${grammarLearnedCount()} LEARNED</span></div>
      <div class="gml-layout">
        <aside class="gml-rail">${rail}</aside>
        <div class="gml-main">
          <div class="gml-listhead">
            <input id="grammarLibSearch" class="gml-search" type="search" placeholder="搜索语法：lower_bound / 引用 / 取模 / lambda…（按 / 聚焦，Enter 打开首条，Esc 清空）" value="${grammarEsc(grammarState.libQuery)}" autocomplete="off">
            <span class="gml-listcnt">${searching ? '全站搜索 · ' + list.length + ' 讲' : (cats.find((c) => c.id === grammarState.libCat) || {}).name + ' · ' + list.length + ' 讲'}</span>
          </div>
          <div class="gml-list">${items}</div>
          ${detail}
        </div>
      </div>
    </section>`;
}

function grammarLibRun(id) {
  const t = grammarLibAll().find((x) => x.id === id);
  if (!t || grammarState.libRun[id]?.status === 'running') return;
  grammarState.libRun[id] = { status: 'running' };
  grammarRender();
  fetch('/api/selfrun', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ code: t.code, input: t.input || '' }),
  })
    .then((r) => r.json())
    .then((res) => {
      const c = (res.cases || [])[0] || {};
      const ok = res.verdict === 'OK' && grammarNormOut(c.actual) === grammarNormOut(t.output);
      grammarState.libRun[id] = { status: ok ? 'ok' : 'bad', verdict: res.verdict || res.error || 'WA', actual: c.actual || res.message || res.error || '', stderr: c.stderr || '', time: c.time != null ? Math.round(c.time) : null };
      grammarRender();
    })
    .catch((e) => {
      grammarState.libRun[id] = { status: 'err', actual: String(e && e.message ? e.message : e) };
      grammarRender();
    });
}

function grammarLibInsert(id) {
  const t = grammarLibAll().find((x) => x.id === id);
  if (!t) return;
  const draft = grammarCurrentCode();
  if (draft.trim() && draft !== TEMPLATE && draft !== t.code && !confirm('用手册示例替换当前编辑器草稿？')) return;
  if (typeof editorSetValue === 'function') editorSetValue(t.code, 0, 0);
  else {
    const ed = document.getElementById('code');
    if (ed) ed.value = t.code;
  }
  if (typeof setView === 'function') setView('oj');
  grammarToast('示例已放入编辑器 · ' + t.title);
}

function grammarLibLearn(id) {
  if (!grammar) return;
  if (!grammar.learned) grammar.learned = {};
  if (grammar.learned[id]) delete grammar.learned[id];
  else grammar.learned[id] = grammarToday();
  grammarSave();
  grammarRender();
  grammarToast(grammar.learned[id] ? '已标记学会：' + id : '已取消标记：' + id);
}

function grammarLibRemember() {
  if (!grammar) return;
  grammar.lib = { cat: grammarState.libCat, topic: grammarState.libTopic || '' };
  grammarSave();
}

function grammarLibNext(id) {
  const list = grammarLibFiltered();
  if (!list.length) return;
  const idx = Math.max(0, list.findIndex((t) => t.id === id));
  const learned = (grammar && grammar.learned) || {};
  const order = list.slice(idx + 1).concat(list.slice(0, idx + 1));
  const pick = order.find((t) => !learned[t.id]) || order[0];
  grammarState.libTopic = pick.id;
  if (!grammarState.libQuery.trim()) grammarState.libCat = pick.cat;
  grammarLibRemember();
  grammarRender();
  grammarScrollTo('.gml-detail');
  grammarToast('下一讲 · ' + pick.title);
}

function grammarLibAsk(id) {
  const t = grammarLibAll().find((x) => x.id === id);
  if (!t) return;
  grammarAskAI(`你是我的 C++ 语法教练。请讲清楚语法手册这一讲：「${t.title}」。\n\n讲解要点：\n${(t.points || []).join('\n')}\n\n示例代码：\n\`\`\`cpp\n${t.code}\n\`\`\`\n\n易坑：\n${(t.pitfalls || []).join('\n')}\n\n请先用一个生活化比喻讲它解决什么问题，再逐行点出示例里最关键的 2～3 行，最后给一个 2 分钟能做完的小练习（不要直接给答案）。不要重写我当前的题目代码。`);
}

function grammarPracticeHtml() {
  const gs = grammarState;
  const tracks = GRAMMAR_TRACKS.map((track) => {
    const questions = GRAMMAR_QUIZ.filter((q) => q.track === track.id);
    const passed = questions.filter((q) => grammar.practice[q.id] === 'passed').length;
    return `<button type="button" class="g-study-track" data-g-track="${track.id}" aria-pressed="${!gs.quizReview && gs.track === track.id}">
      <strong>${track.title}</strong><span>${track.focus}</span><small>${passed} / ${questions.length} 已答对</small>
    </button>`;
  }).join('');
  const retry = GRAMMAR_QUIZ.filter((q) => grammar.practice[q.id] === 'retry').length;
  const q = gs.quiz[gs.quizIndex];
  const answered = gs.quizIndex < gs.quizResult.length;
  const trackTitle = gs.quizReview ? '错题复练' : GRAMMAR_TRACKS.find((t) => t.id === gs.track).title;
  let body;
  if (gs.quizDone) {
    const missed = gs.quiz.filter((_, i) => gs.quizResult[i] === false);
    body = `<h3 tabindex="-1" id="grammarQuestion">本轮答对 ${gs.quiz.length - missed.length} / ${gs.quiz.length} 题</h3>
      ${missed.length ? `<ul class="g-study-missed">${missed.map((item) => `<li>${grammarEsc(item.q)} ${grammarLessonLink(item)}</li>`).join('')}</ul>
        <button class="grammar-btn primary" type="button" data-g-round-review>重练本轮错题</button>` : '<p>本轮全部答对，可以换一个专题。</p>'}
      <button class="grammar-btn subtle" type="button" data-g-track="${gs.track}">重练当前专题</button>`;
  } else {
    const correct = gs.quizResult[gs.quizIndex];
    body = `<div class="g-study-kicker"><span>${trackTitle}</span><span>第 ${gs.quizIndex + 1} / ${gs.quiz.length} 题</span></div>
      <h3 id="grammarQuestion" tabindex="-1">${grammarEsc(q.q)}</h3>
      <pre class="grammar-quiz-code">${grammarEsc(q.code)}</pre>
      <form id="grammarAnswerForm">
        ${q.kind === 'choice' ? `<fieldset ${answered ? 'disabled' : ''}><legend>选一个答案</legend>
          ${q.options.map((option, i) => `<label class="g-study-choice ${answered && i === q.answer ? 'correct' : answered && i === gs.quizSelected ? 'incorrect' : ''}">
            <input type="radio" name="answer" value="${i}" ${i === gs.quizSelected ? 'checked' : ''}><code>${grammarEsc(option)}</code></label>`).join('')}
          </fieldset>` : `<label class="g-study-output">你的答案<textarea name="answer" rows="2" spellcheck="false" ${answered ? 'readonly' : ''}>${grammarEsc(gs.quizInput)}</textarea></label>`}
        ${answered ? '' : '<button class="grammar-btn primary" type="submit">检查答案</button>'}
      </form>
      ${answered ? `<div class="g-study-feedback ${correct ? 'correct' : 'incorrect'}" id="grammarFeedback" tabindex="-1">
        <strong>${correct ? '答对了' : '正确答案'}${correct ? '' : ' · ' + grammarEsc(q.kind === 'choice' ? q.options[q.answer] : q.answer)}</strong>
        <p>${grammarEsc(q.why)}</p>
        ${grammarLessonLink(q)}
        </div><button class="grammar-btn primary" type="button" data-g-next>${gs.quizIndex + 1 < gs.quiz.length ? '下一题' : '看本轮结果'}</button>` : ''}`;
  }
  return `<div class="g-study-layout">
    <aside class="g-study-sidebar"><h2>训练专题</h2>${tracks}
      <button class="grammar-btn ghost" type="button" data-g-review ${retry ? '' : 'disabled'}>复练错题（${retry}）</button>
    </aside>
    <section class="grammar-panel g-study-lesson" id="grammarDrill">${body}</section>
  </div>`;
}

function grammarLessonLink(question) {
  const topic = grammarLibAll().find((item) => item.id === question.topic);
  return topic ? `<button class="grammar-btn subtle" type="button" data-g-lesson="${topic.id}">补这一讲 · ${grammarEsc(topic.title)}</button>` : '';
}

function grammarRender() {
  const ws = document.getElementById('grammarWorkspace');
  if (!ws) return;
  if (!grammar) grammar = grammarLoad();
  if (!grammarState.quiz) grammarNewQuiz();
  const keep = ws.scrollTop;
  const content = {
    practice: grammarPracticeHtml,
    manual: grammarManualHtml,
    diagnose: () => grammarScanHtml() + `<div class="grammar-columns">${grammarSymptomHtml()}${grammarCardsHtml()}</div>`,
  };
  ws.innerHTML = `<div class="grammar-shell">${grammarHeroHtml()}${content[grammarState.view]()}</div>`;
  ws.scrollTop = keep;
  if (grammarState.libSearchFocus) {
    const box = document.getElementById('grammarLibSearch');
    if (box) {
      box.focus({ preventScroll: true });
      box.setSelectionRange(...grammarState.libSearchFocus);
    }
    grammarState.libSearchFocus = null;
  }
}

function grammarNewQuiz(questions = GRAMMAR_QUIZ.filter((q) => q.track === grammarState.track), review = false) {
  if (!questions.length) return;
  Object.assign(grammarState, {
    quiz: questions, quizIndex: 0, quizSelected: -1, quizInput: '',
    quizDone: false, quizResult: [], quizReview: review,
  });
}

function grammarAnswer(value) {
  const gs = grammarState;
  if (gs.quizDone || gs.quizIndex < gs.quizResult.length) return;
  const q = gs.quiz[gs.quizIndex];
  const raw = String(value ?? '').trim();
  if (!raw) { grammarToast(q.kind === 'choice' ? '先选一个答案' : '先写下你的答案'); return; }
  gs.quizSelected = q.kind === 'choice' ? Number(raw) : -1;
  gs.quizInput = raw;
  const correct = q.kind === 'choice' ? gs.quizSelected === q.answer
    : q.numeric ? /^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(raw) && Number(raw) === q.answer
      : raw.replace(/\s+/g, ' ') === q.answer;
  gs.quizResult.push(correct);
  grammar.practice[q.id] = correct ? 'passed' : 'retry';
  grammarRecordAnswer(correct);
  grammarRender();
  document.getElementById('grammarFeedback')?.focus();
}

function grammarNext() {
  const gs = grammarState;
  if (gs.quizDone || gs.quizIndex >= gs.quizResult.length) return;
  if (gs.quizIndex === gs.quiz.length - 1) {
    gs.quizDone = true;
    grammar.drills.sets++;
    grammar.drills.best = Math.max(grammar.drills.best, gs.quizResult.filter(Boolean).length);
    grammarSave();
  } else {
    gs.quizIndex++;
    gs.quizSelected = -1;
    gs.quizInput = '';
  }
  grammarRender();
  document.getElementById('grammarQuestion')?.focus();
}

/* ---------------- 操作 / AI / 原书 ---------------- */

function grammarToast(message) {
  if (typeof toast === 'function') toast(message);
}

function grammarCopy(text, label) {
  const done = () => {
    if (grammar) { grammar.copies = (grammar.copies || 0) + 1; grammarSave(); }
    grammarToast((label || '片段') + '已复制');
  };
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(done).catch(() => grammarCopyFallback(text, done));
  } else {
    grammarCopyFallback(text, done);
  }
}

function grammarCopyFallback(text, done) {
  try {
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    const copied = document.execCommand('copy');
    ta.remove();
    if (copied) done();
    else grammarToast('当前浏览器不允许复制，请手动选中代码');
  } catch (e) {
    grammarToast('当前浏览器不允许复制，请手动选中代码');
  }
}

function grammarScrollTo(selector) {
  setTimeout(() => {
    const target = document.querySelector(selector);
    if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }, 30);
}

function grammarOpenProblem() {
  const p = grammarCurrentProblem();
  if (!p) { grammarToast('还没有选中题目'); return; }
  if (typeof setView === 'function') setView('oj');
  if (typeof selectProblem === 'function') selectProblem(p.id, false);
}

function grammarJumpLine(line) {
  if (!line) return;
  const ed = document.getElementById('code');
  if (!ed) return;
  const lines = ed.value.split('\n');
  const target = Math.max(0, Math.min(lines.length - 1, line - 1) );
  let pos = 0;
  for (let i = 0; i < target; i++) pos += lines[i].length + 1;
  const end = pos + (lines[target] || '').length;
  if (typeof editorSetValue === 'function') editorSetValue(ed.value, pos, end);
  if (typeof setView === 'function') setView('oj');
  setTimeout(() => { ed.focus(); ed.setSelectionRange(pos, end); }, 30);
  grammarToast('已在编辑器定位到 L' + line);
}

function grammarOpenBook(section, label) {
  if (!section) return;
  if (typeof openBook !== 'function') { grammarToast('原书阅读器还没准备好'); return; }
  grammarToast('正在打开原书 · ' + (label || section));
  openBook(section, label || '').catch(() => grammarToast('没有找到对应章节'));
}

function grammarPromptForScan() {
  const p = grammarCurrentProblem();
  const code = grammarCurrentCode();
  const diags = grammarState.diagnostics.length ? grammarState.diagnostics.map((d, i) => `${i + 1}. ${d.title}${d.line ? '（L' + d.line + '）' : ''}：${d.message} 建议：${d.fix}`).join('\n') : '本地体检未发现明显问题。';
  return `你是我的 C++ 语法教练。先不要重写整份代码，请只按下面这份本地体检结果，帮我判断哪些是真正需要改的，并给出最小修改。\n\n题目：${p ? (p.label ? p.label + ' · ' : '') + p.title : '未选题'}\n\n本地体检结果：\n${diags}\n\n当前代码：\n\`\`\`cpp\n${code}\n\`\`\`\n\n输出：优先讲最严重的 1～2 条；每条给出原因、具体改哪一行、改完怎么验证。`;
}

function grammarAskAI(prompt) {
  if (typeof aiSetMode === 'function') aiSetMode('debug');
  if (typeof aiOpen === 'function') aiOpen();
  const input = document.getElementById('aiInput');
  if (input) {
    input.value = prompt;
    input.focus();
  }
  grammarToast('问题已放进 AI 助手，点发送即可');
}

function grammarAskScan() {
  grammarAskAI(grammarPromptForScan());
}

function grammarAskSymptom(key) {
  const s = GRAMMAR_SYMPTOMS.find((x) => x.key === key);
  if (!s) return;
  grammarAskAI(`你是我的 C++ 语法教练。请只针对「${s.label}」这个症状帮我排查当前题目和代码，不要先给完整答案。\n\n题目：${grammarCurrentProblem() ? grammarCurrentProblem().title : '未选题'}\n\n症状：${s.lead}\n\n当前代码：\n\`\`\`cpp\n${grammarCurrentCode() || '（编辑器还没有代码）'}\n\`\`\`\n\n请按“先检查什么 → 最容易错在哪里 → 最小验证方法”的顺序回答。`);
}

function grammarAskCard(id) {
  const c = GRAMMAR_CARDS.find((x) => x.id === id);
  if (!c) return;
  grammarAskAI(`请用最少的例子，给我讲清楚这张 C++ 语法卡：「${c.title}」。\n\n卡片说明：${c.summary}\n\n示例代码：\n\`\`\`cpp\n${c.code}\n\`\`\`\n\n请先讲它解决的问题，再讲一个最容易踩的坑，最后给一个 2 分钟能做的练习。不要重写我当前的题目代码。`);
}

/* ---------------- 事件绑定 ---------------- */

function grammarBind() {
  const ws = document.getElementById('grammarWorkspace');
  if (!ws || ws.dataset.bound === '1') return;
  ws.dataset.bound = '1';
  ws.addEventListener('click', (e) => {
    const action = e.target.closest('[data-g-view],[data-g-track],[data-g-review],[data-g-round-review],[data-g-lesson]');
    if (action) {
      const { gView, gTrack, gReview, gRoundReview, gLesson } = action.dataset;
      if (gView) {
        grammarState.view = gView;
      } else if (gTrack) {
        grammarState.track = gTrack;
        grammarNewQuiz();
      } else if (gLesson) {
        const topic = grammarLibAll().find((t) => t.id === gLesson);
        if (!topic) return;
        grammarState.libCat = topic.cat;
        grammarState.libQuery = '';
        grammarState.libTopic = topic.id;
        grammarState.view = 'manual';
        grammarLibRemember();
      } else if (gReview !== undefined) {
        grammarNewQuiz(GRAMMAR_QUIZ.filter((q) => grammar.practice[q.id] === 'retry'), true);
      } else if (gRoundReview !== undefined) {
        grammarNewQuiz(grammarState.quiz.filter((_, i) => grammarState.quizResult[i] === false), true);
      }
      grammarRender();
      if (gLesson) {
        document.getElementById('grammarLectureTitle')?.focus();
      } else if (gView) {
        ws.querySelector('[data-g-view][aria-pressed="true"]')?.focus({ preventScroll: true });
      } else {
        document.getElementById('grammarQuestion')?.focus();
      }
      return;
    }
    const target = e.target.closest('[data-g-scan],[data-g-symptom],[data-g-card],[data-g-copy-card],[data-g-copy-symptom],[data-g-ask],[data-g-ask-symptom],[data-g-ask-card],[data-g-book],[data-g-open-problem],[data-g-next],[data-g-scroll-cards],[data-g-scroll-manual],[data-g-line],[data-g-lib-cat],[data-g-lib-topic],[data-g-lib-run],[data-g-lib-copy],[data-g-lib-insert],[data-g-lib-ask],[data-g-lib-learn],[data-g-lib-next]');
    if (!target) return;
    if (target.dataset.gLibCat) { grammarState.libCat = target.dataset.gLibCat; grammarState.libQuery = ''; grammarLibRemember(); grammarRender(); return; }
    if (target.dataset.gLibTopic) { grammarState.libTopic = target.dataset.gLibTopic; grammarLibRemember(); grammarRender(); return; }
    if (target.dataset.gLibNext) { grammarLibNext(target.dataset.gLibNext); return; }
    if (target.dataset.gLibRun) { grammarLibRun(target.dataset.gLibRun); return; }
    if (target.dataset.gLibCopy) {
      const t = grammarLibAll().find((x) => x.id === target.dataset.gLibCopy);
      if (t) grammarCopy(t.code, '手册示例');
      return;
    }
    if (target.dataset.gLibInsert) { grammarLibInsert(target.dataset.gLibInsert); return; }
    if (target.dataset.gLibAsk) { grammarLibAsk(target.dataset.gLibAsk); return; }
    if (target.dataset.gLibLearn) { grammarLibLearn(target.dataset.gLibLearn); return; }
    if (target.dataset.gScrollManual !== undefined) { grammarScrollTo('#grammarManual'); return; }
    if (target.dataset.gScan !== undefined) { grammarScan(); return; }
    if (target.dataset.gSymptom) { grammarState.symptom = target.dataset.gSymptom; grammarRender(); return; }
    if (target.dataset.gCard) { grammarState.card = target.dataset.gCard; grammarRender(); return; }
    if (target.dataset.gCopyCard) {
      const c = GRAMMAR_CARDS.find((x) => x.id === target.dataset.gCopyCard);
      if (c) grammarCopy(c.code, '语法卡');
      return;
    }
    if (target.dataset.gCopySymptom) {
      const s = GRAMMAR_SYMPTOMS.find((x) => x.key === target.dataset.gCopySymptom);
      if (s) grammarCopy(s.good, '修法');
      return;
    }
    if (target.dataset.gAsk !== undefined) { grammarAskScan(); return; }
    if (target.dataset.gAskSymptom) { grammarAskSymptom(target.dataset.gAskSymptom); return; }
    if (target.dataset.gAskCard) { grammarAskCard(target.dataset.gAskCard); return; }
    if (target.dataset.gLine) { grammarJumpLine(Number(target.dataset.gLine)); return; }
    if (target.dataset.gBook) { grammarOpenBook(target.dataset.gBook, target.dataset.gBookLabel || ''); return; }
    if (target.dataset.gOpenProblem !== undefined) { grammarOpenProblem(); return; }
    if (target.dataset.gNext !== undefined) { grammarNext(); return; }
    if (target.dataset.gScrollCards !== undefined) {
      const cards = document.getElementById('grammarCards');
      if (cards) cards.scrollIntoView({ behavior: 'smooth', block: 'start' });
      return;
    }
  });
  ws.addEventListener('submit', (e) => {
    if (e.target.id !== 'grammarAnswerForm') return;
    e.preventDefault();
    grammarAnswer(new FormData(e.target).get('answer'));
  });
  const search = (box) => {
    if (box.value === grammarState.libQuery) return;
    grammarState.libQuery = box.value;
    grammarState.libSearchFocus = [box.selectionStart, box.selectionEnd];
    grammarRender();
  };
  ws.addEventListener('input', (e) => {
    if (e.target.id === 'grammarLibSearch' && !e.isComposing) search(e.target);
    if (e.target.form?.id === 'grammarAnswerForm') {
      if (e.target.type === 'radio') grammarState.quizSelected = Number(e.target.value);
      else grammarState.quizInput = e.target.value;
    }
  });
  ws.addEventListener('compositionend', (e) => {
    if (e.target.id === 'grammarLibSearch') search(e.target);
  });
  ws.addEventListener('keydown', (e) => {
    const inBox = e.target && e.target.id === 'grammarLibSearch';
    if (e.isComposing || e.keyCode === 229) return;
    if (e.key === '/' && !inBox && !e.target.closest('textarea,input,[contenteditable]')) {
      const box = document.getElementById('grammarLibSearch');
      if (box) { e.preventDefault(); box.focus(); box.select(); }
      return;
    }
    if (e.key === 'Escape' && inBox) {
      grammarState.libQuery = '';
      grammarState.libSearchFocus = [0, 0];
      grammarRender();
      return;
    }
    if (e.key === 'Enter' && inBox) {
      const list = grammarLibFiltered();
      if (list.length) {
        grammarState.libTopic = list[0].id;
        grammarState.libQuery = '';
        grammarState.libCat = list[0].cat;
        grammarLibRemember();
        grammarRender();
        grammarScrollTo('.gml-detail');
      }
    }
  });
}

function grammarBoot() {
  grammar = grammarLoad();
  grammar.visits = (grammar.visits || 0) + 1;
  if (!grammar.daily || grammar.daily.date !== grammarToday()) {
    grammar.daily = { date: grammarToday(), answered: 0, correct: 0 };
  }
  grammarSave();
  if (!grammarState.quiz) grammarNewQuiz();
  grammarBind();
  grammarRender();
  grammarLoadLib();
}

function grammarAfterData() {
  if (!grammar) grammar = grammarLoad();
  if (typeof currentView !== 'undefined' && currentView === 'grammar') grammarRender();
}

grammarBoot();

/* app.js 的题库加载可能晚于本文件；数据到位后再补一次上下文。 */
setTimeout(() => {
  if (typeof state !== 'undefined' && state.problems && state.problems.length) grammarAfterData();
}, 1200);
