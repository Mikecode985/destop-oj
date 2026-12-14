import json, io, collections
d = json.load(io.open('web/exams.json', encoding='utf-8'))
for t in ['fill', 'short', 'codefill', 'codefix', 'program', 'multi']:
    q = next(q for e in d['exams'] for q in e['questions'] if q['type'] == t)
    print('=====', t)
    print(json.dumps(q, ensure_ascii=False)[:1100])
