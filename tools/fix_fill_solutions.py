# -*- coding: utf-8 -*-
"""修 4 份结果填空参考解（答案含换行导致字符串字面量断裂）与 lqa00-f1（多打印诊断行）。"""
import json, io, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOL = os.path.join(ROOT, 'data', 'solutions')
data = json.load(io.open(os.path.join(ROOT, 'data', 'problems.json'), encoding='utf-8'))
ps = {p['id']: p for p in data['problems']}

for pid in ['lqa04-e4', 'lqa06-f1', 'lqa06-f2', 'lqa08-f1']:
    ans = ps[pid]['answer']
    src = ('// %s《%s》：结果填空，OJ 里只输出答案（多行答案按题面顺序逐行输出）。\n'
           '#include <bits/stdc++.h>\nint main() {\n'
           '    std::cout << R"(%s)" << "\\n";\n    return 0;\n}\n') % (ps[pid]['label'], ps[pid]['title'], ans)
    io.open(os.path.join(SOL, pid + '.cpp'), 'w', encoding='utf-8', newline='\n').write(src)

p = os.path.join(SOL, 'lqa00-f1.cpp')
s = io.open(p, encoding='utf-8').read()
s = s.replace('''    cout << below << " " << target - below << "\\n";
    cout << above << " " << above - target << "\\n";
    cout << (above - target < target - below ? above : below) << "\\n";''',
'''    // 两个候选：50 位最大均衡数在目标下方，52 位最小均衡数在目标上方
    // 只输出距离更近的那个（并列取较小的），不打印中间诊断
    cout << (above - target < target - below ? above : below) << "\\n";''')
assert 'cout << below' not in s
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('solutions fixed')
