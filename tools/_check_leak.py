import json, io, re
d = json.load(io.open('data/problems.json', encoding='utf-8'))
fills = [p for p in d['problems'] if p.get('mode') == 'fill']
leak = []
for p in fills:
    ans = (p.get('answer') or '').strip()
    if not ans:
        continue
    fields = {
        'statement': p.get('statement_md', ''),
        'input': p.get('input_md', ''),
        'output': p.get('output_md', ''),
        'constraints': p.get('constraints_md', ''),
        'note': p.get('note_md', ''),
        'hint_md': p.get('hint_md', ''),
        'hints': ' '.join(p.get('hints') or []),
        'source': p.get('source', ''),
        'difficulty_note': p.get('difficulty_note', ''),
        'tags': ' '.join(p.get('tags') or []),
        'code_files': json.dumps(p.get('code_files') or [], ensure_ascii=False),
        'solution_name': p.get('solution_name', ''),
    }
    for k, v in fields.items():
        if ans and ans in str(v):
            leak.append((p['id'], k, ans[:30]))
print('answer appears in visible fields:', len(leak))
for x in leak[:20]:
    print(' ', x)
print('--- code_files present on fills:', sum(1 for p in fills if p.get('code_files')))
for p in fills[:3]:
    print(p['id'], json.dumps(p.get('code_files'), ensure_ascii=False)[:160], '| sol:', p.get('solution_name'))
