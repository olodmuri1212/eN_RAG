---
source_url: "https://docs.enlightcloud.com/latest/Terraform/python-sdk/"
title: "Python SDK â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:41.879060+00:00"
---

# Python SDK â Client Usage GuideÂ¶

The generated Python SDK is a **pip-installable, type-hinted client library** for the eNlight API. Use it to embed eNlight API calls directly in Python scripts, web backends (Django, Flask, FastAPI), data pipelines, and automation tools.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Python | >= 3.8  
pip | any  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/python-sdk/
    âââ enlight_sdk/
    â   âââ __init__.py
    â   âââ api_client.py     â HTTP client with auth + retry logic
    â   âââ models/           â data models (one per schema)
    â   â   âââ vm.py
    â   â   âââ compute.py
    â   â   âââ ...
    â   âââ api/              â endpoint methods (one per tag)
    â       âââ vms_api.py
    â       âââ compute_api.py
    â       âââ ...
    âââ setup.py
    âââ requirements.txt
    âââ README.md
    

* * *

## Step 1 â InstallÂ¶
    
    
    cd generated/<spec-name>/python-sdk
    pip install -e .
    

Or install directly from the directory in another project:
    
    
    pip install /path/to/generated/eNlight/python-sdk
    

* * *

## Step 2 â Initialize the ClientÂ¶
    
    
    from enlight_sdk import ApiClient
    
    client = ApiClient(
        base_url="https://api.example.com",
        api_key="your-api-key",
    )
    
    # Or with bearer token
    client = ApiClient(
        base_url="https://api.example.com",
        bearer_token="your-jwt-token",
    )
    

### Using environment variables (recommended for production)Â¶
    
    
    import os
    from enlight_sdk import ApiClient
    
    client = ApiClient(
        base_url=os.environ["ENLIGHT_API_URL"],
        api_key=os.environ["ENLIGHT_API_KEY"],
    )
    

* * *

## Step 3 â Make API CallsÂ¶

### List ResourcesÂ¶
    
    
    # List all VMs
    response = client.get("/vms")
    vms = response.json()
    for vm in vms:
        print(vm["name"], vm["status"])
    
    # List compute nodes
    response = client.get("/compute")
    nodes = response.json()
    

### Get a Single ResourceÂ¶
    
    
    response = client.get(f"/vms/{vm_guid}")
    vm = response.json()
    print(f"VM {vm['name']} is {vm['status']}")
    

### Create a ResourceÂ¶
    
    
    response = client.post("/vms", json={
        "name": "web-server-01",
        "vmm_id": "vmm-abc123",
        "template_name": "ubuntu-22.04",
        "min_cpu": 2,
        "max_cpu": 4,
        "min_ram": 4096,
        "max_ram": 8192,
    })
    new_vm = response.json()
    print(f"Created VM: {new_vm['vm_guid']}")
    

### Update a ResourceÂ¶
    
    
    response = client.put(f"/vms/{vm_guid}", json={
        "max_cpu": 8,
        "max_ram": 16384,
    })
    

### Delete a ResourceÂ¶
    
    
    response = client.delete(f"/vms/{vm_guid}")
    print("VM deleted" if response.status_code == 204 else "Error")
    

* * *

## Real-World Use CasesÂ¶

### 1\. VM Inventory ScriptÂ¶
    
    
    #!/usr/bin/env python3
    import os
    from enlight_sdk import ApiClient
    
    client = ApiClient(
        base_url=os.environ["ENLIGHT_API_URL"],
        api_key=os.environ["ENLIGHT_API_KEY"],
    )
    
    vms = client.get("/vms").json()
    running = [v for v in vms if v.get("status") == "running"]
    stopped = [v for v in vms if v.get("status") == "stopped"]
    
    print(f"Total VMs: {len(vms)}")
    print(f"Running:   {len(running)}")
    print(f"Stopped:   {len(stopped)}")
    
    for vm in stopped:
        print(f"  - {vm['name']} ({vm['vm_guid']})")
    

### 2\. Bulk VM ProvisioningÂ¶
    
    
    import os
    from enlight_sdk import ApiClient
    
    client = ApiClient(
        base_url=os.environ["ENLIGHT_API_URL"],
        api_key=os.environ["ENLIGHT_API_KEY"],
    )
    
    vm_specs = [
        {"name": "web-01", "template_name": "ubuntu-22.04", "min_cpu": 2, "max_cpu": 4},
        {"name": "web-02", "template_name": "ubuntu-22.04", "min_cpu": 2, "max_cpu": 4},
        {"name": "db-01",  "template_name": "ubuntu-22.04", "min_cpu": 4, "max_cpu": 8},
    ]
    
    vmm_id = "vmm-abc123"
    created = []
    
    for spec in vm_specs:
        resp = client.post("/vms", json={**spec, "vmm_id": vmm_id, "min_ram": 4096, "max_ram": 8192})
        vm = resp.json()
        created.append(vm["vm_guid"])
        print(f"Created: {spec['name']} â {vm['vm_guid']}")
    
    print(f"\n{len(created)} VMs created.")
    

