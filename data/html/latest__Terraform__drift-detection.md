---
source_url: "https://docs.enlightcloud.com/latest/Terraform/drift-detection/"
title: "Drift Detection Agent â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:32.754314+00:00"
---

# Drift Detection Agent â Client Usage GuideÂ¶

The Drift Detection Agent is a **Go binary** that compares your Terraform state file (`.tfstate`) against the live eNlight API, flagging any resources that have drifted â changed outside of Terraform control.

**Use it to answer:** "Does what Terraform thinks exist actually match what's running in production?"

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Go | >= 1.21 (to build)  
Terraform state file | `terraform.tfstate`  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶

Drift detection is generated **inside the Terraform provider directory** :
    
    
    generated/<spec-name>/terraform-provider/drift-detector/
    âââ main.go                      â CLI binary with --state-file, --format, --resource-type
    âââ go.mod
    âââ drift/
    â   âââ types.go                 â DriftResult, DriftStatus, CheckFunc types
    â   âââ check_vms.go             â compares declared vs live VM state
    â   âââ check_compute.go
    â   âââ check_disks.go
    â   âââ check_gpu.go
    â   âââ ... (one per resource tag)
    âââ run-drift-check.sh           â shell wrapper reading env vars
    âââ drift-examples/
    â   âââ example-drift-report.yaml
    âââ README.md
    

> For the combined (`enlight`) provider, output is at `generated/enlight/terraform-provider/drift-detector/`.

* * *

## Step 1 â BuildÂ¶
    
    
    cd generated/<spec-name>/terraform-provider/drift-detector
    go mod tidy
    go build -o drift-detector .
    

This produces the `drift-detector` binary.

* * *

## Step 2 â Run a Drift CheckÂ¶

### Basic usage (checks all resources in default `terraform.tfstate`)Â¶
    
    
    ./drift-detector \
      --api-url https://api.example.com \
      --api-key your-api-key
    

### Specify a state fileÂ¶
    
    
    ./drift-detector \
      --state-file /path/to/terraform.tfstate \
      --api-url https://api.example.com \
      --api-key your-api-key
    

### Using environment variablesÂ¶
    
    
    export ENLIGHT_API_URL="https://api.example.com"
    export ENLIGHT_API_KEY="your-api-key"
    
    ./drift-detector --state-file terraform.tfstate
    # or use the shell wrapper:
    ./run-drift-check.sh
    

* * *

## Output FormatsÂ¶

### Table (default) â human-readable summaryÂ¶
    
    
    ./drift-detector --format table
    
    
    
    âââââââââââââââââââââââ¬âââââââââââââââââââââââââââ¬âââââââââââ¬âââââââââââââââââââââââââââââââââ
    â Resource Type       â Resource ID              â Status   â Drifted Fields                 â
    âââââââââââââââââââââââ¼âââââââââââââââââââââââââââ¼âââââââââââ¼âââââââââââââââââââââââââââââââââ¤
    â enlight_vms         â vm-001-abc               â MATCH    â                                â
    â enlight_vms         â vm-002-def               â DRIFTED  â max_cpu: 4â8, status: runningâstopped â
    â enlight_compute     â node-001-xyz             â MATCH    â                                â
    â enlight_disks       â disk-003-ghi             â MISSING  â resource not found in live API â
    âââââââââââââââââââââââ´âââââââââââââââââââââââââââ´âââââââââââ´âââââââââââââââââââââââââââââââââ
    
    Summary: 4 resources checked
      â MATCH   : 2
      â DRIFTED : 1
      â MISSING : 1
    

### JSON â for scripting and alertingÂ¶
    
    
    ./drift-detector --format json | jq .
    
    
    
    [
      {
        "resource_type": "enlight_vms",
        "resource_id": "vm-001-abc",
        "status": "MATCH",
        "drifted_fields": []
      },
      {
        "resource_type": "enlight_vms",
        "resource_id": "vm-002-def",
        "status": "DRIFTED",
        "drifted_fields": [
          {"field": "max_cpu", "declared": "4", "live": "8"},
          {"field": "status", "declared": "running", "live": "stopped"}
        ]
      }
    ]
    

### Summary â single line for CI pass/failÂ¶
    
    
    ./drift-detector --format summary
    
    
    
    DRIFT DETECTED: 1 drifted, 1 missing out of 4 resources
    

* * *

## Exit CodesÂ¶

Code | Meaning  
---|---  
`0` | All resources match â no drift  
`1` | Error (state file not found, API unreachable, auth failure)  
`2` | Drift detected (DRIFTED or MISSING resources found)  
  
Exit code 2 is CI-friendly â your pipeline fails when drift is detected.

* * *

## Filtering by Resource TypeÂ¶

