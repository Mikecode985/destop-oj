/* ============================================================
   测评卷模块（附册 E：四套阶段测评卷）
   - 卷列表 → 在线作答（计时/答题卡） → 自动批改 → 分数与分项分析
   - 客观题、填空题、程序填空、程序改错本地判分；程序题调用本机判题服务跑样例
   - 简答题优先请 AI 助教按给分点评分，未配置模型时退回关键词粗判
   ============================================================ */
'use strict';

const EXAM_DATA_URL = '/static/exams.json?v=20261203e2';
const EXAM_STORE = 'oj.exam.v1';
const EXAM_DRAFT_PREFIX = 'oj.exam.draft.';

const EXAM_TYPE_TEXT = {
  single: '单项选择', multi: '多项选择', fill: '填空', short: '简答',
  codefill: '程序填空', codefix: '程序改错', program: '程序设计',
};

const EXAM_PART_ORDER = ['客观题', '填空题', '简答题', '程序填空', '程序改错', '程序设计'];

const examState = {
  loaded: false,
  loading: null,
  exams: [],
  view: 'list',
  exam: null,
  idx: 0,
  answers: {},
  deadline: 0,
  timer: null,
  result: null,
  grading: false,
  gradeMsg: '',
};

/* ---------------- 工具 ---------------- */

function examNorm(v) {
  return String(v == null ? '' : v)
    .replace(/[\uFF01-\uFF5E]/g, (ch) => String.fromCharCode(ch.charCodeAt(0) - 0xFEE0))
    .replace(/\u3000/g, ' ')
    .replace(/[，。；：“”‘’（）]/g, (c) => ({ '，': ',', '。': '.', '；': ';', '：': ':', '“': '"', '”': '"', '‘': "'", '’': "'", '（': '(', '）': ')' }[c] || c))
    .replace(/\s+/g, '')
    .toLowerCase();
}

function examNormOut(v) {
  return String(v == null ? '' : v).replace(/\r/g, '')
    .split('\n').map((l) => l.replace(/[ \t]+$/g, '')).join('\n').replace(/\n+$/g, '');
}

function examFmtTime(sec) {
  const s = Math.max(0, Math.floor(sec));
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const ss = s % 60;
  const pad = (x) => (x < 10 ? '0' + x : '' + x);
  return h > 0 ? h + ':' + pad(m) + ':' + pad(ss) : pad(m) + ':' + pad(ss);
}

function examLoadStore() {
  try {
    const raw = JSON.parse(localStorage.getItem(EXAM_STORE) || 'null');
    if (raw && typeof raw === 'object' && raw.attempts) return raw;
  } catch (e) { }
  return { attempts: {} };
}

function examSaveStore(store) {
  try { localStorage.setItem(EXAM_STORE, JSON.stringify(store)); } catch (e) { }
}

function examSaveDraft() {
  const st = examState;
  if (!st.exam) return;
  try {
    localStorage.setItem(EXAM_DRAFT_PREFIX + st.exam.id, JSON.stringify({
      answers: st.answers, deadline: st.deadline,
    }));
  } catch (e) { }
}

function examClearDraft(id) {
  try { localStorage.removeItem(EXAM_DRAFT_PREFIX + id); } catch (e) { }
}

function examLoadDraft(id) {
  try {
    const raw = JSON.parse(localStorage.getItem(EXAM_DRAFT_PREFIX + id) || 'null');
    if (raw && typeof raw === 'object' && raw.answers) return raw;
  } catch (e) { }
  return null;
}

function examBest(examId) {
  const store = examLoadStore();
  const list = (store.attempts && store.attempts[examId]) || [];
  if (!list.length) return null;
  return list.reduce((a, b) => (b.score > a.score ? b : a), list[0]);
}

/* ---------------- 数据加载 ---------------- */

async function examLoadData() {
  if (examState.loaded) return;
  if (examState.loading) return examState.loading;
  examState.loading = fetch(EXAM_DATA_URL).then((r) => {
    if (!r.ok) throw new Error('试卷数据加载失败：HTTP ' + r.status);
    return r.json();
  }).then((data) => {
    examState.exams = (data && data.exams) || [];
    examState.loaded = true;
    examState.loading = null;
  }).catch((err) => {
    examState.loading = null;
    examState.loadError = String(err.message || err);
  });
  return examState.loading;
}

async function examRender() {
  const root = $('examWorkspace');
  if (!root) return;
  root.innerHTML = '<div class="exam-shell"><div class="exam-empty">正在加载测评卷…</div></div>';
  await examLoadData();
  if (examState.loadError) {
    root.innerHTML = '<div class="exam-shell"><div class="exam-empty">' + esc(examState.loadError) +
      '<br><br>确认 web/exams.json 已就位后刷新页面。</div></div>';
    return;
  }
  if (examState.view === 'paper' && examState.exam) return examRenderPaper();
  if (examState.view === 'result' && examState.result) return examRenderResult();
  examState.view = 'list';
  return examRenderList();
}

/* ---------------- 卷列表 ---------------- */

