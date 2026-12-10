
import json
from pathlib import Path
from collections import Counter

# Find project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# File locations
RESULTS_FILE = PROJECT_DIR / "results" / "results_full.json"
REPORTS_DIR = PROJECT_DIR / "reports"
REPORT_FILE = REPORTS_DIR / "summary_report.txt"

# Read classification results
with RESULTS_FILE.open("r", encoding="utf-8") as file:
    results = json.load(file)

# Count categories
counts = Counter(
    item.get("category", "Unclassified")
    for item in results
)

categories = ["Booking", "Fee", "General", "Unclassified"]

# Create report
total = len(results)

report = [
    "FALCONS SPORTS CLUB - EMAIL CLASSIFICATION SUMMARY",
    "=" * 55,
    "",
    f"Total emails processed: {total}",
    "",
    "Classification counts:",
]

for category in categories:
    report.append(f"{category}: {counts.get(category, 0)}")

report.extend([
    "",
    "=" * 55,
    "Report generated from results/results_full.json"
])

# Save report
REPORTS_DIR.mkdir(exist_ok=True)

with REPORT_FILE.open("w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("Summary report created successfully!")
print(f"Total emails processed: {total}")
print(f"Report saved to: {REPORT_FILE}")