Check only specific resource types:
    
    
    ./drift-detector \
      --resource-type enlight_vms \
      --api-url https://api.example.com \
      --api-key your-api-key
    

* * *

## Drift Status MeaningsÂ¶

Status | Meaning  
---|---  
`MATCH` | All fields in Terraform state match the live API â no drift  
`DRIFTED` | Resource exists in API but one or more fields differ from declared state  
`MISSING` | Resource ID from state file returns 404 from live API  
`UNKNOWN` | No GET-by-ID endpoint available for this resource type â cannot check  
  
* * *

## CI/CD IntegrationÂ¶

### GitHub Actions â Nightly drift checkÂ¶
    
    
    name: Nightly Drift Check
    on:
      schedule:
        - cron: '0 6 * * *'   # 6am UTC daily
      workflow_dispatch:
    
    jobs:
      drift-check:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v3
    
          - uses: actions/setup-go@v4
            with:
              go-version: '1.21'
    
          - name: Build drift detector
            run: |
              cd generated/enlight/terraform-provider/drift-detector
              go build -o drift-detector .
    
          - name: Download Terraform state
            run: |
              # Pull state from your backend
              terraform state pull > terraform.tfstate
            env:
              TF_VAR_api_key: ${{ secrets.ENLIGHT_API_KEY }}
    
          - name: Run drift check
            id: drift
            run: |
              cd generated/enlight/terraform-provider/drift-detector
              ./drift-detector \
                --state-file ../../../terraform.tfstate \
                --api-url ${{ vars.ENLIGHT_API_URL }} \
                --api-key ${{ secrets.ENLIGHT_API_KEY }} \
                --format summary
            continue-on-error: true
    
          - name: Alert on drift
            if: steps.drift.outcome == 'failure'
            uses: slackapi/slack-github-action@v1
            with:
              payload: '{"text": "â ï¸ Infrastructure drift detected in production!"}'
            env:
              SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK }}
    

### GitLab CIÂ¶
    
    
    drift-check:
      stage: verify
      image: golang:1.21
      script:
        - cd generated/enlight/terraform-provider/drift-detector && go build -o drift-detector .
        - ./drift-detector --state-file $CI_PROJECT_DIR/terraform.tfstate
                           --api-url $ENLIGHT_API_URL
                           --api-key $ENLIGHT_API_KEY
                           --format summary
      allow_failure: false
      only:
        - schedules
    

* * *

## Scripting with JSON OutputÂ¶

### List all drifted resourcesÂ¶
    
    
    ./drift-detector --format json | \
      jq '.[] | select(.status == "DRIFTED") | .resource_id'
    

### Get drifted field detailsÂ¶
    
    
    ./drift-detector --format json | \
      jq '.[] | select(.status == "DRIFTED") | {id: .resource_id, fields: .drifted_fields}'
    

### Alert if any MISSING resourcesÂ¶
    
    
    MISSING=$(./drift-detector --format json | jq '[.[] | select(.status == "MISSING")] | length')
    if [ "$MISSING" -gt 0 ]; then
      echo "ALERT: $MISSING resources missing from live API"
      exit 1
    fi
    

### Count by statusÂ¶
    
    
    ./drift-detector --format json | \
      jq 'group_by(.status) | map({status: .[0].status, count: length})'
    

* * *

## Responding to DriftÂ¶

### Option A â Re-apply Terraform (bring live state back to declared)Â¶
    
    
    terraform apply
    

### Option B â Update state to reflect live realityÂ¶
    
    
    terraform refresh
    terraform plan   # review what changed
    

### Option C â Import resource with new stateÂ¶

If a resource was replaced outside Terraform:
    
    
    terraform import enlight_vms.web_server <new_vm_guid>
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`state file not found` | Wrong `--state-file` path | Check path; use `terraform state pull > terraform.tfstate`  
`401 Unauthorized` | Bad API key | Check `--api-key` or `ENLIGHT_API_KEY` env var  
`connection refused` | Wrong API URL | Check `--api-url`  
`go build` fails | Go version too old | Upgrade to Go 1.21+  
All resources `UNKNOWN` | No GET-by-ID endpoints in spec | Check spec for parameterized GET paths (e.g. `/vms/{id}`)  
Exit code 2 in CI but no drift expected | Resources changed manually | Review `--format table` output; re-apply Terraform  
  
* * *

## See AlsoÂ¶

  * [Policy Engine Guide](https://docs.enlightcloud.com/latest/Terraform/drift-detection/13-policy-engine.md) â enforce rules _before_ apply (drift prevention)
  * [Terraform Provider Guide](https://docs.enlightcloud.com/latest/Terraform/drift-detection/01-terraform-provider.md) â manage resources with Terraform


