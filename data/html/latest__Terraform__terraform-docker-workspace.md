---
source_url: "https://docs.enlightcloud.com/latest/Terraform/terraform-docker-workspace/"
title: "Terraform Docker Workspace â Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:30.128981+00:00"
---

# Terraform Docker Workspace â Usage GuideÂ¶

The eNlight Code Generator ships a **self-contained interactive Docker workspace** that:

  * Builds all generated Terraform providers (Cloud, Quota, Network, Alerts, IAM, Identity-Service, eNlight combined)
  * Installs them into a local filesystem mirror at `/mirror` â no public registry, no internet required
  * Configures `~/.terraformrc` with `filesystem_mirror` so `terraform init` works with **no warnings**
  * Runs `terraform init` in every example directory during image build
  * Drops you into a persistent `bash` shell where you can edit `.tf` files and run Terraform immediately



* * *

## PrerequisitesÂ¶

Requirement | Version | Notes  
---|---|---  
Docker | >= 24 | `docker --version`  
Docker Compose | >= 2.0 | `docker compose version`  
eNlight API access | â | API URL + API key (for `plan`/`apply`)  
  
No local Go, Terraform, or SDK installation required â everything runs inside the container.

* * *

## How Provider Installation WorksÂ¶

Providers are installed into a local filesystem mirror at `/mirror`. Terraform reads this mirror instead of the public registry â no warning, no internet required.

`terraform init` works normally and produces no warnings. Run it once per example directory.

* * *

## Generated ProvidersÂ¶

Workspace | Terraform Source | OpenAPI Spec  
---|---|---  
`cloud/` | `enlight/cloud` | `Cloud.yaml`  
`quota/` | `enlight/quota` | `Quota.yaml`  
`network/` | `enlight/network` | `Network.yaml`  
`alerts/` | `enlight/alerts` | `Alerts.yaml`  
`iam/` | `enlight/iam` | `IAM.yaml`  
`identity-service/` | `enlight/identity-service` | `Identity-Service.yaml`  
`enlight/` | `enlight/enlight` | All specs merged  
  
* * *

## Step 1 â Generate the ProvidersÂ¶

If not already done, generate all Terraform providers first:
    
    
    cd code-generator
    make gen-terraform       # generate per-spec providers
    # OR generate everything:
    make gen-all
    

This creates `generated/<spec>/terraform-provider/` for each spec.

* * *

## Step 2 â Build the Workspace ImageÂ¶
    
    
    make tf-build
    

This runs `docker compose -f docker-compose.terraform.yml build` and:

  1. Compiles all provider binaries (`go mod tidy && go build`)
  2. Installs each binary into `/mirror/registry.terraform.io/enlight/<spec>/1.0.0/linux_amd64/`
  3. Writes `~/.terraformrc` with `filesystem_mirror` pointing to `/mirror`
  4. Copies all generated example configs into `/workspace/`
  5. Runs `terraform init` in every example directory (mirror is ready, no registry contact)



**First build takes ~5â10 minutes** (downloads Go modules). Subsequent builds use the Docker layer cache and are fast.

* * *

## Step 3 â Open an Interactive ShellÂ¶
    
    
    make tf-shell
    

You are now inside the container at `/workspace`. The bash prompt shows your current directory.
    
    
    === eNlight Terraform Workspace ===
    Providers: cloud | quota | network | alerts | iam | identity-service | enlight
    Tip: cd /workspace/cloud/examples/vms && nano terraform.tfvars && terraform init && terraform plan
         cat /workspace/README.md  for full guide
    
    root@container:/workspace#
    

### Provider-specific shellsÂ¶

Jump directly into a provider workspace:
    
    
    make tf-shell-cloud             # opens at /workspace/cloud/
    make tf-shell-quota             # opens at /workspace/quota/
    make tf-shell-network           # opens at /workspace/network/
    make tf-shell-alerts            # opens at /workspace/alerts/
    make tf-shell-iam               # opens at /workspace/iam/
    make tf-shell-identity-service  # opens at /workspace/identity-service/
    make tf-shell-enlight           # opens at /workspace/enlight/ (all specs merged)
    

* * *

## Step 4 â Set API CredentialsÂ¶

Each example directory has its own `terraform.tfvars`. Edit the one in your working directory:
    
    
    cd /workspace/cloud/examples/vms
    nano terraform.tfvars
    
    
    
    api_url  = "http://<your-api-host>:<port>"   # replace with your spec's API URL
    api_key  = "<your-bearer-token>"
    insecure = true
    

* * *

## Step 5 â Browse Available ExamplesÂ¶
    
    
    ls /workspace/                      # cloud/  quota/  network/  alerts/  iam/  identity-service/  enlight/
    ls /workspace/cloud/examples/       # vms/  compute/  networking/  gpu/  storage/  ...
    

