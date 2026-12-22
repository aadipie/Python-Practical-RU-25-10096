# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
log_path = BASE / "server.log"
report_path = BASE / "report.txt"
audit_path = BASE / "audit.txt"

sample_logs = [
    ("INFO", "User login successful"),
    ("WARNING", "Disk space is getting low"),
    ("ERROR", "Database connection failed"),
    ("INFO", "Request processed successfully"),
    ("INFO", "User profile updated"),
    ("WARNING", "High memory usage detected"),
    ("ERROR", "Payment service timeout"),
    ("INFO", "Scheduled backup started"),
    ("INFO", "Scheduled backup completed"),
    ("WARNING", "Retry attempt for remote service"),
    ("ERROR", "File not found during processing"),
    ("INFO", "New user registered"),
    ("INFO", "Request processed successfully"),
    ("WARNING", "CPU usage above threshold"),
    ("ERROR", "Database connection failed"),
    ("INFO", "Cache cleared successfully"),
    ("INFO", "User logout successful"),
    ("WARNING", "Certificate expires soon"),
    ("ERROR", "Payment service timeout"),
    ("INFO", "Health check passed"),
]
with log_path.open("w", encoding="utf-8") as file:
    for index, (level, message) in enumerate(sample_logs):
        timestamp = datetime(2026, 1, 1, 9, 0, 0).replace(minute=index).isoformat(sep=" ")
        file.write(f"{timestamp} {level} {message}\n")

with log_path.open("r", encoding="utf-8") as file:
    lines = file.readlines()

severity = Counter()
words = Counter()
for line in lines:
    match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
    if match:
        severity[match.group()] += 1
    words.update(re.findall(r"[A-Za-z']+", line.lower()))

total_words = sum(len(re.findall(r"\S+", line)) for line in lines)
total_chars = sum(len(line) for line in lines)
top_words = words.most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 32,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_chars}",
    "",
    "Severity counts:",
]
report.extend(f"  {level}: {severity[level]}" for level in ("INFO", "WARNING", "ERROR"))
report += ["", "Top 5 frequent words:"]
report.extend(f"  {word}: {count}" for word, count in top_words)

with report_path.open("w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

with audit_path.open("a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print(f"\nFiles created: {log_path.name}, {report_path.name}, {audit_path.name}")