### 3\. Flask Endpoint â Proxy to eNlightÂ¶
    
    
    from flask import Flask, jsonify
    import os
    from enlight_sdk import ApiClient
    
    app = Flask(__name__)
    client = ApiClient(
        base_url=os.environ["ENLIGHT_API_URL"],
        api_key=os.environ["ENLIGHT_API_KEY"],
    )
    
    @app.route("/api/vms")
    def list_vms():
        vms = client.get("/vms").json()
        return jsonify(vms)
    
    @app.route("/api/vms/<vm_guid>")
    def get_vm(vm_guid):
        vm = client.get(f"/vms/{vm_guid}").json()
        return jsonify(vm)
    

### 4\. FastAPI + AsyncÂ¶
    
    
    from fastapi import FastAPI
    import httpx
    import os
    
    app = FastAPI()
    BASE_URL = os.environ["ENLIGHT_API_URL"]
    API_KEY  = os.environ["ENLIGHT_API_KEY"]
    
    @app.get("/vms")
    async def list_vms():
        async with httpx.AsyncClient() as c:
            r = await c.get(f"{BASE_URL}/vms", headers={"X-API-Key": API_KEY})
            return r.json()
    

### 5\. Scheduled Cleanup (cron / Celery)Â¶
    
    
    import os
    from enlight_sdk import ApiClient
    from datetime import datetime, timedelta
    
    client = ApiClient(
        base_url=os.environ["ENLIGHT_API_URL"],
        api_key=os.environ["ENLIGHT_API_KEY"],
    )
    
    def cleanup_stale_vms():
        """Delete VMs with name prefix 'ci-' older than 24h."""
        vms = client.get("/vms").json()
        for vm in vms:
            if vm["name"].startswith("ci-"):
                client.delete(f"/vms/{vm['vm_guid']}")
                print(f"Deleted stale CI VM: {vm['name']}")
    

### 6\. Monitoring â Check Resource StatusÂ¶
    
    
    import os
    import sys
    from enlight_sdk import ApiClient
    
    client = ApiClient(
        base_url=os.environ["ENLIGHT_API_URL"],
        api_key=os.environ["ENLIGHT_API_KEY"],
    )
    
    def health_check():
        vms = client.get("/vms").json()
        stopped = [v for v in vms if v.get("status") != "running"]
        if stopped:
            print(f"ALERT: {len(stopped)} VMs not running:")
            for v in stopped:
                print(f"  - {v['name']} is {v['status']}")
            sys.exit(1)
        print(f"OK: all {len(vms)} VMs running")
    
    health_check()
    

* * *

## Error HandlingÂ¶
    
    
    import requests
    from enlight_sdk import ApiClient
    
    client = ApiClient(base_url="...", api_key="...")
    
    try:
        response = client.get("/vms/nonexistent-id")
        response.raise_for_status()
        vm = response.json()
    except requests.HTTPError as e:
        if e.response.status_code == 404:
            print("VM not found")
        elif e.response.status_code == 401:
            print("Authentication failed â check API key")
        else:
            print(f"API error {e.response.status_code}: {e.response.text}")
    except requests.ConnectionError:
        print("Cannot connect to API â check ENLIGHT_API_URL")
    

* * *

## CI/CD IntegrationÂ¶

### GitHub ActionsÂ¶
    
    
    - name: Run VM inventory check
      env:
        ENLIGHT_API_URL: ${{ vars.ENLIGHT_API_URL }}
        ENLIGHT_API_KEY: ${{ secrets.ENLIGHT_API_KEY }}
      run: |
        pip install -e generated/eNlight/python-sdk/
        python scripts/check-inventory.py
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`ModuleNotFoundError: enlight_sdk` | SDK not installed | Run `pip install -e .` in the sdk directory  
`401 Unauthorized` | Bad API key | Check `ENLIGHT_API_KEY` env var  
`ConnectionError` | Wrong API URL | Check `ENLIGHT_API_URL` env var  
`JSONDecodeError` | Non-JSON response | Check API URL is correct and reachable  
  
* * *

## See AlsoÂ¶

  * [CLI Tool Guide](https://docs.enlightcloud.com/latest/Terraform/python-sdk/02-cli-tool.md) â for shell scripting without Python
  * [TypeScript SDK Guide](https://docs.enlightcloud.com/latest/Terraform/python-sdk/05-typescript-sdk.md) â for Node.js applications