* * *

## Step 6 â Run Terraform CommandsÂ¶
    
    
    cd /workspace/cloud/examples/vms
    nano terraform.tfvars    # set api_url + api_key
    
    terraform init
    terraform plan
    terraform apply
    terraform destroy
    

### Available Terraform commandsÂ¶

Command | Purpose  
---|---  
`terraform validate` | Check HCL syntax â no API needed  
`terraform plan` | Show what would be created/changed/deleted  
`terraform apply` | Create or update resources  
`terraform destroy` | Delete all resources in this config  
`terraform show` | Show current state  
`terraform state list` | List all resources in state  
`terraform output` | Show output values  
`terraform refresh` | Sync state with live API  
  
> `terraform init` is already run during image build. You only need it again if you create a new custom directory (see Editing section below).

* * *

## Step 7 â Switch Between ProvidersÂ¶

Each provider is a separate workspace directory. Switch freely:
    
    
    # Cloud provider
    cd /workspace/cloud/examples/networking
    terraform plan
    
    # Quota provider
    cd /workspace/quota/examples/complete
    terraform plan
    
    # eNlight combined provider (all specs merged)
    cd /workspace/enlight/examples/vms
    terraform plan
    

* * *

## Workspace LayoutÂ¶
    
    
    /workspace/
    âââ README.md
    âââ cloud/
    â   âââ examples/
    â       âââ vms/
    â       â   âââ main.tf
    â       â   âââ terraform.tfvars   â edit api_url + api_key here
    â       âââ compute/
    â       âââ networking/
    â       âââ gpu/
    â       âââ storage/
    â       âââ complete/
    âââ quota/examples/...
    âââ network/examples/...
    âââ alerts/examples/...
    âââ iam/examples/...
    âââ identity-service/examples/...
    âââ enlight/examples/...          â combined provider (all specs merged)
    

> Every example directory has its own `terraform.tfvars` â edit the one in your working directory.  
>  Providers are resolved from `/mirror` via `filesystem_mirror` in `/root/.terraformrc` â no warnings.

* * *

## Editing `.tf` FilesÂ¶

Edit configuration files directly inside the container:
    
    
    nano /workspace/cloud/examples/vms/main.tf
    vim  /workspace/cloud/examples/vms/main.tf
    

Or create your own workspace directory:
    
    
    mkdir -p /workspace/cloud/my-infra
    cp /workspace/cloud/examples/vms/main.tf /workspace/cloud/my-infra/
    cp /workspace/cloud/examples/vms/terraform.tfvars /workspace/cloud/my-infra/
    nano /workspace/cloud/my-infra/main.tf
    cd /workspace/cloud/my-infra
    terraform init
    terraform plan
    

* * *

## Workspace PersistenceÂ¶

The `/workspace` directory is backed by a **named Docker volume** (`terraform-workspace`). Your edits, state files, and `.tfvars` changes **persist between container restarts** :
    
    
    make tf-shell      # edit files, run terraform, exit
    make tf-shell      # re-enter â all changes still there
    

### Reset the workspaceÂ¶

To start completely fresh (removes all edits and state):
    
    
    make tf-workspace-reset
    

* * *

## Make Targets ReferenceÂ¶

Target | Description  
---|---  
`make tf-build` | Build the workspace Docker image (all 7 providers)  
`make tf-shell` | Open interactive shell at `/workspace`  
`make tf-shell-cloud` | Open shell in `/workspace/cloud/`  
`make tf-shell-quota` | Open shell in `/workspace/quota/`  
`make tf-shell-network` | Open shell in `/workspace/network/`  
`make tf-shell-alerts` | Open shell in `/workspace/alerts/`  
`make tf-shell-iam` | Open shell in `/workspace/iam/`  
`make tf-shell-identity-service` | Open shell in `/workspace/identity-service/`  
`make tf-shell-enlight` | Open shell in `/workspace/enlight/` (all specs merged)  
`make tf-validate` | Validate all providers' example configs  
`make tf-plan PROVIDER=cloud EXAMPLE=vms` | Run `terraform plan` for a specific example  
`make tf-workspace-reset` | Delete workspace volume (fresh start)  
  
* * *

## Shell Script LauncherÂ¶
    
    
    # Open workspace shell
    ./docker/start-terraform-workspace.sh
    
    # Jump to a specific provider workspace
    ./docker/start-terraform-workspace.sh cloud
    
    # Jump to a specific example directory
    ./docker/start-terraform-workspace.sh cloud vms
    
    # Run a terraform command directly (non-interactive)
    ./docker/start-terraform-workspace.sh cloud vms validate
    ./docker/start-terraform-workspace.sh cloud vms plan
    ./docker/start-terraform-workspace.sh cloud vms apply
    ./docker/start-terraform-workspace.sh cloud vms destroy
    

