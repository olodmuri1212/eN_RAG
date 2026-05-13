---
source_url: "https://docs.enlightcloud.com/latest/Terraform/terraform-provider/"
title: "Terraform Provider â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:28.741636+00:00"
---

# Terraform Provider â Client Usage GuideÂ¶

The eNlight Code Generator produces a **production-ready Terraform provider** written in Go that lets you declare, create, update, and destroy eNlight infrastructure resources using standard Terraform HCL configuration.

* * *

## How Local Provider Installation WorksÂ¶

The generated provider uses a **filesystem mirror** (not the public Terraform registry). After running `./install.sh`:

  * The provider binary is installed into `~/.terraform.d/plugins/registry.terraform.io/enlight/<spec>/1.0.0/<os_arch>/`
  * `dev.tfrc` configures Terraform to read from this mirror instead of the registry
  * `terraform init` works normally with **no warnings**
  * No internet required after the initial Go module download



* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Terraform | >= 1.0  
Go | >= 1.21 (to build the provider)  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶

After running `make gen-terraform` the provider lives at:
    
    
    generated/<spec-name>/terraform-provider/
    âââ provider/
    â   âââ provider.go          â provider registration + configuration schema
    â   âââ client.go            â HTTP client + APIResponse helpers
    â   âââ resource_vms.go      â CRUD for VM resources
    â   âââ resource_compute.go
    â   âââ data_source_vms.go   â read-only data sources
    â   âââ ...                  â one file per resource/data source
    âââ examples/
    â   âââ vms/
    â   â   âââ main.tf
    â   â   âââ terraform.tfvars â fill in api_url + api_key (copied by install.sh)
    â   â   âââ dev.tfrc         â filesystem_mirror config (copied by install.sh)
    â   âââ compute/main.tf
    â   âââ networking/main.tf
    â   âââ complete/main.tf     â all resources in one file
    âââ main.tf
    âââ variables.tf
    âââ terraform.tfvars         â fill in api_url + api_key here
    âââ dev.tfrc                 â filesystem_mirror config (written by install.sh with real path)
    âââ install.sh               â builds provider + installs to mirror + writes dev.tfrc
    âââ README.md
    

* * *

## Option A â Docker Workspace (recommended, no local setup)Â¶
    
    
    make tf-build && make tf-shell-cloud
    # terraform init already done during image build â go straight to plan
    cd /workspace/cloud/examples/vms
    terraform plan -var-file=terraform.tfvars
    