function examRenderList() {
  const root = $('examWorkspace');
  const cards = examState.exams.map((e, i) => {
    const best = examBest(e.id);
    const draft = examLoadDraft(e.id);
    const cnt = e.questions.length;
    const bestLine = best ? ('最好成绩 <b>' + best.score + '</b> / ' + e.total + ' 分 · ' + esc(best.when || '')) : '还没做过';
    const goText = draft ? '继续作答' : '开始作答';
    return '<article class="exam-card">' +
      '<div class="ec-top"><span class="ec-no">PAPER ' + (i + 1) + '</span>' +
      '<span class="ec-score"><b>' + e.total + '</b> 分</span></div>' +
      '<h3>' + esc(e.title.replace(/\s*\{#.*$/, '')) + '</h3>' +
      '<div class="ec-meta">' +
      '<span class="ec-tag">' + cnt + ' 题</span>' +
      '<span class="ec-tag">' + e.minutes + ' 分钟</span>' +
      '<span class="ec-tag">覆盖第 ' + esc(e.cover) + ' 章</span>' +
      '</div>' +
      '<div class="ec-best">' + bestLine + '</div>' +
      '<div class="ec-actions">' +
      '<button class="exam-btn primary" data-exam-open="' + esc(e.id) + '">' + goText + '</button>' +
      (best ? '<button class="exam-btn" data-exam-review="' + esc(e.id) + '">看上次报告</button>' : '') +
      '</div></article>';
  }).join('');

  root.innerHTML = '<div class="exam-shell">' +
    '<div class="exam-hero"><div>' +
    '<span class="exam-badge">附册 E · 阶段测评</span>' +
    '<h2 style="margin-top:10px">测评卷</h2>' +
    '<p>四套卷各 19 题、150 分、240 分钟：8 单选＋3 多选＋3 填空＋1 简答＋1 程序填空＋1 程序改错＋2 程序设计。' +
    '交卷后客观题与填空类当场判分，程序题用本机编译器跑书中样例，简答题按给分点判定（可请 AI 助教细评）。</p>' +
    '<div class="exam-ai-line">简答批改：' + (examHasAI() ? '<b>AI 助教已就绪</b>，交卷时按书中给分点逐条评分' : '<b>关键词粗判</b>，配置 AI 助教后可按给分点细评') +
    '<button class="exam-btn" id="examAIConfig" style="margin-left:10px;padding:4px 12px">AI 助教设置</button></div>' +
    '</div></div>' +
    '<div class="exam-cards">' + cards + '</div></div>';

  root.querySelectorAll('[data-exam-open]').forEach((b) => {
    b.onclick = () => examOpen(b.getAttribute('data-exam-open'));
  });
  root.querySelectorAll('[data-exam-review]').forEach((b) => {
    b.onclick = () => examShowLast(b.getAttribute('data-exam-review'));
  });
  const aiBtn = $('examAIConfig');
  if (aiBtn) aiBtn.onclick = () => { if (typeof aiOpen === 'function') aiOpen(); };
}

function examHasAI() {
  return typeof aiConfig !== 'undefined' && !!aiConfig && !!aiConfig.key && !!aiConfig.base && !!aiConfig.model;
}

function examShowLast(examId) {
  const store = examLoadStore();
  const list = (store.attempts && store.attempts[examId]) || [];
  if (!list.length) return;
  const last = list[list.length - 1];
  const exam = examState.exams.find((e) => e.id === examId);
  if (!exam) return;
  examState.exam = exam;
  examState.result = last;
  examState.view = 'result';
  examRenderResult();
}

/* ---------------- 开始 / 继续 ---------------- */

function examOpen(examId) {
  const exam = examState.exams.find((e) => e.id === examId);
  if (!exam) return;
  const draft = examLoadDraft(examId);
  examState.exam = exam;
  examState.result = null;
  examState.view = 'paper';
  examState.autoSubmitted = false;
  if (draft) {
    examState.answers = draft.answers || {};
    examState.deadline = draft.deadline || (Date.now() + exam.minutes * 60000);
    const left = examState.deadline - Date.now();
    if (left <= 0) examState.deadline = Date.now() + 60000;
  } else {
    examState.answers = {};
    examState.deadline = Date.now() + exam.minutes * 60000;
  }
  examState.idx = examFirstTodo(exam);
  examRenderPaper();
  examStartTimer();
  examSaveDraft();
}

function examFirstTodo(exam) {
  for (let i = 0; i < exam.questions.length; i++) {
    if (!examAnswered(exam.questions[i])) return i;
  }
  return 0;
}

function examAnswered(q) {
  const a = examState.answers[q.no];
  if (a == null) return false;
  if (typeof a === 'string') return a.trim() !== '';
  if (Array.isArray(a)) return a.length > 0;
  if (typeof a === 'object') return Object.keys(a).some((k) => String(a[k] || '').trim() !== '');
  return false;
}

function examStartTimer() {
  examStopTimer();
  examState.timer = setInterval(() => {
    const left = examState.deadline - Date.now();
    const el = $('examTimer');
    if (el) {
      el.textContent = examFmtTime(left / 1000);
      el.classList.toggle('warn', left <= 15 * 60000 && left > 5 * 60000);
      el.classList.toggle('danger', left <= 5 * 60000);
    }
    if (left <= 0) {
      examStopTimer();
      toast('时间到，自动交卷');
      examSubmit(true);
    }
  }, 500);
}

function examStopTimer() {
  if (examState.timer) clearInterval(examState.timer);
  examState.timer = null;
}

/* ---------------- 作答页 ---------------- */

function examRenderPaper() {
  const exam = examState.exam;
  const root = $('examWorkspace');
  const q = exam.questions[examState.idx];
  const done = exam.questions.filter((x) => examAnswered(x)).length;
  const cells = exam.questions.map((x, i) => {
    const cls = 'es-cell' + (examAnswered(x) ? ' done' : '') + (i === examState.idx ? ' now' : '');
    return '<button class="' + cls + '" data-exam-jump="' + i + '" title="第 ' + x.no + ' 题">' + x.no + '</button>';
  }).join('');

  root.innerHTML = '<div class="exam-shell exam-paper">' +
    '<div class="exam-topbar">' +
    '<div><div class="et-title">' + esc(exam.title.replace(/\s*\{#.*$/, '')) + '</div>' +
    '<div class="et-sub">' + exam.questions.length + ' 题 · ' + exam.total + ' 分 · 已答 ' + done + ' 题</div></div>' +
    '<div class="et-spacer"></div>' +
    '<div class="exam-timer" id="examTimer">' + examFmtTime((examState.deadline - Date.now()) / 1000) + '</div>' +
    '<button class="exam-btn" id="examBackList">返回列表</button>' +
    '<button class="exam-btn primary" id="examSubmitBtn">交卷批改</button>' +
    '</div>' +
    '<div class="exam-body">' +
    '<aside class="exam-sheet"><h4>答题卡</h4><div class="es-grid">' + cells + '</div>' +
    '<div class="es-legend"><span><i style="background:var(--accent)"></i>已答</span>' +
    '<span><i style="background:var(--line-strong)"></i>未答</span></div></aside>' +
    '<main class="exam-question" id="examQuestion">' + examQuestionHtml(q) + '</main>' +
    '</div></div>';

  examBindPaper();
}

function examQuestionHtml(q) {
  let body = '';
  if (q.title) body += '<h3 class="exam-qtitle">' + esc(q.title) + '</h3>';
  body += '<div class="exam-stem">' + mdToHtml(q.stem_md || '') + '</div>';

  if (q.type === 'single' || q.type === 'multi') {
    const cur = examState.answers[q.no];
    const picked = q.type === 'single' ? [cur] : (Array.isArray(cur) ? cur : []);
    body += '<div class="exam-opts">' + (q.options || []).map((o) => {
      const on = picked.indexOf(o.key) >= 0;
      return '<div class="exam-opt' + (on ? ' on' : '') + '" data-exam-opt="' + esc(o.key) + '">' +
        '<span class="okey">' + esc(o.key) + '</span><span>' + mdToHtml(o.text) + '</span></div>';
    }).join('') + '</div>';
    body += '<div class="exam-code-hint">' + (q.type === 'single' ? '单选：点一下即为答案。' : '多选：可多选；少选按比例给分，选中错误项整题 0 分。') + '</div>';
  } else if (q.type === 'fill') {
    body += '<div style="margin-top:14px"><input class="exam-input" id="examFill" placeholder="只填最终答案，不带单位、不写过程" value="' +
      esc(examState.answers[q.no] || '') + '"></div>';
    if (q.input_md && examNorm(q.input_md).indexOf('无输入') < 0) {
      body += '<div class="exam-code-hint">' + esc(q.input_md) + '</div>';
    }
  } else if (q.type === 'short') {
    const subs = q.subs || [];
    body += '<div style="margin-top:12px"><textarea class="exam-textarea" id="examShort" placeholder="分点作答，写清“为什么”。' +
      (subs.length ? '共 ' + subs.length + ' 小问，分值 ' + subs.map((s) => s.score).join(' / ') + '。' : '') + '" style="min-height:190px">' +
      esc(typeof examState.answers[q.no] === 'string' ? examState.answers[q.no] : '') + '</textarea></div>';
    body += '<div class="exam-code-hint">交卷时若已配置 AI 助教，会按书中给分点逐条评分并给出批语；未配置则按关键词粗判。</div>';
  } else if (q.type === 'codefill') {
    const cur = examState.answers[q.no] || {};
    body += '<div class="exam-code-hint">把下面框架里的空按编号填好，交卷时会拼回原程序并核对。共 ' + q.blanks.length + ' 空，每空 ' +
      (q.score / q.blanks.length) + ' 分。</div>';
    body += '<div class="exam-blanks">' + q.blanks.map((b) =>
      '<div class="exam-blank-row"><span class="bl">(' + b.no + ')</span>' +
      '<input class="exam-input" data-exam-blank="' + b.no + '" value="' + esc(cur[b.no] || '') + '"></div>').join('') + '</div>';
    body += '<div class="exam-code-hint">原程序框架（空位见 /* (n) */）：</div>' +
      '<pre style="background:var(--panel-soft);border:1px solid var(--line);border-radius:10px;padding:12px 14px;overflow:auto;font-family:var(--mono);font-size:12.5px">' +
      esc(q.template || '') + '</pre>';
  } else if (q.type === 'codefix') {
    const cur = examState.answers[q.no] || {};
    body += '<div class="exam-code-hint">只改指定的几行，把改正后的整行写进对应输入框（不要增删其它语句）。</div>';
    body += '<div class="exam-blanks">' + (q.fixes || []).map((f) =>
      '<div class="exam-blank-row"><span class="bl">' + f.mark + '（' + f.score + '分）</span>' +
      '<input class="exam-input" data-exam-fix="' + esc(f.mark) + '" value="' + esc(cur[f.mark] || '') + '" placeholder="改正后的整行代码"></div>').join('') + '</div>';
    body += '<div class="exam-code-hint">有错误的原程序：</div>' +
      '<pre style="background:var(--panel-soft);border:1px solid var(--line);border-radius:10px;padding:12px 14px;overflow:auto;font-family:var(--mono);font-size:12.5px">' +
      esc(q.buggy || '') + '</pre>';
  } else if (q.type === 'program') {
    body += '<div class="exam-code-hint">提交 C++17 程序（需 #include &lt;bits/stdc++.h&gt;）；交卷后在本机编译并跑书中样例，按通过比例给分。</div>';
    body += '<textarea class="exam-textarea code" id="examCode" spellcheck="false" placeholder="#include <bits/stdc++.h>\nusing namespace std;\nint main() {\n    \n    return 0;\n}">' +
      esc(examState.answers[q.no] || '') + '</textarea>';
    if (q.samples && q.samples.length) {
      body += '<div class="exam-samples">' + q.samples.map((s, i) =>
        '<div class="exam-sample"><div><div class="io-h">样例输入 ' + (i + 1) + '</div><pre>' + esc(s.in) +
        '</pre></div><div><div class="io-h">样例输出 ' + (i + 1) + '</div><pre>' + esc(s.out) + '</pre></div></div>').join('') + '</div>';
    }
  }

  const total = examState.exam.questions.length;
  const nav = '<div class="exam-nav">' +
    '<button class="exam-btn" id="examPrev"' + (examState.idx === 0 ? ' disabled' : '') + '>上一题</button>' +
    '<button class="exam-btn" id="examNext"' + (examState.idx === total - 1 ? ' disabled' : '') + '>下一题</button>' +
    '<span class="en-spacer"></span><span class="en-progress">第 ' + (examState.idx + 1) + ' / ' + total + ' 题</span></div>';

  return '<div class="exam-qhead"><span class="qno">第 ' + q.no + ' 题</span>' +
    '<span class="qtype">' + (EXAM_TYPE_TEXT[q.type] || q.type) + '</span>' +
    '<span class="qscore">' + q.score + ' 分</span></div>' + body + nav;
}

function examBindPaper() {
  const root = $('examWorkspace');
  const q = examState.exam.questions[examState.idx];

  root.querySelectorAll('[data-exam-jump]').forEach((b) => {
    b.onclick = () => { examCommitCurrent(); examState.idx = Number(b.getAttribute('data-exam-jump')); examRenderPaper(); };
  });
  root.querySelectorAll('[data-exam-opt]').forEach((el) => {
    el.onclick = () => {
      const key = el.getAttribute('data-exam-opt');
      if (q.type === 'single') {
        examState.answers[q.no] = key;
      } else {
        const cur = Array.isArray(examState.answers[q.no]) ? examState.answers[q.no].slice() : [];
        const i = cur.indexOf(key);
        if (i >= 0) cur.splice(i, 1); else cur.push(key);
        examState.answers[q.no] = cur.sort();
      }
      const wrap = el.parentNode;
      wrap.querySelectorAll('.exam-opt').forEach((x) => {
        const k = x.getAttribute('data-exam-opt');
        const on = q.type === 'single' ? k === examState.answers[q.no] : (examState.answers[q.no] || []).indexOf(k) >= 0;
        x.classList.toggle('on', on);
      });
      examSaveDraft();
      const cells = root.querySelectorAll('[data-exam-jump]');
      if (cells[examState.idx]) cells[examState.idx].classList.toggle('done', examAnswered(q));
    };
  });
  const fill = $('examFill');
  if (fill) fill.oninput = () => { examState.answers[q.no] = fill.value; examSaveDraft(); };
  const shortTA = $('examShort');
  if (shortTA) shortTA.oninput = () => { examState.answers[q.no] = shortTA.value; examSaveDraft(); };
  const codeTA = $('examCode');
  if (codeTA) {
    codeTA.oninput = () => { examState.answers[q.no] = codeTA.value; examSaveDraft(); };
    codeTA.onkeydown = (e) => {
      if (e.key === 'Tab') {
        e.preventDefault();
        const s = codeTA.selectionStart, en = codeTA.selectionEnd;
        const v = codeTA.value;
        codeTA.value = v.slice(0, s) + '    ' + v.slice(en);
        codeTA.selectionStart = codeTA.selectionEnd = s + 4;
        examState.answers[q.no] = codeTA.value;
      }
    };
  }
  root.querySelectorAll('[data-exam-blank]').forEach((inp) => {
    inp.oninput = () => {
      const cur = Object.assign({}, examState.answers[q.no] || {});
      cur[inp.getAttribute('data-exam-blank')] = inp.value;
      examState.answers[q.no] = cur;
      examSaveDraft();
    };
  });
  root.querySelectorAll('[data-exam-fix]').forEach((inp) => {
    inp.oninput = () => {
      const cur = Object.assign({}, examState.answers[q.no] || {});
      cur[inp.getAttribute('data-exam-fix')] = inp.value;
      examState.answers[q.no] = cur;
      examSaveDraft();
    };
  });
  const prev = $('examPrev'), next = $('examNext');
  if (prev) prev.onclick = () => { examCommitCurrent(); examState.idx = Math.max(0, examState.idx - 1); examRenderPaper(); };
  if (next) next.onclick = () => { examCommitCurrent(); examState.idx = Math.min(examState.exam.questions.length - 1, examState.idx + 1); examRenderPaper(); };
  $('examBackList').onclick = () => { examCommitCurrent(); examStopTimer(); examState.view = 'list'; examState.exam = null; examRenderList(); };
  $('examSubmitBtn').onclick = () => examAskSubmit();
}

function examCommitCurrent() {
  const q = examState.exam && examState.exam.questions[examState.idx];
  if (!q) return;
  if (q.type === 'fill') {
    const el = $('examFill'); if (el) examState.answers[q.no] = el.value;
  } else if (q.type === 'short') {
    const el = $('examShort'); if (el) examState.answers[q.no] = el.value;
  } else if (q.type === 'program') {
    const el = $('examCode'); if (el) examState.answers[q.no] = el.value;
  }
  examSaveDraft();
}

/* ---------------- 交卷 ---------------- */

function examAskSubmit() {
  examCommitCurrent();
  const exam = examState.exam;
  const done = exam.questions.filter((x) => examAnswered(x)).length;
  const left = exam.questions.length - done;
  const box = document.createElement('div');
  box.className = 'exam-modal';
  box.innerHTML = '<div class="em-card"><h3>现在交卷？</h3><p>' +
    '已答 ' + done + ' / ' + exam.questions.length + ' 题' +
    (left > 0 ? '，还有 <b>' + left + '</b> 题空着。' : '，全部答完。') +
    '交卷后立即批改并记录成绩。</p><div class="em-actions">' +
    '<button class="exam-btn" data-em-cancel>继续作答</button>' +
    '<button class="exam-btn primary" data-em-go>交卷并批改</button></div></div>';
  document.body.appendChild(box);
  box.querySelector('[data-em-cancel]').onclick = () => box.remove();
  box.querySelector('[data-em-go]').onclick = () => { box.remove(); examSubmit(false); };
}

async function examSubmit(auto) {
  if (examState.grading) return;
  examState.autoSubmitted = !!auto;
  examCommitCurrent();
  examStopTimer();
  const exam = examState.exam;
  examState.grading = true;
  examState.view = 'result';
  const root = $('examWorkspace');
  root.innerHTML = '<div class="exam-shell"><div class="exam-empty">' +
    '<div style="font-weight:600;color:var(--ink);margin-bottom:8px">正在批改…</div>' +
    '<div id="examGradeMsg" style="font-size:12.5px">客观题与填空题判分中</div>' +
    '<div class="exam-progress-line" style="max-width:420px;margin:14px auto 0">' +
    '<div class="epl-bar"><i id="examGradeBar"></i></div></div></div></div>';

  const result = await examGrade(exam, examState.answers);
  examState.grading = false;
  examState.result = result;
  const store = examLoadStore();
  store.attempts[exam.id] = store.attempts[exam.id] || [];
  store.attempts[exam.id].push(result);
  examSaveStore(store);
  examClearDraft(exam.id);
  examRenderResult();
}

function examGradeMsg(text, pct) {
  const m = $('examGradeMsg');
  if (m) m.textContent = text;
  const b = $('examGradeBar');
  if (b && pct != null) b.style.width = Math.max(0, Math.min(100, pct)) + '%';
}

async function examGrade(exam, answers) {
  const per = [];
  const total = exam.questions.length;
  for (let i = 0; i < total; i++) {
    const q = exam.questions[i];
    const a = answers[q.no];
    let got = 0;
    let note = '';
    let extra = null;
    try {
      if (q.type === 'single') {
        got = examNorm(a) === examNorm(q.answer) ? q.score : 0;
      } else if (q.type === 'multi') {
        got = examGradeMulti(q, a);
      } else if (q.type === 'fill') {
        const ok = examFillMatch(q, a);
        got = ok ? q.score : 0;
      } else if (q.type === 'short') {
        examGradeMsg('第 ' + q.no + ' 题简答评分中…', (i / total) * 100);
        const r = await examGradeShort(q, a);
        got = r.got; note = r.note; extra = r.extra;
      } else if (q.type === 'codefill') {
        const r = await examGradeCodeFill(q, a);
        got = r.got; note = r.note;
      } else if (q.type === 'codefix') {
        const r = examGradeCodeFix(q, a);
        got = r.got; note = r.note;
      } else if (q.type === 'program') {
        examGradeMsg('第 ' + q.no + ' 题编译并跑样例…', (i / total) * 100);
        const r = await examGradeProgram(q, a);
        got = r.got; note = r.note;
      }
    } catch (err) {
      note = '判分出错：' + (err.message || err);
    }
    per.push({ no: q.no, type: q.type, score: q.score, got: Math.max(0, Math.min(q.score, Math.round(got))), note: note, extra: extra });
    examGradeMsg('已完成 ' + (i + 1) + ' / ' + total + ' 题', ((i + 1) / total) * 100);
  }
  const score = per.reduce((s, x) => s + x.got, 0);
  const parts = {};
  per.forEach((x) => {
    const key = examPartOf(x.type);
    parts[key] = parts[key] || { got: 0, total: 0 };
    parts[key].got += x.got;
    parts[key].total += x.score;
  });
  return {
    examId: exam.id,
    when: new Date().toLocaleString('zh-CN', { hour12: false }),
    score: score,
    total: exam.total,
    per: per,
    parts: parts,
    chapters: examChapterStats(exam, per),
    answers: JSON.parse(JSON.stringify(answers || {})),
    auto: !!examState.autoSubmitted,
  };
}

function examPartOf(type) {
  if (type === 'single' || type === 'multi') return '客观题';
  if (type === 'fill') return '填空题';
  if (type === 'short') return '简答题';
  if (type === 'codefill') return '程序填空';
  if (type === 'codefix') return '程序改错';
  return '程序设计';
}

function examGradeMulti(q, a) {
  const picked = Array.isArray(a) ? a.slice().sort() : [];
  if (!picked.length) return 0;
  const right = String(q.answer || '').split('').sort();
  const m = right.length;
  if (picked.length === 4 && m < 4) return 0;
  if (picked.some((k) => right.indexOf(k) < 0)) return 0;
  if (picked.length === m) return q.score;
  return Math.round((q.score * picked.length) / m);
}

function examFillMatch(q, a) {
  const v = examNorm(a);
  if (!v) return false;
  const accepts = [q.answer].concat(q.accept || []);
  return accepts.some((x) => examNorm(x) === v);
}

function examSplice(template, values) {
  return String(template || '').replace(/\/\*\s*\((\d+)\)\s*\*\//g, (m, n) => String(values[n] == null ? '' : values[n]));
}

async function examGradeCodeFill(q, a) {
  const cur = a && typeof a === 'object' ? a : {};
  const per = q.score / q.blanks.length;
  let got = 0;
  const wrong = [];
  q.blanks.forEach((b) => {
    const v = examNorm(cur[b.no]);
    const ok = v && (b.accept || []).some((x) => examNorm(x) === v);
    if (ok) got += per; else wrong.push('(' + b.no + ')');
  });
  let note = wrong.length ? ('空 ' + wrong.join('、') + ' 与参考答案不一致') : '全部空与参考答案一致';
  // 写法不同但等价：把填好的整段程序拼回原框架编译，跑通全部样例就给满分
  if (got < q.score && (q.tests || []).length && Object.keys(cur).length) {
    const code = examSplice(q.template, cur);
    let pass = 0;
    let ce = '';
    for (const t of q.tests) {
      let r;
      try { r = await examRunOnce(code, t.in); } catch (e) { ce = String(e.message || e); break; }
      if (r.verdict === 'CE') { ce = String(r.message || '').slice(0, 120); break; }
      if (r.status !== 'TLE' && r.status !== 'RE' && examNormOut(r.out) === examNormOut(t.out)) pass++;
    }
    if (!ce && pass === q.tests.length) {
      got = q.score;
      note = '按参考答案逐空不完全一致，但拼回原框架后编译通过并跑通全部样例（等价写法）';
    } else if (ce) {
      note += '；拼回框架后编译失败：' + ce.replace(/\n/g, ' ');
    } else if (pass === 0) {
      note += '；拼回框架后未能跑通样例';
    }
  }
  return { got: Math.round(got), note: note };
}

function examNormLine(v) {
  return String(v || '').replace(/\s+/g, '').replace(/；/g, ';').toLowerCase();
}

function examFixKey(v) {
  return examNormLine(v).replace(/[;{}]/g, '');
}

function examGradeCodeFix(q, a) {
  const cur = a && typeof a === 'object' ? a : {};
  let got = 0;
  const wrong = [];
  (q.fixes || []).forEach((f) => {
    const v = examFixKey(cur[f.mark]);
    const ok = !!v && (f.accept || []).some((x) => {
      const t = examFixKey(x);
      return !!t && (v === t || v.indexOf(t) >= 0 || (v.length >= 6 && t.indexOf(v) >= 0));
    });
    if (ok) got += f.score; else wrong.push(f.mark);
  });
  const note = wrong.length ? ('修改处 ' + wrong.join('、') + ' 与参考答案不一致') : '四处修改均与参考答案一致';
  return { got: got, note: note };
}

async function examRunOnce(code, input) {
  const r = await fetch('/api/selfrun', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ id: '', code: code, input: input == null ? '' : input }),
  });
  let data = null;
  try { data = await r.json(); } catch (e) { }
  if (!r.ok) throw new Error((data && data.error) || ('判题服务返回 HTTP ' + r.status));
  const c = (data && data.cases && data.cases[0]) || {};
  return { verdict: data.verdict, status: c.status || '', out: c.actual || '', message: data.message || '' };
}

async function examGradeProgram(q, a) {
  const code = String(a || '');
  if (!code.trim()) return { got: 0, note: '未提交代码' };
  const tests = q.tests || [];
  if (!tests.length) return { got: 0, note: '本题没有样例数据' };
  let passed = 0;
  const detail = [];
  for (let i = 0; i < tests.length; i++) {
    const t = tests[i];
    let r;
    try {
      r = await examRunOnce(code, t.in);
    } catch (err) {
      return { got: 0, note: '判题失败：' + (err.message || err) };
    }
    if (r.verdict === 'CE') return { got: 0, note: '编译失败：' + String(r.message || '').slice(0, 160) };
    if (r.status === 'TLE') { detail.push('样例' + (i + 1) + ' 超时'); continue; }
    if (r.status === 'RE') { detail.push('样例' + (i + 1) + ' 运行错误'); continue; }
    if (examNormOut(r.out) === examNormOut(t.out)) passed++;
    else detail.push('样例' + (i + 1) + ' 输出不符');
  }
  const got = Math.round((q.score * passed) / tests.length);
  return { got: got, note: '通过样例 ' + passed + ' / ' + tests.length + (detail.length ? '（' + detail.join('；') + '）' : '') };
}

/* ---- 简答题：AI 助教优先，关键词兜底 ---- */

const EXAM_SHORT_RUBRIC = {
  lqexam1: {
    1: { score: 4, full: 2, half: 1, groups: [['唯一', '全等', '逐字符'], ['部分分'], ['单位', '空格', '前导零', '多余', '过程']] },
    2: { score: 5, full: 2, half: 1, groups: [['测试点', '部分分'], ['暴力', '小规模', '保底'], ['优化']] },
    3: { score: 4, full: 2, half: 1, groups: [['闰年', '400'], ['29', '二月'], ['2024', '2000', '1900']] },
  },
  lqexam2: {
    1: { score: 4, full: 2, half: 1, groups: [['范围', '上下界', '候选'], ['顺序'], ['漏', '重复', '剪枝']] },
    2: { score: 5, full: 2, half: 1, groups: [['剪枝', '跳过', '提前'], ['超过', '超出', '12'], ['减少', '节点', '枚举量']] },
    3: { score: 4, full: 2, half: 1, groups: [['误', '剪掉', '漏'], ['可行', '最优']] },
  },
  lqexam3: {
    1: { score: 4, full: 2, half: 1, groups: [['有序'], ['查找', '确定值'], ['最优', '可行', '判定']] },
    2: { score: 5, full: 2, half: 1, groups: [['上取整', 'r - l + 1'], ['mid'], ['单调', '收敛', '死循环']] },
    3: { score: 4, full: 2, half: 1, groups: [['check'], ['6'], ['7', '5'], ['floor', '向下取整', '整除']] },
  },
  lqexam4: {
    1: { score: 4, full: 2, half: 1, groups: [['visited', '访问标记', '标记'], ['nm'], ['指数', '子集']] },
    2: { score: 5, full: 2, half: 1, groups: [['栈深度', '递归栈', '栈溢出'], ['vector', 'stack', 'queue', '堆'], ['visited', '标记']] },
    3: { score: 4, full: 2, half: 1, groups: [['面积', '相同', '一致'], ['BFS'], ['最短', '首次到达']] },
  },
};

function examSplitSubs(text) {
  const t = String(text || '');
  const re = /第\s*[（(]\s*([123])\s*[）)]\s*问|[（(]\s*([123])\s*[）)]/g;
  const marks = [];
  let m;
  while ((m = re.exec(t))) {
    const no = m[1] || m[2];
    marks.push({ no: no, start: m.index + m[0].length, end: t.length });
  }
  for (let i = 0; i < marks.length - 1; i++) marks[i].end = marks[i + 1].start;
  const map = {};
  if (!marks.length) {
    map[1] = t;
    return map;
  }
  marks.forEach((x, i) => {
    // 同一小问被重复标注时，取第一段
    if (!map[x.no] && marks.findIndex((y) => y.no === x.no) === i) map[x.no] = t.slice(x.start, x.end);
  });
  return map;
}

function examKeywordScore(examId, text) {
  const rubric = EXAM_SHORT_RUBRIC[examId] || {};
  const segs = examSplitSubs(text);
  const whole = String(text || '').toLowerCase();
  let got = 0;
  const lines = [];
  [1, 2, 3].forEach((idx) => {
    const cfg = rubric[idx];
    if (!cfg) return;
    const seg = String(segs[idx] || whole).toLowerCase();
    let hit = cfg.groups.filter((g) => g.some((k) => seg.indexOf(String(k).toLowerCase()) >= 0)).length;
    // 小问切分失败时，改在全文里找（宁可给分，不误伤）
    if (hit < cfg.half) hit = cfg.groups.filter((g) => g.some((k) => whole.indexOf(String(k).toLowerCase()) >= 0)).length;
    let s = 0;
    if (hit >= cfg.full) s = cfg.score;
    else if (hit >= cfg.half) s = Math.round(cfg.score / 2);
    got += s;
    lines.push('第（' + idx + '）问 ' + s + '/' + cfg.score + ' 分（命中要点 ' + hit + '/' + cfg.groups.length + '）');
  });
  return { got: got, note: lines.join('；') + '｜关键词粗判，仅供参考' };
}

async function examAIGradeShort(examId, q, text) {
  const messages = [
    { role: 'system', content: '你是蓝桥杯 C/C++ 大学 A 组阅卷老师。严格按给出的给分点评分，只输出 JSON，不要输出任何解释性文字。' },
    { role: 'user', content: '【题目】\n' + (q.stem_md || '') + '\n\n【书中给分点】\n' + (q.answer || '') +
      '\n\n【考生作答】\n' + text + '\n\n请按小问逐条判分（总分 ' + q.score + ' 分），输出 JSON：{"score": 整数, "items":[{"no":1,"score":整数,"hit":"命中的要点","miss":"缺失的要点"}], "comment":"40 字以内的总评"}' },
  ];
  const data = await aiRequest(messages, { max_tokens: 900, temperature: 0.1, timeout: 90 });
  const raw = String(data.content || '');
  const m = raw.match(/\{[\s\S]*\}/);
  if (!m) throw new Error('AI 返回格式无法解析');
  const obj = JSON.parse(m[0]);
  const score = Math.max(0, Math.min(q.score, Math.round(Number(obj.score) || 0)));
  const items = Array.isArray(obj.items) ? obj.items : [];
  const note = 'AI 助教评分：' + (obj.comment || '') + (items.length
    ? '｜' + items.map((x) => '第' + (x.no || '?') + '问 ' + (x.score || 0) + '分').join('，') : '');
  return { got: score, note: note };
}

async function examGradeShort(q, a) {
  const text = String(typeof a === 'string' ? a : '');
  if (!text.trim()) return { got: 0, note: '未作答' };
  const examId = examState.exam && examState.exam.id;
  let aiErr = '';
  if (typeof aiConfig !== 'undefined' && aiConfig && aiConfig.key && aiConfig.base && aiConfig.model) {
    try {
      const r = await examAIGradeShort(examId, q, text);
      return r;
    } catch (err) {
      aiErr = '（AI 助教不可用：' + (err.message || err) + '，已退回关键词粗判）';
    }
  }
  const r = examKeywordScore(examId, text);
  return { got: r.got, note: r.note + aiErr };
}

/* ---------------- 结果页 ---------------- */

function examChapterStats(exam, per) {
  const map = {};
  exam.questions.forEach((q) => {
    const item = per.find((x) => x.no === q.no);
    if (!item) return;
    const chs = (String(q.kp || '').match(/第\s*\d+\s*章/g) || []).map((s) => s.replace(/\s/g, ''));
    const uniq = Array.from(new Set(chs));
    if (!uniq.length) return;
    uniq.forEach((c) => {
      map[c] = map[c] || { got: 0, total: 0 };
      map[c].got += item.got / uniq.length;
      map[c].total += item.score / uniq.length;
    });
  });
  return Object.keys(map).map((k) => ({ chapter: k, got: Math.round(map[k].got), total: Math.round(map[k].total) }))
    .sort((a, b) => (a.got / a.total) - (b.got / b.total));
}

function examRenderResult() {
  const exam = examState.exam;
  const res = examState.result;
  const root = $('examWorkspace');
  if (!exam || !res) { examState.view = 'list'; return examRenderList(); }

  const rate = res.total ? res.score / res.total : 0;
  const tone = rate >= 0.85 ? 'var(--green)' : rate >= 0.6 ? 'var(--accent)' : 'var(--amber)';
  const C = 2 * Math.PI * 58;
  const ring = '<div class="exam-score-ring"><svg width="132" height="132" viewBox="0 0 132 132">' +
    '<circle cx="66" cy="66" r="58" fill="none" stroke="var(--panel-soft)" stroke-width="12"></circle>' +
    '<circle class="fx-ring" cx="66" cy="66" r="58" fill="none" stroke="' + tone + '" stroke-width="12" stroke-linecap="round" ' +
    'stroke-dasharray="' + C.toFixed(1) + ' ' + C.toFixed(1) + '" stroke-dashoffset="' + C.toFixed(1) + '" ' +
    'data-off="' + (C * (1 - Math.min(1, rate))).toFixed(1) + '"></circle></svg>' +
    '<div class="sr-txt"><div><div class="sr-num" id="examScoreNum" style="color:' + tone + '">0</div>' +
    '<div class="sr-sub">/ ' + res.total + ' 分</div></div></div></div>';

  const parts = EXAM_PART_ORDER.filter((k) => res.parts[k]).map((k) => {
    const p = res.parts[k];
    const pct = p.total ? Math.round((p.got / p.total) * 100) : 0;
    return '<div class="exam-part"><span>' + k + '</span>' +
      '<div class="pbar"><i data-w="' + pct + '" style="width:0;background:' + (pct >= 85 ? 'var(--green)' : pct >= 60 ? 'var(--accent)' : 'var(--amber)') + '"></i></div>' +
      '<span class="pval">' + p.got + ' / ' + p.total + '</span></div>';
  }).join('');

  const weak = (res.chapters || []).filter((c) => c.total >= 4).slice(0, 4);
  const weakHtml = weak.length ? weak.map((c) => {
    const pct = c.total ? Math.round((c.got / c.total) * 100) : 0;
    return '<span class="chipx">' + esc(c.chapter) + ' <b>' + pct + '%</b>（' + c.got + '/' + c.total + '）</span>';
  }).join('') : '<span class="chipx">考点信息未标注</span>';

  const items = exam.questions.map((q) => {
    const r = res.per.find((x) => x.no === q.no) || { got: 0, score: q.score, note: '' };
    const cls = r.got >= q.score ? 'ok' : (r.got > 0 ? 'part' : 'bad');
    const ansText = examAnswerText(q, res.answers[q.no]);
    const body = '<div class="qi-body">' +
      '<div><span class="lab">你的作答</span>' + (ansText.yours || '<i style="color:var(--muted-2)">空</i>') + '</div>' +
      (ansText.right ? '<div style="margin-top:6px"><span class="lab">参考答案</span><code>' + esc(ansText.right) + '</code></div>' : '') +
      (r.note ? '<div style="margin-top:6px"><span class="lab">批改</span>' + esc(r.note) + '</div>' : '') +
      (q.explain ? '<div style="margin-top:8px"><span class="lab">解析</span>' + mdToHtml(q.explain) + '</div>' : '') +
      (q.mistakes ? '<div style="margin-top:6px"><span class="lab">常见错误</span>' + esc(q.mistakes) + '</div>' : '') +
      (q.type === 'program' && q.answer ? '<div style="margin-top:6px"><span class="lab">参考思路</span>' + mdToHtml(String(q.answer).slice(0, 900)) + '</div>' : '') +
      '</div>';
    return '<div class="exam-qitem"><div class="qi-head">' +
      '<span class="qi-no">' + q.no + '</span>' +
      '<span class="qi-title">' + (EXAM_TYPE_TEXT[q.type] || '') + (q.title ? ' · ' + esc(q.title) : '') + '</span>' +
      '<span class="qi-score ' + cls + '">' + r.got + '/' + q.score + '</span>' +
      '</div>' + body + '</div>';
  }).join('');

  root.innerHTML = '<div class="exam-shell">' +
    '<div class="exam-result-hero">' + ring +
    '<div class="rh-main"><h2>' + esc(exam.title.replace(/\s*\{#.*$/, '')) + '</h2>' +
    '<div class="rh-line">' + esc(res.when) + (res.auto ? ' 超时自动交卷' : ' 交卷') + ' · 得分率 ' + Math.round(rate * 100) + '%' +
    (rate >= 0.85 ? ' · 可以冲更高的分' : rate >= 0.6 ? ' · 及格线已过，薄弱项在后两段' : ' · 先把客观题和填空题稳住') + '</div>' +
    '<div class="exam-parts">' + parts + '</div></div></div>' +
    '<section class="exam-section"><h3>考点得分 <span class="hint">按每题的考查章节折算，越靠前越薄弱</span></h3>' +
    '<div class="exam-chips">' + weakHtml + '</div></section>' +
    '<section class="exam-section"><h3>逐题批改 <span class="hint">点一行展开作答、参考答案与解析</span></h3>' +
    '<div class="exam-qlist" id="examQList">' + items + '</div></section>' +
    '<div class="exam-actions">' +
    '<button class="exam-btn primary" id="examAgain">重做这套卷</button>' +
    '<button class="exam-btn" id="examBack2">返回测评卷列表</button>' +
    (exam.questions.some((q) => q.type === 'short')
      ? '<button class="exam-btn" id="examRegradeAI">' + (examHasAI() ? 'AI 助教重批简答' : '配置 AI 助教后重批') + '</button>' : '') +
    (weak.length ? '<span class="exam-code-hint" style="margin:0;align-self:center">建议先回看 ' +
      weak.slice(0, 2).map((c) => '《' + c.chapter + '》').join('、') + ' 的例题，再重做错题。</span>' : '') +
    '</div></div>';

  root.querySelectorAll('#examQList .qi-head').forEach((h) => {
    h.onclick = () => h.parentNode.classList.toggle('open');
  });
  root.querySelectorAll('#examQList .exam-qitem').forEach((el, i) => {
    if (i < 20) el.style.setProperty('--i', i);
  });
  requestAnimationFrame(() => {
    root.querySelectorAll('.fx-ring').forEach((c) => c.setAttribute('stroke-dashoffset', c.dataset.off));
    root.querySelectorAll('.pbar i[data-w]').forEach((b) => { b.style.width = b.dataset.w + '%'; });
    if (typeof fxCount === 'function') fxCount($('examScoreNum'), res.score, 900);
    else $('examScoreNum').textContent = String(res.score);
  });
  $('examAgain').onclick = () => { examClearDraft(exam.id); examOpen(exam.id); };
  $('examBack2').onclick = () => { examState.view = 'list'; examState.exam = null; examState.result = null; examRenderList(); };
  if ($('examRegradeAI')) $('examRegradeAI').onclick = examRegradeShortAI;
}

/* ---------------- 简答：AI 助教重批 ---------------- */

async function examRegradeShortAI() {
  const exam = examState.exam;
  const res = examState.result;
  if (!exam || !res) return;
  if (!examHasAI()) {
    if (typeof aiOpen === 'function') aiOpen();
    toast('先填好 API Key 与模型，关窗后点「AI 助教重批简答」');
    return;
  }
  const btn = $('examRegradeAI');
  if (btn) { btn.disabled = true; btn.textContent = 'AI 助教批改中…'; }
  let used = false;
  try {
    for (const q of exam.questions.filter((x) => x.type === 'short')) {
      const r = await examGradeShort(q, res.answers[q.no]);
      const item = res.per.find((x) => x.no === q.no);
      if (!item) continue;
      item.got = Math.max(0, Math.min(q.score, Math.round(r.got)));
      item.note = r.note;
      if (String(r.note).indexOf('AI 助教评分') >= 0) used = true;
    }
    res.score = res.per.reduce((t, x) => t + x.got, 0);
    const parts = {};
    res.per.forEach((x) => {
      const k = examPartOf(x.type);
      parts[k] = parts[k] || { got: 0, total: 0 };
      parts[k].got += x.got;
      parts[k].total += x.score;
    });
    res.parts = parts;
    res.chapters = examChapterStats(exam, res.per);
    const store = examLoadStore();
    const list = store.attempts[exam.id] || [];
    const i = list.findIndex((x) => x.when === res.when);
    if (i >= 0) list[i] = res; else list.push(res);
    examSaveStore(store);
  } catch (err) {
    toast('AI 助教批改失败：' + (err.message || err));
  }
  examRenderResult();
  toast(used ? '简答已由 AI 助教重批，总分已更新' : 'AI 未返回有效评分，仍按关键词粗判');
}

function examAnswerText(q, a) {
  let yours = '';
  if (q.type === 'single' || q.type === 'multi') {
    yours = Array.isArray(a) ? a.join('') : String(a || '');
  } else if (q.type === 'fill' || q.type === 'short') {
    yours = String(a || '').slice(0, 200);
  } else if (q.type === 'codefill') {
    const cur = a || {};
    yours = q.blanks.map((b) => '(' + b.no + ') ' + (cur[b.no] || '空')).join('；');
  } else if (q.type === 'codefix') {
    const cur = a || {};
    yours = (q.fixes || []).map((f) => f.mark + ' ' + (cur[f.mark] || '空')).join('；');
  } else if (q.type === 'program') {
    yours = String(a || '').trim() ? '已提交代码（' + String(a).split('\n').length + ' 行）' : '';
  }
  return { yours: yours, right: q.type === 'program' ? '' : (q.answer || '') };
}
