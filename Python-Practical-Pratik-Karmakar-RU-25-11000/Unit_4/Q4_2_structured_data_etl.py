# Name: Pratik Karmakar
# Roll Number: RU-25-11000
# Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

from pathlib import Path
import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape

HERE = Path(__file__).resolve().parent
CSV_FILE = HERE / "students.csv"
JSON_FILE = HERE / "students_cleaned.json"
XML_FILE = HERE / "students_cleaned.xml"
HTML_FILE = HERE / "students_report.html"

SAMPLE_ROWS = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["101", "Aarav", "CSE", "88", "Pass"],
    ["102", "Diya", "ECE", "76", "Pass"],
    ["103", "Kabir", "CSE", "92", "Pass"],
    ["104", "Meera", "IT", "64", "Pass"],
    ["105", "Rohan", "ECE", "39", "Fail"],
    ["106", "Anaya", "CSE", "81", "Pass"],
    ["107", "Ishaan", "IT", "73", "Pass"],
    ["108", "Sara", "ECE", "95", "Pass"],
    ["109", "Vivaan", "CSE", "55", "Pass"],
    ["110", "Tara", "IT", "68", "Pass"],
]

def create_csv():
    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(SAMPLE_ROWS)

def main():
    create_csv()
    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))

    cleaned = [row for row in records if float(row["Score"]) >= 50]
    scores = [float(row["Score"]) for row in cleaned]
    groups = {}
    for row in cleaned:
        groups.setdefault(row["Branch"], []).append(float(row["Score"]))

    summary = {
        "total_records": len(records),
        "qualified_records": len(cleaned),
        "overall_mean": round(statistics.mean(scores), 2) if scores else 0,
        "minimum_score": min(scores) if scores else None,
        "maximum_score": max(scores) if scores else None,
        "branch_statistics": {
            branch: {
                "count": len(values),
                "mean": round(statistics.mean(values), 2),
                "min": min(values),
                "max": max(values),
            }
            for branch, values in groups.items()
        },
    }

    with JSON_FILE.open("w", encoding="utf-8") as file:
        json.dump({"summary": summary, "students": cleaned}, file, indent=4)

    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = value
    ET.ElementTree(root).write(XML_FILE, encoding="utf-8", xml_declaration=True)

    html_rows = "\n".join(
        "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
        for row in cleaned
    )
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student ETL Report</title>
<style>body{{font-family:Arial;margin:30px}}table{{border-collapse:collapse;width:80%}}
th,td{{border:1px solid #999;padding:9px;text-align:left}}th{{background:#dce8f5}}</style>
</head><body><h1>Qualified Student Report</h1>
<p>Qualified students (score >= 50): {len(cleaned)}</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{html_rows}</table></body></html>"""
    HTML_FILE.write_text(html, encoding="utf-8")

    print("CSV input:", CSV_FILE.name)
    print("Summary:", json.dumps(summary, indent=2))
    print("Created:", JSON_FILE.name, XML_FILE.name, HTML_FILE.name)

if __name__ == "__main__":
    main()
