import random
from datetime import datetime, timedelta

ips = [f"192.168.1.{i}" for i in range(1, 20)]
users = [f"user{i}" for i in range(1, 15)]
locations = ["India", "USA", "UK", "Germany"]

log_lines = []

start_time = datetime.now()

for i in range(1000):  # 🔥 change this to 5000 or 10000 if you want bigger
    time = start_time + timedelta(seconds=i * random.randint(1, 5))
    time_str = time.strftime("%H:%M")

    ip = random.choice(ips)
    user = random.choice(users)
    location = random.choice(locations)

    # Random event type
    event_type = random.choice(["success", "fail", "request"])

    if event_type == "fail":
        log_lines.append(f"{time_str} FAILED login from {ip} user={user} location={location}")
    elif event_type == "success":
        log_lines.append(f"{time_str} SUCCESS login from {ip} user={user} location={location}")
    else:
        log_lines.append(f"{time_str} REQUEST from {ip}")

# 🔴 Inject Brute Force Attack
for i in range(20):
    log_lines.append(f"22:{10+i} FAILED login from 192.168.1.250 user=admin location=India")

# 🔴 Inject Credential Stuffing
for i in range(10):
    log_lines.append(f"23:{10+i} FAILED login from 10.0.0.5 user=user{i} location=USA")

# 🔴 Inject DDoS
for i in range(100):
    log_lines.append(f"18:30 REQUEST from 172.16.0.9")

# 🔴 Inject Impossible Travel
log_lines.append("10:00 SUCCESS login from 8.8.8.8 user=john location=India")
log_lines.append("10:05 SUCCESS login from 8.8.8.8 user=john location=USA")

# Save to file
with open("huge_logs.log", "w") as f:
    for line in log_lines:
        f.write(line + "\n")

print("Log file 'huge_logs.log' generated successfully!")