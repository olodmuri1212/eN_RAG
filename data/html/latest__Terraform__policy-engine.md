---
source_url: "https://docs.enlightcloud.com/latest/Terraform/policy-engine/"
title: "Policy Engine â OPA + Sentinel Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:31.515176+00:00"
---

# Policy Engine â OPA + Sentinel Usage GuideÂ¶

The generated Policy Engine produces **OPA (Open Policy Agent) Rego policies** and **HashiCorp Sentinel policies** , both auto-populated with real constraints extracted from your OpenAPI specification (required fields, numeric ranges, string lengths, enum values).

**Use it to answer:** "Does this Terraform plan violate any compliance rules before we apply it?"

* * *

## What Gets GeneratedÂ¶

Policy engine files live **inside the Terraform provider directory** under `policies/`:
    
    
    generated/<spec>/terraform-provider/policies/
    âââ opa/
    â   âââ common.rego                        â shared helper (deny_missing_required)
    â   âââ vms.rego                           â VM constraints (name 6-100 chars, gpu_count 1-8)
    â   âââ disks.rego                         â Disk constraints (size 1-1800 GB)
    â   âââ compute.rego                       â Compute constraints (threshold 1-100)
    â   âââ vmm.rego                           â VMM constraints
    â   âââ ... (one .rego per resource tag)
    â   âââ validate.sh                        â run all policies against a Terraform plan JSON
    â   âââ hcp_run_task.tf                    â HCP Terraform run task wiring
    â
    âââ sentinel/
        âââ restrict-resource-sizes.sentinel   â numeric range enforcement
        âââ require-resource-tags.sentinel     â required field presence
        âââ enforce-naming-convention.sentinel â string length + naming pattern
        âââ sentinel.hcl                       â policy set configuration
        âââ README.md
    

### Per-spec vs CombinedÂ¶

Path | Scope | Policy files  
---|---|---  
`generated/Cloud/terraform-provider/policies/` | Cloud spec only | ~35 .rego files  
`generated/Quota/terraform-provider/policies/` | Quota spec only | ~7 .rego files  
`generated/Network/terraform-provider/policies/` | Network spec only | ~45 .rego files  
`generated/Alerts/terraform-provider/policies/` | Alerts spec only | ~12 .rego files  
`generated/IAM/terraform-provider/policies/` | IAM spec only | ~8 .rego files  
`generated/Identity-Service/terraform-provider/policies/` | Identity-Service only | ~16 .rego files  
`generated/enlight/terraform-provider/policies/` | **All specs merged** | **~79 .rego files**  
  
Use the **combined`enlight` policy set** when you are using the combined `enlight` Terraform provider â it enforces constraints across all 312 endpoints from all 6 specs in one policy evaluation.

* * *

## PrerequisitesÂ¶

### OPAÂ¶
    
    
    # macOS
    brew install opa
    
    # Linux
    curl -L -o opa https://openpolicyagent.org/downloads/latest/opa_linux_amd64_static
    chmod +x opa && sudo mv opa /usr/local/bin/
    
    # Verify
    opa version
    

### SentinelÂ¶
    
    
    # Download from HashiCorp releases
    wget https://releases.hashicorp.com/sentinel/0.26.0/sentinel_0.26.0_linux_amd64.zip
    unzip sentinel_0.26.0_linux_amd64.zip
    sudo mv sentinel /usr/local/bin/
    
    # Verify
    sentinel version
    

* * *

## OPA Usage â Per-Spec ProviderÂ¶

### Step 1 â Generate a Terraform plan JSONÂ¶
    
    
    cd generated/Cloud/terraform-provider/examples/vms
    terraform init
    terraform plan -out=tfplan.binary
    terraform show -json tfplan.binary > tfplan.json
    

### Step 2 â Run all policies with validate.shÂ¶
    
    
    bash generated/Cloud/terraform-provider/policies/opa/validate.sh tfplan.json
    

