import csv, json
from pathlib import Path
from collections import Counter
root = Path(__file__).resolve().parents[1]
heroes = json.loads((root/'data/heroes.json').read_text(encoding='utf-8'))
with (root/'data/heroes.csv').open(encoding='utf-8-sig', newline='') as f:
    assert list(csv.DictReader(f)) == heroes, 'CSV and JSON differ'
s = json.loads((root/'data/summary.json').read_text(encoding='utf-8'))
assert len(heroes) == s['records']
assert len({h['name'] for h in heroes}) == len(heroes), 'Duplicate exact names'
for k in ('rarity','stars','level','awakening','skills'):
    assert dict(Counter(h[k] for h in heroes)) == s[k], k
for r in s['role_rows']:
    hs = [h for h in heroes if h['role']==r[0]]
    assert r[1:]==[len(hs),sum(h['rarity']=='传说' for h in hs),sum(h['rarity']=='史诗' for h in hs),sum(h['stars']=='6' for h in hs),sum(h['skills']=='满级' for h in hs)]
for r in s['faction_rows']:
    hs=[h for h in heroes if r[0] in h['factions'].split('、')]
    assert len(hs)==r[1] and '、'.join(h['name'] for h in hs)==r[3]
assert s['exclusive_current']==sum(h['exclusive_artifact']!='—' and '历史' not in h['exclusive_artifact'] for h in heroes)
assert s['exclusive_historical']==sum('历史' in h['exclusive_artifact'] for h in heroes)
print('PASS: CSV / JSON / summary consistency; records:',len(heroes))
