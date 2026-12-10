#!/usr/bin/env python3
"""Apply the scorecard fixes to the original workbook and write templates/scorecard.xlsx.
Usage: python3 scripts/fix_workbook.py ORIGINAL.xlsx templates/scorecard.xlsx
"""
import sys
from copy import copy
import openpyxl
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation

src, dst = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(src)
CUR = "'How to use'!$B$19"


def clone(ws, frm, to):
    a, b = ws[frm], ws[to]
    b.font, b.fill, b.border, b.alignment = copy(a.font), copy(a.fill), copy(a.border), copy(a.alignment)
    b.number_format = a.number_format


# ---------- How to use ----------
h = wb["How to use"]
h["B15"] = ("Enter weeks one after another. The summary treats the last row where 'Audience reached' "
            "is filled in as your latest week, and the average it compares against is the 4 weeks before it.")
for c in ("A", "B"):
    clone(h, f"{c}17", f"{c}19")
h["A19"] = "Currency symbol"
h["B19"] = "£"
h["B19"].fill = copy(wb["Weekly scorecard"]["B5"].fill)
h["A20"] = "Flags"
h["B20"] = ("'Small numbers' means the usual weekly count is under 10, so read changes as plain counts, "
            "not percentages. 'Up/Down 25%+' means 25% or more away from the 4-week average before this week.")
for c in ("A", "B"):
    clone(h, f"{c}17", f"{c}20")

# ---------- Weekly scorecard ----------
s = wb["Weekly scorecard"]
for col in "ABCDEFGHIJK":  # clear old array formulas first
    pass
s["A3"] = "Weeks logged"
clone(s, "A5", "A3")
s["B3"] = '=SUMPRODUCT(MAX((B16:B67<>"")*(ROW(B16:B67)-ROW(B16)+1)))'
clone(s, "C5", "B3")
s["B3"].number_format = "0"

s["E4"] = "4-week average (before latest)"
s["G4"] = "Flag"
clone(s, "F4", "G4")
cols = {5: "B", 6: "C", 7: "D", 8: "E", 9: "F", 10: "G", 11: "H"}
for r, c in cols.items():
    rng = f"{c}$16:{c}$67"
    s[f"C{r}"] = f'=IF($B$3=0,"",IF(INDEX({rng},$B$3)="","",INDEX({rng},$B$3)))'
    s[f"D{r}"] = f'=IF($B$3<2,"",IF(INDEX({rng},$B$3-1)="","",INDEX({rng},$B$3-1)))'
    s[f"E{r}"] = f'=IF($B$3<5,"",IFERROR(AVERAGE(INDEX({rng},$B$3-4):INDEX({rng},$B$3-1)),""))'
    small = "" if r == 10 else f'IF(E{r}<10,"Small numbers: read as counts",'
    close = "" if r == 10 else ")"
    s[f"G{r}"] = (f'=IF(OR(C{r}="",E{r}="",E{r}=0),"",{small}'
                  f'IF(ABS(C{r}/E{r}-1)>=0.25,IF(C{r}>E{r},"Up 25%+","Down 25%+"),""){close})')
    clone(s, f"F{r}", f"G{r}")
    s[f"G{r}"].number_format = "General"
    for k in "BCDE":
        if r == 10:
            s[f"{k}{r}"].number_format = "#,##0.00"
s["A10"] = f'="Cost per lead ("&{CUR}&", if you run ads)"'
s["G15"] = f'="Cost per lead ("&{CUR}&", if you run ads)"'
for r in range(16, 68):
    s[f"G{r}"].number_format = "#,##0.00"
s.column_dimensions["G"].width = 30

# Funnel table to the right of the summary
s["I4"], s["J4"], s["K4"] = "Funnel step", "Latest rate", "Usual rate (4-week average)"
steps = [("Reach to new followers", 6, 5), ("Followers to leads", 7, 6),
         ("Leads to conversations", 8, 7), ("Conversations to customers", 9, 8)]
for i, (name, num, den) in enumerate(steps):
    r = 5 + i
    s[f"I{r}"] = name
    s[f"J{r}"] = f'=IFERROR(IF(OR(C{num}="",C{den}=""),"",C{num}/C{den}),"")'
    s[f"K{r}"] = f'=IFERROR(IF(OR(E{num}="",E{den}=""),"",E{num}/E{den}),"")'
    s[f"L{r}"] = (f'=IF(OR(J{r}="",K{r}=""),"",IF(J{r}<K{r}*0.8,"More than 20% below its usual rate",""))')
    for k in "IJKL":
        clone(s, "A5" if k == "I" else "C5", f"{k}{r}")
    for k in "JK":
        s[f"{k}{r}"].number_format = "0.0%"
for k in "IJK":
    clone(s, "F4", f"{k}4")
s["L4"] = "Check"
clone(s, "F4", "L4")
s.column_dimensions["I"].width = 30
s.column_dimensions["J"].width = 14
s.column_dimensions["K"].width = 50
s.column_dimensions["L"].width = 34
s["I9"] = "Each step is compared with its own usual rate, not with the other steps."
s["I9"].font = Font(name="Arial", italic=True, size=9)
s["A12"] = ("Targets in yellow are examples, so replace them with your own. Status is 'On track' at or above "
            "target, 'Watch' within 20% of it and 'Off track' beyond that (the other way round for cost per lead). "
            "The average appears once you have 5 weeks of numbers, because it uses the 4 weeks before the latest.")

# ---------- Marketing calendar: offer share check ----------
c = wb["Marketing calendar"]
c["N4"], c["O4"] = "Offer check", ""
clone(c, "A4", "N4"); clone(c, "A4", "O4")
rows = [
    ("Month to check (first day)", "=DATE(2027,1,1)", "ddd dd mmm yyyy"),
    ("Pieces planned", '=COUNTIFS(A5:A204,">="&O5,A5:A204,"<"&EDATE(O5,1))', "0"),
    ("About your offer (rung 5)", '=COUNTIFS(A5:A204,">="&O5,A5:A204,"<"&EDATE(O5,1),H5:H204,"5 Ready to buy")', "0"),
    ("Offer share", '=IF(O6=0,"",O7/O6)', "0%"),
    ("Check", '=IF(O8="","",IF(O8<=0.2,"OK","Too salesy: aim for 1 in 5 or fewer"))', "General"),
]
for i, (lab, f, nf) in enumerate(rows):
    r = 5 + i
    c[f"N{r}"], c[f"O{r}"] = lab, f
    clone(c, "B5", f"N{r}")
    clone(c, "B5", f"O{r}")
    c[f"N{r}"].fill = copy(c["A3"].fill)
    c[f"O{r}"].number_format = nf
    if i != 0:
        c[f"O{r}"].fill = copy(c["A3"].fill)
c.column_dimensions["N"].width = 28
c.column_dimensions["O"].width = 34

wb.properties.creator = "shubhamchinchalkar"
wb.properties.title = "Scorecard and Marketing Calendar"
wb.save(dst)
print("saved", dst)
