---
source_url: "https://docs.enlightcloud.com/latest/Terraform/go-sdk/"
title: "Go SDK â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:44.452365+00:00"
---

# Go SDK â Client Usage GuideÂ¶

The generated Go SDK is a **Go module-ready client library** for the eNlight API. Use it in Go microservices, CLI tools, Kubernetes operators, and any Go application.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Go | >= 1.18  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/go-sdk/
    âââ client.go        â ApiClient with HTTP methods
    âââ models.go        â Go structs for all API schemas
    âââ api_vms.go       â VM endpoint methods
    âââ api_compute.go   â Compute endpoint methods
    âââ api_disks.go
    âââ go.mod
    âââ go.sum
    âââ README.md
    

* * *

## Step 1 â Add as a DependencyÂ¶

Copy the SDK into your project or reference it as a local module:
    
    
    # Option A: copy into your repo
    cp -r generated/eNlight/go-sdk/ internal/enlight/
    
    # Option B: local replace directive in go.mod
    
    
    
    // go.mod
    module github.com/your-org/your-app
    
    go 1.21
    
    require (
        github.com/your-org/enlight-go-sdk v0.1.0
    )
    
    replace github.com/your-org/enlight-go-sdk => ../generated/eNlight/go-sdk
    

Then:
    
    
    go mod tidy
    

* * *

## Step 2 â Initialize the ClientÂ¶
    
    
    package main
    
    import (
        enlight "github.com/your-org/enlight-go-sdk"
        "os"
    )
    
    func main() {
        client := enlight.NewClient(
            os.Getenv("ENLIGHT_API_URL"),
            os.Getenv("ENLIGHT_API_KEY"),
        )
        _ = client
    }
    

* * *

## Step 3 â Make API CallsÂ¶

### List ResourcesÂ¶
    
    
    vms, err := client.Get("/vms")
    if err != nil {
        log.Fatalf("failed to list VMs: %v", err)
    }
    fmt.Printf("Found %d VMs\n", len(vms))
    

### Get a Single ResourceÂ¶
    
    
    data, err := client.Get("/vms/" + vmGUID)
    if err != nil {
        log.Fatalf("VM not found: %v", err)
    }
    

### Create a ResourceÂ¶
    
    
    body := map[string]interface{}{
        "name":          "web-server-01",
        "vmm_id":        "vmm-abc123",
        "template_name": "ubuntu-22.04",
        "min_cpu":       2,
        "max_cpu":       4,
        "min_ram":       4096,
        "max_ram":       8192,
    }
    result, err := client.Post("/vms", body)
    if err != nil {
        log.Fatalf("failed to create VM: %v", err)
    }
    fmt.Printf("Created VM: %s\n", result["vm_guid"])
    

### Update a ResourceÂ¶
    
    
    update := map[string]interface{}{
        "max_cpu": 8,
        "max_ram": 16384,
    }
    _, err = client.Put("/vms/"+vmGUID, update)
    

### Delete a ResourceÂ¶
    
    
    err = client.Delete("/vms/" + vmGUID)
    if err != nil {
        log.Printf("failed to delete VM %s: %v", vmGUID, err)
    }
    

* * *

## Real-World Use CasesÂ¶

### 1\. VM Inventory CLIÂ¶
    
    
    package main
    
    import (
        "fmt"
        "log"
        "os"
    
        enlight "github.com/your-org/enlight-go-sdk"
    )
    
    func main() {
        client := enlight.NewClient(
            os.Getenv("ENLIGHT_API_URL"),
            os.Getenv("ENLIGHT_API_KEY"),
        )
    
        vms, err := client.Get("/vms")
        if err != nil {
            log.Fatal(err)
        }
    
        fmt.Printf("Total VMs: %d\n", len(vms))
        for _, vm := range vms {
            fmt.Printf("  %s\t%s\t%s\n", vm["vm_guid"], vm["name"], vm["status"])
        }
    }
    

