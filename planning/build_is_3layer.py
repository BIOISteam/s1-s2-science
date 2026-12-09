# Build a two-tab IS topic workbook.
# "Full list" is the untouched backup. "3-layer list" is the working sheet.

import openpyxl
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

SRC = r"C:\Users\Thomas\Documents\s1-s2-science\_work\IS-topic-list-charles.xlsx"
OUT = r"C:\Users\Thomas\Documents\s1-s2-science\_work\IS topic list.xlsx"

# Level 2 catalogue. S2 level 1 uses the same code and names, in its own columns.
TOPICS = {
    "IS01": ("Introduction to Science", "科學入門", "IntroSci"),
    "IS02": ("Water", "水", "Water"),
    "IS03": ("Living Things", "生物", "LivingThings"),
    "IS04": ("Cells", "細胞", "Cells"),
    "IS05": ("Energy", "能量", "Energy"),
    "IS06": ("Particles", "粒子", "Particles"),
    "IS07": ("Atmosphere", "大氣", "Atmosphere"),
    "IS08": ("Electricity", "電", "Electricity"),
    "IS09": ("Acid and Alkali", "酸和鹼", "AcidAlkali"),
    "IS10": ("Senses", "感覺", "Senses"),
    "IS11": ("Force and Motion", "力與運動", "ForceMotion"),
}

# S1 pairs. S2 is filled from TOPICS so the two layers stay separate columns.
GROUPS = {
    "IS01": ("IS01-02", "Introduction to Science & Water", "科學入門與水", "SciWater"),
    "IS02": ("IS01-02", "Introduction to Science & Water", "科學入門與水", "SciWater"),
    "IS03": ("IS03-04", "Living Things & Cells", "生物與細胞", "LifeCells"),
    "IS04": ("IS03-04", "Living Things & Cells", "生物與細胞", "LifeCells"),
    "IS05": ("IS05-06", "Energy & Particles", "能量與粒子", "EnergyPart"),
    "IS06": ("IS05-06", "Energy & Particles", "能量與粒子", "EnergyPart"),
}

