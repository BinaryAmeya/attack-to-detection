import csv
from datetime import datetime, timedelta

output_file = "data/simulated_logs.csv"

start_time = datetime.now()

logs = []

# ---- NORMAL USER BEHAVIOR ----
for i in range(12):
    logs.append([
        (start_time + timedelta(minutes=i)).strftime("%Y-%m-%d %H:%M:%S"),
        "user1",
        "10.0.0.5",
        "login",
        "success"
    ])

# ---- BRUTE FORCE SIMULATION ----
for i in range(8):
    logs.append([
        (start_time + timedelta(seconds=i * 8)).strftime("%Y-%m-%d %H:%M:%S"),
        "admin",
        "203.0.113.10",
        "login",
        "failed"
    ])

# ---- PASSWORD SPRAY SIMULATION ----
users = ["admin", "user2", "user3", "test"]
for i, user in enumerate(users):
    logs.append([
        (start_time + timedelta(seconds=90 + i * 10)).strftime("%Y-%m-%d %H:%M:%S"),
        user,
        "203.0.113.20",
        "login",
        "failed"
    ])

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "username", "ip_address", "event_type", "status"])
    writer.writerows(logs)

print("Advanced attack simulations generated.")
