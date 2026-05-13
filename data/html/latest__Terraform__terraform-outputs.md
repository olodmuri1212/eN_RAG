---
source_url: "https://docs.enlightcloud.com/latest/Terraform/terraform-outputs/"
title: "Terraform Outputs â How to Use Data Source ResultsÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:34.043882+00:00"
---

# Terraform Outputs â How to Use Data Source ResultsÂ¶

Every generated data source exposes a `results` attribute â a list of objects returned by the eNlight API. This guide shows how to declare outputs, filter them, and pass them to other resources.

* * *

## What `results` ContainsÂ¶

When you query a data source, the provider populates `results` as:
    
    
    list(map(string))
    

Each element is a flat string map representing one API object. Nested fields are JSON-serialised into a single string value.

Example â a single VM object in `results`:
    
    
    {
      vm_guid   = "abc-123"
      name      = "web-server-01"
      status    = "running"
      min_cpu   = "2"
      max_cpu   = "4"
      min_ram   = "4096"
      ip        = "10.0.1.10"
    }
    

> All values are strings (even numbers and booleans), because Terraform's `TypeMap` only supports `string` element types.

* * *

## Basic Output â Full Result ListÂ¶
    
    
    data "cloud_vms" "all" {}
    
    output "all_vms" {
      description = "All VMs returned by the API"
      value       = data.cloud_vms.all.results
    }
    

Running `terraform output`:
    
    
    all_vms = [
      {
        vm_guid = "abc-123"
        name    = "web-server-01"
        status  = "running"
        ...
      },
      ...
    ]
    

* * *

## Generic Response MetadataÂ¶

Generated examples can also expose a generic response object for each resource or data source, for example:
    
    
    output "vms_post_response" {
      value = {
        status           = cloud_vms.vms_post.response_status
        error_code       = cloud_vms.vms_post.response_error_code
        message          = cloud_vms.vms_post.response_message
        http_status_code = cloud_vms.vms_post.http_status_code
        body             = cloud_vms.vms_post.response_body
      }
    }
    

Typical eNlight envelope:
    
    
    {
      "status": "error",
      "error_code": 101,
      "message": "Error: can only concatenate str (not \"int\") to str"
    }
    

These fields are most useful for successful reads/applies and for APIs that return a standard envelope. Terraform still stops immediately on provider errors, so a failed `apply` cannot produce a new output block after the failure.

* * *

## Output â Count of ResultsÂ¶
    
    
    data "cloud_vms" "all" {}
    
    output "vm_count" {
      description = "Total number of VMs"
      value       = length(data.cloud_vms.all.results)
    }
    

* * *

## Output â A Single Field from All ResultsÂ¶

Use `[*]` (splat) to extract one field across all items:
    
    
    data "cloud_vms" "all" {}
    
    output "vm_names" {
      description = "Names of all VMs"
      value       = data.cloud_vms.all.results[*]["name"]
    }
    

Output:
    
    
    vm_names = ["web-server-01", "db-server-02", "cache-01"]
    

* * *

## Output â Specific Item by IndexÂ¶
    
    
    data "cloud_vms" "all" {}
    
    output "first_vm" {
      description = "First VM in the list"
      value       = data.cloud_vms.all.results[0]
    }
    
    output "first_vm_id" {
      description = "GUID of the first VM"
      value       = data.cloud_vms.all.results[0]["vm_guid"]
    }
    

* * *

## Filtering Results with `for` ExpressionsÂ¶

### Filter by statusÂ¶
    
    
    data "cloud_vms" "all" {}
    
    output "running_vms" {
      description = "Only running VMs"
      value = [
        for vm in data.cloud_vms.all.results : vm
        if vm["status"] == "running"
      ]
    }
    

### Extract specific fields onlyÂ¶
    
    
    output "vm_summary" {
      description = "Name and IP of every VM"
      value = [
        for vm in data.cloud_vms.all.results : {
          name = vm["name"]
          ip   = vm["ip"]
        }
      ]
    }
    

### Build a lookup map keyed by IDÂ¶
    
    
    output "vms_by_guid" {
      description = "Map of vm_guid â VM object"
      value = {
        for vm in data.cloud_vms.all.results : vm["vm_guid"] => vm
      }
    }
    

* * *

## Using Data Source Results in ResourcesÂ¶

You can pass a field from a data source directly to a resource:
    
    
    data "cloud_vmm" "main" {}
    
    resource "cloud_vms" "new_vm" {
      vmm_id        = data.cloud_vmm.main.results[0]["vmm_id"]
      name          = "auto-provisioned"
      template_name = "ubuntu-22.04"
      min_cpu       = 2
      max_cpu       = 4
      min_ram       = 4096
      max_ram       = 8192
      # ... other required fields
    }
    

