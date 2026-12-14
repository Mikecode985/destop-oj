import json, io
d = json.load(io.open('web/exams.json', encoding='utf-8'))
for e in d['exams']:
    for q in e['questions']:
        if q['type'] == 'fill':
            print('===', e['id'], q['no'], q['title'])
            print(q['stem_md'])
            print('out:', q['output_md'], '| constraints:', q['constraints_md'])
