# Hybrid Cloud Auto-scaling (VirtualBox to GCP)
**Author:** Aditya Jaiswal (B22CS025)  
**Course:** Virtualization and Cloud Computing  

## Overview
This project implements a local-to-cloud auto-scaling mechanism. 
It monitors local VM resource usage via Prometheus and Node Exporter. 
If RAM usage exceeds 75%, a Python script triggers an instance creation on GCP.

## Setup
1. Move service files to `/etc/systemd/system/`.
2. Start services: `sudo systemctl enable --now prometheus node_exporter`.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run the controller: `python3 scripts/autoscale.py`.

## Testing
Trigger a load using:
`stress-ng --vm 1 --vm-bytes 3800M(adjust according to RAM) --timeout 120s`