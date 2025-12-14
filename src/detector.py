import pandas as pd

INPUT_FILE = "data/simulated_logs.csv"
OUTPUT_FILE = "output/alerts.csv"

FAILED_THRESHOLD = 4
TIME_WINDOW_SECONDS = 120

df = pd.read_csv(INPUT_FILE)
df["timestamp"] = pd.to_datetime(df["timestamp"])

failed = df[df["status"] == "failed"]

alerts = []

for ip, group in failed.groupby("ip_address"):
    group = group.sort_values("timestamp")

    time_diff = (group["timestamp"].max() - group["timestamp"].min()).seconds
    users_targeted = group["username"].nunique()
    attempts = len(group)

    if attempts >= FAILED_THRESHOLD and time_diff <= TIME_WINDOW_SECONDS:
        threat = "Brute Force" if users_targeted == 1 else "Password Spray"
        severity = "HIGH" if attempts >= 6 else "MEDIUM"

        alerts.append({
            "ip_address": ip,
            "failed_attempts": attempts,
            "users_targeted": users_targeted,
            "time_window_seconds": time_diff,
            "threat_type": threat,
            "severity": severity
        })

alerts_df = pd.DataFrame(alerts)
alerts_df.to_csv(OUTPUT_FILE, index=False)

print("Advanced detection completed. Alerts generated.")