# code, english, chinese, shorthand
# 7.3 is the corrected name. 7.10 stays inhaled and exhaled air.
SUBS = {
    "IS01": [
        ("1.1", "Identify the steps of scientific investigation", "識別科學探究的步驟", "SciSteps"),
        ("1.2", "Distinguish variables", "辨別變項", "Variables"),
        ("1.3", "Hazard warning symbols & lab safety", "危險警告標誌與實驗室安全", "LabSafety"),
        ("1.4", "Apparatus & cross-sectional diagrams", "儀器與剖面圖", "Apparatus"),
        ("1.5", "Measurement", "量度", "Measure"),
        ("1.6", "Structure and usage of the Bunsen burner", "本生燈的結構與使用", "Bunsen"),
        ("1.7", "Invention VS discovery; branch of science; other scientific investigation", "發明與發現；科學分支；其他科學探究", "SciBranches"),
    ],
    "IS02": [
        ("2.1", "State change of water in relation to the particle model", "水的物態變化與粒子模型", "WaterStates"),
        ("2.2", "Rate of evaporation & Water cycle", "蒸發速率與水循環", "WaterCycle"),
        ("2.3", "Water purification", "水的淨化", "PurifyWater"),
        ("2.4", "Water treatment in HK & Water conservation&pollution", "香港水處理、節約用水與污染", "HKWater"),
        ("2.5", "Dissolving and its particle model", "溶解及其粒子模型", "Dissolve"),
    ],
    "IS03": [
        ("3.1", "Characteristics of Living Things", "生物的特徵", "LifeTraits"),
        ("3.2", "Classification of Animals", "動物的分類", "ClassAnimals"),
        ("3.3", "Classification of Plants", "植物的分類", "ClassPlants"),
        ("3.4", "Drawing Keys", "繪製檢索表", "DrawingKeys"),
        ("3.5", "Habitats and Biodiversity", "生境與生物多樣性", "HabitatBiodiv"),
    ],
    "IS04": [
        ("4.1", "Animal and Plant Cells", "動物細胞與植物細胞", "AnimPlantCell"),
        ("4.2", "Microscopes", "顯微鏡", "Microscope"),
        ("4.3", "Cell Division and Differentiation", "細胞分裂與分化", "CellDivision"),
        ("4.4", "Sex Cells, DNA, Chromosomes", "性細胞、DNA與染色體", "SexCellDNA"),
        ("4.5", "Reproductive System", "生殖系統", "ReproSystem"),
        ("4.6", "Childbirth", "分娩", "Childbirth"),
        ("4.7", "Menstrual Cycle", "月經週期", "Menstrual"),
        ("4.8", "Birth Control, Parenting and Puberty", "避孕、親職與青春期", "BirthPuberty"),
        ("4.9", "Heredity, Variations and Twins", "遺傳、變異與雙胞胎", "Heredity"),
    ],
    "IS05": [
        ("5.1", "Energy, Sankey diagram and efficiency", "能量、桑基圖與效率", "SankeyEff"),
        ("5.2", "Heat transfer", "熱傳遞", "HeatTransfer"),
        ("5.3", "Energy sources", "能源", "EnergySource"),
    ],
    "IS06": [
        ("6.1", "Particle Theory", "粒子學說", "PartTheory"),
        ("6.2", "Parameters of Same Type of Particles", "同類粒子的參數", "SameParticles"),
        ("6.3", "Dissolving", "溶解", "DissolvePtcl"),
        ("6.4", "Thermal Expansion and Contraction", "熱脹冷縮", "ThermalExp"),
        ("6.5", "Gas Pressure and Density", "氣體壓強與密度", "GasPressDens"),
    ],
    "IS07": [
        ("7.1", "Composition of Air and their uses", "空氣的成分及其用途", "AirCompose"),
        ("7.2", "Respiration and Photosynthesis", "呼吸作用與光合作用", "RespPhotosyn"),
        ("7.3", "Gas test and Iodine test", "氣體檢驗與碘液測試", "GasIodine"),
        ("7.4", "Balance between photosynthesis and respiration", "光合作用與呼吸作用的平衡", "PhotoRespBal"),
        ("7.5", "Four factors of photosynthesis tests", "光合作用四個因素的測試", "PhotoFactors"),
        ("7.6", "Stomata and guard cells", "氣孔與保衛細胞", "Stomata"),
        ("7.7", "Food Chain", "食物鏈", "FoodChain"),
        ("7.8", "Respiratory System Structures, Adaptation and Smoking", "呼吸系統的結構、適應與吸煙", "RespSmoking"),
        ("7.9", "Ventilation", "換氣", "Ventilation"),
        ("7.10", "Inhaled and Exhaled Air", "吸入空氣與呼出空氣", "InhaleExhale"),
        ("7.11", "Global Warming and Pollution", "全球增溫與污染", "GlobalWarm"),
    ],
    "IS08": [
        ("8.1", "Closed Circuits and Open Circuits", "閉合電路與開路", "OpenCloseCir"),
        ("8.2", "Circuit components and symbols", "電路元件與符號", "CircuitSym"),
        ("8.3", "Free electrons, conductors and insulators", "自由電子、導體與絕緣體", "Conductors"),
        ("8.4", "Voltage, Current, Resistance", "電壓、電流與電阻", "VoltCurrRes"),
        ("8.5", "Series", "串聯", "SeriesCir"),
        ("8.6", "Parallel", "並聯", "ParallelCir"),
        ("8.7", "Household electricity", "家居用電", "HouseholdElec"),
        ("8.8", "Power Calculation", "功率計算", "PowerCalc"),
    ],
    "IS09": [
        ("9.1", "Properties and Common Names and Applications of Acid and Alkali", "酸和鹼的性質、常見名稱與應用", "AcidAlkaliUse"),
        ("9.2", "pH Scale", "pH值", "pHScale"),
        ("9.3", "Indicators", "指示劑", "Indicators"),
        ("9.4", "Word Equations of Acids and Alkalis", "酸和鹼的文字方程式", "WordEquation"),
        ("9.5", "Neutralization", "中和作用", "Neutralize"),
        ("9.6", "Acid Reactions with Metals and Carbonates", "酸與金屬及碳酸鹽的反應", "AcidMetalCO3"),
        ("9.7", "Extraction of Salt + Acid Rain + Diluting and Handling", "鹽的提取、酸雨、稀釋與處理", "SaltAcidRain"),
    ],
    "IS10": [
        ("10.1", "Sense Organs", "感覺器官", "SenseOrgans"),
        ("10.2", "Eye Defects", "眼睛缺陷", "EyeDefects"),
        ("10.3", "Hearing", "聽覺", "Hearing"),
        ("10.4", "Taste, Smell and Touch", "味覺、嗅覺與觸覺", "TasteSmell"),
        ("10.5", "Brain and our senses", "腦與感覺", "BrainSenses"),
    ],
    "IS11": [
        ("11.1", "Speed, Distance and Time", "速率、距離與時間", "SpeedDistTime"),
        ("11.2", "Uniform and Non-Uniform Motion", "勻速與非勻速運動", "UniformMotion"),
        ("11.3", "Functions and Measurement of Forces", "力的作用與量度", "MeasureForce"),
        ("11.4", "Types of Forces", "力的種類", "ForceTypes"),
        ("11.5", "Free Body Diagram", "隔離體圖", "FreeBodyDiag"),
        ("11.6", "Space Flight", "太空飛行", "SpaceFlight"),
    ],
}

