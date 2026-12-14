# -*- coding: utf-8 -*-
"""填空题：隐藏样例与参考程序（等于答案），思路文案改为可解释口径。"""
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'web', 'app.js')
s = io.open(P, encoding='utf-8').read()

old = "  html += sampleHtml(p);"
new = "  if (!isFill) html += sampleHtml(p);"
assert old in s
s = s.replace(old, new, 1)

old = "  if (p.has_solution) html += `"
new = "  if (p.has_solution && !isFill) html += `"
assert old in s
s = s.replace(old, new, 1)

start = s.index('function fillIdeaHtml(p) {')
end = s.index('async function submitFill(reveal) {')
new_fn = '''function fillIdeaHtml(p) {
  let hints = Array.isArray(p.hints) ? p.hints.slice() : [];
  if (!hints.length && p.hint_md) hints = String(p.hint_md).split('\\n');
  hints = hints.map((x) => String(x).trim()).filter(Boolean)
    .filter((h) => !/^先看数据范围：/.test(h) && !/^这道题的关键知识点是/.test(h) && !/^写完先拿样例/.test(h));
  const lead = '本题是结果填空：答案来自题库里的参考程序实算（同名 .cpp）。考场上只能推导或手算，平时练习可以自己写程序验证。';
  const note = p.note_md ? `<div class="fill-idea-note">${mdToHtml(p.note_md)}</div>` : '';
  const list = hints.length ? `<ol>${hints.map((h) => `<li>${mdToHtml(h)}</li>`).join('')}</ol>` : '';
  return `<div class="fill-idea"><b>思路</b><p class="fill-idea-lead">${lead}</p>${list}${note}</div>`;
}

'''
s = s[:start] + new_fn + s[end:]
io.open(P, 'w', encoding='utf-8').write(s)
print('fill idea patched')
