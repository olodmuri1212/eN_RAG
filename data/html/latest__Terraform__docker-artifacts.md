---
source_url: "https://docs.enlightcloud.com/latest/Terraform/docker-artifacts/"
title: "Docker Artifacts â Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:27.429534+00:00"
---

# Docker Artifacts â Usage GuideÂ¶

Run any generated artifact (CLI, SDKs, Swagger UI, policy engine, drift detector, etc.) inside a Docker container â no local Python, Node.js, Go, Java, or .NET installation required.

* * *

## PrerequisitesÂ¶

Requirement | Version | Notes  
---|---|---  
Docker | >= 24 | `docker --version`  
Docker Compose | >= 2.0 | `docker compose version`  
make | any | Pre-installed on Linux/macOS  
  
* * *

## FilesÂ¶

File | Purpose  
---|---  
`Dockerfile.artifacts` | Multi-stage Dockerfile â one build target per artifact type  
`docker-compose.artifacts.yml` | Compose services â one per artifact, `SPEC_NAME` selects the spec  
`Makefile` | Convenience targets â `make artifact-cli`, `make artifact-swagger`, etc.  
  
* * *

## Selecting a SpecÂ¶

Every `make artifact-*` target accepts `SPEC_NAME=` to choose which spec's artifact to run.

Value | Spec  
---|---  
`Cloud` (default) | Cloud spec â 196 endpoints  
`Quota` | Quota spec â 24 endpoints  
`Network` | Network/IPAM spec â 156 endpoints  
`Alerts` | Alerts spec â 47 endpoints  
`IAM` | IAM spec â 50 endpoints  
`Identity_Service` | Identity Service spec â 25 endpoints  
`enlight` | Combined â all specs merged (498 endpoints)  
      
    
    make artifact-cli SPEC_NAME=Quota
    make artifact-swagger SPEC_NAME=Network
    make artifact-go-sdk SPEC_NAME=enlight
    

* * *

## All TargetsÂ¶

Run `make help` to see the full list. Quick reference:

### API DocumentationÂ¶
    
    
    make artifact-swagger                     # Cloud spec on http://localhost:8080
    make artifact-swagger SPEC_NAME=Network   # Network spec on http://localhost:8080
    

Opens an Nginx-served Swagger UI in your browser. Press `Ctrl+C` to stop.

* * *

### CLI ToolÂ¶
    
    
    make artifact-cli                         # Cloud CLI â prints enlight --help
    make artifact-cli SPEC_NAME=enlight       # Combined CLI
    

The container installs the CLI and runs `enlight --help`. To use it interactively:
    
    
    SPEC_NAME=Cloud docker compose -f docker-compose.artifacts.yml run --rm cli bash
    # Then inside the container:
    enlight --help
    enlight vms list --api-url https://your-api.example.com --api-key YOUR_KEY
    

* * *

### Interactive TerminalÂ¶
    
    
    make artifact-terminal                    # starts the Python REPL shell
    make artifact-terminal SPEC_NAME=Quota
    

Drops into the interactive terminal. Type `help` inside the shell for available commands.

* * *

### SDKsÂ¶
    
    
    make artifact-python-sdk   SPEC_NAME=Cloud   # installs + smoke-tests Python SDK
    make artifact-ts-sdk       SPEC_NAME=Cloud   # npm install + tsc compile
    make artifact-js-sdk       SPEC_NAME=Cloud   # npm install + require smoke-test
    make artifact-go-sdk       SPEC_NAME=Cloud   # go mod tidy + go build
    make artifact-java-sdk     SPEC_NAME=Cloud   # mvn compile
    make artifact-dotnet-sdk   SPEC_NAME=Cloud   # dotnet build
    

Each container installs/builds the SDK and prints a success message. Exit code 0 = OK.

* * *

### IaC â Terraform ProviderÂ¶
    
    
    make artifact-terraform SPEC_NAME=Cloud
    