HEADERS = [
    "Grade",
    "Subject",
    "Level_1_Code",
    "Level_1_EN",
    "Level_1_ZH",
    "Level_1_Shorthand",
    "Level_2_Code",
    "Level_2_EN",
    "Level_2_ZH",
    "Level_2_Shorthand",
    "Level_3_Code",
    "Level_3_EN",
    "Level_3_ZH",
    "Level_3_Shorthand",
]

GROUP_FILLS = {
    "IS01-02": "D6EAF8",
    "IS03-04": "E8F6E8",
    "IS05-06": "FFF4E0",
    "IS07": "F3E8F8",
    "IS08": "E8F4F8",
    "IS09": "FDE8E8",
    "IS10": "EAF8F2",
    "IS11": "F8F4E4",
}

thin = Border(
    left=Side(style="thin", color="D0D5DD"),
    right=Side(style="thin", color="D0D5DD"),
    top=Side(style="thin", color="D0D5DD"),
    bottom=Side(style="thin", color="D0D5DD"),
)
header_fill = PatternFill("solid", fgColor="1F4E79")
header_font = Font(name="Calibri", bold=True, color="FFFFFF", size=11)
body_font = Font(name="Calibri", size=11)
wrap = Alignment(wrap_text=True, vertical="center")
center = Alignment(wrap_text=True, vertical="center", horizontal="center")


def level1_for(code):
    if code in GROUPS:
        return GROUPS[code]
    en, zh, short = TOPICS[code]
    return code, en, zh, short


rows = []
for code in [f"IS{n:02d}" for n in range(1, 12)]:
    grade = "S1" if code <= "IS06" else "S2"
    l1_code, l1_en, l1_zh, l1_short = level1_for(code)
    l2_en, l2_zh, l2_short = TOPICS[code]
    for sub_code, sub_en, sub_zh, sub_short in SUBS[code]:
        rows.append([
            grade,
            "Integrated Science",
            l1_code, l1_en, l1_zh, l1_short,
            code, l2_en, l2_zh, l2_short,
            sub_code, sub_en, sub_zh, sub_short,
        ])

