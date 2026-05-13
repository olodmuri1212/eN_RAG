---
source_url: "https://docs.enlightcloud.com/latest/Terraform/java-sdk/"
title: "Java SDK â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:47.104509+00:00"
---

# Java SDK â Client Usage GuideÂ¶

The generated Java SDK is a **Maven project** using OkHttp for HTTP calls and Gson for JSON serialization. Use it in Spring Boot applications, Android apps, data pipelines, and any Java 11+ project.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Java | >= 11  
Maven | >= 3.6  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/java-sdk/
    âââ src/
    â   âââ main/java/com/enlight/enlight/
    â       âââ ApiClient.java      â HTTP client with auth
    â       âââ models/             â POJOs for all API schemas
    â       â   âââ Vm.java
    â       â   âââ ComputeNode.java
    â       â   âââ ...
    â       âââ api/                â endpoint methods per tag
    â           âââ VmsApi.java
    â           âââ ComputeApi.java
    â           âââ ...
    âââ pom.xml
    âââ README.md
    

* * *

## Step 1 â Add to Your ProjectÂ¶

### Option A â Install to local Maven repoÂ¶
    
    
    cd generated/<spec-name>/java-sdk
    mvn install
    

Then in your `pom.xml`:
    
    
    <dependency>
        <groupId>com.enlight</groupId>
        <artifactId>enlight-java-sdk</artifactId>
        <version>1.0.0</version>
    </dependency>
    

### Option B â Copy source directlyÂ¶
    
    
    cp -r generated/<spec-name>/java-sdk/src/main/java/com/enlight/enlight/ \
        src/main/java/com/enlight/enlight/
    

* * *

## Step 2 â Initialize the ClientÂ¶
    
    
    import com.enlight.enlight.ApiClient;
    
    ApiClient client = new ApiClient(
        System.getenv("ENLIGHT_API_URL"),
        System.getenv("ENLIGHT_API_KEY")
    );
    
    // Or with bearer token
    ApiClient client = new ApiClient(
        System.getenv("ENLIGHT_API_URL"),
        null,  // no API key
        System.getenv("ENLIGHT_BEARER_TOKEN")
    );
    

* * *

## Step 3 â Make API CallsÂ¶

### List ResourcesÂ¶
    
    
    import com.enlight.enlight.ApiClient;
    import java.util.List;
    import java.util.Map;
    
    ApiClient client = new ApiClient(apiUrl, apiKey);
    
    // List all VMs
    List<Map<String, Object>> vms = client.get("/vms");
    System.out.println("Total VMs: " + vms.size());
    for (Map<String, Object> vm : vms) {
        System.out.println(vm.get("name") + " - " + vm.get("status"));
    }
    

### Get a Single ResourceÂ¶
    
    
    Map<String, Object> vm = client.get("/vms/" + vmGuid);
    System.out.println("VM: " + vm.get("name") + " is " + vm.get("status"));
    

### Create a ResourceÂ¶
    
    
    import java.util.HashMap;
    import java.util.Map;
    
    Map<String, Object> payload = new HashMap<>();
    payload.put("name", "web-server-01");
    payload.put("vmm_id", "vmm-abc123");
    payload.put("template_name", "ubuntu-22.04");
    payload.put("min_cpu", 2);
    payload.put("max_cpu", 4);
    payload.put("min_ram", 4096);
    payload.put("max_ram", 8192);
    
    Map<String, Object> newVm = client.post("/vms", payload);
    System.out.println("Created VM: " + newVm.get("vm_guid"));
    

### Update a ResourceÂ¶
    
    
    Map<String, Object> update = new HashMap<>();
    update.put("max_cpu", 8);
    update.put("max_ram", 16384);
    client.put("/vms/" + vmGuid, update);
    

### Delete a ResourceÂ¶
    
    
    client.delete("/vms/" + vmGuid);
    System.out.println("VM deleted");
    

* * *

## Real-World Use CasesÂ¶

### 1\. Spring Boot REST ControllerÂ¶
    
    
    @RestController
    @RequestMapping("/api")
    public class VMController {
    
        private final ApiClient enlightClient;
    
        public VMController(
            @Value("${enlight.api.url}") String apiUrl,
            @Value("${enlight.api.key}") String apiKey
        ) {
            this.enlightClient = new ApiClient(apiUrl, apiKey);
        }
    
        @GetMapping("/vms")
        public ResponseEntity<List<Map<String, Object>>> listVMs() {
            List<Map<String, Object>> vms = enlightClient.get("/vms");
            return ResponseEntity.ok(vms);
        }
    
        @PostMapping("/vms")
        public ResponseEntity<Map<String, Object>> createVM(
            @RequestBody Map<String, Object> body
        ) {
            Map<String, Object> vm = enlightClient.post("/vms", body);
            return ResponseEntity.status(201).body(vm);
        }
    
        @DeleteMapping("/vms/{id}")
        public ResponseEntity<Void> deleteVM(@PathVariable String id) {
            enlightClient.delete("/vms/" + id);
            return ResponseEntity.noContent().build();
        }
    }
    

