# -*- coding: utf-8 -*-
"""汇总蓝桥题与测评卷程序题的测试点情况，写 data/gendata_report.json。"""
import io
import json
from collections import Counter

bank = json.load(io.open('data/problems.json', encoding='utf-8'))
rows = {}
dist = Counter()
single = []
for p in bank['problems']:
    pid = p['id']
    if not pid.startswith('lqa'):
        continue
    if p.get('mode') == 'fill' or p.get('kind') in ('think', 'reading'):
        continue
    n = len(p.get('tests') or [])
    outs = {(t.get('out') or '').strip() for t in p.get('tests') or []}
    rows[pid] = {'title': p.get('title'), 'tests': n, 'distinct_out': len(outs)}
    dist[n] += 1
    if n <= 1:
        single.append((pid, p.get('title')))

exams = json.load(io.open('web/exams.json', encoding='utf-8'))
exam_rows = {}
for e in exams['exams']:
    for q in e['questions']:
        if q.get('type') in ('program', 'codefill', 'codefix'):
            exam_rows['%s-%d' % (e['id'], q['no'])] = {
                'title': q['title'], 'type': q['type'],
                'tests': len(q.get('tests') or []),
            }

report = {
    'note': 'lqa 程序题测试点由 tools/gendata/build.py 生成（参考解实跑得期望输出）；'
            '测评卷 program / codefill 由 tools/exam_gen.py 生成；codefix 按文字比对判分，不需要测试点。',
    'lqa_program_problems': len(rows),
    'tests_per_problem': dict(sorted(dist.items())),
    'still_single_test': single,
    'problems': rows,
    'exam_programs': exam_rows,
}
json.dump(report, io.open('data/gendata_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lqa program problems:', len(rows))
print('tests distribution:', dict(sorted(dist.items())))
print('single-test problems:', single)
