import json, io, collections
r = json.load(io.open('data/audit_report.json', encoding='utf-8'))
for it in r['issues']:
    if it['type'] in ('compile_fail', 'solver_mismatch', 'sample_not_in_tests', 'sample_out_mismatch', 'no_tests'):
        print(it['type'], '|', it.get('id'), '|', it.get('label'), '|', it.get('title'), '|', str(it.get('msg') or it.get('fails') or it.get('sample'))[:300])
print('---- stats', r['stats']['errors'], r['stats']['warns'])
