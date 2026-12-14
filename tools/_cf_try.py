import io
import json
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(io.open(os.path.join(ROOT, 'web', 'exams.json'), encoding='utf-8'))
q = d['exams'][0]['questions'][15]
code = q['template']
for i, b in enumerate(q['blanks'], start=1):
    tok = sorted(b['accept'], key=lambda s: (len(s), s))[0]
    code = code.replace('/* (%d) */' % i, tok, 1)
src = os.path.join(ROOT, 'tools', 'examref', '_build', 'cf_test.cpp')
io.open(src, 'w', encoding='utf-8').write(code)
print(code)
r = subprocess.run(['g++', '-O2', '-std=c++17', '-o', src + '.exe', src], capture_output=True)
print('RC', r.returncode)
print(r.stderr.decode('gbk', 'replace')[:1500])
