import ast
import openpyxl

src = r"C:\Users\Thomas\Documents\s1-s2-science\_work\build_is_3layer.py"
tree = ast.parse(open(src, encoding="utf-8").read())
ns = {}
for node in tree.body:
    if isinstance(node, ast.Assign):
        for t in node.targets:
            if isinstance(t, ast.Name) and t.id in {"TOPICS", "GROUPS", "SUBS"}:
                ns[t.id] = ast.literal_eval(node.value)

wb = openpyxl.load_workbook(
    r"C:\Users\Thomas\Documents\s1-s2-science\_work\IS topic list.xlsx",
    data_only=True,
)
ws = wb["3-layer list"]
print("changed cells vs last generated sheet:")
n = 0
for r in range(2, ws.max_row + 1):
    code = ws.cell(r, 7).value
    sub = ws.cell(r, 11).value
    l1 = ns["GROUPS"].get(code)
    if l1 is None:
        en, zh, short = ns["TOPICS"][code]
        l1 = (code, en, zh, short)
    l2 = ns["TOPICS"][code]
    l3 = next(s for s in ns["SUBS"][code] if s[0] == sub)
    expected = [
        "S1" if code <= "IS06" else "S2",
        "Integrated Science",
        l1[0], l1[1], l1[2], l1[3],
        code, l2[0], l2[1], l2[2],
        l3[0], l3[1], l3[2], l3[3],
    ]
    for c, exp in enumerate(expected, 1):
        got = ws.cell(r, c).value
        if got != exp:
            n += 1
            print(f"R{r} C{c} {ws.cell(1,c).value} [{sub}]")
            print(f"  was: {exp}")
            print(f"  now: {got}")
print("total diffs", n)
