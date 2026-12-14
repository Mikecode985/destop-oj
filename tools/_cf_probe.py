import io
import json

d = json.load(io.open('web/exams.json', encoding='utf-8'))
for e in d['exams'][:2]:
    for q in e['questions']:
        if q.get('no') == 16:
            print('=' * 60, e['id'], q['title'])
            print(q['input_md'])
            print('--BLANKS--')
            for b in q['blanks']:
                print(' ', b['no'], b['accept'])
            print('--TEMPLATE--')
            print(q['template'])
