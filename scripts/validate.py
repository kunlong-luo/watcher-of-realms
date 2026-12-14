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
assert {r[0] for r in s['role_rows']} == {h['role'] for h in heroes}
assert sum(r[1] for r in s['role_rows']) == len(heroes)
assert {r[0] for r in s['faction_rows']} == {f for h in heroes for f in h['factions'].split('、')}
assert s['lord_records'] == sum(h['lord_of'] != '—' for h in heroes)
for h in heroes:
    assert h['lord_of'] == '—' or h['lord_of'] in h['factions'].split('、')
    assert h['rarity'] in ('传说','史诗')
    assert h['stars'] in ('—', *[str(i)+suffix for i in range(1,7) for suffix in ('','*')])
    assert h['awakening'] in ('—', *['A'+str(i)+suffix for i in range(6) for suffix in ('','*')])
    assert h['skills'] in ('—','满级','未满')
for r in s['faction_rows']:
    lords = '、'.join(h['name'] for h in heroes if h['lord_of']==r[0])
    assert r[2] == (lords or ('—' if r[0]=='待核实' else '未确认'))
for k,v in s['coverage'].items():
    expected = {'current':sum(h[k]!='—' and not h[k].endswith('*') for h in heroes),
                'historical':sum(h[k].endswith('*') for h in heroes),
                'unknown':sum(h[k]=='—' for h in heroes),
                'approximate':0}
    assert v == expected and sum(v.values()) == len(heroes), k
assert s['ownership_review']['historical'] == [h['name'] for h in heroes if h['ownership_evidence']=='历史拥有']
assert s['ownership_review']['possible_duplicate'] == [h['name'] for h in heroes if '疑似重复' in h['ownership_evidence']]
account=json.loads((root/'data/account.json').read_text(encoding='utf-8'))
assert isinstance(account['level'], int) and account['level']>0
assert '账号等级 | '+str(account['level'])+'级' in (root/'docs/01-account.md').read_text(encoding='utf-8')
print('PASS: CSV / JSON / summary / coverage / account consistency; records:',len(heroes))

profiles=json.loads((root/'data/hero-profiles.json').read_text(encoding='utf-8'))
ps=json.loads((root/'data/profile-summary.json').read_text(encoding='utf-8'))
assert [p['name'] for p in profiles] == [h['name'] for h in heroes]
assert ps['records'] == len(profiles)
assert dict(Counter(p['identity_status'] for p in profiles)) == ps['identity']
assert dict(Counter(p['profile_status'] for p in profiles)) == ps['profile']
for h,p in zip(heroes, profiles):
    assert p['role_snapshot'] == h['role']
    assert p['identity_status'] in ('未映射','候选映射','高置信候选','历史明确英文名','称号已确认；中文姓名待核')
    assert (p['english_name'] is None) == (p['identity_status']=='未映射')
    assert p['profile_status'] in ('有专项资料','部分机制待核验','职业模板待个体核验')
    assert set(p['gear']) == {'main','sub','sets','artifact'}
    assert p['sources'] and p['priority']
print('PASS: profile coverage, status counts and role references')

plans=json.loads((root/'data/lineup-plans.json').read_text(encoding='utf-8'))
tasks=json.loads((root/'data/training-plan.json').read_text(encoding='utf-8'))
by_name={h['name']:h for h in heroes}
assert len({p['id'] for p in plans})==len(plans)
assert len({t['id'] for t in tasks})==len(tasks)
assert [t['rank'] for t in tasks]==list(range(1,len(tasks)+1))
for p in plans:
    assert p['status']=='候选待实测'
    assert p['priority'] in ('P0','P1','P2','P3')
    assert p['core'] and p['setup'] and p['test'] and p['gate'] and p['sources']
    for k in ('lords','core','support','reserve'):
        assert len(set(p[k]))==len(p[k]), (p['id'],k)
        assert all(n in by_name for n in p[k]), (p['id'],k)
    assert all(by_name[n]['lord_of']!='—' for n in p['lords'])
    assert all(by_name[n]['ownership_evidence']=='现有档案记录' for n in p['core']+p['support'])
for t in tasks:
    assert all(n in by_name for n in t['heroes']), t['id']
    assert t['condition'] and t['accept'] and t['resource']
print('PASS: lineup references, lord candidates, evidence and training tasks:',len(plans),len(tasks))

gaps=json.loads((root/'data/mechanism-gaps.json').read_text(encoding='utf-8'))
recruit=json.loads((root/'data/recruitment-targets.json').read_text(encoding='utf-8'))
gap_ids={g['id'] for g in gaps}
plan_ids={p['id'] for p in plans}
known_en={p['english_name'].casefold() for p in profiles if p['english_name']}
assert len(gap_ids)==len(gaps)
for g in gaps:
    assert all(n in by_name for n in g['owned'])
    assert set(g['modes'])<=plan_ids and g['test']
