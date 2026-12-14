# -*- coding: utf-8 -*-
"""填空面板样式改为跟随主题变量。"""
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'web', 'style.css')
s = io.open(P, encoding='utf-8').read()
mark = '/* ===== 结果填空面板 ===== */'
i = s.index(mark)
s = s[:i] + '''/* ===== 结果填空面板 ===== */
.fill-box { display: none; }
.work-pane.fill-mode > :not(.fill-box) { display: none !important; }
.work-pane.fill-mode > .fill-box { display: block; padding: 22px 24px; overflow: auto; }
.fill-card { max-width: 560px; margin: 0 auto; color: var(--ink); }
.fill-kicker { font: 600 10.5px/1 var(--mono); letter-spacing: .18em; text-transform: uppercase; color: var(--muted); }
.fill-card h3 { margin: 10px 0 8px; font-size: 20px; color: var(--ink); }
.fill-lead { margin: 0 0 18px; font-size: 13px; line-height: 1.75; color: var(--muted); }
.fill-label { display: block; font-size: 12px; color: var(--muted); margin-bottom: 6px; }
#fillInput { width: 100%; min-height: 96px; box-sizing: border-box; padding: 10px 12px; border: 1px solid var(--line-strong); border-radius: 10px; font: 14px/1.6 var(--mono); background: var(--panel-soft); color: var(--ink); resize: vertical; }
#fillInput::placeholder { color: var(--muted); opacity: .7; }
#fillInput:focus { outline: none; border-color: var(--accent); box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 16%, transparent); }
.fill-actions { display: flex; align-items: center; gap: 10px; margin-top: 12px; flex-wrap: wrap; }
.fill-submit { padding: 7px 16px; border: 0; border-radius: 8px; background: var(--green); color: #fff; font-size: 13px; cursor: pointer; }
.fill-submit:hover { filter: brightness(.94); }
.fill-ghost { padding: 6px 12px; border: 1px solid var(--line-strong); border-radius: 8px; background: transparent; color: var(--ink); font-size: 12.5px; cursor: pointer; }
.fill-ghost:hover { background: var(--panel-soft); }
.fill-state { font-size: 12px; color: var(--muted); }
.fill-feedback { margin-top: 16px; padding: 12px 14px; border-radius: 10px; font-size: 13px; line-height: 1.7; color: var(--ink); }
.fill-feedback.ok { background: var(--green-soft); border: 1px solid var(--green); }
.fill-feedback.bad { background: var(--red-soft); border: 1px solid var(--red); }
.fill-feedback.show { background: var(--accent-soft); border: 1px solid var(--accent); }
.fill-answer { margin-top: 6px; }
.fill-answer code { padding: 2px 6px; border-radius: 5px; background: rgba(127,127,127,.18); font: 14px/1.5 var(--mono); color: inherit; }
.fill-idea { margin-top: 10px; }
.fill-idea ol { margin: 4px 0 0 18px; padding: 0; }
.fill-idea li { margin: 2px 0; }
.fill-idea-note { margin-top: 6px; opacity: .9; }
.fill-tip { margin-top: 14px; font-size: 11.5px; color: var(--muted); }
'''
io.open(P, 'w', encoding='utf-8').write(s)
print('css themed')
