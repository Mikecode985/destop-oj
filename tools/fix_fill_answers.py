# -*- coding: utf-8 -*-
"""修正 6 道结果填空题的错误答案，并重写/重编译其参考解。"""
import json, io, os, subprocess, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'data', 'problems.json')
SOL = os.path.join(ROOT, 'data', 'solutions')
BIN = os.path.join(ROOT, 'data', '_audit_bin')

FIX = {
    'lqa04-e2': '11027421',
    'lqa04-e4': '443',
    'lqa06-f1': '11',
    'lqa06-f2': '171',
    'lqa08-f1': '1',
    'lqa15-e1': '40257',
}

data = json.load(io.open(P, encoding='utf-8'))
ps = {p['id']: p for p in data['problems']}
for pid, ans in FIX.items():
    p = ps[pid]
    p['answer'] = ans
    if p.get('tests'):
        p['tests'][0]['out'] = ans
    for s in p.get('samples') or []:
        s['out'] = ans
    src = ('// %s《%s》：结果填空，OJ 里只输出答案（按独立复算修正）。\n'
           '#include <bits/stdc++.h>\nint main() {\n'
           '    std::cout << R"(%s)" << "\\n";\n    return 0;\n}\n') % (p['label'], p['title'], ans)
    io.open(os.path.join(SOL, pid + '.cpp'), 'w', encoding='utf-8', newline='\n').write(src)
    exe = os.path.join(BIN, pid + '.exe')
    if os.path.exists(exe): os.remove(exe)
json.dump(data, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=None, separators=(',', ':'))
print('answers fixed:', len(FIX))

# 编译 + 逐题核对参考解输出
fails = 0
for p in data['problems']:
    if p.get('mode') != 'fill':
        continue
    pid = p['id']
    exe = os.path.join(BIN, pid + '.exe')
    src = os.path.join(SOL, pid + '.cpp')
    rc = subprocess.run(['g++', '-O2', '-std=c++17', '-o', exe, src], capture_output=True)
    if rc.returncode != 0:
        print('COMPILE FAIL', pid, rc.stderr.decode('utf-8', 'replace')[:160]); fails += 1; continue
    out = subprocess.run([exe], capture_output=True).stdout.decode('utf-8', 'replace')
    norm = lambda s: re.sub(r'\s+', ' ', s).strip()
    if norm(out) != norm(p['answer']):
        print('MISMATCH', pid, 'solution=', repr(out), 'answer=', repr(p['answer'])); fails += 1
print('fill checked, fails =', fails, 'total fill =', sum(1 for p in data['problems'] if p.get('mode') == 'fill'))
