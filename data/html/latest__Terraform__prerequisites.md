---
source_url: "https://docs.enlightcloud.com/latest/Terraform/prerequisites/"
title: "Prerequisites â eNlight Code GeneratorÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:05.596527+00:00"
---

# Prerequisites â eNlight Code GeneratorÂ¶

This page covers everything you need to install before you can:

  1. **Run the generator** (produce artifacts from your OpenAPI spec)
  2. **Use the generated artifacts** (deploy, build, or consume what was generated)



* * *

## Part 1 â Generator PrerequisitesÂ¶

These are required on the machine that **runs** `python generate.py` / `make generate`.

Requirement | Version | Notes  
---|---|---  
Python | >= 3.7 | `python --version` to check  
pip | any | included with Python >= 3.4  
PyYAML | any | `pip install pyyaml`  
requests | any | `pip install requests`  
Docker | any | **Optional** â only needed for TypeScript/JavaScript SDK via openapi-generator-cli. Fallback (basic structure) activates automatically if Docker is absent.  
  
### Install all generator dependencies at onceÂ¶
    
    
    cd code-generator
    pip install -r requirements.txt
    

### Verify the generator is readyÂ¶
    
    
    python generate.py --list       # lists OpenAPI specs found in specs/
    make generate                   # runs generation with current config
    

* * *

## Part 2 â Generated Artifact PrerequisitesÂ¶

Each artifact type has its own runtime requirements. Install only what you need for the artifacts you use.

* * *

### Terraform ProviderÂ¶

