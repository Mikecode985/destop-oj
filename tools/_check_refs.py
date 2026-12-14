# -*- coding: utf-8 -*-
"""跨文件引用完整性检查：题库 / 试卷 / 原书目录 / 测评卷引用题目是否存在。"""
import io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p):
    return json.load(io.open(os.path.join(ROOT, p), encoding='utf-8'))

probs = rd('data/problems.json')['problems']
ids = {p['id'] for p in probs}
bad = []

# 1) 题目内部引用
for p in probs:
    for k in ('related', 'related_ids', 'book_section', 'book_ref'):
        v = p.get(k)
        if isinstance(v, str) and v.startswith('lqa') and v not in ids:
            bad.append(('problem.%s' % k, p['id'], v))
    if p.get('mode') == 'fill':
        if not p.get('answer'):
            bad.append(('fill-no-answer', p['id'], ''))
        if not p.get('tests'):
            bad.append(('fill-no-tests', p['id'], ''))
        else:
            if (p['tests'][0].get('out') or '').strip() != (p['answer'] or '').strip():
                bad.append(('fill-answer!=tests0', p['id'], repr(p['answer']) + ' vs ' + repr(p['tests'][0].get('out'))))
    # 有判题数据的题必须有 in/out
    for i, t in enumerate(p.get('tests') or []):
        if 'out' not in t:
            bad.append(('test-no-out', p['id'], str(i)))

# 2) 试卷
ex = rd('web/exams.json')
for e in ex['exams']:
    seen = set()
    total = 0
    for q in e['questions']:
        if q['no'] in seen:
            bad.append(('exam-dup-no', e['id'], q['no']))
        seen.add(q['no'])
        total += q.get('score', 0)
        if q['type'] in ('single', 'multi'):
            keys = {(o.get('key') if isinstance(o, dict) else o) for o in (q.get('options') or [])}
            ans = q.get('answer')
            ans_keys = ans if isinstance(ans, list) else [ans]
            for a in ans_keys:
                if a not in keys:
                    bad.append(('exam-ans-not-in-options', e['id'], '%s ans=%s keys=%s' % (q['no'], a, sorted(keys))))
        if q['type'] == 'fill':
            if not q.get('answer_short') and not q.get('accept'):
                bad.append(('exam-fill-no-short', e['id'], q['no']))
        if q['type'] in ('codefill', 'codefix', 'program'):
            pid = q.get('problem_id') or q.get('pid')
            if pid and pid not in ids:
                bad.append(('exam-ref-missing-problem', e['id'], q['no'] + ' -> ' + str(pid)))
            if pid and pid in ids:
                pp = next(x for x in probs if x['id'] == pid)
                if pp.get('mode') == 'fill':
                    bad.append(('exam-ref-fill-problem', e['id'], q['no'] + ' -> ' + pid))
    if total != e.get('total', total):
        bad.append(('exam-total-mismatch', e['id'], '%s vs %s' % (total, e.get('total'))))

# 3) 原书目录
man = rd('web/book/manifest.json')
sec_ids = {s['id'] for s in man.get('sections', [])}
for s in man.get('sections', []):
    for key in ('pdf', 'md', 'file'):
        v = s.get(key)
        if v and not os.path.isfile(os.path.join(ROOT, 'web', 'book', v)):
            bad.append(('book-missing-file', s['id'], v))
    for pid in (s.get('problems') or []):
        if pid not in ids:
            bad.append(('book-ref-missing-problem', s['id'], pid))

# 4) 参考解文件与题目对应
sol_dir = os.path.join(ROOT, 'data', 'solutions')
sol = {f[:-4] for f in os.listdir(sol_dir) if f.endswith('.cpp')}
orphan = sorted(sol - ids)
if orphan:
    bad.append(('orphan-solutions', '', ', '.join(orphan[:8])))
fill_with_sol = [p['id'] for p in probs if p.get('mode') == 'fill' and p['id'] in sol]
print('填空题带参考解文件（服务端已拒访，仅提示）：', len(fill_with_sol))

print('问题数：', len(bad))
for b in bad[:40]:
    print('  ', b)
