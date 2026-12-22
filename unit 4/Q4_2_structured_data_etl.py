# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 4
# Question Number: 4.2

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape
from pathlib import Path

BASE = Path(__file__).resolve().parent
csv_file = BASE / "students.csv"
json_file = BASE / "students_cleaned.json"
xml_file = BASE / "students_cleaned.xml"
html_file = BASE / "students_report.html"

records = [
    {"ID":"S001","Name":"Aarav","Branch":"CSE","Score":91,"Status":"Pass"},
    {"ID":"S002","Name":"Diya","Branch":"ECE","Score":78,"Status":"Pass"},
    {"ID":"S003","Name":"Kabir","Branch":"CSE","Score":56,"Status":"Pass"},
    {"ID":"S004","Name":"Meera","Branch":"ME","Score":42,"Status":"Pass"},
    {"ID":"S005","Name":"Ishaan","Branch":"ECE","Score":33,"Status":"Fail"},
    {"ID":"S006","Name":"Riya","Branch":"CSE","Score":88,"Status":"Pass"},
    {"ID":"S007","Name":"Vivaan","Branch":"ME","Score":67,"Status":"Pass"},
    {"ID":"S008","Name":"Sara","Branch":"ECE","Score":95,"Status":"Pass"},
    {"ID":"S009","Name":"Arjun","Branch":"CSE","Score":49,"Status":"Pass"},
    {"ID":"S010","Name":"Nisha","Branch":"ME","Score":29,"Status":"Fail"},
    {"ID":"S011","Name":"Dev","Branch":"ECE","Score":73,"Status":"Pass"},
    {"ID":"S012","Name":"Tara","Branch":"CSE","Score":82,"Status":"Pass"},
]
fields = ["ID", "Name", "Branch", "Score", "Status"]
with csv_file.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)

with csv_file.open("r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))
for row in data:
    row["Score"] = float(row["Score"])

threshold = 50
cleaned = [row for row in data if row["Score"] >= threshold]
groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("SUMMARY BY BRANCH")
for branch, scores in sorted(groups.items()):
    print(f"{branch}: count={len(scores)}, mean={statistics.mean(scores):.2f}, "
          f"min={min(scores):.2f}, max={max(scores):.2f}")
print(f"\nRecords meeting score threshold ({threshold}+): {len(cleaned)}")

with json_file.open("w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(xml_file, encoding="utf-8", xml_declaration=True)

table_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(row[field]))}</td>" for field in fields) + "</tr>"
    for row in cleaned
)
html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Student ETL Report</title>
<style>
body{{font-family:Arial,sans-serif;margin:32px;background:#f4f6f8;color:#222}}
h1{{color:#183153}} table{{border-collapse:collapse;background:white;width:100%}}
th,td{{border:1px solid #ccd2d8;padding:10px;text-align:left}}
th{{background:#183153;color:white}} tr:nth-child(even){{background:#edf2f7}}
</style></head><body><h1>Student Performance Report</h1>
<p>Threshold: score ≥ {threshold}. Records retained: {len(cleaned)}.</p>
<table><thead><tr>{''.join(f'<th>{field}</th>' for field in fields)}</tr></thead>
<tbody>{table_rows}</tbody></table></body></html>"""
html_file.write_text(html, encoding="utf-8")
print("\nCreated:", csv_file.name, json_file.name, xml_file.name, html_file.name)