# Uniqueness: shorthand may repeat across level 1 and level 2 on S2, because those two cells are the same chapter.
for idx, name in ((5, "L1"), (9, "L2"), (13, "L3")):
    seen = {}
    for r in rows:
        key = r[idx]
        seen.setdefault(key, []).append(r[6] + " " + r[10])
    dupes = {k: v for k, v in seen.items() if len(set(v)) > 1 and not (idx == 5 and k in {TOPICS[c][2] for c in TOPICS if c >= "IS07"})}
    # L1 shorthand repeats down every subtopic of a group. Compare distinct level-2 parents only.
    if idx == 5:
        pairs = {}
        for r in rows:
            pairs.setdefault(r[idx], set()).add(r[2])
        bad = {k: v for k, v in pairs.items() if len(v) > 1}
        if bad:
            raise SystemExit(f"L1 shorthand used by more than one group: {bad}")
    elif idx == 9:
        pairs = {}
        for r in rows:
            pairs.setdefault(r[idx], set()).add(r[6])
        bad = {k: v for k, v in pairs.items() if len(v) > 1}
        if bad:
            raise SystemExit(f"L2 shorthand collision: {bad}")
    else:
        counts = {}
        for r in rows:
            counts[r[idx]] = counts.get(r[idx], 0) + 1
        bad = {k: v for k, v in counts.items() if v > 1}
        if bad:
            raise SystemExit(f"L3 shorthand collision: {bad}")

if len(rows) != 71:
    raise SystemExit(f"expected 71 subtopics, got {len(rows)}")

wb = openpyxl.load_workbook(SRC)
if "3-layer list" in wb.sheetnames:
    del wb["3-layer list"]
ws = wb.create_sheet("3-layer list")

for col, header in enumerate(HEADERS, 1):
    cell = ws.cell(1, col, header)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = center
    cell.border = thin

changed_73 = None
for r_i, row in enumerate(rows, 2):
    fill = PatternFill("solid", fgColor=GROUP_FILLS[row[2]])
    for c_i, value in enumerate(row, 1):
        cell = ws.cell(r_i, c_i, value)
        cell.font = body_font
        cell.alignment = center if c_i in (1, 3, 6, 7, 10, 11, 14) else wrap
        cell.border = thin
        cell.fill = fill
    if row[10] == "7.3":
        changed_73 = r_i

if changed_73:
    ws.cell(changed_73, 12).comment = Comment(
        "Corrected on the 3-layer tab. The Full list backup still says \"Inhaled and Exhaled Air\". 7.10 keeps that name.",
        "IS topic list",
        width=280,
        height=70,
    )

widths = {
    1: 10, 2: 22,
    3: 16, 4: 38, 5: 22, 6: 16,
    7: 14, 8: 28, 9: 16, 10: 16,
    11: 14, 12: 62, 13: 36, 14: 16,
}
for col, width in widths.items():
    ws.column_dimensions[get_column_letter(col)].width = width

ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:N{len(rows)+1}"
ws.page_setup.orientation = "landscape"
ws.page_setup.fitToPage = True
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 0
ws.page_setup.paperSize = ws.PAPERSIZE_A3
ws.sheet_properties.tabColor = "1F4E79"
ws.oddHeader.left.text = "IS topic list — 3-layer working tab"
ws.oddFooter.left.text = "Full list tab is the untouched backup"
ws.row_dimensions[1].height = 22
for r in range(2, len(rows) + 2):
    ws.row_dimensions[r].height = 32

wb["Full list"].sheet_properties.tabColor = "98A2B3"
# Keep the backup first.
wb.move_sheet("3-layer list", offset=1)

wb.save(OUT)
print(f"saved {OUT}")
print(f"sheets: {wb.sheetnames}")
print(f"rows: {len(rows)}")
print("7.3:", [r for r in rows if r[10] == "7.3"][0][11])
print("7.10:", [r for r in rows if r[10] == "7.10"][0][11])