* * *

## DebuggingÂ¶

A quick escalation ladder â start at the top and work down only if the previous step doesn't resolve it.

* * *

### Level 1 â Syntax and config check (no API required)Â¶
    
    
    terraform fmt           # reformat .tf files in place
    terraform validate      # catch syntax errors and type mismatches
    

`validate` contacts no API â it only parses HCL. Always run this first.

* * *

### Level 2 â Preview what would happenÂ¶
    
    
    terraform plan                          # uses terraform.tfvars by default
    terraform plan -var-file=terraform.tfvars   # explicit (useful in custom dirs)
    terraform plan -refresh=false           # skip live-API state refresh (faster)
    terraform plan -target=enlight_cloud_vms.my_vm   # plan a single resource only
    

Reading plan output: \- `+` green â will be created \- `~` yellow â will be updated in-place \- `-/+` red â will be destroyed and recreated (destructive!) \- `-` red â will be destroyed

* * *

### Level 3 â Inspect current stateÂ¶
    
    
    terraform state list                         # list every resource in state
    terraform state show enlight_cloud_vms.my_vm  # dump full state for one resource
    terraform show                               # show entire state in human-readable form
    terraform show -json | jq .                  # full JSON (pipe into jq for filtering)
    terraform output                             # show declared output values
    terraform output -json | jq .               # JSON outputs
    

* * *

### Level 4 â Verbose provider logsÂ¶

Increase log verbosity to see every HTTP request the provider makes:
    
    
    # Inside the container â prefix any terraform command:
    TF_LOG=DEBUG terraform plan
    TF_LOG=TRACE terraform apply   # maximum verbosity
    
    # Log to a file instead of stdout:
    TF_LOG=DEBUG TF_LOG_PATH=/tmp/tf-debug.log terraform plan
    cat /tmp/tf-debug.log          # review after the run
    
    # Log levels (most â least verbose):
    #   TRACE  â every function call and HTTP body
    #   DEBUG  â HTTP requests/responses, provider decisions
    #   INFO   â major lifecycle events
    #   WARN   â warnings only
    #   ERROR  â errors only
    

> Set on the host before entering the container if you want the log level baked into the shell: 
>     
>     
>     export TF_LOG=DEBUG
>     make tf-shell
>     

* * *

### Level 5 â Sync and refresh stateÂ¶
    
    
    # Pull fresh state from the live API (updates .tfstate without changing resources):
    terraform refresh
    
    # Force re-read a single resource without changing others:
    terraform apply -refresh-only -target=enlight_cloud_vms.my_vm
    

Use `refresh` when the live infrastructure changed outside of Terraform (manual edits, other tools) and the state file is out of sync.

* * *

### Level 6 â Import existing resources into stateÂ¶

If a resource already exists in the API but isn't tracked by Terraform:
    
    
    # terraform import <resource_type>.<name> <remote_id>
    terraform import enlight_cloud_vms.my_vm <vm-guid-from-api>
    
    # Verify the import worked:
    terraform state show enlight_cloud_vms.my_vm
    terraform plan   # should show no changes if .tf matches reality
    

* * *

### Level 7 â State surgery (use carefully)Â¶
    
    
    # Remove a resource from state without destroying it in the API:
    terraform state rm enlight_cloud_vms.my_vm
    
    # Rename a resource in state (after refactoring .tf):
    terraform state mv enlight_cloud_vms.old_name enlight_cloud_vms.new_name
    
    # Pull raw state JSON (read-only):
    terraform state pull | jq .resources
    
    # Overwrite remote state with a local file (dangerous â backup first):
    cp terraform.tfstate terraform.tfstate.bak
    terraform state push terraform.tfstate
    

* * *

### Level 8 â Full recovery (last resort)Â¶
    
    
    # Wipe all local state and start fresh â resources remain in API:
    rm -f terraform.tfstate terraform.tfstate.backup
    terraform import ...   # re-import resources you still need
    
    # OR â nuclear option: destroy everything and rebuild:
    terraform destroy      # removes all resources from API
    terraform apply        # recreate from scratch
    

> Before destroying, verify what will be removed: `terraform plan -destroy`

* * *

