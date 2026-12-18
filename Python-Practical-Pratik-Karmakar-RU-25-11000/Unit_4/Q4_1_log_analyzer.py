# Name: Pratik Karmakar
# Roll Number: RU-25-11000
# Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator

from pathlib import Path
from datetime import datetime
from collections import Counter
import re

HERE = Path(__file__).resolve().parent
LOG_FILE = HERE / "server.log"
REPORT_FILE = HERE / "report.txt"
AUDIT_FILE = HERE / "audit.txt"

def create_sample_log():
    entries = [
        ("INFO", "Server started successfully"),
        ("INFO", "User login completed"),
        ("WARNING", "Disk space is getting low"),
        ("ERROR", "Database connection failed"),
        ("INFO", "Retrying database connection"),
        ("INFO", "Database connection restored"),
        ("WARNING", "High memory usage detected"),
        ("ERROR", "Payment service timeout"),
        ("INFO", "Scheduled backup started"),
        ("INFO", "Scheduled backup completed"),
        ("WARNING", "Slow response from API"),
        ("INFO", "User logout completed"),
        ("ERROR", "File upload failed"),
        ("INFO", "New user registered"),
        ("INFO", "Email notification sent"),
        ("WARNING", "CPU usage above threshold"),
        ("INFO", "Cache cleared successfully"),
        ("ERROR", "Authentication service unavailable"),
        ("INFO", "Service health check passed"),
        ("INFO", "Server shutdown requested"),
    ]
    with LOG_FILE.open("w", encoding="utf-8") as file:
        for index, (level, message) in enumerate(entries, start=1):
            timestamp = f"2026-12-{(index % 28) + 1:02d} 10:{index:02d}:00"
            file.write(f"{timestamp} {level} {message}\n")

def analyze():
    with LOG_FILE.open("r", encoding="utf-8") as file:
        lines = file.readlines()

    severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    words = []
    for line in lines:
        for level in severity:
            if re.search(rf"\b{level}\b", line):
                severity[level] += 1
        words.extend(re.findall(r"\b[a-zA-Z]{3,}\b", line.lower()))

    top_words = Counter(words).most_common(5)
    total_words = sum(len(line.split()) for line in lines)
    total_characters = sum(len(line) for line in lines)

    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 32,
        f"Total lines: {len(lines)}",
        f"Total words: {total_words}",
        f"Total characters: {total_characters}",
        "",
        "Severity counts:",
        *(f"{level}: {count}" for level, count in severity.items()),
        "",
        "Top 5 frequent words:",
        *(f"{word}: {count}" for word, count in top_words),
    ]
    with REPORT_FILE.open("w", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")

    with AUDIT_FILE.open("a", encoding="utf-8") as file:
        file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")

    print("\n".join(report))
    print(f"\nReport saved to: {REPORT_FILE.name}")
    print(f"Audit entry appended to: {AUDIT_FILE.name}")

if __name__ == "__main__":
    create_sample_log()
    analyze()
