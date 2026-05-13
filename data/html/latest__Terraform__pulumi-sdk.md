---
source_url: "https://docs.enlightcloud.com/latest/Terraform/pulumi-sdk/"
title: "Pulumi SDK â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:48.436605+00:00"
---

# Pulumi SDK â Client Usage GuideÂ¶

The generated Pulumi SDK produces **three language-specific Pulumi packages** â TypeScript, Python, and Go â each providing `CustomResource` classes for every eNlight resource. Use Pulumi stacks to declare, provision, and manage eNlight infrastructure with full state tracking.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Pulumi CLI | >= 3.0  
eNlight API access | API key or bearer token  
Language runtime | Node.js >= 16 (TS), Python >= 3.8, or Go >= 1.18  
  
Install Pulumi CLI:
    
    
    curl -fsSL https://get.pulumi.com | sh
    

* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/pulumi-sdk/
    âââ typescript/
    â   âââ src/
    â   â   âââ Vms.ts             â pulumi.CustomResource for VMs
    â   â   âââ Compute.ts
    â   â   âââ Disks.ts
    â   â   âââ index.ts
    â   âââ package.json
    â
    âââ python/
    â   âââ pulumi_enlight/
    â   â   âââ vms.py             â pulumi.CustomResource for VMs
    â   â   âââ compute.py
    â   â   âââ disks.py
    â   â   âââ __init__.py
    â   âââ setup.py
    â
    âââ go/
        âââ vms.go                 â Go struct + constructor per resource
        âââ compute.go
        âââ disks.go
        âââ go.mod
    

* * *

## TypeScript UsageÂ¶

### Step 1 â Create a Pulumi ProjectÂ¶
    
    
    mkdir my-enlight-stack && cd my-enlight-stack
    pulumi new typescript
    

### Step 2 â Install the SDKÂ¶
    
    
    npm install /path/to/generated/eNlight/pulumi-sdk/typescript
    

Or add to `package.json`:
    
    
    {
      "dependencies": {
        "@your-org/pulumi-enlight": "file:../generated/eNlight/pulumi-sdk/typescript"
      }
    }
    

### Step 3 â Write a Pulumi StackÂ¶
    
    
    // index.ts
    import * as pulumi from '@pulumi/pulumi';
    import * as enlight from '@your-org/pulumi-enlight';
    
    const config = new pulumi.Config();
    const apiUrl = config.require('apiUrl');
    const apiKey = config.requireSecret('apiKey');
    
    // Declare a VM
    const webServer = new enlight.Vms('web-server-01', {
      name: 'web-server-01',
      vmm_id: 'vmm-abc123',
      template_name: 'ubuntu-22.04',
      min_cpu: 2,
      max_cpu: 4,
      min_ram: 4096,
      max_ram: 8192,
    }, { provider: new enlight.Provider({ apiUrl, apiKey }) });
    
    // Declare a disk for the VM
    const dataDisk = new enlight.Disks('data-disk', {
      vm_guid: webServer.vmGuid,
      size: 100,
      type: 'ssd',
    });
    
    // Export outputs
    export const vmGuid = webServer.vmGuid;
    export const vmName = webServer.name;
    

### Step 4 â DeployÂ¶
    
    
    pulumi config set apiUrl https://api.example.com
    pulumi config set --secret apiKey your-api-key
    
    pulumi up
    pulumi stack output vmGuid
    pulumi destroy   # tear down
    

* * *

## Python UsageÂ¶

### Step 1 â Create a Pulumi ProjectÂ¶
    
    
    mkdir my-enlight-stack && cd my-enlight-stack
    pulumi new python
    

### Step 2 â Install the SDKÂ¶
    
    
    pip install /path/to/generated/eNlight/pulumi-sdk/python
    # or
    pip install -e ../generated/eNlight/pulumi-sdk/python
    

### Step 3 â Write a Pulumi StackÂ¶
    
    
    # __main__.py
    import pulumi
    import pulumi_enlight as enlight
    
    config = pulumi.Config()
    api_url = config.require("apiUrl")
    api_key = config.require_secret("apiKey")
    
    provider = enlight.Provider("enlight-provider", api_url=api_url, api_key=api_key)
    
    # Declare a VM
    web_server = enlight.Vms(
        "web-server-01",
        name="web-server-01",
        vmm_id="vmm-abc123",
        template_name="ubuntu-22.04",
        min_cpu=2,
        max_cpu=4,
        min_ram=4096,
        max_ram=8192,
        opts=pulumi.ResourceOptions(provider=provider),
    )
    
    # Declare a compute node
    node = enlight.Compute(
        "cluster-node-01",
        name="cluster-node-01",
        vmm_id="vmm-abc123",
        populated_threshold=80,
        opts=pulumi.ResourceOptions(provider=provider),
    )
    
    # Export
    pulumi.export("vm_guid", web_server.vm_guid)
    pulumi.export("node_id", node.id)
    

### Step 4 â DeployÂ¶
    
    
    pulumi config set apiUrl https://api.example.com
    pulumi config set --secret apiKey your-api-key
    
    pulumi up
    pulumi destroy
    

* * *

## Go UsageÂ¶

