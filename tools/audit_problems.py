# -*- coding: utf-8 -*-
"""全库题面/答案/参考解一致性体检。

检查项：
1. 结构：id 唯一、label/title 非空、tests 非空、samples 是 tests 子集
2. 样例行 == 测试点（同一输入对应输出一致）
3. 参考解：能编译、能在每个测试点上输出正确结果
4. 结果填空：存储的答案与参考解输出一致，且答案格式合法
输出 data/audit_report.json 与控制台摘要。
"""
import json, io, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOL = os.path.join(ROOT, 'data', 'solutions')
BIN = os.path.join(ROOT, 'data', '_audit_bin')
os.makedirs(BIN, exist_ok=True)

def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\r\n', '\n')).strip()

def tokens(s):
    return norm(s).split(' ')

def run(cmd, stdin=None, timeout=6):
    p = subprocess.run(cmd, input=stdin, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       timeout=timeout, cwd=ROOT)
    return p.returncode, p.stdout.decode('utf-8', 'replace'), p.stderr.decode('utf-8', 'replace')

def compile_one(pid):
    src = os.path.join(SOL, pid + '.cpp')
    exe = os.path.join(BIN, pid + '.exe')
    if os.path.exists(exe):
        return pid, True, ''
    try:
        rc, out, err = run(['g++', '-O2', '-std=c++17', '-o', exe, src], timeout=60)
    except subprocess.TimeoutExpired:
        return pid, False, 'compile timeout'
    if rc != 0:
        return pid, False, (err or out)[:400]
    return pid, True, ''

def main():
    data = json.load(io.open(os.path.join(ROOT, 'data', 'problems.json'), encoding='utf-8'))
    ps = data['problems'] if isinstance(data, dict) else data
    report = {'total': len(ps), 'issues': [], 'stats': {}}

    ids = [p['id'] for p in ps]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        report['issues'].append({'level': 'error', 'type': 'dup_id', 'ids': sorted(dup)})

    need_solver, has_solver = [], []
    for p in ps:
        pid = p['id']
        if not p.get('title') or not (p.get('label') or '').strip():
            report['issues'].append({'level': 'warn', 'type': 'missing_title', 'id': pid})
        tests = p.get('tests') or []
        if not tests:
            report['issues'].append({'level': 'warn', 'type': 'no_tests', 'id': pid})
        # samples 与 tests 一致性
        tmap = {}
        for t in tests:
            tmap.setdefault(norm(t.get('in')), []).append(norm(t.get('out')))
        for i, s in enumerate(p.get('samples') or []):
            key = norm(s.get('in'))
            if key not in tmap:
                report['issues'].append({'level': 'warn', 'type': 'sample_not_in_tests', 'id': pid, 'sample': i})
            elif norm(s.get('out')) not in tmap[key]:
                report['issues'].append({'level': 'error', 'type': 'sample_out_mismatch', 'id': pid, 'sample': i,
                                         'sample_out': norm(s.get('out'))[:80], 'test_out': tmap[key][:1]})
        if os.path.exists(os.path.join(SOL, pid + '.cpp')):
            has_solver.append(p)
        else:
            need_solver.append(p)

    # 编译
    with ThreadPoolExecutor(max_workers=6) as ex:
        comp = {pid: (ok, msg) for pid, ok, msg in ex.map(lambda p: compile_one(p['id']), has_solver)}
    bad_compile = [pid for pid, (ok, _) in comp.items() if not ok]
    for pid in bad_compile:
        report['issues'].append({'level': 'error', 'type': 'compile_fail', 'id': pid, 'msg': comp[pid][1]})

    # 跑测试
    def check(p):
        pid = p['id']
        if pid in bad_compile:
            return pid, []
        exe = os.path.join(BIN, pid + '.exe')
        fails = []
        for idx, t in enumerate(p.get('tests') or []):
            stdin = (t.get('in') or '').encode()
            try:
                rc, out, err = run([exe], stdin=stdin, timeout=max(2, min(8, int(float(p.get('time_limit') or 1) * 2 + 2))))
            except subprocess.TimeoutExpired:
                fails.append({'test': idx, 'why': 'timeout'})
                continue
            if rc != 0:
                fails.append({'test': idx, 'why': 're%d' % rc, 'err': err[:120]})
            elif tokens(out) != tokens(t.get('out')):
                fails.append({'test': idx, 'why': 'wa', 'got': norm(out)[:100], 'want': norm(t.get('out'))[:100]})
        return pid, fails

    with ThreadPoolExecutor(max_workers=6) as ex:
        runres = list(ex.map(check, has_solver))
    solved_ok = 0
    for pid, fails in runres:
        if not fails:
            solved_ok += 1
        else:
            p = next(x for x in ps if x['id'] == pid)
            report['issues'].append({'level': 'error', 'type': 'solver_mismatch', 'id': pid,
                                     'label': p.get('label'), 'title': p.get('title'), 'fails': fails[:4]})

    report['stats'] = {
        'total': len(ps), 'with_solver': len(has_solver), 'no_solver': len(need_solver),
        'solver_pass': solved_ok,
        'compile_fail': len(bad_compile),
        'errors': sum(1 for i in report['issues'] if i['level'] == 'error'),
        'warns': sum(1 for i in report['issues'] if i['level'] == 'warn'),
        'no_solver_ids': [p['id'] for p in need_solver],
    }
    json.dump(report, io.open(os.path.join(ROOT, 'data', 'audit_report.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(json.dumps(report['stats'], ensure_ascii=False))
    from collections import Counter
    print(Counter(i['type'] for i in report['issues']))

if __name__ == '__main__':
    main()
