#!/usr/bin/env python3
"""Search recorded heroes by Chinese or English name, role or faction."""
import argparse
import json
import unicodedata
from pathlib import Path

def norm(text):
    return unicodedata.normalize("NFKC", str(text or "")).casefold().strip()

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("query", help="Chinese/English name, role or faction")
    ap.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1])
    args=ap.parse_args()
    if not norm(args.query):
        ap.error("query must not be blank")
    def load(name):
        return json.loads((args.root/"data"/(name+".json")).read_text(encoding="utf-8"))
    heroes, profiles, plans = (load(n) for n in ("heroes","hero-profiles","lineup-plans"))
    lookup={x["name"]:x for x in profiles}
    found=[]
    for h in heroes:
        p=lookup[h["name"]]
        if not any(norm(args.query) in norm(v) for v in (h["name"],p["english_name"],h["role"],h["factions"])):
            continue
        found.append(h["name"])
        print(f"{h['name']} / {p['english_name'] or '—'} [{p['identity_status']}]")
        print(f"  {h['rarity']} | {h['role']} | {h['factions']} | 星级 {h['stars']} | 等级 {h['level']} | 觉醒 {h['awakening']} | 技能 {h['skills']} | 专属 {h['exclusive_artifact']}")
        print(f"  资料状态：{p['profile_status']}；拥有状态：{h['ownership_evidence']}")
        ids=[z["id"] for z in plans if any(h["name"] in z[k] for k in ("lords","core","support","reserve"))]
        print("  候选玩法：" + ("、".join(ids) or "—"))
    print(f"共匹配 {len(found)} 条记录；候选映射不等于身份确认。")

if __name__=="__main__":
    main()