### Step 1 â Create a Pulumi ProjectÂ¶
    
    
    mkdir my-enlight-stack && cd my-enlight-stack
    pulumi new go
    

### Step 2 â Add the ModuleÂ¶

In `go.mod`:
    
    
    require github.com/your-org/pulumi-enlight v0.1.0
    
    replace github.com/your-org/pulumi-enlight => ../generated/eNlight/pulumi-sdk/go
    
    
    
    go mod tidy
    

### Step 3 â Write a Pulumi StackÂ¶
    
    
    // main.go
    package main
    
    import (
        enlight "github.com/your-org/pulumi-enlight"
        "github.com/pulumi/pulumi/sdk/v3/go/pulumi"
        "github.com/pulumi/pulumi/sdk/v3/go/pulumi/config"
    )
    
    func main() {
        pulumi.Run(func(ctx *pulumi.Context) error {
            cfg := config.New(ctx, "")
            apiUrl := cfg.Require("apiUrl")
            apiKey := cfg.RequireSecret("apiKey")
    
            provider, _ := enlight.NewProvider(ctx, "provider", &enlight.ProviderArgs{
                ApiUrl: pulumi.String(apiUrl),
                ApiKey: apiKey,
            })
    
            vm, err := enlight.NewVms(ctx, "web-server-01", &enlight.VmsArgs{
                Name:         pulumi.String("web-server-01"),
                VmmId:        pulumi.String("vmm-abc123"),
                TemplateName: pulumi.String("ubuntu-22.04"),
                MinCpu:       pulumi.Int(2),
                MaxCpu:       pulumi.Int(4),
                MinRam:       pulumi.Int(4096),
                MaxRam:       pulumi.Int(8192),
            }, pulumi.Provider(provider))
            if err != nil {
                return err
            }
    
            ctx.Export("vmGuid", vm.VmGuid)
            return nil
        })
    }
    

* * *

## Multi-Resource Stack Example (Python)Â¶
    
    
    # __main__.py
    import pulumi
    import pulumi_enlight as enlight
    
    provider = enlight.Provider("provider",
        api_url=pulumi.Config().require("apiUrl"),
        api_key=pulumi.Config().require_secret("apiKey"),
    )
    
    opts = pulumi.ResourceOptions(provider=provider)
    
    # Web tier
    web_vms = [
        enlight.Vms(f"web-{i}", name=f"web-{i:02d}",
            vmm_id="vmm-abc123", template_name="ubuntu-22.04",
            min_cpu=2, max_cpu=4, min_ram=4096, max_ram=8192,
            opts=opts)
        for i in range(1, 4)
    ]
    
    # Database tier
    db_vm = enlight.Vms("db-primary", name="db-primary",
        vmm_id="vmm-abc123", template_name="ubuntu-22.04",
        min_cpu=8, max_cpu=16, min_ram=16384, max_ram=32768,
        opts=opts)
    
    # Database disk
    db_disk = enlight.Disks("db-data",
        vm_guid=db_vm.vm_guid,
        size=500, type="ssd",
        opts=opts)
    
    pulumi.export("web_vm_guids", [v.vm_guid for v in web_vms])
    pulumi.export("db_vm_guid", db_vm.vm_guid)
    

* * *

## CI/CD IntegrationÂ¶

### GitHub ActionsÂ¶
    
    
    name: Pulumi Up
    on:
      push:
        branches: [main]
    
    jobs:
      deploy:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v3
    
          - uses: pulumi/actions@v4
            with:
              command: up
              stack-name: prod
              work-dir: infrastructure/
            env:
              PULUMI_ACCESS_TOKEN: ${{ secrets.PULUMI_ACCESS_TOKEN }}
              ENLIGHT_API_URL: ${{ vars.ENLIGHT_API_URL }}
              ENLIGHT_API_KEY: ${{ secrets.ENLIGHT_API_KEY }}
    

* * *

## Pulumi State ManagementÂ¶

Pulumi tracks resource state. All three languages use the same Pulumi state backend:
    
    
    # Use Pulumi Cloud (default)
    pulumi login
    
    # Use local state
    pulumi login --local
    
    # Use S3/GCS/Azure Blob
    pulumi login s3://my-state-bucket
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`resource already exists` | Pulumi state out of sync | Run `pulumi refresh`  
`401 Unauthorized` | Bad API key | `pulumi config set --secret apiKey NEW_KEY`  
`module not found` | SDK path wrong | Check `package.json`/`go.mod`/`setup.py` path  
`pulumi: command not found` | Pulumi not installed | Run `curl -fsSL https://get.pulumi.com | sh`  
Drift after manual change | Resource changed outside Pulumi | Run `pulumi refresh` then `pulumi up`  
  
* * *

## See AlsoÂ¶

  * [Terraform Provider Guide](https://docs.enlightcloud.com/latest/Terraform/pulumi-sdk/01-terraform-provider.md) â alternative IaC using Terraform HCL
  * [CloudFormation Engine Guide](https://docs.enlightcloud.com/latest/Terraform/pulumi-sdk/11-cloudformation-engine.md) â CF-style declarative templates
  * [Drift Detection Guide](https://docs.enlightcloud.com/latest/Terraform/pulumi-sdk/12-drift-detection.md) â detect when live state diverges