### 2\. Kubernetes Operator PatternÂ¶
    
    
    func (r *VMReconciler) Reconcile(ctx context.Context, req ctrl.Request) (ctrl.Result, error) {
        client := enlight.NewClient(r.APIUrl, r.APIKey)
    
        // Check if VM exists in eNlight
        vm, err := client.Get("/vms/" + req.Name)
        if err != nil {
            // Create it
            _, err = client.Post("/vms", map[string]interface{}{
                "name":   req.Name,
                "vmm_id": r.DefaultVMMID,
            })
            return ctrl.Result{}, err
        }
    
        // VM exists â check desired vs actual state
        _ = vm
        return ctrl.Result{}, nil
    }
    

### 3\. HTTP Handler â Proxy APIÂ¶
    
    
    package main
    
    import (
        "encoding/json"
        "net/http"
        "os"
    
        enlight "github.com/your-org/enlight-go-sdk"
    )
    
    var client = enlight.NewClient(
        os.Getenv("ENLIGHT_API_URL"),
        os.Getenv("ENLIGHT_API_KEY"),
    )
    
    func listVMsHandler(w http.ResponseWriter, r *http.Request) {
        vms, err := client.Get("/vms")
        if err != nil {
            http.Error(w, err.Error(), http.StatusInternalServerError)
            return
        }
        w.Header().Set("Content-Type", "application/json")
        json.NewEncoder(w).Encode(vms)
    }
    
    func main() {
        http.HandleFunc("/vms", listVMsHandler)
        http.ListenAndServe(":8080", nil)
    }
    

### 4\. Parallel VM ProvisioningÂ¶
    
    
    package main
    
    import (
        "fmt"
        "sync"
        "os"
    
        enlight "github.com/your-org/enlight-go-sdk"
    )
    
    func main() {
        client := enlight.NewClient(
            os.Getenv("ENLIGHT_API_URL"),
            os.Getenv("ENLIGHT_API_KEY"),
        )
    
        var wg sync.WaitGroup
        for i := 1; i <= 5; i++ {
            wg.Add(1)
            go func(n int) {
                defer wg.Done()
                _, err := client.Post("/vms", map[string]interface{}{
                    "name":          fmt.Sprintf("worker-%02d", n),
                    "vmm_id":        "vmm-abc123",
                    "template_name": "ubuntu-22.04",
                    "min_cpu":       2,
                    "max_cpu":       4,
                    "min_ram":       4096,
                    "max_ram":       8192,
                })
                if err != nil {
                    fmt.Printf("Failed to create worker-%02d: %v\n", n, err)
                    return
                }
                fmt.Printf("Created worker-%02d\n", n)
            }(i)
        }
        wg.Wait()
    }
    

* * *

## Error HandlingÂ¶
    
    
    result, err := client.Get("/vms/" + vmGUID)
    if err != nil {
        var apiErr *enlight.APIError
        if errors.As(err, &apiErr) {
            switch apiErr.StatusCode {
            case 404:
                fmt.Println("VM not found")
            case 401:
                fmt.Println("Authentication failed")
            default:
                fmt.Printf("API error %d: %s\n", apiErr.StatusCode, apiErr.Message)
            }
        } else {
            fmt.Printf("Network error: %v\n", err)
        }
    }
    

* * *

## CI/CD IntegrationÂ¶

### GitHub ActionsÂ¶
    
    
    - name: Provision test VMs
      env:
        ENLIGHT_API_URL: ${{ vars.ENLIGHT_API_URL }}
        ENLIGHT_API_KEY: ${{ secrets.ENLIGHT_API_KEY }}
      run: |
        cd cmd/provision
        go run main.go
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`undefined: enlight.NewClient` | Wrong import path | Ensure `go.mod` replace directive is set  
`connection refused` | Wrong API URL | Check `ENLIGHT_API_URL` env var  
`401 Unauthorized` | Bad API key | Check `ENLIGHT_API_KEY` env var  
`go mod tidy` fails | Module path mismatch | Update `go.mod` module path to match actual path  
  
* * *

## See AlsoÂ¶

  * [TypeScript SDK Guide](https://docs.enlightcloud.com/latest/Terraform/go-sdk/05-typescript-sdk.md) â for Node.js applications
  * [Drift Detection Guide](https://docs.enlightcloud.com/latest/Terraform/go-sdk/12-drift-detection.md) â the drift detector is also a Go binary using the same patterns


