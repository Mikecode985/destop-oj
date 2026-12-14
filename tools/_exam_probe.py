import io
import json

d = json.load(io.open('web/exams.json', encoding='utf-8'))
print(type(d), list(d)[:10] if isinstance(d, dict) else len(d))
exams = d['exams'] if isinstance(d, dict) and 'exams' in d else d
for e in exams:
    print('==', e.get('id'), e.get('title'), len(e.get('questions', [])))
    for q in e.get('questions', []):
        if q.get('type') in ('program', 'codefill', 'codefix'):
            print('  ', q.get('no'), q.get('type'), q.get('title'), 'tests=', len(q.get('tests') or []),
                  'score=', q.get('score'))
            print('     keys:', [k for k in q if k not in ('statement', 'template')])