* * *

## Outputs â Templates ExampleÂ¶
    
    
    data "cloud_templates" "all" {
      type = "KVM"
    }
    
    output "template_names" {
      value = data.cloud_templates.all.results[*]["name"]
    }
    
    output "default_template" {
      value = [
        for t in data.cloud_templates.all.results : t
        if t["is_default"] == "true"
      ]
    }
    

* * *

## Outputs â Multiple Data Sources TogetherÂ¶
    
    
    data "cloud_vms"       "all" {}
    data "cloud_vmm"       "all" {}
    data "cloud_templates" "all" {}
    
    output "infrastructure_summary" {
      value = {
        vm_count       = length(data.cloud_vms.all.results)
        vmm_count      = length(data.cloud_vmm.all.results)
        template_count = length(data.cloud_templates.all.results)
      }
    }
    

* * *

## Sensitive OutputsÂ¶

Mark outputs containing credentials or IPs as sensitive so they are redacted in logs:
    
    
    data "cloud_vms" "all" {}
    
    output "vm_ips" {
      description = "IP addresses of all VMs"
      sensitive   = true
      value       = data.cloud_vms.all.results[*]["ip"]
    }
    

* * *

## outputs.tf â Recommended File LayoutÂ¶

Keep outputs in a dedicated `outputs.tf` file alongside `main.tf`:
    
    
    examples/vms/
    âââ main.tf          â data sources + resources
    âââ outputs.tf       â all output blocks
    âââ variables.tf     â input variables
    âââ terraform.tfvars â api_url, api_key values
    âââ dev.tfrc         â provider mirror config
    

**outputs.tf** :
    
    
    output "all_vms" {
      description = "Raw VM list from the API"
      value       = data.cloud_vms.all.results
    }
    
    output "running_vm_names" {
      description = "Names of running VMs only"
      value = [
        for vm in data.cloud_vms.all.results : vm["name"]
        if vm["status"] == "running"
      ]
    }
    
    output "vm_count" {
      description = "Total number of VMs"
      value       = length(data.cloud_vms.all.results)
    }
    

* * *

## Reading Outputs After ApplyÂ¶
    
    
    # Show all outputs
    terraform output
    
    # Show a specific output as JSON (useful for scripting)
    terraform output -json all_vms
    
    # Show raw value (no quotes)
    terraform output -raw first_vm_id
    
    # Pipe into jq for pretty-printing
    terraform output -json all_vms | jq '.[] | {name: .name, status: .status}'
    

* * *

## Passing Terraform Outputs to Other ToolsÂ¶

### Export to shell variableÂ¶
    
    
    VM_ID=$(terraform output -raw first_vm_id)
    curl -H "Authorization: Bearer $API_KEY" \
         "https://api.example.com/vms/$VM_ID"
    

### Export full list to JSON fileÂ¶
    
    
    terraform output -json all_vms > vms.json
    

* * *

## TroubleshootingÂ¶

Issue | Cause | Fix  
---|---|---  
`results` is empty list `[]` | API returned no data or empty body | Check filters / credentials  
Field value is `"null"` string | API returned `null` for that field | Use `try(vm["field"], "")` to default  
`Error: Unsupported attribute` on `results[0]["field"]` | Field name differs from API | Run `terraform output -json` to inspect actual keys  
Output shows `<sensitive>` | Output block has `sensitive = true` | Use `terraform output -json <name>` to reveal value  
All values are strings not numbers | `TypeMap` constraint in provider schema | Cast in HCL: `tonumber(vm["min_cpu"])`  
  
* * *

## Type Casting HelpersÂ¶

Because all `results` values are strings, use HCL built-ins when you need the real type:
    
    
    # String â number
    tonumber(vm["min_cpu"])
    
    # String â bool
    vm["is_default"] == "true"
    
    # String (JSON) â object (for nested fields)
    jsondecode(vm["metadata"])
    

* * *

## See AlsoÂ¶

  * [01 â Terraform Provider](https://docs.enlightcloud.com/latest/Terraform/terraform-outputs/01-terraform-provider.md) â setup and basic usage
  * [14 â Docker Workspace](https://docs.enlightcloud.com/latest/Terraform/terraform-outputs/14-terraform-docker-workspace.md) â run Terraform in Docker
  * [12 â Drift Detection](https://docs.enlightcloud.com/latest/Terraform/terraform-outputs/12-drift-detection.md) â compare live state with `.tfstate`


