# -*- coding: utf-8 -*-
"""把指定题的 tests 还原成"只有样例"，供 build.py 重跑前使用。"""
import io
import json
import sys

pids = sys.argv[1].split(',')
bank = json.load(io.open('data/problems.json', encoding='utf-8'))
P = {p['id']: p for p in bank['problems']}
for pid in pids:
    p = P[pid]
    s = (p.get('samples') or [{}])[0]
    p['tests'] = [{'in': s.get('in', ''), 'out': s.get('out', '')}]
json.dump(bank, io.open('data/problems.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('reset', len(pids))
