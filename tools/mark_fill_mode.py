# -*- coding: utf-8 -*-
"""结果填空识别（幂等）：蓝桥书里所有「无输入、只交答案」的题。"""
import json, io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'data', 'problems.json')
data = json.load(io.open(P, encoding='utf-8'))
ps = data['problems']
n = 0
for p in ps:
    tests = p.get('tests') or []
    if not tests:
        continue
    no_input = all(not (t.get('in') or '').strip() for t in tests)
    lqa = str(p['id']).startswith('lqa')
    labeled = '结果填空' in (p.get('label') or '') or re.search(r'-f\d+', p['id'])
    if lqa and (no_input or labeled):
        ans = (tests[0].get('out') or '').strip()
        if not ans:
            continue
        p['mode'] = 'fill'
        p['answer'] = ans
        p['judge_note'] = '结果填空：只交答案，按答案比对判分（忽略空白与千分位）。'
        n += 1
    elif p.get('mode') == 'fill' and not lqa:
        p.pop('mode', None); p.pop('answer', None); p.pop('judge_note', None)
json.dump(data, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=None, separators=(',', ':'))
print('fill total:', sum(1 for p in ps if p.get('mode') == 'fill'), 'marked now:', n)
for p in ps:
    if p.get('mode') == 'fill':
        print(' ', p['id'], '|', p['label'], '|', p['title'], '|', repr(p['answer'])[:40])
