---
source_url: "https://docs.enlightcloud.com/latest/Terraform/cloudformation-engine/"
title: "CloudFormation Engine â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:51.112135+00:00"
---

# CloudFormation Engine â Client Usage GuideÂ¶

The generated CloudFormation Engine is a **Python-based declarative stack tool** for eNlight. Write YAML templates declaring eNlight resources; the engine handles create, update, and delete operations against the live API. No Terraform or Go required.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Python | >= 3.8  
pip | any  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/cloudformation-engine/
    âââ enlight_cfn/
    â   âââ __init__.py
    â   âââ engine.py          â stack lifecycle (create, describe, delete)
    â   âââ cli.py             â enlight-cfn CLI entry point
    â   âââ intrinsics.py      â !Ref, !GetAtt, !Sub, !If resolvers
    â   âââ resources/         â one handler module per API tag
    â       âââ vms.py
    â       âââ compute.py
    â       âââ disks.py
    â       âââ ...
    âââ setup.py
    âââ examples/
    â   âââ basic-stack.yaml
    â   âââ complete-stack.yaml
    âââ README.md
    

* * *

## Step 1 â InstallÂ¶
    
    
    cd generated/<spec-name>/cloudformation-engine
    pip install -e .
    

This installs the `enlight-cfn` command.

* * *

## Step 2 â Write a Stack TemplateÂ¶

Create a YAML template declaring your resources:
    
    
    # my-stack.yaml
    eNlightTemplateFormatVersion: "enlight-2024"
    
    Parameters:
      VmmId:
        Type: String
        Description: "The VMM (hypervisor manager) ID"
      ApiUrl:
        Type: String
        Default: "https://api.example.com"
    
    Resources:
    
      WebServer:
        Type: Enlight::Vms::Vms
        Properties:
          name: "web-server-01"
          vmm_id: !Ref VmmId
          template_name: "ubuntu-22.04"
          min_cpu: 2
          max_cpu: 4
          min_ram: 4096
          max_ram: 8192
    
      DataDisk:
        Type: Enlight::Disks::Disks
        Properties:
          vm_guid: !GetAtt WebServer.vm_guid
          size: 100
          type: ssd
    
      DatabaseServer:
        Type: Enlight::Vms::Vms
        Properties:
          name: "db-server-01"
          vmm_id: !Ref VmmId
          template_name: "ubuntu-22.04"
          min_cpu: 8
          max_cpu: 16
          min_ram: 16384
          max_ram: 32768
    
    Outputs:
      WebServerGuid:
        Description: "GUID of the web server VM"
        Value: !GetAtt WebServer.vm_guid
      DatabaseServerGuid:
        Description: "GUID of the database VM"
        Value: !GetAtt DatabaseServer.vm_guid
    

* * *

## Step 3 â Deploy the StackÂ¶

### Create StackÂ¶
    
    
    enlight-cfn create-stack \
      --template my-stack.yaml \
      --api-url https://api.example.com \
      --api-key your-api-key \
      --parameter VmmId=vmm-abc123 \
      --timeout 120
    

Output:
    
    
    Creating stack from my-stack.yaml...
      â WebServer        (Enlight::Vms::Vms)       â vm-guid-001
      â DataDisk         (Enlight::Disks::Disks)    â disk-guid-002
      â DatabaseServer   (Enlight::Vms::Vms)        â vm-guid-003
    
    Stack created successfully.
    Outputs:
      WebServerGuid   = vm-guid-001
      DatabaseServerGuid = vm-guid-003
    

### Describe StackÂ¶
    
    
    enlight-cfn describe-stack --template my-stack.yaml \
      --api-url https://api.example.com \
      --api-key your-api-key
    

### Update StackÂ¶

Edit `my-stack.yaml` then re-run:
    
    
    enlight-cfn update-stack \
      --template my-stack.yaml \
      --api-url https://api.example.com \
      --api-key your-api-key \
      --parameter VmmId=vmm-abc123
    

### Delete StackÂ¶
    
    
    enlight-cfn delete-stack --template my-stack.yaml \
      --api-url https://api.example.com \
      --api-key your-api-key
    

* * *

## Template Intrinsic FunctionsÂ¶

The engine supports CloudFormation-style intrinsic functions:

### `!Ref` â Reference a parameter or resource IDÂ¶
    
    
    vmm_id: !Ref VmmId          # resolves to the VmmId parameter value
    

### `!GetAtt` â Get an attribute from a created resourceÂ¶
    
    
    vm_guid: !GetAtt WebServer.vm_guid   # resolves to the vm_guid returned by the API
    

### `!Sub` â String substitutionÂ¶
    
    
    name: !Sub "server-${Environment}-01"   # resolves to e.g. "server-prod-01"
    

### `!If` â Conditional valueÂ¶
    
    
    min_cpu: !If [IsProd, 4, 2]    # 4 if IsProd condition true, else 2
    

* * *

## Template Structure ReferenceÂ¶
    
    
    eNlightTemplateFormatVersion: "enlight-2024"   # required header
    
    Parameters:                    # input variables
      ParamName:
        Type: String | Number
        Default: "value"           # optional
        Description: "..."
    
    Conditions:                    # boolean conditions
      IsProd: !Equals [!Ref Env, "prod"]
    
    Resources:                     # required â declares infrastructure
      LogicalName:                 # unique name within this template
        Type: Enlight::<Tag>::<Resource>
        Properties:
          field_name: value
          other_field: !Ref ParamName
    
    Outputs:                       # values to display after stack creation
      OutputName:
        Description: "..."
        Value: !GetAtt LogicalName.field_name
    

### Resource TypesÂ¶

Resource types follow the pattern `Enlight::<Tag>::<Resource>`. Examples:

