# -*- coding: utf-8 -*-
"""填空面板配色对齐 studio 工作区（深色面）。"""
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
.fill-card { max-width: 560px; margin: 0 auto; color: #e9f7f0; }
.fill-kicker { font: 600 10.5px/1 var(--mono); letter-spacing: .18em; text-transform: uppercase; color: #8fb3a4; }
.fill-card h3 { margin: 10px 0 8px; font-size: 20px; color: #f4fffa; }
.fill-lead { margin: 0 0 18px; font-size: 13px; line-height: 1.75; color: #a7c4b6; }
.fill-label { display: block; font-size: 12px; color: #9dbaac; margin-bottom: 6px; }
#fillInput { width: 100%; min-height: 92px; box-sizing: border-box; padding: 10px 12px; border: 1px solid rgba(141,226,193,.22); border-radius: 10px; font: 14px/1.6 var(--mono); background: rgba(255,255,255,.055); color: #eafff7; resize: vertical; }
#fillInput::placeholder { color: #7fa294; }
#fillInput:focus { outline: none; border-color: rgba(141,226,193,.55); box-shadow: 0 0 0 3px rgba(141,226,193,.12); }
.fill-actions { display: flex; align-items: center; gap: 10px; margin-top: 12px; flex-wrap: wrap; }
.fill-submit { padding: 7px 16px; border: 0; border-radius: 8px; background: #2f8f66; color: #f4fffa; font-size: 13px; cursor: pointer; }
.fill-submit:hover { background: #37a276; }
.fill-ghost { padding: 6px 12px; border: 1px solid rgba(141,226,193,.24); border-radius: 8px; background: transparent; color: #cfe8dc; font-size: 12.5px; cursor: pointer; }
.fill-ghost:hover { background: rgba(141,226,193,.10); }
.fill-state { font-size: 12px; color: #9dbaac; }
.fill-feedback { margin-top: 16px; padding: 12px 14px; border-radius: 10px; font-size: 13px; line-height: 1.7; }
.fill-feedback.ok { background: rgba(79,197,154,.14); border: 1px solid rgba(79,197,154,.45); color: #d9f7e9; }
.fill-feedback.bad { background: rgba(255,120,110,.12); border: 1px solid rgba(255,120,110,.40); color: #ffd9d4; }
.fill-feedback.show { background: rgba(120,170,255,.12); border: 1px solid rgba(120,170,255,.38); color: #dbe9ff; }
.fill-answer { margin-top: 6px; }
.fill-answer code { padding: 2px 6px; border-radius: 5px; background: rgba(255,255,255,.12); font: 14px/1.5 var(--mono); color: #eafff7; }
.fill-idea { margin-top: 10px; }
.fill-idea ol { margin: 4px 0 0 18px; padding: 0; }
.fill-idea li { margin: 2px 0; }
.fill-idea-note { margin-top: 6px; opacity: .9; }
.fill-tip { margin-top: 14px; font-size: 11.5px; color: #7fa294; }
'''
io.open(P, 'w', encoding='utf-8').write(s)
print('css dark aligned')
