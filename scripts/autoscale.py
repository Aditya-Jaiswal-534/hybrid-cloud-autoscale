import requests
import time
import subprocess

# --- CONFIGURATION ---
PROMETHEUS_URL = "http://localhost:9090/api/v1/query"
THRESHOLD = 0.75 
CHECK_INTERVAL = 10 
GCP_PROJECT = "your-project-id"
GCP_ZONE = "us-central1-a"
TEMPLATE_NAME = "your-template-name"
NEW_VM_NAME = "cloud-worker-node"

def get_memory_usage():
    query = '(node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / node_memory_MemTotal_bytes'
    try:
        response = requests.get(PROMETHEUS_URL, params={'query': query})
        results = response.json()['data']['result']
        if results:
            return float(results[0]['value'][1])
    except Exception as e:
        print(f"Error: {e}")
    return 0

def scale_to_gcp():
    print(f"Threshold exceeded. Scaling to GCP...")
    command = [
        "gcloud", "compute", "instances", "create", NEW_VM_NAME,
        f"--source-instance-template={TEMPLATE_NAME}",
        f"--zone={GCP_ZONE}",
        f"--project={GCP_PROJECT}",
        "--no-service-account",
        "--no-scopes"
    ]
    subprocess.run(command)

def main():
    print("Monitoring active...")
    while True:
        usage = get_memory_usage()
        if usage > THRESHOLD:
            scale_to_gcp()
            break 
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()