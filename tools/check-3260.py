# -*- coding: utf-8 -*-
"""check-3260.py  ClawHunt #3260 交付自检：统计字数/表格格数/隐私条数/借鉴与不适用/来源/媒体引用，打印 PASS/FAIL。"""
import csv, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")
results = []

def item(name, ok, detail):
    results.append((name, ok, detail))
    print(("PASS " if ok else "FAIL ") + name + " -> " + detail)

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def cjk(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s))

memo = read(os.path.join(OUT, "memo.md"))
matrix = read(os.path.join(OUT, "matrix.md"))
priv = read(os.path.join(OUT, "privacy-checklist.md"))
body = read(os.path.join(OUT, "solution-body.md"))

n = cjk(memo)
item("中文字数(memo)", 3000 <= n <= 5000, "%d 字（要求 3000-5000）" % n)

m = re.search(r"##\s*摘要\s*\n+(.+?)\n\s*\n", memo, re.S)
abs_len = cjk(m.group(1)) if m else -1
item("摘要字数", 0 < abs_len <= 200, "%d 字（要求 <=200）" % abs_len)

# 表格格数：取 matrix.md 第一张表，行=5 维，列=3 对象
rows = [l for l in matrix.splitlines() if l.strip().startswith("|")]
data_rows = [l for l in rows if not re.match(r"^\|[\s\-|:]+\|$", l.strip())][1:]
cells = 0
unknown = 0
for r in data_rows:
    cols = [c.strip() for c in r.strip().strip("|").split("|")]
    obj_cells = cols[1:]
    cells += len(obj_cells)
    unknown += sum(1 for c in obj_cells if "未公开" in c)
item("对照表格数", len(data_rows) == 5 and cells == 15, "维度行=%d 对象格=%d（要求 5 行 15 格）" % (len(data_rows), cells))
print("     其中标注未公开的格子：%d" % unknown)

prows = [l for l in priv.splitlines() if re.match(r"^\|\s*P\d+", l.strip())]
item("隐私建议条数", len(prows) >= 4, "%d 条（要求 >=4）" % len(prows))

bene = sorted(set(re.findall(r"\bB([1-9])\b", memo)))
item("可借鉴点", len(bene) >= 5, "%d 条（B%s）" % (len(bene), ",".join(bene)))

nz = sorted(set(re.findall(r"\bN([1-9])\b", memo)))
item("不适用点", len(nz) >= 3, "%d 条（N%s）" % (len(nz), ",".join(nz)))

with open(os.path.join(OUT, "sources.csv"), encoding="utf-8") as f:
    src = list(csv.DictReader(f))
ok_access = [r for r in src if (r.get("accessed") or "").strip() == "2026-12-12"]
item("来源条数", len(src) >= 8, "%d 行（要求 >=8）" % len(src))
item("来源访问日期", len(ok_access) == len(src), "%d/%d 行为 2026-12-12" % (len(ok_access), len(src)))
item("来源字段完整", all(all((r.get(k) or "").strip() for k in ["id","object","title","url","accessed","publisher","note"]) for r in src), "7 列均有值")

wing = [r["id"] for r in src if r["object"] == "The Wing" and r["id"] not in ("S16",)]
wing_media = [r["id"] for r in src if r["object"] == "The Wing" and r["publisher"] in ("The Cut","Fortune","The Boston Globe","Observer","Entrepreneur")]
item("The Wing 公开报道", len(wing_media) >= 2, "%d 条（%s）" % (len(wing_media), ",".join(wing_media)))

bc = len(body)
item("正文长度(solution-body)", bc < 9900, "%d 字符（要求 <9900）" % bc)
item("正文含仓库链接", "https://github.com/" in body, "含 github.com 链接")

failed = [r for r in results if not r[1]]
print("")
print("SUMMARY: %d checks, %d PASS, %d FAIL" % (len(results), len(results) - len(failed), len(failed)))
print("OVERALL: " + ("PASS" if not failed else "FAIL"))
sys.exit(0 if not failed else 1)
