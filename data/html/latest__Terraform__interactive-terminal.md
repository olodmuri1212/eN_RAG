---
source_url: "https://docs.enlightcloud.com/latest/Terraform/interactive-terminal/"
title: "Interactive Terminal â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:36.381132+00:00"
---

# Interactive Terminal â Client Usage GuideÂ¶

The generated Interactive Terminal is a **REPL shell** (Read-Eval-Print Loop) that gives you a live, conversational interface to the eNlight API. No scripting needed â type commands, see results, iterate. Ideal for API exploration, debugging, and ad-hoc queries.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Python | >= 3.8  
pip | any  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/interactive-terminal/
    âââ terminal.py      â the REPL shell
    âââ requirements.txt
    âââ README.md
    

* * *

## Step 1 â Install DependenciesÂ¶
    
    
    cd generated/<spec-name>/interactive-terminal
    pip install -r requirements.txt
    

* * *

## Step 2 â LaunchÂ¶
    
    
    python terminal.py
    

You will see the shell prompt:
    
    
    eNlight Interactive Terminal
    Type 'help' for available commands, 'exit' to quit
    (enlight) _
    

* * *

## Step 3 â ConfigureÂ¶

The terminal automatically loads `~/.enlight/config.yaml` on startup (the same file used by the CLI). You can create or update it with the CLI:
    
    
    enlight config init --host https://api.example.com --bearer-token YOUR_TOKEN --timeout 60
    # or update a single value:
    enlight config set timeout 120   # increase for slow API endpoints
    enlight config set host https://api.example.com
    

Or set credentials from inside the shell at runtime:
    
    
    (enlight) config https://api.example.com your-api-key
    

For bearer token authentication:
    
    
    (enlight) config https://api.example.com "" your-jwt-token
    

Test the connection:
    
    
    (enlight) ping
    â Connected to https://api.example.com
    

> **Timeout:** The terminal respects the `timeout` value from `~/.enlight/config.yaml` (default: 30 s). For APIs that are slow to respond, set a higher value before launching: `enlight config set timeout 120`

* * *

## Built-in CommandsÂ¶

### Generic HTTP CommandsÂ¶

These work against any endpoint in the spec:

Command | Description  
---|---  
`get <path>` | HTTP GET  
`post <path> <json>` | HTTP POST with JSON body  
`put <path> <json>` | HTTP PUT with JSON body  
`delete <path>` | HTTP DELETE  
`patch <path> <json>` | HTTP PATCH with JSON body  
  
### Resource-Specific CommandsÂ¶

The terminal generates dedicated commands per API tag:

Command | Description  
---|---  
`vm_list` | List all virtual machines  
`vm_get <guid>` | Get a specific VM  
`vm_create <json>` | Create a VM  
`vm_action <guid> <action>` | Perform VM lifecycle action  
`compute_list` | List compute nodes  
`disk_list` | List disks  
`gpu_list` | List GPU hosts  
  
### Utility CommandsÂ¶

Command | Description  
---|---  
`help` | Show all available commands  
`config <url> <key>` | Set API connection  
`ping` | Test API connectivity  
`history` | Show command history  
`clear` | Clear the screen  
`exit` / `quit` | Exit the terminal  
  
* * *

## Use CasesÂ¶

### 1\. Explore the API InteractivelyÂ¶
    
    
    (enlight) help
    (enlight) vm_list
    (enlight) get /vms
    (enlight) get /compute
    

### 2\. Inspect a Specific VMÂ¶
    
    
    (enlight) vm_get vm-123-abc
    {
      "vm_guid": "vm-123-abc",
      "name": "web-server-01",
      "status": "running",
      "cpu": 4,
      "ram": 8192
    }
    

### 3\. Create a ResourceÂ¶
    
    
    (enlight) vm_create {"name": "test-vm", "vmm_id": "vmm-abc123", "template_name": "ubuntu-22.04", "min_cpu": 2, "max_cpu": 4, "min_ram": 4096, "max_ram": 8192}
    

### 4\. Run Generic API CallsÂ¶
    
    
    (enlight) get /vms
    (enlight) get /vms/vm-123-abc
    (enlight) post /vms {"name": "new-vm", "vmm_id": "vmm-abc123"}
    (enlight) delete /vms/vm-123-abc
    

### 5\. Debug an EndpointÂ¶
    
    
    (enlight) get /vmm
    (enlight) get /gpu
    (enlight) get /disks
    (enlight) get /networking
    

### 6\. VM Lifecycle ActionsÂ¶
    
    
    (enlight) vm_action vm-123-abc start
    (enlight) vm_action vm-123-abc stop
    (enlight) vm_action vm-123-abc restart
    

* * *

## Session Workflow ExampleÂ¶

A typical exploration session:
    
    
    $ python terminal.py
    
    (enlight) config https://api.example.com my-api-key-here
    â Configuration saved
    
    (enlight) ping
    â Connected to https://api.example.com
    
    (enlight) vm_list
    ââââââââââââââââ¬âââââââââââââââ¬ââââââââââ
    â VM GUID      â Name         â Status  â
    ââââââââââââââââ¼âââââââââââââââ¼ââââââââââ¤
    â vm-001-abc   â web-server   â running â
    â vm-002-def   â db-server    â stopped â
    ââââââââââââââââ´âââââââââââââââ´ââââââââââ
    
    (enlight) vm_get vm-001-abc
    {
      "vm_guid": "vm-001-abc",
      "name": "web-server",
      "status": "running",
      "vmm_id": "vmm-xyz",
      "min_cpu": 2,
      "max_cpu": 4,
      "min_ram": 4096,
      "max_ram": 8192
    }
    
    (enlight) get /compute
    [...]
    
    (enlight) exit
    

* * *

## Differences vs CLI ToolÂ¶

Feature | Interactive Terminal | CLI Tool  
---|---|---  
Use case | Exploration, debugging | Scripting, automation  
Interface | REPL shell | One command per invocation  
Scripting | Not ideal | Excellent (pipe + jq)  
History | In-session | No  
Output | Formatted display | `--format table/json/yaml`  
Installation | `python terminal.py` | `pip install -e .` â `enlight`  
  
Use the **Interactive Terminal** when you want to explore the API live.  
Use the **CLI Tool** when you want to script and automate.

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`Connection refused` | Wrong API host | Run `config https://correct-host.com YOUR_KEY`  
`401 Unauthorized` | Bad API key | Re-run `config <url> <new-key>`  
Request hangs / no response | API endpoint timing out | Exit terminal, run `enlight config set timeout 120`, relaunch  
`Command not found` | Typo or unsupported endpoint | Run `help` to see available commands  
Python import error | Dependencies not installed | Run `pip install -r requirements.txt`  
  
* * *

## See AlsoÂ¶

  * [CLI Tool Guide](https://docs.enlightcloud.com/latest/Terraform/interactive-terminal/02-cli-tool.md) â for scripting and automation
  * [Python SDK Guide](https://docs.enlightcloud.com/latest/Terraform/interactive-terminal/04-python-sdk.md) â for embedding API calls in Python applications


