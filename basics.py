"""Basic Python practice: variables, loops, functions, lists and dicts."""

# Variables and printing
name = "Farhan"
role = "Cloud Operations Engineer"
print(f"{name} - {role}")

# Lists and loops
services = ["IAM", "CloudWatch", "EC2", "Security Hub", "Config"]
for service in services:
    print("AWS service:", service)

# Dictionaries
server = {"hostname": "prod-app-01", "cpu_percent": 42, "disk_percent": 71}
print(server["hostname"], "disk at", server["disk_percent"], "%")

# Functions with a simple health check, like a maintenance-window pre-check
def check_disk(disk_percent, threshold=85):
    if disk_percent >= threshold:
        return "STOP: disk above threshold, do not patch"
    return "OK: disk has room"

print(check_disk(server["disk_percent"]))
print(check_disk(96))

# List comprehension: filter servers that need attention
servers = [
    {"hostname": "prod-app-01", "disk_percent": 71},
    {"hostname": "prod-db-01", "disk_percent": 92},
    {"hostname": "nonprod-web-01", "disk_percent": 55},
]
attention = [s["hostname"] for s in servers if s["disk_percent"] >= 85]
print("Needs attention:", attention)
