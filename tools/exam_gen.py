# -*- coding: utf-8 -*-
"""给测评卷的 codefill / program 题补测试点：用参考实现实跑生成期望输出。

- program：参考解在 tools/examref/<e>_<no>.cpp（本次手写）
- codefill：把 q.template 的 /* (n) */ 占位符按 accept 里能编译通过的最短写法拼回去
- codefix：不跑代码判分（exam.js 里只做文字比对），跳过
"""
import io
import json
import os
import random
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAMS = os.path.join(ROOT, 'web', 'exams.json')
REF = os.path.join(ROOT, 'tools', 'examref')
TMP = os.path.join(ROOT, 'tools', 'examref', '_build')
os.makedirs(TMP, exist_ok=True)


def compile_cpp(src, exe):
    r = subprocess.run(['g++', '-O2', '-std=c++17', '-o', exe, src], capture_output=True)
    err = r.stderr.decode('gbk', 'replace') if r.stderr else ''
    return r.returncode == 0, err[:400]


def run(exe, stdin_text, timeout=5.0):
    try:
        p = subprocess.run([exe], input=stdin_text.encode(), capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None
    if p.returncode != 0:
        return None
    return p.stdout.decode('utf-8', 'replace').replace('\r\n', '\n')


def norm(s):
    return '\n'.join(line.rstrip() for line in (s or '').strip().splitlines()).strip()


# ---------------- 输入构造 ----------------
def L(*xs):
    return ' '.join(str(x) for x in xs)


def gen_e1_18(r):
    out = ['a', 'zzzzzzzzzz', 'aabbbcccaa', 'ababab']
    s = ''.join(r.choice('abc') for _ in range(100000))
    # 再塞一段 500 个相同字符，保证最长段不是 1
    p = r.randrange(0, 99500)
    s = s[:p] + 'q' * 500 + s[p + 500:]
    out.append(s)
    return out


def gen_e1_19(r):
    out = [L(1, 2) + '\n1',
           L(5, 2) + '\n1 1 1 1 1',
           L(6, 5) + '\n2 3 2 3 1 4',
           L(100000, 1000000000) + '\n' + L(*([500000000] * 100000)),
           L(100000, r.randint(2, 10 ** 9)) + '\n' + L(*[r.randint(1, 10 ** 9) for _ in range(100000)])]
    return out


def gen_e2_18(r):
    out = [L(1, 5) + '\n5',
           L(3, 100) + '\n1 2 3',
           L(50, 60) + '\n' + L(*[r.randint(1, 100) for _ in range(50)]),
           L(100000, 123456789) + '\n' + L(*[r.randint(1, 10 ** 9) for _ in range(100000)])]
    return out


def gen_e2_19(r):
    out = ['1 1 1\n7\n1 1 1 1']
    rows = ['3 3 2', '1 2 3', '4 5 6', '7 8 9', '1 1 2 2', '2 2 3 3']
    out.append('\n'.join(rows))
    n = m = 300
    lines = [L(n, m, 100000)]
    for _ in range(n):
        lines.append(L(*[r.randint(0, 10 ** 9) for _ in range(m)]))
    for _ in range(100000):
        r1 = r.randint(1, n); r2 = r.randint(r1, n)
        c1 = r.randint(1, m); c2 = r.randint(c1, m)
        lines.append(L(r1, c1, r2, c2))
    out.append('\n'.join(lines))
    return out


def gen_e3_18(r):
    out = [L(1, 1) + '\n7',
           L(3, 3) + '\n1 2 3',
           L(20, 7) + '\n' + L(*[r.randint(1, 50) for _ in range(20)]),
           L(100000, 1) + '\n' + L(*[r.randint(1, 10 ** 9) for _ in range(100000)]),
           L(100000, 100000) + '\n' + L(*[r.randint(1, 10 ** 9) for _ in range(100000)])]
    return out


def gen_e3_19(r):
    out = ['1 1\n5', '2 2\n1 -1\n-1 2']
    n = m = 500
    lines = [L(n, m)]
    for _ in range(n):
        lines.append(L(*[r.randint(0, 10 ** 9) for _ in range(m)]))
    out.append('\n'.join(lines))
    n = m = 300
    lines = [L(n, m)]
    for _ in range(n):
        lines.append(L(*[-1 if r.random() < 0.05 else r.randint(0, 1000) for _ in range(m)]))
    out.append('\n'.join(lines))
    return out


def gen_e4_18(r):
    out = [L(1, 1) + '\n1 1',
           L(5, 6) + '\n3 5\n4 7\n5 8\n6 9\n7 11']
    lines = [L(1000, 10000)]
    for _ in range(1000):
        lines.append(L(r.randint(1, 1000), r.randint(1, 1000)))
    out.append('\n'.join(lines))
    lines = [L(1000, 10000)] + [L(1, 1000)] * 1000
    out.append('\n'.join(lines))
    return out


def gen_e4_19(r):
    out = [L(1) + '\n42',
           L(200) + '\n' + L(*[r.randint(1, 100) for _ in range(200)]),
           L(7) + '\n' + L(*[100] * 7)]
    return out


GENS = {
    ('lqexam1', 18): gen_e1_18, ('lqexam1', 19): gen_e1_19,
    ('lqexam2', 18): gen_e2_18, ('lqexam2', 19): gen_e2_19,
    ('lqexam3', 18): gen_e3_18, ('lqexam3', 19): gen_e3_19,
    ('lqexam4', 18): gen_e4_18, ('lqexam4', 19): gen_e4_19,
}

# codefill 题的输入构造
CF_GENS = {
    '众数统计（并列取最小）': lambda r: [
        L(1) + '\n7',
        L(7) + '\n3 1 3 2 1 3 2',
        L(100000) + '\n' + L(*[r.randint(0, 1000) for _ in range(100000)]),
        L(6) + '\n' + L(*[r.randint(0, 3) for _ in range(6)]),
    ],
    '前缀和区间查询': lambda r: [
        L(1, 1) + '\n5\n1 1',
        L(5, 3) + '\n1 2 3 4 5\n1 5\n2 4\n3 3',
        L(100000, 1) + '\n' + '\n'.join(str(r.randint(0, 1000)) for _ in range(100000))
        + '\n' + '\n'.join(L(r.randint(1, 20), r.randint(21, 99999)) for _ in range(100000)),
    ],
    '忽略大小写的回文判定': lambda r: [
        'a', 'AbBa', 'abcba', 'AbCdDcBa',
        ''.join(r.choice('abcABC') for _ in range(100000)),
    ],
    '模意义组合数': lambda r: [
        L(1, 0, 1000000007), L(5, 2, 1000000007), L(1000, 500, 1000000007),
        L(100000, 50000, 1000000007), L(10, 4, 97),
    ],
}


def splice(template, accept_lists, pick):
    code = template
    for i, opts in enumerate(accept_lists, start=1):
        tok = pick(opts)
        code = code.replace('/* (%d) */' % i, tok, 1)
    return code


def main():
    random.seed(20261205)
    r = random.Random(7)
    d = json.load(io.open(EXAMS, encoding='utf-8'))
    report = {}
    for e in d['exams']:
        eid = e['id']
        for q in e['questions']:
            typ = q.get('type')
            key = (eid, q['no'])
            exe = None
            if typ == 'program':
                src = os.path.join(REF, '%s_%d.cpp' % ('e' + eid[-1], q['no']))
                if not os.path.exists(src):
                    report['%s-%d' % (eid, q['no'])] = 'no-ref'
                    continue
                exe = os.path.join(TMP, '%s_%d.exe' % (eid, q['no']))
                ok, err = compile_cpp(src, exe)
                if not ok:
                    report['%s-%d' % (eid, q['no'])] = 'CE: ' + err
                    continue
                inputs = GENS[key](r)
            elif typ == 'codefill':
                accept_lists = [b.get('accept') or [''] for b in q.get('blanks') or []]
                src = os.path.join(TMP, '%s_%d.cpp' % (eid, q['no']))
                exe = os.path.join(TMP, '%s_%d.exe' % (eid, q['no']))
                # accept 列表里往往有多种等价写法，拼回框架后能编过且跑通样例的才算数
                ok = False
                err = ''
                for pick in (lambda o: o[0], lambda o: min(o, key=lambda s: (len(s), s))):
                    code = splice(q['template'], accept_lists, pick)
                    io.open(src, 'w', encoding='utf-8').write(code)
                    ok, err = compile_cpp(src, exe)
                    if not ok:
                        continue
                    good = True
                    for s in q.get('samples') or []:
                        got = run(exe, s['in'] if s['in'].endswith('\n') else s['in'] + '\n')
                        if got is None or norm(got) != norm(s['out']):
                            good = False
                            break
                    if good:
                        break
                    ok = False
                if not ok:
                    report['%s-%d' % (eid, q['no'])] = 'CE: ' + err
                    continue
                gen = CF_GENS.get(q['title'])
                if not gen:
                    report['%s-%d' % (eid, q['no'])] = 'no-gen'
                    continue
                inputs = gen(r)
            else:
                continue

            # 先用原样例校验参考实现，样例都对才敢往下加数据
            bad = 0
            for s in q.get('samples') or []:
                got = run(exe, s['in'] if s['in'].endswith('\n') else s['in'] + '\n')
                if got is None or norm(got) != norm(s['out']):
                    bad += 1
            if bad:
                report['%s-%d' % (eid, q['no'])] = 'sample-fail %d/%d' % (bad, len(q['samples']))
                continue

            seen = {norm(s['in']) for s in q.get('samples') or []}
            added = []
            for text in inputs:
                if norm(text) in seen:
                    continue
                seen.add(norm(text))
                got = run(exe, text if text.endswith('\n') else text + '\n')
                if got is None or not got.strip():
                    continue
                added.append({'in': text if text.endswith('\n') else text + '\n', 'out': got})
            q['tests'] = [{'in': s['in'], 'out': s['out']} for s in q.get('samples') or []]
            q['tests'] += added
            report['%s-%d' % (eid, q['no'])] = 'added %d, total %d' % (len(added), len(q['tests']))

    json.dump(d, io.open(EXAMS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k in sorted(report):
        print(k, '->', report[k])


if __name__ == '__main__':
    main()
