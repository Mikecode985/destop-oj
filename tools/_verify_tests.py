# -*- coding: utf-8 -*-
"""对着一道已补测试点的题，实投正确解 / 错解，确认判题按测试点走。"""
import io
import json
import urllib.request

BASE = 'http://127.0.0.1:8765'


def post(path, payload):
    req = urllib.request.Request(BASE + path, data=json.dumps(payload).encode(),
                                 headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())


def submit(pid, code):
    d = post('/api/submit', {'id': pid, 'code': code})
    return d


pid = 'lqa17-p2'
good = io.open('data/solutions/%s.cpp' % pid, encoding='utf-8').read()
bad = '#include <bits/stdc++.h>\nint main(){printf("-1\\n");}\n'

r = submit(pid, good)
print('正确解 ->', r.get('verdict'), [(c.get('status'), str(c.get('actual', ''))[:12]) for c in r.get('cases', [])])
r2 = submit(pid, bad)
print('错解   ->', r2.get('verdict'), [(c.get('status'), str(c.get('actual', ''))[:12]) for c in r2.get('cases', [])])
