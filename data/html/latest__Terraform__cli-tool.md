---
source_url: "https://docs.enlightcloud.com/latest/Terraform/cli-tool/"
title: "CLI Tool â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:37.645836+00:00"
---

# CLI Tool â Client Usage GuideÂ¶

The generated CLI tool is a **Click-based Python command-line interface** covering all API endpoints from your OpenAPI spec. It supports table, JSON, and YAML output, and is designed for both interactive use and shell scripting.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Python | >= 3.8  
pip | any  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/cli/
    âââ <spec_name>_cli/
    â   âââ __init__.py
    â   âââ cli.py           â all commands (auto-generated)
    â   âââ config.py        â configuration management (~/.enlight/config.yaml)
    â   âââ api_client.py    â HTTP client with auth
    â   âââ formatters.py    â table / JSON / YAML output
    âââ setup.py
    âââ README.md
    

* * *

## Step 1 â InstallÂ¶
    
    
    cd generated/<spec-name>/cli
    pip install -e .
    

This installs the `enlight` command on your `PATH`.

* * *

## Step 2 â ConfigureÂ¶
    
    
    enlight config init
    

### Single-spec CLIÂ¶

When the CLI was generated from a single OpenAPI spec, `config init` prompts for one host URL:
    
    
    API Host:                    http://<your-api-host>:<port>
    API Key:                     your-api-key
    Bearer Token:                (leave empty if using API key)
    Request timeout in seconds:  30
    

Config is saved to `~/.enlight/config.yaml`:
    
    
    host: http://<your-api-host>:<port>
    api_key: your-api-key
    bearer_token: ''
    timeout: 30
    

### Combined CLI â Per-Spec HostsÂ¶

