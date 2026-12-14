# -*- coding: utf-8 -*-
"""跑生成器 → 用参考解实跑得到期望输出 → 写回 problems.json。

规则：
- 原有样例永远保留为第 1 组测试，不覆盖。
- 新用例必须：参考解正常退出（RC=0）、输出非空、耗时 < 题目时限。
- 同一份输入只保留一次；与样例输入相同的丢弃。
- 疑似"写死输出"（多组不同输入得到完全相同输出）会单独标记，交人工确认。
"""
import io
import json
import os
import subprocess
import sys
import time
import random

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'gendata'))

PROBLEMS = os.path.join(ROOT, 'data', 'problems.json')
BIN = os.path.join(ROOT, 'data', '_audit_bin')


def run_exe(pid, stdin_text, timeout):
    exe = os.path.join(BIN, pid + '.exe')
    t0 = time.time()
    try:
        p = subprocess.run([exe], input=stdin_text.encode('utf-8'),
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, 'TLE', time.time() - t0
    cost = time.time() - t0
    if p.returncode != 0:
        return None, 'RE(%s)' % p.returncode, cost
    text = p.stdout.decode('utf-8', 'replace').replace('\r\n', '\n')
    return text, 'OK', cost


def main():
    only = None
    if len(sys.argv) > 1:
        only = set(sys.argv[1].split(','))
    bank = json.load(io.open(PROBLEMS, encoding='utf-8'))
    probs = {p['id']: p for p in bank['problems']}

    import specs_a
    mods = [specs_a]
    for name in ('specs_b', 'specs_c', 'specs_d'):
        try:
            mods.append(__import__(name))
        except ImportError:
            pass
    SPECS = {}
    for m in mods:
        SPECS.update(m.SPECS)

    report = {}
    changed = 0
    for pid, gen in sorted(SPECS.items()):
        if only and pid not in only:
            continue
        p = probs.get(pid)
        if not p:
            report[pid] = {'error': '题目不存在'}
            continue
        limit = float(p.get('time_limit') or 1.0)
        r = random.Random('gen-' + pid)
        try:
            cands = [c for c in gen(r) if c and c.strip()]
        except Exception as e:
            report[pid] = {'error': '生成器异常: %r' % e}
            continue

        sample_in = (p.get('samples') or [{}])[0].get('in') or ''
        old_tests = p.get('tests') or []
        seen = {sample_in.strip()}
        cases = []
        skipped = []
        for text in cands:
            key = text.strip()
            if key in seen:
                continue
            seen.add(key)
            out, status, cost = run_exe(pid, text, max(2.0, limit + 1.5))
            if status != 'OK':
                skipped.append((status, cost, len(text)))
                continue
            if not out.strip():
                skipped.append(('EMPTY', cost, len(text)))
                continue
            if cost > limit * 1.05 + 0.12:
                skipped.append(('SLOW %.2fs' % cost, cost, len(text)))
                continue
            cases.append({'in': text if text.endswith('\n') else text + '\n',
                          'out': out, 'cost': round(cost, 3)})
            if len(cases) >= 6:
                break

        if not cases:
            report[pid] = {'added': 0, 'skipped': skipped}
            continue

        # 疑似写死输出
        outs = {c['out'].strip() for c in cases}
        flag = 'same-output' if len(outs) == 1 and len(cases) > 1 else ''

        new_tests = list(old_tests) + [{'in': c['in'], 'out': c['out']} for c in cases]
        p['tests'] = new_tests
        changed += 1
        report[pid] = {'added': len(cases), 'total': len(new_tests),
                       'skipped': skipped, 'flag': flag,
                       'in_sizes': [len(c['in']) for c in cases]}

    json.dump(bank, io.open(PROBLEMS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out_path = os.path.join(ROOT, 'data', 'gendata_report.json')
    json.dump(report, io.open(out_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('updated problems:', changed, '/', len(SPECS))
    bad = {k: v for k, v in report.items() if v.get('error') or not v.get('added')}
    print('no case added:', len(bad))
    for k, v in list(bad.items())[:30]:
        print(' ', k, v)
    flags = {k: v['flag'] for k, v in report.items() if v.get('flag')}
    print('flagged same-output:', len(flags), list(flags)[:15])


if __name__ == '__main__':
    main()
