---
source_url: "https://docs.enlightcloud.com/latest/Terraform/dotnet-sdk/"
title: ".NET / C# SDK â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:43.164885+00:00"
---

# .NET / C# SDK â Client Usage GuideÂ¶

The generated .NET SDK is a **NuGet-compatible C# client library** using RestSharp for HTTP calls. Use it in ASP.NET Web APIs, Azure Functions, WPF desktop apps, console tools, and any .NET 6+ project.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
.NET | >= 6.0  
NuGet | any (included with .NET SDK)  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/dotnet-sdk/
    âââ EnlightSdk/
    â   âââ ApiClient.cs         â async HTTP client
    â   âââ Models/              â C# POCOs
    â   â   âââ Vm.cs
    â   â   âââ ComputeNode.cs
    â   â   âââ ...
    â   âââ Api/                 â endpoint methods per tag
    â       âââ VmsApi.cs
    â       âââ ComputeApi.cs
    â       âââ ...
    âââ EnlightSdk.csproj
    âââ README.md
    

* * *

## Step 1 â Add to Your ProjectÂ¶

### Option A â Add project referenceÂ¶
    
    
    dotnet add reference /path/to/generated/eNlight/dotnet-sdk/EnlightSdk/EnlightSdk.csproj
    

Or in your `.csproj`:
    
    
    <ItemGroup>
      <ProjectReference Include="../generated/eNlight/dotnet-sdk/EnlightSdk/EnlightSdk.csproj" />
    </ItemGroup>
    

### Option B â Pack as NuGet and installÂ¶
    
    
    cd generated/<spec-name>/dotnet-sdk/EnlightSdk
    dotnet pack -c Release
    dotnet add package YourOrg.EnlightSdk --source ./bin/Release
    

* * *

## Step 2 â Initialize the ClientÂ¶
    
    
    using EnlightSdk;
    
    var client = new ApiClient(
        baseUrl: Environment.GetEnvironmentVariable("ENLIGHT_API_URL")!,
        apiKey: Environment.GetEnvironmentVariable("ENLIGHT_API_KEY")
    );
    
    // Or with bearer token
    var client = new ApiClient(
        baseUrl: Environment.GetEnvironmentVariable("ENLIGHT_API_URL")!,
        bearerToken: Environment.GetEnvironmentVariable("ENLIGHT_BEARER_TOKEN")
    );
    

### Configuring TimeoutÂ¶

The default request timeout is **30 seconds**. Override it via the `Configuration` class:
    
    
    using EnlightSdk;
    
    var config = new Configuration
    {
        BasePath      = Environment.GetEnvironmentVariable("ENLIGHT_API_URL")!,
        ApiKey        = Environment.GetEnvironmentVariable("ENLIGHT_API_KEY") ?? string.Empty,
        TimeoutSeconds = 120,   // increase for slow API endpoints
    };
    
    var client = new ApiClient(config);
    

* * *

## Step 3 â Make API CallsÂ¶

All methods are `async` and return `Task<T>`.

### List ResourcesÂ¶
    
    
    var vms = await client.GetAsync<List<Dictionary<string, object>>>("/vms");
    Console.WriteLine($"Total VMs: {vms.Count}");
    foreach (var vm in vms)
    {
        Console.WriteLine($"{vm["name"]} - {vm["status"]}");
    }
    

### Get a Single ResourceÂ¶
    
    
    var vm = await client.GetAsync<Dictionary<string, object>>($"/vms/{vmGuid}");
    Console.WriteLine($"VM {vm["name"]} is {vm["status"]}");
    

### Create a ResourceÂ¶
    
    
    var newVm = await client.PostAsync<Dictionary<string, object>>("/vms", new {
        name = "web-server-01",
        vmm_id = "vmm-abc123",
        template_name = "ubuntu-22.04",
        min_cpu = 2,
        max_cpu = 4,
        min_ram = 4096,
        max_ram = 8192,
    });
    Console.WriteLine($"Created VM: {newVm["vm_guid"]}");
    

### Update a ResourceÂ¶
    
    
    await client.PutAsync($"/vms/{vmGuid}", new { max_cpu = 8, max_ram = 16384 });
    

### Delete a ResourceÂ¶
    
    
    await client.DeleteAsync($"/vms/{vmGuid}");
    Console.WriteLine("VM deleted");
    

* * *

## Real-World Use CasesÂ¶

### 1\. ASP.NET Core ControllerÂ¶
    
    
    using Microsoft.AspNetCore.Mvc;
    using EnlightSdk;
    
    [ApiController]
    [Route("api/[controller]")]
    public class VmsController : ControllerBase
    {
        private readonly ApiClient _client;
    
        public VmsController(IConfiguration config)
        {
            _client = new ApiClient(
                config["Enlight:ApiUrl"]!,
                config["Enlight:ApiKey"]
            );
        }
    
        [HttpGet]
        public async Task<IActionResult> List()
        {
            var vms = await _client.GetAsync<List<object>>("/vms");
            return Ok(vms);
        }
    
        [HttpPost]
        public async Task<IActionResult> Create([FromBody] object body)
        {
            var vm = await _client.PostAsync<object>("/vms", body);
            return Created("", vm);
        }
    
        [HttpDelete("{id}")]
        public async Task<IActionResult> Delete(string id)
        {
            await _client.DeleteAsync($"/vms/{id}");
            return NoContent();
        }
    }
    