Requirement | Version | Install  
---|---|---  
Terraform | >= 1.0 | [terraform.io/downloads](https://developer.hashicorp.com/terraform/downloads)  
Go | >= 1.21 | [go.dev/dl](https://go.dev/dl/) â only needed to build/modify the provider  
eNlight API key | â | From eNlight dashboard  
      
    
    terraform --version    # >= 1.0
    go version             # >= 1.21 (only if building from source)
    

* * *

### CLI ToolÂ¶

Requirement | Version | Install  
---|---|---  
Python | >= 3.8 | [python.org](https://python.org)  
pip | any | included with Python  
click | >= 8.0 | installed automatically via `pip install -e .`  
requests | any | installed automatically via `pip install -e .`  
eNlight API key | â | From eNlight dashboard  
      
    
    cd generated/<spec>/cli
    pip install -e .
    enlight --help
    

* * *

### Interactive TerminalÂ¶

Requirement | Version | Install  
---|---|---  
Python | >= 3.8 | [python.org](https://python.org)  
pip | any | included with Python  
eNlight API key | â | From eNlight dashboard  
      
    
    cd generated/<spec>/interactive-terminal
    pip install -r requirements.txt
    python terminal.py
    

* * *

### Python SDKÂ¶

Requirement | Version | Install  
---|---|---  
Python | >= 3.8 | [python.org](https://python.org)  
pip | any | included with Python  
requests | any | installed automatically via `pip install -e .`  
eNlight API key | â | From eNlight dashboard  
      
    
    cd generated/<spec>/python-sdk
    pip install -e .
    

* * *

### TypeScript SDKÂ¶

Requirement | Version | Install  
---|---|---  
Node.js | >= 16 | [nodejs.org](https://nodejs.org)  
npm | >= 7 | included with Node.js  
TypeScript | >= 4.5 | `npm install -g typescript`  
eNlight API key | â | From eNlight dashboard  
      
    
    node --version    # >= 16
    cd generated/<spec>/typescript-sdk
    npm install
    npm run build
    

* * *

### Go SDKÂ¶

Requirement | Version | Install  
---|---|---  
Go | >= 1.18 | [go.dev/dl](https://go.dev/dl/)  
eNlight API key | â | From eNlight dashboard  
      
    
    go version    # >= 1.18
    cd generated/<spec>/go-sdk
    go mod tidy
    

* * *

### JavaScript SDKÂ¶

Requirement | Version | Install  
---|---|---  
Node.js | >= 14 (Node.js usage) | [nodejs.org](https://nodejs.org)  
Modern browser | Chrome 90+, Firefox 88+, Safari 14+ (browser usage) | â  
eNlight API key | â | From eNlight dashboard  
      
    
    cd generated/<spec>/javascript-sdk
    npm install
    

* * *

### Java SDKÂ¶

Requirement | Version | Install  
---|---|---  
Java | >= 11 | [adoptium.net](https://adoptium.net)  
Maven | >= 3.6 | [maven.apache.org](https://maven.apache.org)  
eNlight API key | â | From eNlight dashboard  
      
    
    java --version    # >= 11
    mvn --version     # >= 3.6
    cd generated/<spec>/java-sdk
    mvn compile
    

* * *

### .NET / C# SDKÂ¶

Requirement | Version | Install  
---|---|---  
.NET SDK | >= 6.0 | [dotnet.microsoft.com](https://dotnet.microsoft.com/download)  
eNlight API key | â | From eNlight dashboard  
      
    
    dotnet --version    # >= 6.0
    cd generated/<spec>/dotnet-sdk
    dotnet build
    

* * *

### Pulumi SDKÂ¶

Requirement | Version | Install  
---|---|---  
Pulumi CLI | >= 3.0 | `curl -fsSL https://get.pulumi.com \| sh`  
Language runtime | Node.js >= 16, Python >= 3.8, or Go >= 1.18 | depending on which SDK  
eNlight API key | â | From eNlight dashboard  
      
    
    pulumi version    # >= 3.0
    

* * *

### CloudFormation EngineÂ¶

Requirement | Version | Install  
---|---|---  
Python | >= 3.8 | [python.org](https://python.org)  
pip | any | included with Python  
PyYAML | any | installed automatically via `pip install -e .`  
requests | any | installed automatically via `pip install -e .`  
eNlight API key | â | From eNlight dashboard  
      
    
    cd generated/<spec>/cloudformation-engine
    pip install -e .
    enlight-cfn --help
    

* * *

### Drift Detection AgentÂ¶

Requirement | Version | Install  
---|---|---  
Go | >= 1.21 | [go.dev/dl](https://go.dev/dl/)  
Terraform state file | `terraform.tfstate` | produced by `terraform apply`  
eNlight API key | â | From eNlight dashboard  
      
    
    go version    # >= 1.21
    cd generated/<spec>/terraform-provider/drift-detector
    go build -o drift-detector .
    ./drift-detector --help
    

* * *

### Policy Engine (OPA + Sentinel)Â¶

**OPA:**

Requirement | Notes | Install  
---|---|---  
OPA CLI | Policy evaluation | `brew install opa` or [openpolicyagent.org/docs/latest/#running-opa](https://www.openpolicyagent.org/docs/latest/#running-opa)  
Terraform plan JSON | Input for evaluation | `terraform show -json tfplan.binary > tfplan.json`  
  
**Sentinel:**

Requirement | Notes | Install  
---|---|---  
HCP Terraform / Terraform Enterprise | Sentinel runs server-side | [hashicorp.com/products/terraform](https://www.hashicorp.com/products/terraform)  
Sentinel CLI | Local testing only | [docs.hashicorp.com/sentinel/intro/getting-started/install](https://docs.hashicorp.com/sentinel/intro/getting-started/install)  
  
* * *

## Summary TableÂ¶

Artifact | Language/Runtime | Min Version | Docker needed?  
---|---|---|---  
Generator itself | Python | 3.7 | Optional  
Terraform Provider | Terraform + Go | TF 1.0, Go 1.21 | No  
CLI Tool | Python | 3.8 | No  
Interactive Terminal | Python | 3.8 | No  
Python SDK | Python | 3.8 | No  
TypeScript SDK | Node.js + TypeScript | Node 16, TS 4.5 | No (Docker used by generator, not runtime)  
Go SDK | Go | 1.18 | No  
JavaScript SDK | Node.js or Browser | Node 14 / modern browser | No  
Java SDK | Java + Maven | Java 11, Maven 3.6 | No  
.NET SDK | .NET | 6.0 | No  
Pulumi SDK | Pulumi CLI + runtime | Pulumi 3.0 | No  
CloudFormation Engine | Python | 3.8 | No  
Drift Detection Agent | Go | 1.21 | No  
Policy Engine (OPA) | OPA CLI | latest | No  
Policy Engine (Sentinel) | HCP Terraform | â | No  
  
* * *

## eNlight API AccessÂ¶

Every generated artifact (except Swagger UI) needs an eNlight API credential:

Credential | Where to get it | How to use it  
---|---|---  
API Key | eNlight dashboard â API Keys | `--api-key` flag or `ENLIGHT_API_KEY` env var  
Bearer Token | OAuth flow / session token | `Authorization: Bearer <token>` header  
API Base URL | eNlight dashboard | `--api-url` flag or `ENLIGHT_API_URL` env var  
  
### Recommended: use environment variablesÂ¶
    
    
    export ENLIGHT_API_URL="https://api.example.com"
    export ENLIGHT_API_KEY="your-api-key-here"
    

All generated artifacts read these env vars automatically.

* * *

## See AlsoÂ¶

  * [docs/README.md](https://docs.enlightcloud.com/latest/Terraform/) â index of all client usage guides
  * [../README.md](https://docs.enlightcloud.com/latest/Terraform/README.md) â generator setup and quick start
  * [../generator-config.yaml](https://docs.enlightcloud.com/latest/Terraform/generator-config.yaml) â enable/disable specific artifacts


