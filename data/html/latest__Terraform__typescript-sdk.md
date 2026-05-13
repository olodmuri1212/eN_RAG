---
source_url: "https://docs.enlightcloud.com/latest/Terraform/typescript-sdk/"
title: "TypeScript SDK â Client Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:49.811046+00:00"
---

# TypeScript SDK â Client Usage GuideÂ¶

The generated TypeScript SDK is a **fully-typed Node.js/browser client** for the eNlight API. Use it in Node.js backends, serverless functions (AWS Lambda, Vercel, Cloudflare Workers), Next.js API routes, and any TypeScript application.

* * *

## PrerequisitesÂ¶

Requirement | Version  
---|---  
Node.js | >= 16  
npm or yarn | any  
TypeScript | >= 4.5  
eNlight API access | API key or bearer token  
  
* * *

## Generated OutputÂ¶
    
    
    generated/<spec-name>/typescript-sdk/
    âââ src/
    â   âââ index.ts          â main exports
    â   âââ ApiClient.ts      â HTTP client with types
    â   âââ models/           â TypeScript interfaces
    â   â   âââ Vm.ts
    â   â   âââ ComputeNode.ts
    â   â   âââ ...
    â   âââ api/              â endpoint methods per tag
    â       âââ VmsApi.ts
    â       âââ ComputeApi.ts
    â       âââ ...
    âââ package.json
    âââ tsconfig.json
    âââ README.md
    

* * *

## Step 1 â InstallÂ¶
    
    
    cd generated/<spec-name>/typescript-sdk
    npm install
    npm run build
    

To use in another project, install from the local path:
    
    
    npm install /path/to/generated/eNlight/typescript-sdk
    

Or add to `package.json`:
    
    
    {
      "dependencies": {
        "@your-org/enlight-sdk": "file:../generated/eNlight/typescript-sdk"
      }
    }
    

* * *

## Step 2 â Initialize the ClientÂ¶
    
    
    import { ApiClient } from '@your-org/enlight-sdk';
    
    const client = new ApiClient({
      baseUrl: process.env.ENLIGHT_API_URL!,
      apiKey: process.env.ENLIGHT_API_KEY!,
    });
    
    // Or with bearer token
    const client = new ApiClient({
      baseUrl: process.env.ENLIGHT_API_URL!,
      bearerToken: process.env.ENLIGHT_BEARER_TOKEN!,
    });
    

* * *

## Step 3 â Make API CallsÂ¶

### List ResourcesÂ¶
    
    
    // List all VMs
    const vms = await client.get<Vm[]>('/vms');
    vms.forEach(vm => console.log(vm.name, vm.status));
    
    // List compute nodes
    const nodes = await client.get<ComputeNode[]>('/compute');
    

### Get a Single ResourceÂ¶
    
    
    const vm = await client.get<Vm>(`/vms/${vmGuid}`);
    console.log(`VM ${vm.name} is ${vm.status}`);
    

### Create a ResourceÂ¶
    
    
    const newVm = await client.post<Vm>('/vms', {
      name: 'web-server-01',
      vmm_id: 'vmm-abc123',
      template_name: 'ubuntu-22.04',
      min_cpu: 2,
      max_cpu: 4,
      min_ram: 4096,
      max_ram: 8192,
    });
    console.log(`Created VM: ${newVm.vm_guid}`);
    

### Update a ResourceÂ¶
    
    
    await client.put(`/vms/${vmGuid}`, { max_cpu: 8, max_ram: 16384 });
    

### Delete a ResourceÂ¶
    
    
    await client.delete(`/vms/${vmGuid}`);
    

* * *

## Real-World Use CasesÂ¶

### 1\. Next.js API RouteÂ¶
    
    
    // pages/api/vms.ts
    import type { NextApiRequest, NextApiResponse } from 'next';
    import { ApiClient } from '@your-org/enlight-sdk';
    
    const client = new ApiClient({
      baseUrl: process.env.ENLIGHT_API_URL!,
      apiKey: process.env.ENLIGHT_API_KEY!,
    });
    
    export default async function handler(req: NextApiRequest, res: NextApiResponse) {
      if (req.method === 'GET') {
        const vms = await client.get('/vms');
        res.status(200).json(vms);
      } else if (req.method === 'POST') {
        const vm = await client.post('/vms', req.body);
        res.status(201).json(vm);
      }
    }
    