Builds the Terraform provider binary inside a container and lists the example configs. For an interactive workspace with all 7 providers pre-installed, use the Terraform workspace instead â see [14 â Docker Workspace](https://docs.enlightcloud.com/latest/Terraform/docker-artifacts/14-terraform-docker-workspace.md).

* * *

### IaC â Pulumi SDKÂ¶
    
    
    make artifact-pulumi SPEC_NAME=Cloud
    

Installs the Pulumi TypeScript SDK via npm. Set `PULUMI_ACCESS_TOKEN` if you need to run `pulumi up`:
    
    
    PULUMI_ACCESS_TOKEN=your-token make artifact-pulumi SPEC_NAME=Cloud
    

* * *

### IaC â CloudFormation EngineÂ¶
    
    
    make artifact-cfn SPEC_NAME=Cloud
    

Installs the CloudFormation engine and runs `enlight-cfn --help`. To deploy a stack, mount your template directory:
    
    
    mkdir -p stacks
    # Place your stack YAML files in stacks/
    SPEC_NAME=Cloud docker compose -f docker-compose.artifacts.yml run --rm cloudformation \
      enlight-cfn create-stack --template /stacks/my-stack.yaml \
        --api-url https://your-api.example.com --api-key YOUR_KEY
    

* * *

### Operations â Drift DetectionÂ¶
    
    
    make artifact-drift SPEC_NAME=Cloud
    

Builds the drift detector binary and runs `drift-detector --help`. To detect drift against live state, place your `terraform.tfstate` in the repo root (it is mounted read-only):
    
    
    cp /path/to/your/terraform.tfstate .
    SPEC_NAME=Cloud docker compose -f docker-compose.artifacts.yml run --rm drift-detector \
      drift-detector --state /state/terraform.tfstate \
        --api-url https://your-api.example.com --api-key YOUR_KEY
    

* * *

### Operations â Policy Engine (OPA)Â¶
    
    
    make artifact-policy SPEC_NAME=Cloud
    

Runs `opa check` against all generated OPA policies. To validate a Terraform plan:
    
    
    # Generate a plan JSON first (from your local Terraform or the workspace container):
    terraform plan -out=tfplan.binary && terraform show -json tfplan.binary > tfplan.json
    
    # Then validate:
    SPEC_NAME=Cloud docker compose -f docker-compose.artifacts.yml run --rm policy-engine \
      opa eval -d /artifact/opa/ -i /input/tfplan.json 'data.enlight.policy.deny'
    

* * *

## Passing API CredentialsÂ¶

Set environment variables on the host â they are passed through to every container:
    
    
    export ENLIGHT_API_URL=https://your-enlight-api.example.com
    export ENLIGHT_API_KEY=your-api-key-here
    
    make artifact-cli SPEC_NAME=enlight
    

Or inline for a single command:
    
    
    ENLIGHT_API_URL=https://api.example.com ENLIGHT_API_KEY=secret make artifact-cli
    

* * *

## Rebuilding ImagesÂ¶

Docker caches build layers. If you update `generated/` content, force a rebuild:
    
    
    SPEC_NAME=Cloud docker compose -f docker-compose.artifacts.yml build --no-cache cli
    

Or rebuild all at once:
    
    
    docker compose -f docker-compose.artifacts.yml build --no-cache
    

* * *

## Related GuidesÂ¶

  * [14 â Terraform Docker Workspace](https://docs.enlightcloud.com/latest/Terraform/docker-artifacts/14-terraform-docker-workspace.md) â interactive Terraform workspace with all 7 providers
  * [02 â CLI Tool](https://docs.enlightcloud.com/latest/Terraform/docker-artifacts/02-cli-tool.md) â CLI commands reference
  * [13 â Policy Engine](https://docs.enlightcloud.com/latest/Terraform/docker-artifacts/13-policy-engine.md) â OPA + Sentinel details
  * [12 â Drift Detection](https://docs.enlightcloud.com/latest/Terraform/docker-artifacts/12-drift-detection.md) â drift detector usage


