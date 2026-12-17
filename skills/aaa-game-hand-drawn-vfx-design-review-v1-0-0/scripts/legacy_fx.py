"""Read-only search of the local AAA drawn FX index. No network or third-party packages."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="按类型查手绘特效，按编号或画师核对参考")
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--mode", choices=["type", "source", "group", "list"], default="type")
    ap.add_argument("--style", type=int, choices=range(1, 37), metavar="1..36")
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--seen", action="store_true", help="只查附观察的条目")
    args = ap.parse_args()
    d = json.loads((ROOT / "assets/atlas.json").read_text(encoding="utf-8"))
    obs, posts, groups = d["observed"], d["posts"], d["buckets"]

    def matches(s):
        return all(w in s.lower().replace("_", " ") for w in args.query.lower().replace("_", " ").split())

    def show(k):
        title, artist, tags, url, _ = posts[k]
        label = {"M": "发布者", "S": "社区标签", "E": "示范署名"}[k[0]]
        print(f"  {k} {title} · {label} {artist} · {url}")
        if k in obs:
            print("    " + "　".join(obs[k]))
        else:
            print("    待核画面 · " + tags)

    limit = max(1, args.limit)
    if args.mode == "source":
        keys = sorted(posts, key=lambda k: k not in obs)
        found = [k for k in keys if (not args.seen or k in obs)
                 and matches(" ".join([k, *posts[k][:3], *obs.get(k, [])]))]
        print(f"匹配 {len(found)} 条")
        for k in found[:limit]:
            show(k)
    elif args.mode == "group":
        for name, (tags, question, total, ids) in groups.items():
            if matches(name + " " + tags):
                print(f"{name} · {tags} · 候选 {total} · 选取 {len(ids)} · {question}")
                for k in ids[:limit]:
                    show(k)
                if args.query == name:
                    break
    else:
        rows = [(i, r) for i, r in enumerate(d["leaves"], 1) if matches(r[0] + " " + r[1])]
        rows.sort(key=lambda pair: pair[1][1] != args.query)
        if not rows:
            print("未匹配到细类。用 --mode list 查目录，或用 --mode source 查原始标签。")
        for i, (family, name, bucket, ids, shape, timing, _) in rows[:None if args.mode == "list" else limit]:
            print(f"{i:02d} {family} / {name} · 相邻组 {bucket}")
            if args.mode == "list":
                continue
            print(shape + "。" + timing + "。")
            if args.style:
                a, f = divmod(args.style - 1, 6)
                print("构图与笔法推演 · " + "　".join(d["comps"][a] + d["styles"][f]))
            for k in ids:
                show(k)


if __name__ == "__main__":
    main()
