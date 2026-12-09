import openpyxl
from collections import OrderedDict

wb = openpyxl.load_workbook(
    r"C:\Users\Thomas\Documents\s1-s2-science\_work\IS topic list.xlsx",
    read_only=True,
    data_only=True,
)
ws = wb["3-layer list"]
rows = list(ws.iter_rows(min_row=2, values_only=True))
groups = OrderedDict()
for r in rows:
    groups.setdefault((r[0], r[2], r[3], r[4], r[5]), OrderedDict())
    groups[(r[0], r[2], r[3], r[4], r[5])].setdefault((r[6], r[7], r[8], r[9]), [])
    groups[(r[0], r[2], r[3], r[4], r[5])][(r[6], r[7], r[8], r[9])].append(r[10:])

for g, topics in groups.items():
    print("L1", " | ".join(str(x) for x in g))
    for t, subs in topics.items():
        print("  L2", " | ".join(str(x) for x in t), f"({len(subs)})")
        for s in subs:
            print("    ", " | ".join(str(x) for x in s))
    print()
