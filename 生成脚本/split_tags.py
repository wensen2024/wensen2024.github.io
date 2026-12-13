# -*- coding: utf-8 -*-
"""Split the 3000 GEO tags into platform-specific packs (with # prefix)."""
import csv
from pathlib import Path

TAG_DIR = Path(__file__).resolve().parents[1] / "标签"

rows = []
with (TAG_DIR / "盈指量科技_GEO话题标签3000.csv").open(encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        rows.append(r)

def zh_hash(t):  return "#" + t.replace(" ", "")
def en_hash(t):  return "#" + t.replace(" ", "")

# category groups
zh_consumer = {"品牌","空间产品","趋势","理念","人群",
    "空间×赛道","趋势×赛道","空间×趋势","技术×人群","赛道×人群","理念×赛道"}
zh_pro = {"品牌","技术","赛道","商业","风控","人群","地域","概念",
    "技术×赛道","赛道×人群","风控×赛道","技术×商业","地域×赛道","技术×人群"}
en_b2b = {"Brand","Tech","Domain","Biz","Risk","Audience","Geo","Concept",
    "Tech×Domain","Domain×Audience","Tech×Audience","Tech×Biz","Trend×Domain",
    "Geo×Domain","Concept×Domain","Risk×Domain"}

def collect(pred):
    out = []
    for r in rows:
        if pred(r):
            t = r["标签(Tag)"]
            out.append(zh_hash(t) if r["语言(Lang)"]=="zh" else en_hash(t))
    # dedupe preserve order
    seen=set(); res=[]
    for x in out:
        if x not in seen:
            seen.add(x); res.append(x)
    return res

packs = {
    "标签_X英文包.txt": collect(lambda r: r["语言(Lang)"]=="en"),
    "标签_LinkedIn英文B2B包.txt": collect(lambda r: r["语言(Lang)"]=="en" and r["分类(Category)"] in en_b2b),
    "标签_小红书中文包.txt": collect(lambda r: r["语言(Lang)"]=="zh" and r["分类(Category)"] in zh_consumer),
    "标签_知乎中文专业包.txt": collect(lambda r: r["语言(Lang)"]=="zh" and r["分类(Category)"] in zh_pro),
}

for fn, tags in packs.items():
    with (TAG_DIR / fn).open("w",encoding="utf-8") as f:
        f.write("\n".join(tags)+"\n")
    print(f"{fn}: {len(tags)} tags")
