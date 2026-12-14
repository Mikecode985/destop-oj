import io
import json

d = json.load(io.open('web/exams.json', encoding='utf-8'))
for e in d['exams']:
    for q in e['questions']:
        if q.get('type') == 'program':
            print('=' * 70)
            print(e['id'], q['no'], q['title'])
            print('[STEM]', q.get('stem_md', '').strip())
            print('[IN]', q.get('input_md', '').strip())
            print('[OUT]', q.get('output_md', '').strip())
            print('[CON]', q.get('constraints_md', '').strip())
            print('[SAMPLE]', json.dumps(q.get('samples'), ensure_ascii=False))