### 2\. Spring Boot ConfigurationÂ¶
    
    
    # application.yml
    enlight:
      api:
        url: ${ENLIGHT_API_URL}
        key: ${ENLIGHT_API_KEY}
    

### 3\. Scheduled Task (Spring)Â¶
    
    
    @Component
    public class VMCleanupJob {
    
        private final ApiClient client;
    
        public VMCleanupJob(ApiClient client) {
            this.client = client;
        }
    
        @Scheduled(cron = "0 0 2 * * *")  // 2am daily
        public void cleanupStaleVMs() {
            List<Map<String, Object>> vms = client.get("/vms");
            vms.stream()
                .filter(vm -> ((String) vm.get("name")).startsWith("ci-"))
                .forEach(vm -> {
                    client.delete("/vms/" + vm.get("vm_guid"));
                    System.out.println("Deleted: " + vm.get("name"));
                });
        }
    }
    

### 4\. Parallel Provisioning with CompletableFutureÂ¶
    
    
    import java.util.concurrent.CompletableFuture;
    import java.util.stream.IntStream;
    
    ApiClient client = new ApiClient(apiUrl, apiKey);
    
    List<CompletableFuture<Map<String, Object>>> futures = IntStream.rangeClosed(1, 5)
        .mapToObj(i -> CompletableFuture.supplyAsync(() -> {
            Map<String, Object> payload = new HashMap<>();
            payload.put("name", "worker-0" + i);
            payload.put("vmm_id", "vmm-abc123");
            payload.put("template_name", "ubuntu-22.04");
            payload.put("min_cpu", 2);
            payload.put("max_cpu", 4);
            payload.put("min_ram", 4096);
            payload.put("max_ram", 8192);
            return client.post("/vms", payload);
        }))
        .collect(Collectors.toList());
    
    CompletableFuture.allOf(futures.toArray(new CompletableFuture[0])).join();
    System.out.println("All 5 VMs created");
    

* * *

## Error HandlingÂ¶
    
    
    try {
        Map<String, Object> vm = client.get("/vms/" + vmGuid);
    } catch (ApiException e) {
        if (e.getStatusCode() == 404) {
            System.err.println("VM not found");
        } else if (e.getStatusCode() == 401) {
            System.err.println("Authentication failed");
        } else {
            System.err.println("API error: " + e.getMessage());
        }
    } catch (IOException e) {
        System.err.println("Network error: " + e.getMessage());
    }
    

* * *

## Maven Dependencies (generated `pom.xml`)Â¶
    
    
    <dependencies>
        <dependency>
            <groupId>com.squareup.okhttp3</groupId>
            <artifactId>okhttp</artifactId>
            <version>4.12.0</version>
        </dependency>
        <dependency>
            <groupId>com.google.code.gson</groupId>
            <artifactId>gson</artifactId>
            <version>2.10.1</version>
        </dependency>
    </dependencies>
    

* * *

## CI/CD IntegrationÂ¶

### GitHub ActionsÂ¶
    
    
    - name: Run Java inventory check
      env:
        ENLIGHT_API_URL: ${{ vars.ENLIGHT_API_URL }}
        ENLIGHT_API_KEY: ${{ secrets.ENLIGHT_API_KEY }}
      run: |
        cd generated/eNlight/java-sdk
        mvn install -q
        cd ../../..
        mvn exec:java -Dexec.mainClass="com.enlight.InventoryCheck"
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`ClassNotFoundException: ApiClient` | SDK not on classpath | Run `mvn install` and add dependency  
`401 Unauthorized` | Bad API key | Check `ENLIGHT_API_KEY` env var  
`ConnectException` | Wrong API URL | Check `ENLIGHT_API_URL`  
`NullPointerException` on env var | Env var not set | Ensure `ENLIGHT_API_URL` and `ENLIGHT_API_KEY` are exported  
Java version error | Java < 11 | Upgrade to Java 11+  
  
* * *

## See AlsoÂ¶

  * [.NET SDK Guide](https://docs.enlightcloud.com/latest/Terraform/java-sdk/09-dotnet-sdk.md) â for C# / ASP.NET applications
  * [Python SDK Guide](https://docs.enlightcloud.com/latest/Terraform/java-sdk/04-python-sdk.md) â lighter alternative for scripting


