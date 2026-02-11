import subprocess
import time

def check_pod_health():
    result = subprocess.run(
        ["kubectl", "get", "pods", "--no-headers"],
        capture_output=True, text=True
    )
    return result.stdout

while True:
    status = check_pod_health()

    if "CrashLoopBackOff" in status:
        print("⚠ Failure detected! Restarting deployment...")
        subprocess.run(["kubectl", "rollout", "restart", "deployment/self-healing-app"])

    time.sleep(10)
