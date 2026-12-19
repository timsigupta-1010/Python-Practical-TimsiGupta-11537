
# Unit 4 - Question 4.1
# Multi-File Log Analyzer

from datetime import datetime
from collections import Counter

# Create sample log file
logs = [
    "2026-12-01 INFO Server started",
    "2026-12-01 WARNING Low memory",
    "2026-12-01 ERROR File missing",
    "2026-12-01 INFO User logged in",
    "2026-12-01 INFO Connection successful",
    "2026-12-01 WARNING High CPU",
    "2026-12-01 ERROR Database failed",
    "2026-12-01 INFO Server running",
    "2026-12-01 INFO User logged out",
    "2026-12-01 WARNING Disk space low",
    "2026-12-01 INFO Backup completed",
    "2026-12-01 ERROR Network error",
    "2026-12-01 INFO Request received",
    "2026-12-01 INFO Request completed",
    "2026-12-01 WARNING Slow response",
    "2026-12-01 INFO Server running",
    "2026-12-01 ERROR Access denied",
    "2026-12-01 INFO New connection",
    "2026-12-01 WARNING Memory warning",
    "2026-12-01 INFO Server stopped"
]

with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

# Read and analyze file
with open("server.log", "r") as file:
    data = file.readlines()

total_lines = len(data)
total_words = 0
total_chars = 0

levels = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

all_words = []

for line in data:
    total_words += len(line.split())
    total_chars += len(line)

    for level in levels:
        if level in line:
            levels[level] += 1

    all_words.extend(
        word.strip(".,:!?").lower()
        for word in line.split()
    )

# Top 5 frequent words
common = Counter(all_words).most_common(5)

# Generate report
with open("report.txt", "w") as file:
    file.write("--- SERVER LOG REPORT ---\n")
    file.write("Total lines: " + str(total_lines) + "\n")
    file.write("Total words: " + str(total_words) + "\n")
    file.write("Total characters: " + str(total_chars) + "\n")

    for level, count in levels.items():
        file.write(level + ": " + str(count) + "\n")

    file.write("\nTop 5 frequent words:\n")

    for word, count in common:
        file.write(word + ": " + str(count) + "\n")

# Append audit timestamp
with open("audit.txt", "a") as file:
    file.write("Executed: " + str(datetime.now()) + "\n")

print("Total lines:", total_lines)
print("Total words:", total_words)
print("Total characters:", total_chars)
print("Severity levels:", levels)
print("Top 5 words:", common)
print("Report saved in report.txt")
print("Audit saved in audit.txt")