When the combined `enlight` CLI is generated from multiple specs, `config init` prompts for a separate host URL for each spec. The number of prompts and their default values are determined automatically by the `combine.per_spec` entries in `generator-config.yaml` â no manual changes to the generator are needed when specs are added or removed.
    
    
    Cloud API Host [http://<cloud-host>:<port>]:
    Quota API Host [http://<quota-host>:<port>]:
    Network API Host [http://<network-host>:<port>]:
    Alerts API Host [http://<alerts-host>:<port>]:
    Iam API Host [http://<iam-host>:<port>]:
    Identity Service API Host [http://<identity-service-host>:<port>]:
    API Key (optional):
    Bearer Token (optional):
    Request timeout in seconds [30]:
    

Config is saved to `~/.enlight/config.yaml` with one key per spec:
    
    
    cloud_host: http://<cloud-host>:<port>
    quota_host: http://<quota-host>:<port>
    network_host: http://<network-host>:<port>
    alerts_host: http://<alerts-host>:<port>
    iam_host: http://<iam-host>:<port>
    identity_service_host: http://<identity-service-host>:<port>
    bearer_token: <your-bearer-token>
    api_key: ''
    timeout: 30
    

Each command routes to the correct backend automatically â `enlight vms list` (Cloud spec) hits `cloud_host`, `enlight quotamanage list` (Quota spec) hits `quota_host`, and so on. No manual routing configuration is needed.

### Adding a new specÂ¶

To add a new spec (e.g. `IPAM.yaml`) to the combined CLI:

  1. Add the spec to `generator-config.yaml` under `combine.per_spec`:


    
    
    combine:
      per_spec:
        IPAM.yaml:
          api_url: "http://<ipam-host>:<port>"
    

  1. Regenerate: `make generate` (or `python3 generate.py`)
  2. The new `ipam_host` key is automatically added to `config init` prompts â no `generate.py` changes needed.



### View and update configÂ¶

View current config:
    
    
    enlight config show
    

Update a single value without re-running `config init`:
    
    
    # Single-spec CLI
    enlight config set host https://api.example.com
    enlight config set api_key NEW_KEY
    enlight config set bearer_token YOUR_JWT_TOKEN
    enlight config set timeout 60
    
    # Combined CLI â update individual spec hosts
    enlight config set cloud_host http://<cloud-host>:<port>
    enlight config set quota_host http://<quota-host>:<port>
    enlight config set network_host http://<network-host>:<port>
    enlight config set alerts_host http://<alerts-host>:<port>
    enlight config set iam_host http://<iam-host>:<port>
    enlight config set identity_service_host http://<identity-service-host>:<port>
    

* * *

## Step 3 â UseÂ¶

### Command StructureÂ¶
    
    
    enlight <group> <command> [options]
    

Every API tag becomes a command group. Every endpoint within that tag becomes a subcommand.
    
    
    enlight --help               # list all groups
    enlight vms --help           # list vm commands
    enlight vms list --help      # show options for a command
    

### Common PatternsÂ¶

Command Pattern | HTTP Method | Description  
---|---|---  
`enlight <group> list` | GET (collection) | List all resources  
`enlight <group> get <id>` | GET /{id} | Get single resource  
`enlight <group> create [options]` | POST | Create a resource  
`enlight <group> update <id> [options]` | PUT/PATCH | Update a resource  
`enlight <group> delete <id>` | DELETE | Delete a resource  
  
* * *

## Output FormatsÂ¶

Every command supports `--format`:
    
    
    enlight vms list                    # table (default, colored)
    enlight vms list --format json      # JSON array â great for jq piping
    enlight vms list --format yaml      # YAML â great for config files
    

### Table Output (default)Â¶
    
    
    â­âââââââââââââââ¬âââââââââââ¬ââââââââââ¬ââââââ¬âââââââââââ®
    â VM GUID      â Name     â Status  â CPU â RAM (GB) â
    ââââââââââââââââ¼âââââââââââ¼ââââââââââ¼ââââââ¼âââââââââââ¤
    â vm-123-abc   â web-01   â running â 4   â 8192     â
    â vm-456-def   â db-01    â stopped â 8   â 16384    â
    â°âââââââââââââââ´âââââââââââ´ââââââââââ´ââââââ´âââââââââââ¯
    

* * *

## Use CasesÂ¶

### 1\. List and Inspect ResourcesÂ¶
    
    
    # List all VMs
    enlight vms list
    
    # Get a specific VM
    enlight vms get vm-123-abc
    
    # List compute nodes
    enlight compute list
    
    # List disks
    enlight disks list
    

### 2\. Create ResourcesÂ¶
    
    
    # Create a VM
    enlight vms create \
      --name web-server-01 \
      --vmm-id vmm-abc123 \
      --template-name ubuntu-22.04 \
      --min-cpu 2 \
      --max-cpu 4 \
      --min-ram 4096 \
      --max-ram 8192
    
    # Create a disk
    enlight disks create \
      --vm-guid vm-123-abc \
      --size 100 \
      --type ssd
    

### 3\. Update ResourcesÂ¶
    
    
    # Update VM CPU/RAM
    enlight vms update vm-123-abc \
      --max-cpu 8 \
      --max-ram 16384
    

### 4\. Delete ResourcesÂ¶
    
    
    enlight vms delete vm-123-abc
    enlight disks delete disk-xyz789
    

* * *

## Scripting ExamplesÂ¶

### Get all running VMs as JSONÂ¶
    
    
    enlight vms list --format json | jq '.[] | select(.status == "running")'
    

### Get all VM namesÂ¶
    
    
    enlight vms list --format json | jq -r '.[] | .name'
    

### Count total resourcesÂ¶
    
    
    enlight vms list --format json | jq '. | length'
    

### Create a VM and capture its IDÂ¶
    
    
    VM_ID=$(enlight vms create \
      --name prod-web-01 \
      --vmm-id vmm-abc123 \
      --template-name ubuntu-22.04 \
      --format json | jq -r '.vm_guid')
    echo "Created VM: $VM_ID"
    

### Stop all running VMsÂ¶
    
    
    enlight vms list --format json | \
      jq -r '.[] | select(.status == "running") | .vm_guid' | \
      while read guid; do
        echo "Stopping: $guid"
        enlight vms delete "$guid"
      done
    

### Batch VM creationÂ¶
    
    
    #!/bin/bash
    for i in {1..5}; do
      enlight vms create \
        --name "web-0$i" \
        --vmm-id vmm-abc123 \
        --template-name ubuntu-22.04 \
        --min-cpu 2 --max-cpu 4 \
        --min-ram 4096 --max-ram 8192
    done
    

### Check if resource exists before creatingÂ¶
    
    
    #!/bin/bash
    if ! enlight vms list --format json | jq -e '.[] | select(.name == "web-01")' > /dev/null; then
      echo "VM web-01 not found â creating..."
      enlight vms create --name web-01 --vmm-id vmm-abc123 --template-name ubuntu-22.04
    fi
    

### Export resource inventory to YAMLÂ¶
    
    
    enlight vms list --format yaml > vm-inventory.yaml
    enlight disks list --format yaml > disk-inventory.yaml
    enlight compute list --format yaml > compute-inventory.yaml
    

* * *

## CI/CD IntegrationÂ¶

### GitHub Actions â Automated provisioningÂ¶
    
    
    name: Provision VMs
    on:
      workflow_dispatch:
        inputs:
          vm_count:
            description: 'Number of VMs to create'
            default: '1'
    
    jobs:
      provision:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v3
    
          - name: Install CLI
            run: |
              pip install -e generated/eNlight/cli/
    
          - name: Configure CLI
            run: |
              # Single-spec CLI
              enlight config set host ${{ vars.ENLIGHT_API_URL }}
              enlight config set api_key ${{ secrets.ENLIGHT_API_KEY }}
              # Combined CLI (per-spec hosts)
              # enlight config set cloud_host ${{ vars.CLOUD_API_URL }}
              # enlight config set quota_host ${{ vars.QUOTA_API_URL }}
    
          - name: Create VMs
            run: |
              for i in $(seq 1 ${{ github.event.inputs.vm_count }}); do
                enlight vms create \
                  --name "ci-vm-$(date +%Y%m%d)-$i" \
                  --vmm-id ${{ vars.VMM_ID }} \
                  --template-name ubuntu-22.04 \
                  --min-cpu 2 --max-cpu 4 \
                  --min-ram 4096 --max-ram 8192
              done
    

### GitLab CI â Nightly cleanupÂ¶
    
    
    cleanup-stale-vms:
      schedule:
        - cron: '0 2 * * *'
      script:
        - pip install -e generated/eNlight/cli/
        - enlight config set host $ENLIGHT_API_URL
        - enlight config set api_key $ENLIGHT_API_KEY
        - |
          enlight vms list --format json | \
            jq -r '.[] | select(.name | startswith("ci-")) | .vm_guid' | \
            xargs -I{} enlight vms delete {}
    

* * *

## All Available Command GroupsÂ¶

The CLI generates one command group per OpenAPI tag. Common groups include:

Group | Description  
---|---  
`vms` | Virtual machine lifecycle  
`compute` | Compute node management  
`disks` | Disk management  
`gpu` | GPU host management  
`gpu-requests` | GPU allocation requests  
`networking` | Network interface management  
`storage` | Storage management  
`templates` | VM templates  
`vmm` | VMM (hypervisor manager) operations  
`vm-config` | VM configuration settings  
`backups` | VM backup operations  
  
Run `enlight --help` after install to see the full list for your spec.

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`CLI not configured` | Config file missing | Run `enlight config init`  
`Connection refused` | Wrong API host | Check with `enlight config show`, update with `enlight config set host URL`  
`401 Unauthorized` | Invalid or expired API key | `enlight config set api_key NEW_KEY`  
`Unknown error` / request hangs | API endpoint slow or timing out | `enlight config set timeout 120`  
`Module not found` | Install incomplete | Re-run `pip install -e .` in the cli directory  
Command group missing | Endpoint tag excluded in config | Check `exclude:` block in `generator-config.yaml`  
JSON parse error | API returned non-JSON | Check API host URL is correct (no trailing slash issues)  
Combined CLI hits wrong backend | Config has stale `host` key | Run `enlight config init` again to write per-spec `*_host` keys  
Combined CLI â one spec unreachable | That spec's backend is down | `enlight config set <spec>_host http://new-url` to point to the new address  
  
* * *

## See AlsoÂ¶

  * [Interactive Terminal Guide](https://docs.enlightcloud.com/latest/Terraform/cli-tool/03-interactive-terminal.md) â REPL for live API exploration
  * [Python SDK Guide](https://docs.enlightcloud.com/latest/Terraform/cli-tool/04-python-sdk.md) â embed eNlight calls in Python scripts


