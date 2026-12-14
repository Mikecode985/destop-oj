# -*- coding: utf-8 -*-
"""测评卷结构与答案自检。"""
import json, io, re

d = json.load(io.open('web/exams.json', encoding='utf-8'))
issues = []
for e in d['exams']:
    total = sum(q['score'] for q in e['questions'])
    if total != e.get('total'):
        issues.append(('score_total', e['id'], total, e.get('total')))
    for q in e['questions']:
        t = q['type']
        if t in ('single', 'multi'):
            keys = [o['key'] for o in q['options']]
            if not q.get('answer') or any(k not in keys for k in q['answer']):
                issues.append(('choice_answer', e['id'], q['no'], q.get('answer')))
            if t == 'multi' and len(q['answer']) < 2:
                issues.append(('multi_short', e['id'], q['no'], q['answer']))
        elif t == 'fill':
            if not q.get('accept'):
                issues.append(('fill_no_accept', e['id'], q['no']))
        elif t == 'short':
            if not q.get('subs') or sum(s['score'] for s in q['subs']) != q['score']:
                issues.append(('short_subs', e['id'], q['no'], q.get('subs'), q['score']))
            ref = q.get('answer') or ''
            for s in q.get('subs') or []:
                if ('第（%d）问' % s['no']) not in ref:
                    issues.append(('short_missing_sub', e['id'], q['no'], s['no']))
        elif t == 'codefill':
            holes = len(re.findall(r'/\*\s*\((\d+)\)\s*\*/', q.get('template') or ''))
            blanks = q.get('blanks') or []
            if holes != len(blanks):
                issues.append(('blank_count', e['id'], q['no'], holes, len(blanks)))
            for b in blanks:
                if not b.get('accept'):
                    issues.append(('blank_no_accept', e['id'], q['no'], b.get('no')))
        elif t == 'codefix':
            fixes = q.get('fixes') or []
            if not fixes:
                issues.append(('fix_none', e['id'], q['no']))
            for f in fixes:
                if not f.get('accept'):
                    issues.append(('fix_no_accept', e['id'], q['no'], f.get('no')))
        elif t == 'program':
            if not (q.get('tests') or []):
                issues.append(('program_no_tests', e['id'], q['no']))
for i in issues:
    print(i)
print('issues:', len(issues))