### 2\. Express.js BackendÂ¶
    
    
    import express from 'express';
    import { ApiClient } from '@your-org/enlight-sdk';
    
    const app = express();
    app.use(express.json());
    
    const enlight = new ApiClient({
      baseUrl: process.env.ENLIGHT_API_URL!,
      apiKey: process.env.ENLIGHT_API_KEY!,
    });
    
    app.get('/api/vms', async (req, res) => {
      const vms = await enlight.get('/vms');
      res.json(vms);
    });
    
    app.post('/api/vms', async (req, res) => {
      const vm = await enlight.post('/vms', req.body);
      res.status(201).json(vm);
    });
    
    app.delete('/api/vms/:id', async (req, res) => {
      await enlight.delete(`/vms/${req.params.id}`);
      res.status(204).send();
    });
    
    app.listen(3000);
    

### 3\. AWS Lambda FunctionÂ¶
    
    
    import { Handler } from 'aws-lambda';
    import { ApiClient } from '@your-org/enlight-sdk';
    
    const client = new ApiClient({
      baseUrl: process.env.ENLIGHT_API_URL!,
      apiKey: process.env.ENLIGHT_API_KEY!,
    });
    
    export const handler: Handler = async (event) => {
      const vms = await client.get('/vms');
      return {
        statusCode: 200,
        body: JSON.stringify(vms),
      };
    };
    

### 4\. Bulk Provisioning ScriptÂ¶
    
    
    import { ApiClient } from '@your-org/enlight-sdk';
    
    const client = new ApiClient({
      baseUrl: process.env.ENLIGHT_API_URL!,
      apiKey: process.env.ENLIGHT_API_KEY!,
    });
    
    async function provisionCluster(nodeCount: number) {
      const promises = Array.from({ length: nodeCount }, (_, i) =>
        client.post('/vms', {
          name: `cluster-node-${i + 1}`,
          vmm_id: 'vmm-abc123',
          template_name: 'ubuntu-22.04',
          min_cpu: 4,
          max_cpu: 8,
          min_ram: 8192,
          max_ram: 16384,
        })
      );
      const results = await Promise.all(promises);
      console.log(`Created ${results.length} nodes`);
      return results;
    }
    
    provisionCluster(5);
    

### 5\. VM Health Check (cron job / monitoring)Â¶
    
    
    import { ApiClient } from '@your-org/enlight-sdk';
    
    const client = new ApiClient({
      baseUrl: process.env.ENLIGHT_API_URL!,
      apiKey: process.env.ENLIGHT_API_KEY!,
    });
    
    async function checkHealth(): Promise<void> {
      const vms = await client.get<{ name: string; status: string; vm_guid: string }[]>('/vms');
      const unhealthy = vms.filter(v => v.status !== 'running');
      if (unhealthy.length > 0) {
        console.error(`ALERT: ${unhealthy.length} VMs not running:`);
        unhealthy.forEach(v => console.error(`  - ${v.name}: ${v.status}`));
        process.exit(1);
      }
      console.log(`OK: all ${vms.length} VMs running`);
    }
    
    checkHealth();
    

* * *

## Error HandlingÂ¶
    
    
    try {
      const vm = await client.get(`/vms/${vmGuid}`);
    } catch (error: any) {
      if (error.status === 404) {
        console.error('VM not found');
      } else if (error.status === 401) {
        console.error('Authentication failed');
      } else {
        console.error(`API error: ${error.message}`);
      }
    }
    

* * *

## TypeScript TypesÂ¶

All models are fully typed. Example:
    
    
    interface Vm {
      vm_guid: string;
      name: string;
      vmm_id: string;
      template_name: string;
      status: string;
      min_cpu: number;
      max_cpu: number;
      min_ram: number;
      max_ram: number;
    }
    

Your IDE will provide autocomplete and type checking on all API responses.

* * *

## CI/CD IntegrationÂ¶

### GitHub ActionsÂ¶
    
    
    - name: Check VM inventory
      env:
        ENLIGHT_API_URL: ${{ vars.ENLIGHT_API_URL }}
        ENLIGHT_API_KEY: ${{ secrets.ENLIGHT_API_KEY }}
      run: |
        cd generated/eNlight/typescript-sdk
        npm install && npm run build
        npx ts-node scripts/health-check.ts
    

* * *

## TroubleshootingÂ¶

Error | Cause | Fix  
---|---|---  
`Cannot find module` | SDK not built | Run `npm install && npm run build`  
`401 Unauthorized` | Bad API key | Check `ENLIGHT_API_KEY` env var  
TypeScript errors | Version mismatch | Ensure TypeScript >= 4.5  
`fetch is not defined` | Node.js < 18 | Add `node-fetch`: `npm install node-fetch`  
  
* * *

## See AlsoÂ¶

  * [JavaScript SDK Guide](https://docs.enlightcloud.com/latest/Terraform/typescript-sdk/07-javascript-sdk.md) â browser-compatible non-TypeScript version
  * [Go SDK Guide](https://docs.enlightcloud.com/latest/Terraform/typescript-sdk/06-go-sdk.md) â for Go backends


