# -*- coding: utf-8 -*-
import json, urllib.request, urllib.error

BASE = 'http://127.0.0.1:8765'

def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
                                 headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8', 'replace')

print(call('POST', '/api/submit', {'id': 'lqa01-f1', 'code': 'int main(){}'}))
print(call('POST', '/api/selfrun', {'id': 'lqa01-f1', 'code': 'int main(){}', 'input': ''}))
print(call('GET', '/api/solution/lqa01-f1'))
st, txt = call('GET', '/api/problem/lqa01-f1')
d = json.loads(txt)
print('detail keys:', sorted(d.keys()))
print('code_files in detail:', 'code_files' in d, '| solution_name:', repr(d.get('solution_name')),
      '| has_solution:', d.get('has_solution'), '| test_count:', d.get('test_count'),
      '| answer:', 'answer' in d, '| mode:', d.get('mode'))
# 普通题不受影响
print(call('POST', '/api/selfrun', {'id': '', 'code': '#include <bits/stdc++.h>\nint main(){int a,b;std::cin>>a>>b;std::cout<<a+b;}', 'input': '3 4\n'}))
