"""Search or audit individually reviewed FX cards. No network required."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TIERS = ("基准", "同图细读", "旁证", "像素")


def audit(data):
    categories = data["categories"]
    if any(not c["criterion"].strip() for c in categories) or [c["id"] for c in categories] != list(range(1, 85)) or data["target"] != 30:
        raise ValueError("细类编号或目标有误")
    used, media, locations, records = set(), set(), set(), set()
    for r in data["records"]:
        uid = r["id"]
        if uid in records or r["tier"] not in TIERS or not 1 <= r["cat"] <= 84:
            raise ValueError(uid + " 编号或分层异常")
        records.add(uid)
        if any(not r[field].strip() for field in ("author","title","at","seen","method","reason","qualification","page")):
            raise ValueError(uid + " 缺分析或出处")
        for field in ("source", "preview", "credit"):
            url = urlsplit(r[field])
            if url.scheme != "https" or not url.hostname:
                raise ValueError(uid + " 网址无效")
        sha = r["sha256"]
        if len(sha) != 64 or len(bytes.fromhex(sha)) != 32 or min(r["size"]) < 1:
            raise ValueError(uid + " 图像指纹异常")
        if not r["sampled"] or r["sampled"] != sorted(set(r["sampled"])) or not all(0 <= i < r["frames"] for i in r["sampled"]):
            raise ValueError(uid + " 抽样帧异常")
        where = (sha,r["at"])
        if where in locations:
            raise ValueError(uid + " 画面位置重复")
        locations.add(where)
        if r["tier"] == "基准":
            if r["medium"] in ("动态合成","像素动画","项目画面") or r["page"].startswith("it"):
                raise ValueError(uid + " 分层不匹配")
            if sha in used or r["preview"] in media:
                raise ValueError(uid + " 基准图像重复")
            used.add(sha)
            media.add(r["preview"])
    if any(r["tier"] == "同图细读" and r["sha256"] not in used for r in data["records"]):
        raise ValueError("缺同图主记录")
    return Counter(r["cat"] for r in data["records"] if r["tier"] == "基准")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="逐件查证。默认只输出署名基准，数字按细类编号匹配。")
    p.add_argument("query", nargs="?", default="")
    p.add_argument("--mode", choices=["type","list","source","audit"], default="type")
    p.add_argument("--tier", choices=[*TIERS, "全部"], default="基准")
    p.add_argument("--limit", type=int, default=6)
    args=p.parse_args()
    if args.limit < 1:
        p.error("limit 必须为正数")
    data=json.loads((ROOT/"assets/verified.json").read_text(encoding="utf-8"))
    count=audit(data)
    cats={r["id"]:r for r in data["categories"]}
    target=data["target"]
    records=data["records"]
    if args.mode=="audit":
        print("结构与重复检查通过。有效性和视觉归属仍须人工核对。")
        print("基准",sum(count.values()),"涉及细类",len(count),"达标",sum(n>=target for n in count.values()),"尚缺",sum(max(0,target-count[i]) for i in cats))
        print(dict(Counter(r["tier"] for r in records)))
        return
    q=args.query.strip().casefold()
    exact={r["id"].casefold() for r in records}
    pages={r["page"].casefold() for r in records}
    match=lambda text: all(w in text.casefold() for w in q.split())
    ids=[i for i,c in cats.items() if (int(q)==i if q.isdecimal() else match(c["family"]+" "+c["name"]))]
    if args.mode=="list" or (ids and q):
        for i in ids:
            print(f"{i:02} {cats[i]['family']} · {cats[i]['name']}  {count[i]}/{target}  缺 {max(0,target-count[i])}")
            if args.mode!="list":
                print("归类依据  "+cats[i]["criterion"])
        if args.mode=="list":
            return
    def keep(r):
        if args.tier!="全部" and args.tier!=r["tier"]:
            return False
        if q and set(q.split()) <= exact:
            return r["id"].casefold() in q.split()
        if ids or q.isdecimal():
            return r["cat"] in ids
        if q in pages:
            return r["page"].casefold()==q
        return match(" ".join(r[k] for k in ("id","page","author","title","medium","at","seen","method","reason","statement")))
    hits=[r for r in records if keep(r)]
    print(f"{args.tier} · 匹配 {len(hits)} 条 · 本次显示 {min(len(hits),args.limit)} 条")
    if not hits:
        print("无匹配记录。可加 --tier 全部 查旁证，不能用于补足原作数量。")
    for r in hits[:args.limit]:
        print("\n",r["id"],r["tier"],cats[r["cat"]]["name"],r["author"],r["title"],r["at"])
        if r["statement"]:
            print("作者说明摘要  "+r["statement"])
        print("画面  "+r["seen"]+"\n建议画法  "+r["method"]+"\n设计判断  "+r["reason"])
        print(r["qualification"], "静图" if r["frames"]==1 else "抽帧序号从 0 起 "+str(r["sampled"]))
        print("出处  "+r["source"]+"\n原预览  "+r["preview"])


if __name__=="__main__":
    main()
