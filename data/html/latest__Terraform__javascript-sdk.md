---
source_url: "https://docs.enlightcloud.com/latest/Terraform/javascript-sdk/"
title: "JavaScript SDK â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:45.722520+00:00"
---

# JavaScript SDK â Client Usage GuideÂ¶

The generated JavaScript SDK is a **browser and Node.js compatible client** for the eNlight API. No TypeScript required â use it in plain JavaScript projects, browser-based dashboards, and Node.js scripts.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Node.js | >= 14 (for Node.js usage)  
Modern browser | Chrome 90+, Firefox 88+, Safari 14+ (for browser usage)  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/javascript-sdk/
    âââ src/
    â   âââ index.js        â main exports
    â   âââ ApiClient.js    â HTTP client
    â   âââ api/            â endpoint methods per tag
    â       âââ vmsApi.js
    â       âââ computeApi.js
    â       âââ ...
    âââ dist/               â bundled browser-ready files (after build)
    âââ package.json
    âââ README.md
    

* * *

## Step 1 â InstallÂ¶

### Node.jsÂ¶
    
    
    cd generated/<spec-name>/javascript-sdk
    npm install
    

Use in another project:
    
    
    npm install /path/to/generated/eNlight/javascript-sdk
    

### Browser (CDN / bundler)Â¶

After building:
    
    
    npm run build
    

Include the bundle:
    
    
    <script src="dist/enlight-sdk.min.js"></script>
    

* * *

## Step 2 â Initialize the ClientÂ¶

### Node.jsÂ¶
    
    
    const { ApiClient } = require('@your-org/enlight-sdk');
    
    const client = new ApiClient({
      baseUrl: process.env.ENLIGHT_API_URL,
      apiKey: process.env.ENLIGHT_API_KEY,
    });
    

### BrowserÂ¶
    
    
    const client = new EnlightSDK.ApiClient({
      baseUrl: 'https://api.example.com',
      bearerToken: 'your-jwt-token',  // use bearer token in browser (not API key)
    });
    

### ES Modules (Node.js 16+ / Vite / Webpack)Â¶
    
    
    import { ApiClient } from '@your-org/enlight-sdk';
    
    const client = new ApiClient({
      baseUrl: import.meta.env.VITE_ENLIGHT_API_URL,
      apiKey: import.meta.env.VITE_ENLIGHT_API_KEY,
    });
    

* * *

## Step 3 â Make API CallsÂ¶
    
    
    // List all VMs
    const vms = await client.get('/vms');
    console.log(`Found ${vms.length} VMs`);
    
    // Get a single VM
    const vm = await client.get(`/vms/${vmGuid}`);
    console.log(`VM ${vm.name} is ${vm.status}`);
    
    // Create a VM
    const newVm = await client.post('/vms', {
      name: 'web-server-01',
      vmm_id: 'vmm-abc123',
      template_name: 'ubuntu-22.04',
      min_cpu: 2,
      max_cpu: 4,
      min_ram: 4096,
      max_ram: 8192,
    });
    console.log(`Created: ${newVm.vm_guid}`);
    
    // Update
    await client.put(`/vms/${vmGuid}`, { max_cpu: 8 });
    
    // Delete
    await client.delete(`/vms/${vmGuid}`);
    

* * *

## Real-World Use CasesÂ¶

### 1\. React Dashboard â Fetch VM ListÂ¶
    
    
    import { useEffect, useState } from 'react';
    import { ApiClient } from '@your-org/enlight-sdk';
    
    const client = new ApiClient({
      baseUrl: process.env.REACT_APP_ENLIGHT_API_URL,
      bearerToken: localStorage.getItem('enlight_token'),
    });
    
    function VMList() {
      const [vms, setVms] = useState([]);
      const [loading, setLoading] = useState(true);
    
      useEffect(() => {
        client.get('/vms')
          .then(data => setVms(data))
          .catch(console.error)
          .finally(() => setLoading(false));
      }, []);
    
      if (loading) return <p>Loading...</p>;
    
      return (
        <table>
          <thead>
            <tr><th>Name</th><th>Status</th><th>CPU</th></tr>
          </thead>
          <tbody>
            {vms.map(vm => (
              <tr key={vm.vm_guid}>
                <td>{vm.name}</td>
                <td>{vm.status}</td>
                <td>{vm.max_cpu}</td>
              </tr>
            ))}
          </tbody>
        </table>
      );
    }
    

### 2\. Vue.js ComponentÂ¶
    
    
    <template>
      <div>
        <ul>
          <li v-for="vm in vms" :key="vm.vm_guid">
            {{ vm.name }} â {{ vm.status }}
          </li>
        </ul>
      </div>
    </template>
    
    <script>
    import { ApiClient } from '@your-org/enlight-sdk';
    
    const client = new ApiClient({
      baseUrl: process.env.VUE_APP_ENLIGHT_API_URL,
      apiKey: process.env.VUE_APP_ENLIGHT_API_KEY,
    });
    
    export default {
      data() {
        return { vms: [] };
      },
      async created() {
        this.vms = await client.get('/vms');
      },
    };
    </script>
    

### 3\. Node.js Script â CleanupÂ¶
    
    
    const { ApiClient } = require('@your-org/enlight-sdk');
    
    const client = new ApiClient({
      baseUrl: process.env.ENLIGHT_API_URL,
      apiKey: process.env.ENLIGHT_API_KEY,
    });
    
    async function cleanupCIVMs() {
      const vms = await client.get('/vms');
      const stale = vms.filter(v => v.name.startsWith('ci-'));
    
      for (const vm of stale) {
        await client.delete(`/vms/${vm.vm_guid}`);
        console.log(`Deleted: ${vm.name}`);
      }
      console.log(`Cleaned up ${stale.length} CI VMs`);
    }
    
    cleanupCIVMs().catch(console.error);
    

### 4\. Serverless â Cloudflare WorkerÂ¶
    
    
    import { ApiClient } from '@your-org/enlight-sdk';
    
    export default {
      async fetch(request, env) {
        const client = new ApiClient({
          baseUrl: env.ENLIGHT_API_URL,
          apiKey: env.ENLIGHT_API_KEY,
        });
    
        const vms = await client.get('/vms');
        return new Response(JSON.stringify(vms), {
          headers: { 'Content-Type': 'application/json' },
        });
      },
    };
    

* * *

## Error HandlingÂ¶
    
    
    try {
      const vm = await client.get(`/vms/${vmGuid}`);
    } catch (error) {
      if (error.status === 404) {
        console.error('VM not found');
      } else if (error.status === 401) {
        console.error('Authentication failed â check API key');
      } else {
        console.error(`API error: ${error.message}`);
      }
    }
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`Cannot find module` | SDK not installed | Run `npm install`  
`401 Unauthorized` | Bad API key | Check `ENLIGHT_API_KEY` env var  
CORS error in browser | API server CORS policy | Use bearer token; configure API server CORS headers  
`fetch is not defined` | Old Node.js (<18) | Add `node-fetch`: `npm install node-fetch` and `global.fetch = require('node-fetch')`  
  
* * *

## See AlsoÂ¶

  * [TypeScript SDK Guide](https://docs.enlightcloud.com/latest/Terraform/javascript-sdk/05-typescript-sdk.md) â typed version of this SDK
  * [Python SDK Guide](https://docs.enlightcloud.com/latest/Terraform/javascript-sdk/04-python-sdk.md) â for Python backends


