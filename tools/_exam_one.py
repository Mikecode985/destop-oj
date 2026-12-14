import io
import json

d = json.load(io.open('web/exams.json', encoding='utf-8'))
q = d['exams'][0]['questions'][15]
print('TITLE', q['title'], q['type'])
print('STEM', q['stem_md'][:300])
print('INPUT', q['input_md'][:200])
print('SAMPLES', json.dumps(q['samples'], ensure_ascii=False))
print('BLANKS', json.dumps(q['blanks'], ensure_ascii=False)[:800])
print('ANSWER', json.dumps(q['answer'], ensure_ascii=False)[:600])
print('TEMPLATE>>>')
print(q['template'])