### 2\. appsettings.json ConfigurationÂ¶
    
    
    {
      "Enlight": {
        "ApiUrl": "https://api.example.com",
        "ApiKey": ""
      }
    }
    

Load from environment in production:
    
    
    export Enlight__ApiUrl="https://api.example.com"
    export Enlight__ApiKey="your-api-key"
    

### 3\. Azure FunctionÂ¶
    
    
    using Microsoft.Azure.Functions.Worker;
    using Microsoft.Azure.Functions.Worker.Http;
    using EnlightSdk;
    
    public class VMInventoryFunction
    {
        private readonly ApiClient _client;
    
        public VMInventoryFunction()
        {
            _client = new ApiClient(
                baseUrl: Environment.GetEnvironmentVariable("ENLIGHT_API_URL")!,
                apiKey: Environment.GetEnvironmentVariable("ENLIGHT_API_KEY")
            );
        }
    
        [Function("VMInventory")]
        public async Task<HttpResponseData> Run(
            [HttpTrigger(AuthorizationLevel.Function, "get")] HttpRequestData req)
        {
            var vms = await _client.GetAsync<List<object>>("/vms");
            var response = req.CreateResponse(System.Net.HttpStatusCode.OK);
            await response.WriteAsJsonAsync(vms);
            return response;
        }
    }
    

### 4\. Console App â VM Inventory ReportÂ¶
    
    
    using EnlightSdk;
    
    var client = new ApiClient(
        baseUrl: Environment.GetEnvironmentVariable("ENLIGHT_API_URL")!,
        apiKey: Environment.GetEnvironmentVariable("ENLIGHT_API_KEY")
    );
    
    var vms = await client.GetAsync<List<Dictionary<string, object>>>("/vms");
    var running = vms.Where(v => v["status"]?.ToString() == "running").ToList();
    var stopped = vms.Where(v => v["status"]?.ToString() == "stopped").ToList();
    
    Console.WriteLine($"Total VMs : {vms.Count}");
    Console.WriteLine($"Running   : {running.Count}");
    Console.WriteLine($"Stopped   : {stopped.Count}");
    
    if (stopped.Any())
    {
        Console.WriteLine("\nStopped VMs:");
        foreach (var vm in stopped)
            Console.WriteLine($"  - {vm["name"]} ({vm["vm_guid"]})");
    }
    

### 5\. Parallel VM ProvisioningÂ¶
    
    
    using EnlightSdk;
    
    var client = new ApiClient(
        baseUrl: Environment.GetEnvironmentVariable("ENLIGHT_API_URL")!,
        apiKey: Environment.GetEnvironmentVariable("ENLIGHT_API_KEY")
    );
    
    var tasks = Enumerable.Range(1, 5).Select(i =>
        client.PostAsync<Dictionary<string, object>>("/vms", new {
            name = $"worker-{i:D2}",
            vmm_id = "vmm-abc123",
            template_name = "ubuntu-22.04",
            min_cpu = 2,
            max_cpu = 4,
            min_ram = 4096,
            max_ram = 8192,
        })
    );
    
    var results = await Task.WhenAll(tasks);
    Console.WriteLine($"Created {results.Length} VMs");
    

* * *

## Error HandlingÂ¶
    
    
    try
    {
        var vm = await client.GetAsync<Dictionary<string, object>>($"/vms/{vmGuid}");
    }
    catch (ApiException ex) when (ex.StatusCode == 404)
    {
        Console.Error.WriteLine("VM not found");
    }
    catch (ApiException ex) when (ex.StatusCode == 401)
    {
        Console.Error.WriteLine("Authentication failed â check ENLIGHT_API_KEY");
    }
    catch (HttpRequestException ex)
    {
        Console.Error.WriteLine($"Network error: {ex.Message}");
    }
    

* * *

## NuGet Dependencies (generated `.csproj`)Â¶
    
    
    <PackageReference Include="RestSharp" Version="110.2.0" />
    <PackageReference Include="Newtonsoft.Json" Version="13.0.3" />
    

* * *

## CI/CD IntegrationÂ¶

### GitHub ActionsÂ¶
    
    
    - name: Run .NET inventory check
      env:
        ENLIGHT_API_URL: ${{ vars.ENLIGHT_API_URL }}
        ENLIGHT_API_KEY: ${{ secrets.ENLIGHT_API_KEY }}
      run: |
        dotnet run --project tools/InventoryCheck/
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`Project reference not found` | Wrong path | Check path in `.csproj` ProjectReference  
`401 Unauthorized` | Bad API key | Check `ENLIGHT_API_KEY` / `Enlight__ApiKey`  
`HttpRequestException` | Wrong API URL | Check `ENLIGHT_API_URL`  
`TargetFramework` mismatch | SDK targets different .NET | Edit `EnlightSdk.csproj` `TargetFramework` to match your project  
Null reference on env var | Env var not set | Ensure variables are exported before running  
  
* * *

## See AlsoÂ¶

  * [Java SDK Guide](https://docs.enlightcloud.com/latest/Terraform/dotnet-sdk/08-java-sdk.md) â for Java / Spring Boot applications
  * [TypeScript SDK Guide](https://docs.enlightcloud.com/latest/Terraform/dotnet-sdk/05-typescript-sdk.md) â for Node.js backends


