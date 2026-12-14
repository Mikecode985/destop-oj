import io
import json
from datetime import datetime

# 1) 进度里删掉本次测试带出来的 lqa17-p2
prog = json.load(io.open('data/progress.json', encoding='utf-8'))
if 'lqa17-p2' in prog:
    prog.pop('lqa17-p2')
json.dump(prog, io.open('data/progress.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('progress now', len(prog))

# 2) 提交记录里删掉本次 10:35 之后 lqa17-p2 的测试提交
subs = json.load(io.open('data/submissions.json', encoding='utf-8'))
keep, drop = [], []
for s in subs:
    keep.append(s)
drop = [s for s in subs if s.get('problem_id') == 'lqa17-p2' and str(s.get('created_at', '')) >= '2026-12-05 10:30']
keep = [s for s in subs if s not in drop]
json.dump(keep, io.open('data/submissions.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('submissions', len(subs), '->', len(keep), 'dropped', [d.get('created_at') for d in drop])
