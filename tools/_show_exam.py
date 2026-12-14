import io
import json

d = json.load(io.open('web/exams.json', encoding='utf-8'))
for e in d['exams']:
    for q in e['questions']:
        if q.get('type') in ('program', 'codefill'):
            print('==', e['id'], q['no'], q['title'], q['type'], 'tests=', len(q['tests']))
            for t in q['tests']:
                print('   in', repr(t['in'][:40]).ljust(46), '->', repr(t['out'][:50]))