### Quick reference cardÂ¶
    
    
    terraform fmt          # format code
    terraform validate     # syntax check (no API)
    terraform plan         # preview changes
    terraform plan -target=<resource>   # preview one resource
    terraform apply        # apply safely (prompts for confirmation)
    terraform apply -auto-approve       # apply without prompt (CI/scripts)
    terraform destroy      # tear down all resources
    terraform destroy -target=<resource>  # destroy one resource only
    terraform state list   # what's in state
    terraform state show <resource>     # details for one resource
    terraform refresh      # sync state with live API
    terraform import <type>.<name> <id> # bring existing resource under management
    terraform output       # show outputs
    TF_LOG=DEBUG terraform plan         # debug API calls
    

* * *

## CI/CD IntegrationÂ¶

Use the workspace image in automated pipelines â no interactive shell needed.

### GitHub ActionsÂ¶
    
    
    name: Terraform Plan
    on: [push]
    
    jobs:
      plan:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v3
    
          - name: Build workspace image
            run: |
              cd code-generator
              docker compose -f docker-compose.terraform.yml build
    
          - name: Terraform validate
            run: |
              docker compose -f code-generator/docker-compose.terraform.yml run --rm \
                terraform-workspace \
                bash -c "cd /workspace/cloud/examples/vms && terraform validate"
    
          - name: Terraform plan
            env:
              ENLIGHT_API_URL: ${{ vars.ENLIGHT_API_URL }}
              ENLIGHT_API_KEY: ${{ secrets.ENLIGHT_API_KEY }}
            run: |
              docker compose -f code-generator/docker-compose.terraform.yml run --rm \
                -e ENLIGHT_API_URL -e ENLIGHT_API_KEY \
                terraform-workspace \
                bash -c "cd /workspace/cloud/examples/vms && \
                         terraform plan \
                           -var='api_url=$ENLIGHT_API_URL' \
                           -var='api_key=$ENLIGHT_API_KEY' \
                           -input=false"
    

> `terraform init` is already done during image build â no extra step needed in CI.

* * *

## TroubleshootingÂ¶

Problem | Cause | Fix  
---|---|---  
`make tf-build` fails on `go build` | Go module download failed | Check internet connectivity during build  
`terraform validate` passes but `plan` errors | API URL/key wrong | Edit `terraform.tfvars` with real values  
`provider not found` error | Binary missing from mirror | Rebuild image: `make tf-build`  
`doesn't match any of the checksums previously recorded` | Provider rebuilt but volume has stale `.terraform.lock.hcl` | Startup script auto-fixes this on every `make tf-shell`. If it persists: `make tf-workspace-reset && make tf-build`  
`Error: API error 401` | Wrong API key | Update `api_key` in `terraform.tfvars`  
`Error: API error 404` | Wrong API URL | Update `api_url` in `terraform.tfvars`  
`Error: API error 409 Conflict` | Resource already exists in API but not in state | `terraform import <type>.<name> <remote-id>` to bring it under management  
`Error: API error 422` | Invalid field value rejected by API | Check `terraform plan` output â field has wrong type or violates a constraint  
`Error: timeout` | API slow or unreachable | `TF_LOG=DEBUG terraform plan` to see which request hung; check `api_url`  
Plan shows destroy+recreate (`-/+`) unexpectedly | Computed/immutable field changed | Read provider docs for that resource â some fields force replacement  
`state list` shows resource but API shows it deleted | Out-of-band deletion (manual, other tool) | `terraform state rm <resource>` then re-import or re-apply  
`apply` partially succeeded, left in broken state | API error mid-apply | Run `terraform plan` to see what remains; apply or destroy as needed  
`terraform refresh` changes state unexpectedly | Live resources drifted from config | Review with `terraform show`, reconcile config or re-import  
File edits lost after exit | Volume not attached | Run via `make tf-shell`, not `docker run` directly  
Want fresh workspace | Stale state files or lock files | `make tf-workspace-reset`  
No output from `terraform output` | No `output` blocks in `main.tf` | Add `output` blocks â see [15 â Terraform Outputs](https://docs.enlightcloud.com/latest/Terraform/terraform-docker-workspace/15-terraform-outputs.md)  
  
* * *

## See AlsoÂ¶

  * [01 â Terraform Provider](https://docs.enlightcloud.com/latest/Terraform/terraform-docker-workspace/01-terraform-provider.md) â building and using the provider without Docker
  * [12 â Drift Detection](https://docs.enlightcloud.com/latest/Terraform/terraform-docker-workspace/12-drift-detection.md) â detect when live state diverges from `.tfstate`
  * [13 â Policy Engine](https://docs.enlightcloud.com/latest/Terraform/terraform-docker-workspace/13-policy-engine.md) â enforce constraints before `terraform apply`
  * [00 â Prerequisites](https://docs.enlightcloud.com/latest/Terraform/terraform-docker-workspace/00-prerequisites.md) â all runtime requirements