See [14 â Docker Workspace](https://docs.enlightcloud.com/latest/Terraform/terraform-provider/14-terraform-docker-workspace.md) for full details.

* * *

## Option B â Local (host machine)Â¶

### Step 1 â Run install.shÂ¶

`install.sh` does everything in one step: builds the binary, installs it into the local filesystem mirror, and writes `dev.tfrc` with the real absolute path.
    
    
    cd generated/<spec-name>/terraform-provider
    ./install.sh
    

Output: 
    
    
    ==> Building terraform-provider-cloud ...
    ==> Installing into mirror: /home/user/.terraform.d/plugins/registry.terraform.io/enlight/cloud/1.0.0/linux_amd64
    ==> Writing dev.tfrc ...
    
    Done! Edit terraform.tfvars with your real API URL and key, then:
      TF_CLI_CONFIG_FILE=dev.tfrc terraform init
      TF_CLI_CONFIG_FILE=dev.tfrc terraform plan -var-file=terraform.tfvars
    

### Step 2 â Set credentialsÂ¶
    
    
    nano terraform.tfvars
    
    
    
    api_url  = "http://<your-api-host>:<port>"   # replace with your spec's API URL
    api_key  = "<your-bearer-token>"
    insecure = true   # set to false if using valid TLS certificates
    

### Step 3 â Run TerraformÂ¶

From the provider root:
    
    
    TF_CLI_CONFIG_FILE=dev.tfrc terraform init
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan -var-file=terraform.tfvars
    TF_CLI_CONFIG_FILE=dev.tfrc terraform apply -var-file=terraform.tfvars
    

From any example directory (`install.sh` copies both `dev.tfrc` and `terraform.tfvars` there):
    
    
    cd examples/vms
    # Edit terraform.tfvars with your real credentials first
    TF_CLI_CONFIG_FILE=dev.tfrc terraform init
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan -var-file=terraform.tfvars
    

Or set the env var once for your shell session:
    
    
    export TF_CLI_CONFIG_FILE="$(pwd)/dev.tfrc"
    cd examples/vms
    terraform init
    terraform plan  -var-file=terraform.tfvars
    terraform apply -var-file=terraform.tfvars
    terraform destroy -var-file=terraform.tfvars
    

* * *

## Ways to Pass Variable ValuesÂ¶

There are four ways to supply `api_url` and `api_key` (and any other variable) to `terraform plan` / `terraform apply`.

### 1 â `terraform.tfvars` file (recommended)Â¶

Edit `terraform.tfvars` in your working directory, then pass it with `-var-file`:
    
    
    # terraform.tfvars
    api_url = "https://your-real-enlight-host.com"
    api_key = "sk-abc123..."
    
    
    
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan  -var-file=terraform.tfvars
    TF_CLI_CONFIG_FILE=dev.tfrc terraform apply -var-file=terraform.tfvars
    

Each example directory has its own `terraform.tfvars` (written by `install.sh`). Just edit the one in your working directory:
    
    
    cd examples/vms
    nano terraform.tfvars   # set api_url and api_key
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan -var-file=terraform.tfvars
    

* * *

### 2 â Inline `-var` flagsÂ¶

Pass values directly on the command line â no file needed:
    
    
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan \
      -var="api_url=https://your-real-enlight-host.com" \
      -var="api_key=sk-abc123..."
    

Useful for one-off runs or CI pipelines where you don't want a file on disk.

* * *

### 3 â Environment variables (`TF_VAR_*`)Â¶

Terraform reads any environment variable named `TF_VAR_<variable_name>`:
    
    
    export TF_VAR_api_url="https://your-real-enlight-host.com"
    export TF_VAR_api_key="sk-abc123..."
    
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan
    TF_CLI_CONFIG_FILE=dev.tfrc terraform apply
    

Good for CI/CD â set secrets in your pipeline's secret store and export them as `TF_VAR_*`.

* * *

### 4 â Auto-loaded `terraform.tfvars`Â¶

If a file named exactly `terraform.tfvars` exists **in the current directory** , Terraform loads it automatically â no `-var-file` flag needed:
    
    
    cd examples/vms          # terraform.tfvars is here
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan   # auto-loads terraform.tfvars
    

Any `.auto.tfvars` file is also auto-loaded:
    
    
    cp terraform.tfvars production.auto.tfvars   # will be loaded automatically
    

* * *

### Priority Order (highest wins)Â¶

Priority | Source  
---|---  
1 (highest) | `-var` flag on the command line  
2 | `-var-file` flag  
3 | `*.auto.tfvars` files (alphabetical order)  
4 | `terraform.tfvars` (auto-loaded)  
5 (lowest) | `TF_VAR_*` environment variables  
  
* * *

## TLS / Self-Signed CertificatesÂ¶

If your eNlight API uses a **self-signed certificate** or a certificate with only a **legacy Common Name (CN)** field (no SANs), Terraform will fail with:
    
    
    tls: failed to verify certificate: x509: certificate relies on legacy Common Name field, use SANs instead
    

### Fix â set `insecure = true`Â¶

Add `insecure = true` to your provider block or `terraform.tfvars`:

**In`terraform.tfvars`** (recommended â keeps `.tf` files clean): 
    
    
    api_url  = "http://<your-api-host>:<port>"   # replace with your spec's API URL
    api_key  = "<your-bearer-token>"
    insecure = true
    

With a matching variable in `variables.tf`: 
    
    
    variable "insecure" {
      type    = bool
      default = false
    }
    

And in `main.tf` provider block: 
    
    
    provider "cloud" {
      api_url  = var.api_url
      api_key  = var.api_key
      insecure = var.insecure
    }
    

**Or inline** (quick test, not recommended for production): 
    
    
    TF_CLI_CONFIG_FILE=dev.tfrc terraform plan \
      -var="api_url=http://<your-api-host>:<port>" \
      -var="api_key=<your-bearer-token>" \
      -var="insecure=true"
    

> **Security note:** Only use `insecure = true` on internal/private networks. In production, fix the certificate to include proper SANs instead.

* * *

## How `filesystem_mirror` worksÂ¶

`dev.tfrc` (written by `install.sh`) contains:
    
    
    provider_installation {
      filesystem_mirror {
        path    = "/home/user/.terraform.d/plugins"
        include = ["enlight/*"]
      }
      direct {
        exclude = ["enlight/*"]
      }
    }
    

When `TF_CLI_CONFIG_FILE=dev.tfrc` is set, Terraform: 1\. Finds the binary at `~/.terraform.d/plugins/registry.terraform.io/enlight/cloud/1.0.0/<os_arch>/terraform-provider-cloud_v1.0.0` 2\. Never contacts the public registry 3\. Produces **no warnings** â behaves identically to a registry-downloaded provider

* * *

## Declare ResourcesÂ¶

Resource type names follow the pattern `enlight_<tag>` for the combined provider, or `<spec>_<tag>` for per-spec providers. The examples below use the combined `enlight` provider.

### Virtual MachinesÂ¶
    
    
    resource "enlight_vms" "web_server" {
      name          = "web-server-01"   # required, 6-100 chars
      vmm_id        = "1"
      network_id    = "10"
      template      = "ubuntu-22.04"
      template_name = "ubuntu-22.04"
      template_size = "medium"
      template_uuid = "abc-123"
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
      os_name       = "ubuntu"
      vmdisksize    = "50"
      metadata      = "{}"
      gpu_count     = 2               # optional, 1-8
    }
    

### Compute NodesÂ¶
    
    
    resource "enlight_compute" "cluster_node" {
      name                = "cluster-node-01"
      vmm_id              = "1"
      populated_threshold = 80         # required, 1-100
      hypervisor          = "kvm"
      username            = "admin"
      password            = "ChangeMe123!"
      huuid               = "abc-123"
      is_master           = "false"
      status              = "active"
      url                 = "https://compute-node-01.example.com"
    }
    

### GPU RequestsÂ¶
    
    
    resource "enlight_gpu_requests" "ml_gpu" {
      gpu_count       = 2              # required, min 1
      memory_required = 8              # required, min 1
    }
    

* * *

## Read Data SourcesÂ¶

Every data source exposes a `results` attribute of type `list(map(string))`.
    
    
    # List all VMs
    data "enlight_vms" "all_vms" {}
    
    output "vm_count" {
      value = length(data.enlight_vms.all_vms.results)
    }
    
    output "vm_names" {
      value = data.enlight_vms.all_vms.results[*]["name"]
    }
    

For filtering, for-expressions, type casting, and full output patterns see [15 â Terraform Outputs](https://docs.enlightcloud.com/latest/Terraform/terraform-provider/15-terraform-outputs.md).

* * *

## Available Resources (Combined `enlight` Provider)Â¶

Resource | Terraform Type | Operations  
---|---|---  
Virtual Machines | `enlight_vms` | create, read, update, delete  
Compute Nodes | `enlight_compute` | create, read, update, delete  
Disks | `enlight_disks` | create, read, update, delete  
GPU Requests | `enlight_gpu_requests` | create, read, update, delete  
VMM | `enlight_vmm` | create, read, update, delete  
Networks | `enlight_network` | create, read, update, delete  
IP Pools | `enlight_ippool` | create, read, update, delete  
Security Groups | `enlight_securitygroups` | create, read, update, delete  
SSH Keys | `enlight_ssh_keys` | create, read, update, delete  
Templates | `enlight_templates` | read (data source only)  
Alert Checks | `enlight_checks` | create, read, update, delete  
Quotas | `enlight_requestquota` | create, read, update, delete  
  
For the complete list see `provider/provider.go` or run `grep "resource\[" provider/provider.go`.

* * *

## Policy Integration â Validate Before ApplyÂ¶

The generated **Policy Engine** (OPA + Sentinel) sits between `terraform plan` and `terraform apply`. Always run policy checks before applying to catch constraint violations early.

### Policy files locationÂ¶
    
    
    generated/<spec>/terraform-provider/policies/
    âââ opa/
    â   âââ common.rego
    â   âââ vms.rego          â name 6-100 chars, gpu_count 1-8, required fields
    â   âââ compute.rego      â populated_threshold 1-100
    â   âââ disks.rego        â size 1-1800 GB
    â   âââ validate.sh       â runs all OPA policies against a plan JSON
    âââ sentinel/
        âââ restrict-resource-sizes.sentinel
        âââ require-resource-tags.sentinel
        âââ enforce-naming-convention.sentinel
        âââ sentinel.hcl
    

### Recommended workflow: plan â policy check â applyÂ¶
    
    
    export TF_CLI_CONFIG_FILE="$(pwd)/dev.tfrc"
    
    # 1. Plan and export as JSON
    terraform plan -var-file=terraform.tfvars -out=tfplan.binary
    terraform show -json tfplan.binary > tfplan.json
    
    # 2. OPA policy check â exit 1 blocks apply
    bash policies/opa/validate.sh tfplan.json
    
    # 3. Sentinel policy check
    cd policies/sentinel && sentinel apply -config sentinel.hcl && cd ../..
    
    # 4. Apply only if both passed
    terraform apply -var-file=terraform.tfvars tfplan.binary
    

### Example: VM config that violates policyÂ¶
    
    
    # â This will be blocked by OPA and Sentinel
    resource "enlight_vms" "bad" {
      name      = "vm"    # â too short â vms.rego requires minLength=6
      gpu_count = 10      # â exceeds maximum â vms.rego requires max=8
      # ...
    }
    

OPA output: 
    
    
      Checking enlight.vms ... FAIL
      â "enlight_vms: name is too short (min 6 chars)"
      â "enlight_vms: gpu_count 10 exceeds maximum 8"
    
    Results: 76 passed, 1 failed
    

Fix: 
    
    
    resource "enlight_vms" "good" {
      name      = "web-server-01"   # â 13 chars
      gpu_count = 2                 # â within 1-8
      # ...
    }
    

For the full end-to-end VMs policy walkthrough see [13 â Policy Engine](https://docs.enlightcloud.com/latest/Terraform/terraform-provider/13-policy-engine.md#end-to-end-example--vms-resource-with-opa--sentinel).

* * *

## CI/CD IntegrationÂ¶

### GitHub Actions â with policy checkÂ¶
    
    
    name: Terraform Plan + Policy Check
    on:
      pull_request:
        paths: ['terraform/**']
    
    jobs:
      plan-and-check:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v4
    
          - name: Setup Go
            uses: actions/setup-go@v4
            with:
              go-version: '1.22'
    
          - name: Build and install combined provider
            run: cd generated/enlight/terraform-provider && ./install.sh
    
          - name: Install OPA
            run: |
              curl -L -o opa https://openpolicyagent.org/downloads/latest/opa_linux_amd64_static
              chmod +x opa && sudo mv opa /usr/local/bin/
    
          - name: Terraform plan
            env:
              TF_CLI_CONFIG_FILE: generated/enlight/terraform-provider/dev.tfrc
              TF_VAR_api_url: ${{ vars.ENLIGHT_API_URL }}
              TF_VAR_api_key: ${{ secrets.ENLIGHT_API_KEY }}
            run: |
              cd generated/enlight/terraform-provider/examples/vms
              terraform init
              terraform plan -out=tfplan.binary
              terraform show -json tfplan.binary > tfplan.json
    
          - name: OPA policy check
            run: |
              bash generated/enlight/terraform-provider/policies/opa/validate.sh \
                generated/enlight/terraform-provider/examples/vms/tfplan.json
    
          - name: Apply (main branch only)
            if: github.ref == 'refs/heads/main'
            env:
              TF_CLI_CONFIG_FILE: generated/enlight/terraform-provider/dev.tfrc
              TF_VAR_api_url: ${{ vars.ENLIGHT_API_URL }}
              TF_VAR_api_key: ${{ secrets.ENLIGHT_API_KEY }}
            run: |
              cd generated/enlight/terraform-provider/examples/vms
              terraform apply -auto-approve tfplan.binary
    

### GitLab CI â plan + OPA + applyÂ¶
    
    
    stages: [plan, policy, apply]
    
    variables:
      TF_DIR: generated/enlight/terraform-provider/examples/vms
      TF_CLI_CONFIG_FILE: generated/enlight/terraform-provider/dev.tfrc
    
    plan:
      stage: plan
      image: golang:1.22
      script:
        - cd generated/enlight/terraform-provider && ./install.sh
        - cd $TF_DIR
        - terraform init
        - terraform plan -var="api_url=$ENLIGHT_API_URL" -var="api_key=$ENLIGHT_API_KEY" -out=tfplan.binary
        - terraform show -json tfplan.binary > tfplan.json
      artifacts:
        paths: [$TF_DIR/tfplan.binary, $TF_DIR/tfplan.json]
    
    policy-check:
      stage: policy
      image: openpolicyagent/opa:latest
      script:
        - bash generated/enlight/terraform-provider/policies/opa/validate.sh $TF_DIR/tfplan.json
    
    apply:
      stage: apply
      when: manual
      script:
        - cd $TF_DIR && terraform apply tfplan.binary
      only: [main]
    

* * *

## Importing Existing ResourcesÂ¶
    
    
    export TF_CLI_CONFIG_FILE="$(pwd)/dev.tfrc"
    terraform import enlight_vms.my_vm <vm_guid>
    terraform import enlight_compute.my_node <node_id>
    terraform import enlight_vmm.my_vmm <vmm_id>
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`terraform init` registry error | Mirror path wrong or binary missing | Re-run `./install.sh` then `terraform init`  
`provider not found` | Binary not installed in mirror | Re-run `./install.sh`  
`doesn't match any of the checksums previously recorded` | Provider binary was rebuilt but old `.terraform.lock.hcl` has stale checksums | Re-run `./install.sh` â it deletes stale lock files automatically, then run `terraform init`  
`401 Unauthorized` | Wrong or expired API key | Update `api_key` in `terraform.tfvars`  
`dial tcp: lookup your-enlight-api.example.com` | Placeholder URL still in `terraform.tfvars` | Edit `terraform.tfvars` and set the real `api_url`  
`404 Not Found` on import | Resource ID doesn't exist | Verify the ID in eNlight API  
`x509: certificate relies on legacy Common Name field` | API cert has no SANs (self-signed or old cert) | Add `insecure = true` to provider block or `terraform.tfvars`  
`go build` fails | Go version too old | Upgrade to Go 1.21+  
Warning: "Provider development overrides are in effect" | Old `dev.tfrc` with `dev_overrides` block | Re-run `./install.sh` â it rewrites `dev.tfrc` to use `filesystem_mirror`  
`lstat ~/.terraform.d/plugins: no such file or directory` | Mirror directory not created yet | Re-run `./install.sh` to create the mirror path and install binary  
  
* * *

## See AlsoÂ¶

  * [14 â Docker Workspace](https://docs.enlightcloud.com/latest/Terraform/terraform-provider/14-terraform-docker-workspace.md) â run everything inside Docker, no local Go needed
  * [12 â Drift Detection](https://docs.enlightcloud.com/latest/Terraform/terraform-provider/12-drift-detection.md) â detect when live state diverges from `.tfstate`
  * [13 â Policy Engine](https://docs.enlightcloud.com/latest/Terraform/terraform-provider/13-policy-engine.md) â enforce constraints before `terraform apply`


