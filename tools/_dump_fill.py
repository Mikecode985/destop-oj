import json, io
d = json.load(io.open('data/problems.json', encoding='utf-8'))
out = []
for p in d['problems']:
    if p.get('mode') != 'fill':
        continue
    out.append('### %s | %s | %s\n答案: %r\n题面: %s\n输入: %s\n输出: %s\n约束: %s\n提示: %s\n' % (
        p['id'], p['label'], p['title'], p['answer'],
        p.get('statement_md', ''), p.get('input_md', ''), p.get('output_md', ''), p.get('constraints_md', ''),
        ' / '.join(p.get('hints') or [])))
io.open('data/fill_review.txt', 'w', encoding='utf-8').write('\n'.join(out))
print(len(out))
