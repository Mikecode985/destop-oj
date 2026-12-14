# -*- coding: utf-8 -*-
"""给测评卷填空题补上「真正会被判对的短答案」，保留原解析作为参考答案展示。"""
import json, io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'web', 'exams.json')
d = json.load(io.open(P, encoding='utf-8'))
SHORT = {
    ('lqexam1', 12): ['2026'],
    ('lqexam1', 13): ['63'],
    ('lqexam1', 14): ['日', '星期日', '周日', '星期天'],
    ('lqexam2', 12): ['40'],
    ('lqexam2', 13): ['18'],
    ('lqexam2', 14): ['45'],
    ('lqexam3', 12): ['4'],
    ('lqexam3', 13): ['4'],
    ('lqexam3', 14): ['111111111011111111100'],
    ('lqexam4', 12): ['7'],
    ('lqexam4', 13): ['80'],
    ('lqexam4', 14): ['4'],
}
n = 0
for e in d['exams']:
    for q in e['questions']:
        key = (e['id'], q['no'])
        if q['type'] == 'fill' and key in SHORT:
            q['accept'] = SHORT[key]
            q['answer_short'] = SHORT[key][0]
            n += 1
json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('exam fill accepts set:', n)