Output: 
    
    
    Running OPA policy checks against: tfplan.json
    
      Checking enlight.vms ... PASS
      Checking enlight.disks ... FAIL
      {"result": [{"expressions": [{"value": ["disk size 2000 exceeds maximum 1800"]}]}]}
      Checking enlight.compute ... PASS
    
    Results: 2 passed, 1 failed
    

Exit code `0` = all pass, `1` = violations found.

### Step 3 â Check a specific policy with OPA CLI directlyÂ¶
    
    
    # Single policy
    opa eval \
      --data generated/Cloud/terraform-provider/policies/opa/vms.rego \
      --data generated/Cloud/terraform-provider/policies/opa/common.rego \
      --input tfplan.json \
      'data.enlight.vms.deny'
    
    # All violations in one shot
    for rego in generated/Cloud/terraform-provider/policies/opa/*.rego; do
      tag=$(basename "$rego" .rego)
      [ "$tag" = "common" ] && continue
      result=$(opa eval --data "$rego" \
        --data generated/Cloud/terraform-provider/policies/opa/common.rego \
        --input tfplan.json "data.enlight.${tag}.deny" 2>/dev/null)
      echo "$result" | grep -q '"result": \[\]' && echo "  â $tag" || echo "  â $tag VIOLATION"
    done
    

* * *

## OPA Usage â Combined (`enlight`) ProviderÂ¶

When using the combined `enlight` provider (all 6 specs merged, 312 paths), use the combined policy set which enforces constraints across **all resource types at once**.

### Step 1 â Generate plan from the combined providerÂ¶
    
    
    cd generated/enlight/terraform-provider/examples/vms
    terraform init
    terraform plan -out=tfplan.binary
    terraform show -json tfplan.binary > tfplan.json
    

### Step 2 â Run all 79 policiesÂ¶
    
    
    bash generated/enlight/terraform-provider/policies/opa/validate.sh tfplan.json
    

This checks all resource types from Cloud, Quota, Network, Alerts, IAM, and Identity-Service in a single run. Output lists each of the ~79 resource tags.

### Step 3 â Scope to specific resource types (optional)Â¶

When using the combined provider you may only be managing a subset of resources. Filter which policies to run:
    
    
    POLICY_DIR=generated/enlight/terraform-provider/policies/opa
    
    # Only check vms, compute, and network resources
    for tag in vms compute network; do
      printf "  Checking enlight.%s ... " "$tag"
      result=$(opa eval \
        --data "$POLICY_DIR/${tag}.rego" \
        --data "$POLICY_DIR/common.rego" \
        --input tfplan.json \
        "data.enlight.${tag}.deny" 2>/dev/null)
      echo "$result" | grep -q '"result": \[\]' && echo "PASS" || echo "FAIL"
    done
    

### Step 4 â Understand what the combined policies coverÂ¶
    
    
    # Count total policy rules across all specs
    grep -c "^deny\[msg\]" generated/enlight/terraform-provider/policies/opa/*.rego | \
      grep -v ":0" | sort -t: -k2 -rn | head -20
    
    # List all resource types covered
    ls generated/enlight/terraform-provider/policies/opa/*.rego | \
      xargs -I{} basename {} .rego | grep -v common
    

* * *

## What the OPA Policies EnforceÂ¶

Policies are auto-generated from your OpenAPI spec constraints. Real examples from eNlight:

### `vms.rego` â Virtual Machine rulesÂ¶
    
    
    package enlight.vms
    
    import future.keywords.in
    import data.enlight.common
    
    # Required fields from POST/PUT spec
    deny[msg] {
        required_fields := ["action", "base_vm", "name", "vm_guid", "vmm_id", ...]
        missing := common.deny_missing_required(input.resource, required_fields)
        count(missing) > 0
        msg := sprintf("enlight_vms: missing required fields: %v", [missing])
    }
    
    # name must be 6-100 characters
    deny[msg] {
        count(input.resource.name) < 6
        msg := "enlight_vms: name is too short (min 6 chars)"
    }
    
    # gpu_count must be 1-8
    deny[msg] {
        val := to_number(input.resource.gpu_count)
        val > 8
        msg := sprintf("enlight_vms: gpu_count %v exceeds maximum 8", [val])
    }
    

### `compute.rego` â Compute rulesÂ¶
    
    
    # populated_threshold must be 1-100
    deny[msg] {
        val := to_number(input.resource.populated_threshold)
        val < 1
        msg := sprintf("enlight_compute: populated_threshold %v is below minimum 1", [val])
    }
    

### `disks.rego` â Disk rulesÂ¶
    
    
    # size must be 1-1800 GB
    deny[msg] {
        val := to_number(input.resource.size)
        val > 1800
        msg := sprintf("enlight_disks: size %v exceeds maximum 1800", [val])
    }
    

* * *

## Sentinel Usage â Per-Spec and CombinedÂ¶

The same Sentinel workflow applies to both per-spec and the combined `enlight` provider. Just point to the correct `policies/sentinel/` path.

### Step 1 â Run locallyÂ¶
    
    
    # Per-spec (Cloud)
    cd generated/Cloud/terraform-provider/policies/sentinel
    sentinel apply -config sentinel.hcl
    
    # Combined (enlight)
    cd generated/enlight/terraform-provider/policies/sentinel
    sentinel apply -config sentinel.hcl
    

### Step 2 â Policy filesÂ¶

**`restrict-resource-sizes.sentinel`** â enforces numeric ranges from the OpenAPI spec:
    
    
    import "tfplan/v2" as tfplan
    
    # enlight_compute.populated_threshold: minimum=1 and maximum=100
    compute_populated_threshold_valid = rule {
        all tfplan.resource_changes as _, rc {
            rc.type is "enlight_compute" and
            rc.change.actions contains "create" implies
            (rc.change.after.populated_threshold >= 1 and
             rc.change.after.populated_threshold <= 100)
        }
    }
    
    # enlight_vms.gpu_count: minimum=1 and maximum=8
    vms_gpu_count_valid = rule {
        all tfplan.resource_changes as _, rc {
            rc.type is "enlight_vms" and
            rc.change.actions contains "create" implies
            (rc.change.after.gpu_count >= 1 and
             rc.change.after.gpu_count <= 8)
        }
    }
    
    main = rule { compute_populated_threshold_valid and vms_gpu_count_valid }
    

**`require-resource-tags.sentinel`** â enforces required fields from the spec:
    
    
    import "tfplan/v2" as tfplan
    
    enlight_vms_required = rule {
        all tfplan.resource_changes as _, rc {
            rc.type is "enlight_vms" and rc.change.actions contains "create" implies (
                rc.change.after.name is not null and
                rc.change.after.vmm_id is not null
            )
        }
    }
    
    main = rule { enlight_vms_required }
    

**`sentinel.hcl`** â policy set configuration (same for all specs):
    
    
    policy "restrict-resource-sizes" {
      source            = "./restrict-resource-sizes.sentinel"
      enforcement_level = "hard-mandatory"
    }
    
    policy "require-resource-tags" {
      source            = "./require-resource-tags.sentinel"
      enforcement_level = "hard-mandatory"
    }
    
    policy "enforce-naming-convention" {
      source            = "./enforce-naming-convention.sentinel"
      enforcement_level = "soft-mandatory"
    }
    

* * *

## End-to-End Workflow â Combined ProviderÂ¶

Full workflow using the `enlight` combined provider with OPA policy enforcement:
    
    
    # 1. Build and install the combined provider
    cd generated/enlight/terraform-provider
    go mod tidy && go build -o terraform-provider-enlight .
    bash install.sh
    
    # 2. Write your Terraform config using combined provider resources
    cat > main.tf <<'EOF'
    terraform {
      required_providers {
        enlight = { source = "enlight/enlight" }
      }
    }
    
    provider "enlight" {
      api_url = var.api_url
      api_key = var.api_key
    }
    
    resource "enlight_vms" "web" {
      name     = "web-server-01"
      vmm_id   = 1
      template_name = "ubuntu-22.04"
    }
    EOF
    
    # 3. Plan and export as JSON
    terraform init
    terraform plan -out=tfplan.binary
    terraform show -json tfplan.binary > tfplan.json
    
    # 4. Run OPA policy check (blocks apply if violations found)
    bash generated/enlight/terraform-provider/policies/opa/validate.sh tfplan.json
    
    # 5. If all PASS â apply
    [ $? -eq 0 ] && terraform apply tfplan.binary || echo "Blocked by policy violations"
    
    # 6. Run Sentinel locally
    cd generated/enlight/terraform-provider/policies/sentinel
    sentinel apply -config sentinel.hcl
    

* * *

## HCP Terraform IntegrationÂ¶

Upload the combined policy set to HCP Terraform so every `terraform plan` is automatically checked:
    
    
    # hcp_run_task.tf (already generated at policies/opa/hcp_run_task.tf)
    resource "tfe_policy_set" "enlight_policies" {
      name         = "enlight-compliance"
      organization = var.tfe_organization
      kind         = "sentinel"
    
      policy_ids = [
        tfe_policy.restrict_sizes.id,
        tfe_policy.require_tags.id,
        tfe_policy.naming_convention.id,
      ]
    
      workspace_ids = [tfe_workspace.production.id]
    }
    

With this attached, every plan in the workspace runs all policies automatically. `hard-mandatory` violations block apply without override. `soft-mandatory` violations require an authorized user to override.

* * *

## CI/CD IntegrationÂ¶

### GitLab CI â OPA check on every MRÂ¶
    
    
    policy-check:
      stage: validate
      image: openpolicyagent/opa:latest
      script:
        - cd terraform/
        - terraform init
        - terraform plan -out=tfplan.binary
        - terraform show -json tfplan.binary > tfplan.json
        - bash generated/enlight/terraform-provider/policies/opa/validate.sh tfplan.json
      rules:
        - changes: ["terraform/**"]
    

### GitHub Actions â OPA + Sentinel on every PRÂ¶
    
    
    name: Policy Check
    on:
      pull_request:
        paths: ['terraform/**']
    
    jobs:
      policy-check:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v4
    
          - name: Install OPA
            run: |
              curl -L -o opa https://openpolicyagent.org/downloads/latest/opa_linux_amd64_static
              chmod +x opa && sudo mv opa /usr/local/bin/
    
          - name: Generate plan JSON
            env:
              TF_VAR_api_key: ${{ secrets.ENLIGHT_API_KEY }}
              TF_VAR_api_url: ${{ secrets.ENLIGHT_API_URL }}
            run: |
              cd terraform/
              terraform init
              terraform plan -out=tfplan.binary
              terraform show -json tfplan.binary > tfplan.json
    
          - name: OPA policy check
            run: |
              bash generated/enlight/terraform-provider/policies/opa/validate.sh terraform/tfplan.json
    
          - name: Sentinel policy check
            run: |
              wget -q https://releases.hashicorp.com/sentinel/0.26.0/sentinel_0.26.0_linux_amd64.zip
              unzip -q sentinel_0.26.0_linux_amd64.zip && sudo mv sentinel /usr/local/bin/
              cd generated/enlight/terraform-provider/policies/sentinel
              sentinel apply -config sentinel.hcl
    

* * *

## Customizing PoliciesÂ¶

### Add a custom rule to an existing policyÂ¶
    
    
    # Add to opa/vms.rego â block "test" VMs in production
    deny[msg] {
        input.environment == "prod"
        contains(lower(input.resource.name), "test")
        msg := "Production VMs must not contain 'test' in the name"
    }
    

### Add a completely new policy fileÂ¶
    
    
    # opa/my_custom.rego
    package enlight.my_custom
    
    deny[msg] {
        val := to_number(input.resource.size)
        val > 500
        msg := sprintf("Custom resource size %v exceeds 500", [val])
    }
    

Then register it in `validate.sh` â it is auto-discovered since `validate.sh` loops over all `*.rego` files in the directory.

* * *

## Policy Enforcement LevelsÂ¶

Level | OPA | Sentinel  
---|---|---  
`hard-mandatory` | Exit 1, blocks CI | Blocks apply; no override possible  
`soft-mandatory` | Exit 1, blocks CI | Blocks apply; authorized users can override  
`advisory` | Exit 0, warning only | Shows warning; does not block  
  
* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`opa: command not found` | OPA not installed | Install OPA CLI  
`undefined ref: data.enlight.vms` | Wrong package/data path | Check package name matches `.rego` file  
`"result": []` but plan seems wrong | Input format mismatch | Ensure `tfplan.json` is from `terraform show -json`, not `terraform plan -json`  
All checks show PASS immediately | `opa` not in PATH | Verify `which opa` before running `validate.sh`  
`sentinel: command not found` | Sentinel not installed | Download from releases.hashicorp.com/sentinel  
`hard-mandatory policy failed` | Real constraint violation | Fix the Terraform resource to comply  
Policy file has syntax error | Rego syntax issue | Run `opa check opa/vms.rego` to validate  
  
* * *

* * *

## End-to-End Example â VMs Resource with OPA + SentinelÂ¶

This walks through a complete cycle: write a VM Terraform config, run the plan, check it against OPA and Sentinel policies, fix a violation, then verify it passes.

### Step 1 â Set up credentialsÂ¶
    
    
    cd generated/enlight/terraform-provider
    cp terraform.tfvars terraform.tfvars.local   # never commit this
    nano terraform.tfvars.local
    
    
    
    api_url  = "http://<your-api-host>:<port>"   # replace with your spec's API URL
    api_key  = "<your-bearer-token>"
    insecure = true
    

### Step 2 â Write a minimal VM configÂ¶

Create `my-vms.tf` in `generated/enlight/terraform-provider/`:
    
    
    terraform {
      required_providers {
        enlight = { source = "enlight/enlight" }
      }
    }
    
    provider "enlight" {
      api_url  = var.api_url
      api_key  = var.api_key
      insecure = var.insecure
    }
    
    # VM that intentionally violates policy:
    #   - name is too short (< 6 chars)   â violates vms.rego minLength rule
    #   - gpu_count = 10                  â violates vms.rego maximum=8 rule
    resource "enlight_vms" "web" {
      name          = "web"          # â too short â must be 6-100 chars
      vmm_id        = "1"
      network_id    = "10"
      template      = "ubuntu-22.04"
      template_name = "ubuntu-22.04"
      template_size = "medium"
      password      = "ChangeMe123!"
      min_cpu       = "2"
      max_cpu       = "4"
      min_ram       = "2048"
      max_ram       = "4096"
      ippool_id     = "1"
      ip            = "10.0.0.10"
      vlan          = "100"
      gateway       = "10.0.0.1"
      subnet        = "255.255.255.0"
      schedule      = "now"
      policy        = "default"
      template_uuid = "abc-123"
      os_name       = "ubuntu"
      vmdisksize    = "50"
      metadata      = "{}"
      gpu_count     = 10             # â exceeds maximum 8
    }
    

### Step 3 â Install the provider and planÂ¶
    
    
    cd generated/enlight/terraform-provider
    
    # Build and install provider into local mirror
    go mod tidy && go build -o terraform-provider-enlight .
    bash install.sh
    
    # Init and plan (uses dev.tfrc for local mirror)
    TF_CLI_CONFIG_FILE=dev.tfrc terraform init
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan \
      -var-file=terraform.tfvars.local \
      -out=tfplan.binary
    
    # Export plan as JSON for OPA
    terraform show -json tfplan.binary > tfplan.json
    

### Step 4 â Check OPA policiesÂ¶

The OPA policies use `input.resource` directly â so we need to wrap the tfplan.json into the right input shape. The `validate.sh` does this automatically:
    
    
    bash policies/opa/validate.sh tfplan.json
    

Expected output showing the two violations:
    
    
    Running OPA policy checks against: tfplan.json
    
      Checking enlight.vms ...               FAIL
      Checking enlight.compute ...           PASS
      Checking enlight.disks ...             PASS
      Checking enlight.vmm ...               PASS
      ... (remaining resources all PASS)
    
    Results: 76 passed, 1 failed
    

To see the exact violation messages from the vms policy directly:
    
    
    POLICY_DIR=policies/opa
    
    opa eval \
      --data "$POLICY_DIR/vms.rego" \
      --data "$POLICY_DIR/common.rego" \
      --input tfplan.json \
      'data.enlight.vms.deny'
    

Output:
    
    
    {
      "result": [
        {
          "expressions": [
            {
              "value": [
                "enlight_vms: name is too short (min 6 chars)",
                "enlight_vms: gpu_count 10 exceeds maximum 8"
              ]
            }
          ]
        }
      ]
    }
    

### Step 5 â Check Sentinel policiesÂ¶
    
    
    cd policies/sentinel
    sentinel apply -config sentinel.hcl
    

Expected output:
    
    
    Execution trace. The information below will help to locate the policy that failed.
    
    Fail - restrict-resource-sizes.sentinel
    
      vms_gpu_count_valid
        FALSE - enlight_vms gpu_count 10 exceeds maximum 8
    
    1 policies evaluated.
    ## Summary: 1/1 checks FAILED (hard-mandatory)
    

### Step 6 â Fix the violationsÂ¶

Update `my-vms.tf`:
    
    
    resource "enlight_vms" "web" {
      name      = "web-server-01"   # â 13 chars â passes minLength=6
      gpu_count = 4                 # â within 1-8 range
      # ... all other fields same
    }
    

### Step 7 â Re-plan and re-checkÂ¶
    
    
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan \
      -var-file=terraform.tfvars.local \
      -out=tfplan.binary
    
    terraform show -json tfplan.binary > tfplan.json
    
    # OPA
    bash policies/opa/validate.sh tfplan.json
    # â Results: 77 passed, 0 failed
    
    # Sentinel
    cd policies/sentinel && sentinel apply -config sentinel.hcl
    # â 1 policies evaluated.
    # â ## Summary: 1/1 checks PASSED
    

### Step 8 â Apply (once all policies pass)Â¶
    
    
    cd generated/enlight/terraform-provider
    TF_CLI_CONFIG_FILE=dev.tfrc terraform apply \
      -var-file=terraform.tfvars.local \
      tfplan.binary
    

### What each policy file checked in this exampleÂ¶

File | What it checked on `enlight_vms`  
---|---  
`opa/vms.rego` | `name` minLength=6, maxLength=100 Â· `gpu_count` min=1, max=8 Â· `additional_vm_name` minLength=2, maxLength=50 Â· all required fields present  
`opa/common.rego` | Helper: `deny_missing_required` â checks each required field is non-empty  
`sentinel/restrict-resource-sizes.sentinel` | `gpu_count` min=1, max=8 (hard-mandatory)  
`sentinel/require-resource-tags.sentinel` | Required fields must not be null (hard-mandatory)  
`sentinel/enforce-naming-convention.sentinel` | Name pattern `^[a-z][a-z0-9\-]{1,62}$` (soft-mandatory)  
  
### Policy enforcement summaryÂ¶
    
    
    Plan output
        â
        â¼
    terraform show -json â tfplan.json
        â
        ââââ OPA (validate.sh) ââââââââââââââââ exit 0 = all pass â safe to apply
        â         79 policies checked           exit 1 = violations â fix config
        â
        ââââ Sentinel (sentinel apply) ââââââââ PASS â safe to apply
                  3 policies checked            FAIL hard-mandatory â blocked
                                                FAIL soft-mandatory â override or fix
    

* * *

## See AlsoÂ¶

  * [Terraform Provider Guide](https://docs.enlightcloud.com/latest/Terraform/policy-engine/01-terraform-provider.md) â manage resources these policies govern
  * [Drift Detection Guide](https://docs.enlightcloud.com/latest/Terraform/policy-engine/12-drift-detection.md) â detect drift after apply
  * [OPA documentation](https://www.openpolicyagent.org/docs/latest/) â Rego language reference
  * [Sentinel documentation](https://developer.hashicorp.com/sentinel) â Sentinel language reference