targets=recruit['targets']
assert len({t['id'] for t in targets})==len(targets)
assert len({t['english_name'].casefold() for t in targets})==len(targets)
assert dict(Counter(t['priority'] for t in targets))==recruit['priority_counts']
for t in targets:
    assert t['ownership_status']=='未记录拥有，待游戏内确认'
    assert t['priority'] in ('S','A','B') and set(t['gap_ids'])<=gap_ids
    assert t['english_name'].casefold() not in known_en
    assert t['sources'] and t['when'] and t['limitation']
for r in recruit['identity_review']:
    assert r['name'] in by_name and r['possible_english'].casefold() not in {t['english_name'].casefold() for t in targets}
print('PASS: mechanism gaps, external target separation and identity review:',len(gaps),len(targets))

# V2.0: check all generated views without modifying the repository.
import subprocess, sys
subprocess.run([sys.executable, str(root/'scripts/rebuild.py'), '--check'], check=True)
print('PASS: generated views are current')

# Account-specific features and rank: independent from public profile and owned data.
feature_doc=json.loads((root/'data/hero-features.json').read_text(encoding='utf-8'))
features=feature_doc['heroes']
assert [f['name'] for f in features]==[h['name'] for h in heroes]
ranked=[f for f in features if f['rank'] is not None]
assert sorted(f['rank'] for f in ranked)==list(range(1,len(ranked)+1))
for h,f in zip(heroes,features):
    assert f['score'] is None or abs(f['score']-(f['importance']+f['training']))<0.11
    assert h['exclusive_artifact']=='—' or f['exclusive_name']
    assert f['special_skill']=='' or f['sources']
print('PASS: account hero feature and rank coverage:',len(features),len(ranked))

# Faction scores and compact account presentation.
faction_doc=json.loads((root/'data/faction-scores.json').read_text(encoding='utf-8'))
fs=faction_doc['factions']
assert {x['faction'] for x in fs}=={x[0] for x in s['faction_rows'] if x[0]!='待核实'}
assert [x['rank'] for x in fs]==list(range(1,len(fs)+1))
assert all(abs(x['score']-sum(x[k] for k in ('core','depth','coverage','lord')))<0.11 for x in fs)
assert all(0<=x['score']<=100 for x in fs)
assert all(set(f['display'])=={'skill','exclusive','awakening'} for f in features)
print('PASS: faction score and compact feature coverage:',len(fs))

assert sum(x["stars"] for x in account["faction_trials"]) == next(x["cleared"] for x in account["progress"] if x["mode"] == "阵营试炼")
assert len({x["name"] for x in account["faction_trials"]}) == len(account["faction_trials"])
print("PASS: faction trial subtotal")

# Recommended lineups and account handbook layout.
for plan in plans:
    rec = plan.get("recommended")
    if not rec:
        continue
    squads = rec.get("teams", [rec])
    for squad in squads:
        members = squad["members"]
        assert len(members) == len(set(members)), plan["id"]
        assert all(n in by_name for n in members), plan["id"]
        assert all(n in members and by_name[n]["lord_of"] != "—" for n in squad["lords"]), plan["id"]
        if "faction" in squad:
            assert all(squad["faction"] in by_name[n]["factions"].split("、") for n in members)
            assert all(by_name[n]["lord_of"] == squad["faction"] for n in squad["lords"])
        if plan["id"].startswith("ARENA-"):
            assert len(members) <= 5
print("PASS: recommended roster and faction eligibility references")

import re
handbook = (root / "ACCOUNT.md").read_text(encoding="utf-8")
roster = handbook.split("## 7 阵营英雄名录", 1)[1].split("## 8 待补数据", 1)[0]
rows = [line for line in roster.splitlines() if line.startswith("| **")]
assert len(rows) == sum(r[1] for r in s["faction_rows"])
for line in rows:
    cells = line.split(" | ")
    assert len(cells) == 7
    assert re.fullmatch(r"(金|紫)<br>[^&](?:&#8288;[^&])+", cells[1]), line
for line in roster.splitlines():
    if line.startswith("| 英"):
        assert "职&#8288;业" in line
print("PASS: handbook roster and no-wrap role labels")

# Equipment panel snapshots: observed values and derived totals.
panel_doc = json.loads((root / "data/equipment-panels.json").read_text(encoding="utf-8"))
panels = panel_doc["records"]
assert len({x["name"] for x in panels}) == len(panels)
for x in panels:
    assert x["name"] in by_name and x["battle_power"] > 0
    assert set(x["base"]) == set(x["bonus"]) == set(x["total"])
    assert all(abs(x["base"][k] + x["bonus"][k] - x["total"][k]) < 0.001 for k in x["total"])
    assert len(x["gear"]["enhancement_levels"]) == 5
print("PASS: equipment snapshot references and sums:", len(panels))
