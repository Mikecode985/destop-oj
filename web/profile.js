/* ============================================================
   PROFILE · 个人档案（可选）
   只存本机 localStorage；调用 AI 助教时按模式酌情附带字段。
   ============================================================ */
(() => {
  'use strict';
  const doc = document;
  const $ = (id) => doc.getElementById(id);
  const KEY = 'oj.profile.v1';

  const FIELDS = ['pfName', 'pfStage', 'pfMajor', 'pfLevel', 'pfGoal', 'pfStyle', 'pfWeak', 'pfNote'];

  function load() {
    try {
      const raw = localStorage.getItem(KEY);
      if (!raw) return null;
      const p = JSON.parse(raw);
      return (p && typeof p === 'object') ? p : null;
    } catch (_) { return null; }
  }
  function save(p) {
    try { localStorage.setItem(KEY, JSON.stringify(p)); } catch (_) {}
  }
  function collect() {
    const p = { enabled: $('pfEnabled').checked };
    FIELDS.forEach((id) => { p[id.slice(2).toLowerCase()] = $(id).value.trim(); });
    return p;
  }
  function fill(p) {
    $('pfEnabled').checked = !p || p.enabled !== false;
    FIELDS.forEach((id) => {
      const k = id.slice(2).toLowerCase();
      $(id).value = (p && p[k]) || '';
    });
  }
  function hasContent(p) {
    if (!p) return false;
    return FIELDS.some((id) => (p[id.slice(2).toLowerCase()] || '').trim());
  }
  function refreshEntry() {
    const btn = $('aiProfileBtn');
    if (btn) btn.classList.toggle('has', hasContent(load()));
  }

  /* ---------------- 酌情注入 ---------------- */
  const LABEL = {
    name: '称呼', stage: '学习阶段', major: '专业方向', level: '编程基础',
    goal: '当前目标', style: '讲解偏好', weak: '薄弱点', note: '补充说明',
  };
  function pick(mode) {
    if (mode === 'data') return ['level', 'weak'];
    if (mode === 'gen') return ['stage', 'level', 'goal', 'weak'];
    if (mode === 'debug') return ['level', 'weak', 'style'];
    return ['name', 'stage', 'major', 'level', 'goal', 'style', 'weak', 'note'];
  }
  window.__ojProfileBlock = function (mode) {
    const p = load();
    if (!p || p.enabled === false) return '';
    const rows = [];
    pick(mode).forEach((k) => {
      const v = (p[k] || '').trim();
      if (v) rows.push('- ' + LABEL[k] + '：' + v);
    });
    if (!rows.length) return '';
    return '\n\n学生档案（用户自愿填写，仅供因材施教：据此调整讲解深度、例子与语气，不要主动复述档案内容）：\n' + rows.join('\n');
  };

  /* ---------------- 模态 ---------------- */
  let open = false;
  function show() {
    fill(load());
    $('profileLayer').classList.remove('hide');
    open = true;
    doc.body.style.overflow = 'hidden';
    window.setTimeout(() => { const el = $('pfName'); if (el) el.focus(); }, 60);
  }
  function hide() {
    $('profileLayer').classList.add('hide');
    open = false;
    doc.body.style.overflow = '';
  }
  window.__ojOpenProfile = show;

  function init() {
    const layer = $('profileLayer');
    if (!layer) return;
    const entry = $('aiProfileBtn');
    if (entry) entry.addEventListener('click', show);
    $('profileClose').addEventListener('click', hide);
    $('profileCancel').addEventListener('click', hide);
    $('profileBackdrop').addEventListener('click', hide);
    $('profileSave').addEventListener('click', () => {
      const p = collect();
      save(p);
      refreshEntry();
      hide();
      try { if (typeof toast === 'function') toast(hasContent(p) ? '档案已保存：调用助教时会酌情附带' : '档案已保存（当前为空，不会发送任何信息）'); } catch (_) {}
    });
    $('profileClear').addEventListener('click', () => {
      try { localStorage.removeItem(KEY); } catch (_) {}
      fill(null);
      refreshEntry();
      try { if (typeof toast === 'function') toast('档案已清空，不会再发送任何个人信息'); } catch (_) {}
    });
    doc.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && open) { e.stopPropagation(); hide(); }
    }, true);
    refreshEntry();
  }

  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', init);
  else init();
})();