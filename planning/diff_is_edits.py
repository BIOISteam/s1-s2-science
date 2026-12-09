import openpyxl

path = r"C:\Users\Thomas\Documents\s1-s2-science\_work\IS topic list.xlsx"
wb = openpyxl.load_workbook(path, data_only=True)
print("sheets", wb.sheetnames)
full = wb["Full list"]
new = wb["3-layer list"]
print("full", full.max_row, full.max_column)
print("new", new.max_row, new.max_column)
print("--- FULL ---")
for r in range(1, full.max_row + 1):
    vals = []
    for c in range(1, full.max_column + 1):
        v = full.cell(r, c).value
        if v is not None:
            vals.append(f"{c}:{v}")
    if vals:
        print(r, " | ".join(vals))
print("--- NEW ---")
for r in range(1, new.max_row + 1):
    vals = [str(new.cell(r, c).value) for c in range(1, new.max_column + 1)]
    print(r, " || ".join(vals))
