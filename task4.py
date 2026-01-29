from collections import defaultdict
import time

requests = defaultdict(int)

def detect_intrusion(ip):
    requests[ip] += 1
    if requests[ip] > 5:
        print("⚠ Suspicious activity from:", ip)

sample_ips = ["192.168.1.2", "192.168.1.2", "192.168.1.2",
              "192.168.1.2", "192.168.1.2", "192.168.1.2"]

for ip in sample_ips:
    detect_intrusion(ip)
    time.sleep(1)
