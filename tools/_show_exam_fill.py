import json, io, re
d = json.load(io.open('web/exams.json', encoding='utf-8'))
for e in d['exams']:
    for q in e['questions']:
        if q['type'] == 'fill':
            print(e['id'], q['no'], '|', q['title'], '| answer=', repr(q.get('answer'))[:80])
            print('   accept=', json.dumps(q.get('accept'), ensure_ascii=False)[:160])
