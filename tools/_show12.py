import io
import json
import sys

pids = sys.argv[1].split(',') if len(sys.argv) > 1 else []
d = json.load(io.open('data/problems.json', encoding='utf-8'))
P = {p['id']: p for p in d['problems']}
for pid in pids:
    p = P[pid]
    print('==', pid, p['title'], len(p['tests']))
    for t in p['tests']:
        print('  ', repr(t['in'][:50]).ljust(58), '->', repr(t['out'][:40]))
