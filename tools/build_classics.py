# -*- coding: utf-8 -*-
"""经典题入库 runner：编译参考解 → 核对原题样例 → 生成测试 → 小数据暴力对拍 → 写 solutions 与 problems.json。
用法: python tools/build_classics.py [--only cl-001,cl-002] [--no-merge]
"""
import json
import os
import random
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from classic_specs_a import SPECS as A
from classic_specs_b import SPECS as B
from classic_specs_c import SPECS as C
from classic_specs_d import SPECS as D

SPECS = A + B + C + D
GXX = r'C:\Program Files (x86)\Embarcadero\Dev-Cpp\TDM-GCC-64\bin\g++.exe'
WORK = r'C:\Users\Public\oj_cls'
LABELS = {1: '入门', 2: '基础', 3: '提高', 4: '进阶', 5: '挑战', 6: '精锐', 7: '巅峰'}


def norm(text):
    return '\n'.join(line.rstrip() for line in text.replace('\r\n', '\n').strip('\n').split('\n')) if text.strip() else ''


def compile_cpp(src, exe):
    with open(exe + '.cpp', 'w', encoding='utf-8') as f:
        f.write(src)
    p = subprocess.run([GXX, '-O2', '-std=c++17', '-o', exe + '.exe', exe + '.cpp'],
                       capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        raise RuntimeError('compile failed:\n' + p.stderr[:3000])


def run(exe, inp, timeout=20):
    p = subprocess.run([exe + '.exe'], input=inp, capture_output=True, text=True, timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError('runtime error rc=%d stderr=%s' % (p.returncode, p.stderr[:500]))
    return norm(p.stdout)


def main():
    only = None
    no_merge = '--no-merge' in sys.argv
    if '--only' in sys.argv:
        only = set(sys.argv[sys.argv.index('--only') + 1].split(','))
    os.makedirs(WORK, exist_ok=True)
    results = []
    failures = []
    for spec in SPECS:
        pid = spec['id']
        if only and pid not in only:
            continue
        wd = os.path.join(WORK, pid)
        os.makedirs(wd, exist_ok=True)
        exe = os.path.join(wd, 'sol')
        try:
            compile_cpp(spec['sol'], exe)
            # 1) 原题样例核对
            for i, (sin, sout) in enumerate(spec['samples']):
                got = run(exe, sin)
                if got != norm(sout):
                    raise RuntimeError('sample %d mismatch:\ninput=%s\nexpect=%s\ngot=%s' % (i, sin, norm(sout), got))
            # 2) 生成测试
            rng = random.Random('classic-' + pid)
            gens = spec['gen'](rng)
            tests = [{'in': sin, 'out': norm(sout)} for sin, sout in spec['samples']]
            seen = {t['in'] for t in tests}
            for gin in gens:
                if gin in seen:
                    continue
                seen.add(gin)
                tests.append({'in': gin, 'out': run(exe, gin, timeout=60)})
            # 3) 暴力对拍（小输入）
            brute_n = 0
            if 'brute' in spec:
                bexe = os.path.join(wd, 'brute')
                compile_cpp(spec['brute'], bexe)
                if 'brute_gen' in spec:
                    check_inputs = [t['in'] for t in tests[:len(spec['samples'])]] + list(spec['brute_gen'](rng))
                    expect = {t['in']: t['out'] for t in tests}
                    for cin in check_inputs[:10]:
                        got = run(bexe, cin, timeout=60)
                        want = expect.get(cin)
                        if want is None:
                            want = run(exe, cin, timeout=60)
                        if got != want:
                            raise RuntimeError('brute mismatch:\ninput=%s\nsol=%s\nbrute=%s' % (cin[:2000], want[:2000], got[:2000]))
                        brute_n += 1
                else:
                    for t in tests:
                        if len(t['in']) > 20000:
                            continue
                        got = run(bexe, t['in'], timeout=60)
                        if got != t['out']:
                            raise RuntimeError('brute mismatch:\ninput=%s\nsol=%s\nbrute=%s' % (t['in'][:2000], t['out'][:2000], got[:2000]))
                        brute_n += 1
                        if brute_n >= 8:
                            break
            results.append((spec, tests, brute_n))
            print('OK  %s %-28s tests=%2d brute=%d' % (pid, spec['title'], len(tests), brute_n))
        except Exception as e:
            failures.append((pid, str(e)))
            print('FAIL %s: %s' % (pid, str(e)[:1500]))
    print('\n%d ok, %d fail' % (len(results), len(failures)))
    if failures:
        for pid, msg in failures:
            print('---', pid, msg[:800])
        if not no_merge:
            print('存在失败，未写库。修复后重跑。')
            return 1
    if no_merge:
        return 0
    # 写参考解
    sol_dir = os.path.join(ROOT, 'data', 'solutions')
    os.makedirs(sol_dir, exist_ok=True)
    problems = []
    for spec, tests, brute_n in results:
        pid = spec['id']
        sol_name = pid + '.cpp'
        with open(os.path.join(sol_dir, sol_name), 'w', encoding='utf-8') as f:
            f.write(spec['sol'] + '\n')
        nlines = len([l for l in spec['sol'].split('\n') if l.strip()])
        d = spec['diff']
        problems.append({
            'id': pid,
            'kind': 'classic',
            'chapter': 34,
            'chapter_title': '经典算法特训',
            'label': '经典%03d' % int(pid.split('-')[1]),
            'title': spec['title'],
            'difficulty': d,
            'statement_md': spec['st'],
            'input_md': spec['inp'],
            'output_md': spec['outp'],
            'constraints_md': spec['con'],
            'samples': [{'in': t['in'], 'out': t['out']} for t in tests[:len(spec['samples'])]],
            'tests': tests,
            'code_files': [],
            'note_md': '',
            'source': '改编自 %s（题面与样例源自原题；测试数据由本地 OJ 独立生成%s）' % (
                spec['src'], '，并经独立暴力解对拍' if brute_n else ''),
            'solution': 'solutions/' + sol_name,
            'solution_name': sol_name,
            'time_limit': spec.get('tl', 2.0),
            'tags': spec['tags'],
            'hint_md': '先按数据范围估算复杂度：' + spec['con'] + ' 再选择「' + '、'.join(spec['tags']) + '」对应的算法框架。',
            'difficulty_label': LABELS[d],
            'difficulty_note': '互联网经典题（%s）。知识点：%s。参考解约 %d 行非空代码。' % (spec['src'], '、'.join(spec['tags']), nlines),
            'difficulty_factors': [
                {'name': '知识点', 'level': d, 'note': '、'.join(spec['tags'])},
                {'name': '思维', 'level': d, 'note': '经典模型，需要识别题意背后的算法结构'},
                {'name': '实现', 'level': max(1, d - 1), 'note': '约 %d 行非空代码' % nlines},
                {'name': '细节', 'level': d, 'note': '边界、数据范围与输出格式'},
            ],
            'hints': [
                '本题是竞赛经典模型：' + '、'.join(spec['tags']) + '。先回忆该模型的标准做法，再对照数据范围确认复杂度。',
                '把样例在纸上推一遍，确认状态定义 / 贪心策略 / 数据结构维护的信息与题目要求一一对应。',
                '写完先跑样例，再自造最小规模、全相同、全边界三类数据自测；注意 long long 与输出格式。',
            ],
        })
    pj = os.path.join(ROOT, 'data', 'problems.json')
    shutil.copyfile(pj, pj + '.bak-classics-20261119')
    with open(pj, encoding='utf-8') as f:
        data = json.load(f)
    data['problems'] = [p for p in data['problems'] if not p['id'].startswith('cl-')] + problems
    meta = data['meta']
    meta['count'] = len(data['problems'])
    counts = {}
    dc = {}
    for p in data['problems']:
        counts[p['kind']] = counts.get(p['kind'], 0) + 1
        dc[str(p['difficulty'])] = dc.get(str(p['difficulty']), 0) + 1
    meta['counts'] = counts
    meta['difficulty_counts'] = {k: dc[k] for k in sorted(dc)}
    if 34 not in meta['chapters']:
        meta['chapters'].append(34)
    with open(pj, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print('merged: total=%d classics=%d' % (meta['count'], len(problems)))
    print('difficulty_counts=', meta['difficulty_counts'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