Type | Description  
---|---  
`Enlight::Vms::Vms` | Virtual machine  
`Enlight::Disks::Disks` | Disk  
`Enlight::Compute::Compute` | Compute node  
`Enlight::GpuRequests::GpuRequests` | GPU request  
`Enlight::Networking::Networking` | Network interface  
`Enlight::Vmm::Vmm` | VMM / hypervisor manager  
  
Run `enlight-cfn list-types` to see all available resource types for your spec.

* * *

## Use CasesÂ¶

### 1\. Development Environment StackÂ¶
    
    
    # dev-env.yaml
    eNlightTemplateFormatVersion: "enlight-2024"
    Parameters:
      VmmId: { Type: String }
      DevName: { Type: String, Default: "dev" }
    
    Resources:
      DevVM:
        Type: Enlight::Vms::Vms
        Properties:
          name: !Sub "${DevName}-workstation"
          vmm_id: !Ref VmmId
          template_name: ubuntu-22.04
          min_cpu: 4
          max_cpu: 8
          min_ram: 8192
          max_ram: 16384
    
      DevDisk:
        Type: Enlight::Disks::Disks
        Properties:
          vm_guid: !GetAtt DevVM.vm_guid
          size: 200
          type: ssd
    
    Outputs:
      VMGUID: { Value: !GetAtt DevVM.vm_guid }
    
    
    
    enlight-cfn create-stack --template dev-env.yaml \
      --api-url https://api.example.com \
      --api-key $API_KEY \
      --parameter VmmId=vmm-abc123 \
      --parameter DevName=alice
    

### 2\. Production Web TierÂ¶
    
    
    # web-tier.yaml
    eNlightTemplateFormatVersion: "enlight-2024"
    Parameters:
      VmmId: { Type: String }
      NodeCount: { Type: Number, Default: 3 }
    
    Resources:
      WebNode1:
        Type: Enlight::Vms::Vms
        Properties:
          name: web-node-01
          vmm_id: !Ref VmmId
          template_name: ubuntu-22.04
          min_cpu: 4
          max_cpu: 8
          min_ram: 8192
          max_ram: 16384
    
      WebNode2:
        Type: Enlight::Vms::Vms
        Properties:
          name: web-node-02
          vmm_id: !Ref VmmId
          template_name: ubuntu-22.04
          min_cpu: 4
          max_cpu: 8
          min_ram: 8192
          max_ram: 16384
    

### 3\. Ephemeral CI EnvironmentÂ¶
    
    
    #!/bin/bash
    # ci-provision.sh â create stack, run tests, destroy
    
    enlight-cfn create-stack \
      --template ci-env.yaml \
      --api-url $ENLIGHT_API_URL \
      --api-key $ENLIGHT_API_KEY \
      --parameter VmmId=$VMM_ID
    
    # run tests...
    pytest tests/integration/
    
    enlight-cfn delete-stack \
      --template ci-env.yaml \
      --api-url $ENLIGHT_API_URL \
      --api-key $ENLIGHT_API_KEY
    

* * *

## CI/CD IntegrationÂ¶

### GitHub ActionsÂ¶
    
    
    name: Deploy Stack
    on:
      push:
        branches: [main]
    
    jobs:
      deploy:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v3
    
          - name: Install engine
            run: pip install -e generated/eNlight/cloudformation-engine/
    
          - name: Deploy stack
            run: |
              enlight-cfn create-stack \
                --template infrastructure/prod-stack.yaml \
                --api-url ${{ vars.ENLIGHT_API_URL }} \
                --api-key ${{ secrets.ENLIGHT_API_KEY }} \
                --parameter VmmId=${{ vars.VMM_ID }}
    

* * *

## Differences vs AWS CloudFormationÂ¶

The eNlight engine uses a **similar template structure** to AWS CloudFormation, but targets the eNlight API exclusively. AWS is not involved in any way.

Feature | eNlight CF Engine | AWS CloudFormation  
---|---|---  
Target | eNlight API | AWS services  
State storage | Local YAML sidecar file | AWS CloudFormation service  
Rollback | Manual (`delete-stack`) | Automatic  
Change sets | Not supported | Supported  
Intrinsics | `!Ref`, `!GetAtt`, `!Sub`, `!If` | Full intrinsic set  
Template key | `eNlightTemplateFormatVersion` | `AWSTemplateFormatVersion`  
  
* * *

## Request TimeoutÂ¶

All commands accept a `--timeout` flag (default: **120 seconds**). Increase it when creating or deleting resources that take longer to provision:
    
    
    enlight-cfn create-stack \
      --template my-stack.yaml \
      --api-url https://api.example.com \
      --api-key your-api-key \
      --timeout 300
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`Unknown resource type` | Type not in spec | Run `enlight-cfn list-types` to see available types  
`!GetAtt failed` | Wrong attribute name | Check the attribute name against the API response schema  
`401 Unauthorized` | Bad API key | Check `--api-key` value  
`Parameter not provided` | Missing required param | Add `--parameter Name=Value`  
Request timed out | API slow or resource taking long to provision | Add `--timeout 300` (or higher)  
Stack partially created | Resource creation failed mid-run | Manually delete created resources then fix template  
  
* * *

## See AlsoÂ¶

  * [Terraform Provider Guide](https://docs.enlightcloud.com/latest/Terraform/cloudformation-engine/01-terraform-provider.md) â HCL-based IaC with full state management
  * [Pulumi SDK Guide](https://docs.enlightcloud.com/latest/Terraform/cloudformation-engine/10-pulumi-sdk.md) â code-based IaC in TypeScript/Python/Go
  * [Drift Detection Guide](https://docs.enlightcloud.com/latest/Terraform/cloudformation-engine/12-drift-detection.md) â check if deployed resources match declared state


