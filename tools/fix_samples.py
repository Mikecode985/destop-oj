# -*- coding: utf-8 -*-
"""修两处样例：ex-05-03 样例输出错误；lqa27-e3 阅读题不该挂程序样例。"""
import json, io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'data', 'problems.json')
d = json.load(io.open(P, encoding='utf-8'))
ps = {p['id']: p for p in d['problems']}

p = ps['ex-05-03']
p['samples'] = [{'in': '3 4\n....\n.##.\n....\nRRDD', 'out': '1 3 2'}]
tests = p.get('tests') or []
if not any(t.get('in') == p['samples'][0]['in'] for t in tests):
    tests.insert(0, dict(p['samples'][0]))
p['tests'] = tests

q = ps['lqa27-e3']
q['samples'] = []
q['kind'] = 'think'
q.pop('tests', None)

json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=None, separators=(',', ':'))
print('samples fixed; ex-05-03 tests=', len(p['tests']))
