---
source_url: "https://docs.enlightcloud.com/latest/api/Billing/"
title: "Project: Billing ServiceÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:22.659788+00:00"
---

# Project: Billing ServiceÂ¶

### Get Units ListÂ¶

**Method: GET**

> 
>     {{billing_service_url}}/units
>     
> 
> **Query Params**

Param | value  
---|---  
search_text | gb  
limit | 2  
offset | 0  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metrics list fetched successfully.",
        "data": [
            {
                "id": "b23f2934-3575-48a0-8b50-e7836e09bc76",
                "unit_key": "gb",
                "display_name": "GB"
            },
            {
                "id": "f3b692cf-b829-47f2-913e-1994e9c91b5a",
                "unit_key": "percentage",
                "display_name": "%"
            }
        ],
        "total_records": 5,
        "page_per_records": 2
    }
    

### Get Categories ListÂ¶

**Method: GET**

> 
>     {{billing_service_url}}/categories
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**Query Params**

Param | value  
---|---  
search_text | demo  
limit | 5  
from_date | 2024-11-15 12:00  
to_date | 2024-11-15 14:23  
offset | 1  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Categories list fetched successfully.",
        "data": [
            {
                "category_id": "99a133d2-91c9-49d1-99f7-1138d0393153",
                "title": "aher",
                "name": "shubhangi_456",
                "description": "esds python developer",
                "status": "n",
                "date": "2024-11-15T16:07:23",
                "last_updated": "2024-11-15T16:07:23"
            },
            {
                "category_id": "234f9f4b-b5bc-493f-9217-4908d74d9b20",
                "title": "aher",
                "name": "shubhangi_233",
                "description": "esds python developer",
                "status": "y",
                "date": "2024-11-15T15:57:22",
                "last_updated": "2024-11-15T15:57:22"
            },
            {
                "category_id": "63387c8b-d628-4e4a-8bd2-1b74a20acada",
                "title": "trial",
                "name": "demo_46587",
                "description": "asdfasasargrer",
                "status": "y",
                "date": "2024-11-15T14:23:18",
                "last_updated": "2024-11-15T15:48:41"
            },
            {
                "category_id": "8b1a0c04-e6b7-4c2a-93af-e362bc7dea67",
                "title": "aher",
                "name": "shubhangi_",
                "description": "esds python developer",
                "status": "y",
                "date": "2024-11-15T15:43:27",
                "last_updated": "2024-11-15T15:43:27"
            },
            {
                "category_id": "726a3342-b810-4b6a-b50e-518abbff636a",
                "title": "aher",
                "name": "shubhangi",
                "description": "esds python developer",
                "status": "y",
                "date": "2024-11-15T15:41:23",
                "last_updated": "2024-11-15T15:41:23"
            },
            {
                "category_id": "017e16d6-0d7a-495f-844d-1938ce0c3acf",
                "title": "asdtyhc",
                "name": "hbsafdc e",
                "description": "tyj7oo",
                "status": "y",
                "date": "2024-11-15T15:12:30",
                "last_updated": "2024-11-15T15:12:30"
            },
            {
                "category_id": "37dbdc20-e74d-4293-b6bc-63ffd43df68b",
                "title": "asdtyhc",
                "name": "qwe",
                "description": "tyj7oo",
                "status": "y",
                "date": "2024-11-15T15:12:08",
                "last_updated": "2024-11-15T15:12:08"
            },
            {
                "category_id": "9b4e7ed0-37fd-4026-bf63-7508050b2206",
                "title": "asdtyhc",
                "name": "demo",
                "description": "tyj7oo",
                "status": "y",
                "date": "2024-11-15T14:23:33",
                "last_updated": "2024-11-15T14:23:33"
            },
            {
                "category_id": "d2152765-1f15-411f-8c33-e77f715d5584",
                "title": "asdtyhc",
                "name": "vcvc",
                "description": "tyj7oo",
                "status": "y",
                "date": "2024-11-15T14:22:48",
                "last_updated": "2024-11-15T14:22:48"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Category details fetched successfully.",
        "data": {
            "category_id": "234f9f4b-b5bc-493f-9217-4908d74d9b20",
            "title": "trial",
            "name": "demo_465",
            "description": "asdfasasargrer",
            "status": "y"
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Category details not found.",
        "data": {}
    }
    

### Create CategoriesÂ¶

**Method: POST**

> 
>     {{billing_service_url}}/categories
>     
> 
> **Headers**

Content-Type | Value  
---|---  
|   
  
**Body (** raw**)**
    
    
    {
        "name":"Network",
        "title":"Network",
        "description":"Network"
    }
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Category added successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Category name already exists."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": {
            "title": [
                "Ensure this value has at most 255 characters (it has 1624)."
            ],
            "name": [
                "Ensure this value has at most 255 characters (it has 1620)."
            ],
            "description": [
                "Ensure this value has at most 1000 characters (it has 1641)."
            ]
        }
    }
    

### Update CategoriesÂ¶

**Method: PUT**

> 
>     {{billing_service_url}}/categories/94d8bdfd-0489-4386-95ce-b9a04a699abd
>     
> 
> **Body (** raw**)**
    
    
    {
        "name":"eee",
        "title":"sds",
        "description":"sdsdsdsd"
    }
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Category updated successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Category already exists with this name."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Category ID is required"
    }
    

### Delete CategoriesÂ¶

**Method: DELETE**

> 
>     {{billing_service_url}}/categories/98784a9e-fd87-4023-b87e-a886c75ab303
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Category deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Category ID is required"
    }
    

### Show Metrics ListÂ¶

**Method: GET**

> 
>     {{billing_service_url}}/metrics
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metrics list fetched successfully.",
        "data": {
            "records": [
                {
                    "metric_id": "81e13390-487e-4d2a-87ea-e277e4b11485",
                    "title": "Firewall Rule",
                    "name": "firewall_rule_quota",
                    "status": "y",
                    "is_default": "y",
                    "description": "Represents the quota for Firewall Rule resources.",
                    "date": "2025-07-04T06:23:36",
                    "last_updated": "2025-07-04T06:23:36"
                },
                {
                    "metric_id": "75dbfbae-b655-4b35-a4bd-11e76da2f9a3",
                    "title": "Subnet",
                    "name": "subnet_quota",
                    "status": "y",
                    "is_default": "y",
                    "description": "Defines the quota allocated for subnet usage.",
                    "date": "2025-07-04T06:23:36",
                    "last_updated": "2025-07-04T06:23:36"
                },
                {
                    "metric_id": "b2361b01-55b5-4d9d-a479-481a57f4a6e8",
                    "title": "Router",
                    "name": "router_quota",
                    "status": "y",
                    "is_default": "y",
                    "description": "Indicates the quota assigned to routing resources.",
                    "date": "2025-07-04T06:23:36",
                    "last_updated": "2025-07-04T06:23:36"
                },
                {
                    "metric_id": "bc01b561-d044-4547-a397-b05a97d0fc6a",
                    "title": "Network",
                    "name": "network_quota",
                    "status": "y",
                    "is_default": "y",
                    "description": "Represents the quota for network-related resources.",
                    "date": "2025-07-04T06:23:36",
                    "last_updated": "2025-07-04T06:23:36"
                },
                {
                    "metric_id": "844349c6-1418-4faa-9dba-431d5c15c03f",
                    "title": "Security Groups",
                    "name": "security_groups_quota",
                    "status": "y",
                    "is_default": "y",
                    "description": "Represents the quota for Security groups resources.",
                    "date": "2025-07-04T06:23:36",
                    "last_updated": "2025-07-04T06:23:36"
                },
            ],
            "total_records": 5,
            "page_per_records": 5
        }
    }
    

### Create MetricsÂ¶

**Method: POST**

> 
>     {{billing_service_url}}/metrics
>     
> 
> **Body (** raw**)**
    
    
    {
        "title": "Public IP",
        "name": "Public_IP"
    }
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metrics added successfully."
    }
    

### Update MetricsÂ¶

**Method: PUT**

> 
>     {{billing_service_url}}/metrics/b02eb82d-1046-4ddb-b942-1ec6862623b7
>     
> 
> **Body (** raw**)**
    
    
    {
        "title": "RAMMM",    
        "description":"Test update"
    }
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metrics updated successfully."
    }
    

### Delete MetricsÂ¶

**Method: DELETE**

> 
>     {{billing_service_url}}/metrics/7131fe5f-0681-4d89-a24a-4ff2b046c5e1
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metric deleted successfully."
    }
    

### Get Services ListÂ¶

**Method: GET**

> 
>     {{billing_service_url}}/services
>     
> 
> **Query Params**

Param | value  
---|---  
search_text | Vitual  
limit | 1  
offset | 0  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Services fetched successfully.",
        "data": {
            "records": [
                {
                    "service_id": "dbf69ba6-d10d-4726-8021-9264175bd0f4",
                    "name": "vm",
                    "title": "Virtual Machine",
                    "description": "Virtual Machine (VM) represents a unit of compute resource consumption.",
                    "category_id": "8476da69-5616-405e-98fa-15253b779688",
                    "status": "y",
                    "is_default": "y",
                    "category_name": "compute",
                    "metrics": [
                        {
                            "metric_id": "7ef8acca-fea3-4218-a9b0-411c7ca77d4a",
                            "title": "IOPS",
                            "name": "iops-allocated"
                        },
                        {
                            "metric_id": "b942985b-f2a3-4d3f-abb3-af5bd24b2232",
                            "title": "DISK",
                            "name": "disk-allocated"
                        },
                        {
                            "metric_id": "30ed1df2-c70c-4f18-9617-d3f3a1864de7",
                            "title": "CPU",
                            "name": "cpu-allocated"
                        },
                        {
                            "metric_id": "8932ff1e-e38c-4db4-8c26-157d6430407b",
                            "title": "RAM",
                            "name": "memory-allocated"
                        }
                    ]
                },
                {
                    "service_id": "7345dcc7-d31e-4c32-a563-f7a78dbdb423",
                    "name": "public_ip",
                    "title": "Public IP",
                    "description": "Public IP is billed based on its allocation.",
                    "category_id": "0cbe8248-608e-421e-b717-738aa5cdce90",
                    "status": "y",
                    "is_default": "y",
                    "category_name": "network",
                    "metrics": [
                        {
                            "metric_id": "f1c0b03d-7503-4b6a-b4db-783803e6f37c",
                            "title": "Public IP",
                            "name": "public-ip"
                        }
                    ]
                },
                {
                    "service_id": "168abf25-bd47-459c-8616-72134019f3e1",
                    "name": "subnet_quota",
                    "title": "Subnet",
                    "description": "Defines the quota allocated for subnet usage.",
                    "category_id": "0cbe8248-608e-421e-b717-738aa5cdce90",
                    "status": "y",
                    "is_default": "y",
                    "category_name": "network",
                    "metrics": [
                        {
                            "metric_id": "75dbfbae-b655-4b35-a4bd-11e76da2f9a3",
                            "title": "Subnet",
                            "name": "subnet_quota"
                        }
                    ]
                },
                {
                    "service_id": "1c47e437-dc8e-4fc3-886f-18b6524563c1",
                    "name": "router_quota",
                    "title": "Router",
                    "description": "Indicates the quota assigned to routing resources.",
                    "category_id": "0cbe8248-608e-421e-b717-738aa5cdce90",
                    "status": "y",
                    "is_default": "y",
                    "category_name": "network",
                    "metrics": [
                        {
                            "metric_id": "b2361b01-55b5-4d9d-a479-481a57f4a6e8",
                            "title": "Router",
                            "name": "router_quota"
                        }
                    ]
                },
                {
                    "service_id": "652bb367-c4f3-4124-afa1-350605593966",
                    "name": "network_quota",
                    "title": "Network",
                    "description": "Represents the quota for overall network-related resources.",
                    "category_id": "0cbe8248-608e-421e-b717-738aa5cdce90",
                    "status": "y",
                    "is_default": "y",
                    "category_name": "network",
                    "metrics": [
                        {
                            "metric_id": "bc01b561-d044-4547-a397-b05a97d0fc6a",
                            "title": "Network",
                            "name": "network_quota"
                        }
                    ]
                },
                {
                    "service_id": "97d864d1-dce4-4cec-afb1-78d2cfa42151",
                    "name": "security_groups",
                    "title": "Security Groups",
                    "description": "Handles security groups and related quotas.",
                    "category_id": "0cbe8248-608e-421e-b717-738aa5cdce90",
                    "status": "y",
                    "is_default": "y",
                    "category_name": "network",
                    "metrics": [
                        {
                            "metric_id": "844349c6-1418-4faa-9dba-431d5c15c03f",
                            "title": "Security Groups",
                            "name": "security_groups_quota"
                        },
                        {
                            "metric_id": "81e13390-487e-4d2a-87ea-e277e4b11485",
                            "title": "Firewall Rule",
                            "name": "firewall_rule_quota"
                        },
                        {
                            "metric_id": "6332a66d-fd5a-4819-a580-85c266de0e40",
                            "title": "Firewall Policy",
                            "name": "firewall_policy_quota"
                        }
                    ]
                }
            ],
            "total_records": 6,
            "page_per_records": 6
        }
    }
    

### Create ServicesÂ¶

**Method: POST**

> 
>     {{billing_service_url}}/services
>     
> 
> **Body (** raw**)**
    
    
    {
        "name": "VM",
        "title": "VM",
        "description": "VM Resources billing",
        "category_id": "acdf1889-ebff-4e80-b226-982a2c91503f",
        "metrics_ids" :["81e13390-487e-4d2a-87ea-e277e4b11485","75dbfbae-b655-4b35-a4bd-11e76da2f9a3"]
    }
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Service created successfully."
    }
    

### Update ServicesÂ¶

**Method: PUT**

> 
>     {{billing_service_url}}/services/49fec531-4508-4d6d-a9e4-befe0607d0c0
>     
> 
> **Body (** raw**)**
    
    
    {
    
        "title": "network 9",
        "description": "network",
        "category_id": "6ac7f279-8f86-41f9-ba5f-55453033e0e9",
        "metrics_ids" :["368acff8-b145-46d6-af23-c572ac88fc79"]
    }
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Service updated successfully."
    }
    

### Delete ServicesÂ¶

**Method: DELETE**

> 
>     {{billing_service_url}}/services/e4e9cc1b-6dd0-43f7-aa93-af1afaf8ae24
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Default service cannot be deleted."
    }
    

### Get Default Rate ListÂ¶

**Method: GET**

> 
>     {{billing_service_url}}/rate_default
>     
> 
> **Body (** raw**)**
    
    
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metrics list fetched successfully.",
        "data": {
            "records": [
                {
                    "rel_id": "72f40d14-9482-429b-b6fe-f7e71bbb543c",
                    "metric_id": "1540518d-f03b-4065-8435-57e4d6b50674",
                    "service_id": "ab04a586-eeed-4fb6-93fa-875b37be4637",
                    "rel_status": "y",
                    "metric_title": "Test 11",
                    "metric_name": "Test_11",
                    "metric_status": "y",
                    "category_id": "b8b70165-63f8-4fc5-8d04-27bb23496c14",
                    "service_title": "Test 11",
                    "service_name": "Test",
                    "service_status": "y",
                    "category_title": "Test 11",
                    "category_name": "Test_11",
                    "category_status": "y",
                    "default_rate": null,
                    "default_type": null,
                    "default_unit_key": null,
                    "default_unit_name": null
                }
            ],
            "total_records": 1,
            "page_per_records": 1
        }
    }
    

### Update Default RateÂ¶

**Method: PUT**

> 
>     {{billing_service_url}}/rate_default
>     
> 
> **Body (** raw**)**
    
    
    {
        "rates":{
                "1629b8ce-8128-4fa8-b42c-f44a3257784a":{
                        "rate":"150.00",
                        "type":"fixed",
                        "rel_status":"n",
                        "unit_key":"permb"
    
                },
                "1d9ab588-dc69-4c0d-bb75-2ad433301f8f":{
                        "rate":"150.00",
                        "type":"fixed",
                        "rel_status":"n",
                        "unit_key":"permb"
    
                }
            } 
    }
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metrics default rates updated successfully."
    }
    

### Get Activity Logs ListÂ¶

**Method: GET**

> 
>     {{billing_service_url}}/activitylogs
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 401**

Response example:
    
    
    {
        "status": "error",
        "error_code": 401,
        "message": "Unauthorized Access , Invalid access token."
    }
    

### Get Configure Rate ListÂ¶

**Method: GET**

> 
>     {{billing_service_url}}/rate_configure
>     
> 
> **Body (** raw**)**
    
    
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metrics list fetched successfully.",
        "data": {
            "records": [
                {
                    "rel_id": "11962c3c-d121-47b9-b178-2ed18ef2b80e",
                    "metric_id": "34392160-cc53-4a43-b3cc-905262f46acf",
                    "service_id": "66b67fed-4202-45e2-b749-6ec0be5d7186",
                    "rel_status": "n",
                    "metric_title": "CPU",
                    "metric_name": "CPU",
                    "metric_status": "y",
                    "category_id": "acdf1889-ebff-4e80-b226-982a2c91503f",
                    "service_title": "VM",
                    "service_name": "VM",
                    "service_status": "y",
                    "category_title": "Compute",
                    "category_name": "Compute",
                    "category_status": "y",
                    "default_rate": "101.30",
                    "default_type": "fixed",
                    "default_unit_key": "mb",
                    "default_unit_name": "MB"
                },
                {
                    "rel_id": "72f40d14-9482-429b-b6fe-f7e71bbb543c",
                    "metric_id": "1540518d-f03b-4065-8435-57e4d6b50674",
                    "service_id": "ab04a586-eeed-4fb6-93fa-875b37be4637",
                    "rel_status": "n",
                    "metric_title": "Test 11",
                    "metric_name": "Test_11",
                    "metric_status": "y",
                    "category_id": "b8b70165-63f8-4fc5-8d04-27bb23496c14",
                    "service_title": "Test 11",
                    "service_name": "Test",
                    "service_status": "y",
                    "category_title": "Test 11",
                    "category_name": "Test_11",
                    "category_status": "y",
                    "default_rate": "101.30",
                    "default_type": "fixed",
                    "default_unit_key": "mb",
                    "default_unit_name": "MB"
                },
                {
                    "rel_id": "8813cebf-a653-4a77-be63-d168e63c224d",
                    "metric_id": "59d3123b-e97a-41a7-8f5a-48fef4743aa8",
                    "service_id": "66b67fed-4202-45e2-b749-6ec0be5d7186",
                    "rel_status": "y",
                    "metric_title": "RAM",
                    "metric_name": "RAM",
                    "metric_status": "y",
                    "category_id": "acdf1889-ebff-4e80-b226-982a2c91503f",
                    "service_title": "VM",
                    "service_name": "VM",
                    "service_status": "y",
                    "category_title": "Compute",
                    "category_name": "Compute",
                    "category_status": "y",
                    "default_rate": null,
                    "default_type": null,
                    "default_unit_key": null,
                    "default_unit_name": null
                }
            ],
            "total_records": 3,
            "page_per_records": 3
        }
    }
    

### Update Configure RateÂ¶

**Method: PUT**

> 
>     {{billing_service_url}}/rate_configure
>     
> 
> **Body (** raw**)**
    
    
    {
        "rates":{
                "6088bd5a-c990-4a42-be8d-72b68613c4ba":{
                        "rate":"35.00",
                        "type":"fixed",
                        "unit_key":"permb"
                    }
            } 
    }
    

**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metrics configure rates updated successfully."
    }
    

### Shown Activity LogsÂ¶

**Method: GET**

> 
>     http://10.10.23.194:30221/activitylogs
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Activity Logs list fetched successfully.",
        "data": {
            "records": [
                {
                    "id": "860aae80-140f-4561-8161-1546fb11ae24",
                    "username": "admin",
                    "activity": "Metrics default rate created.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "PostmanRuntime/7.43.0",
                    "status": "y",
                    "date": "2024-12-20T12:25:09",
                    "data": "{\"rate\": \"101.3\", \"type\": \"fixed\", \"status\": \"n\", \"rate_id\": \"15487597-b20e-429e-86a0-b35d26e9392b\", \"unit_key\": \"mb\"}"
                },
                {
                    "id": "c7fbda46-c322-4f94-aa57-f9bcd281754d",
                    "username": "admin",
                    "activity": "Metrics configure rates created successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "PostmanRuntime/7.43.0",
                    "status": "y",
                    "date": "2024-12-20T12:27:04",
                    "data": "{\"rate\": \"15.00\", \"type\": \"fixed\", \"rate_id\": \"15487597-b20e-429e-86a0-b35d26e9392b\", \"unit_key\": \"kb\"}"
                },
                {
                    "id": "f225ff95-4aa0-4d49-bdf8-775475e24742",
                    "username": "admin",
                    "activity": "Metrics configure rates updated successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "PostmanRuntime/7.43.0",
                    "status": "y",
                    "date": "2024-12-20T12:28:32",
                    "data": "{\"rate\": \"15.00\", \"type\": \"fixed\", \"rate_id\": \"15487597-b20e-429e-86a0-b35d26e9392b\", \"unit_key\": \"kb\"}"
                },
                {
                    "id": "d15e5aa4-9dfa-476e-8f7c-8c8cd45e880c",
                    "username": "admin",
                    "activity": "Metrics default rate updated.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "PostmanRuntime/7.43.0",
                    "status": "y",
                    "date": "2024-12-20T12:28:35",
                    "data": "{\"rate\": \"101.3\", \"type\": \"fixed\", \"status\": \"n\", \"rate_id\": \"15487597-b20e-429e-86a0-b35d26e9392b\", \"unit_key\": \"mb\"}"
                },
                {
                    "id": "d1d69b44-ffec-4224-961a-5e2081ed119c",
                    "username": "admin",
                    "activity": "Project-specific rates configured successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:51:56",
                    "data": "{\"rate\": \"10\", \"type\": \"dynamic\", \"rate_id\": \"15487597-b20e-429e-86a0-b35d26e9392b\", \"unit_key\": \"permb\"}"
                },
                {
                    "id": "e652f895-f700-4f85-ac2e-041e07163eda",
                    "username": "admin",
                    "activity": "Project-specific rates configured successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:51:56",
                    "data": "{\"rate\": \"10\", \"type\": \"dynamic\", \"rate_id\": \"177b46dd-5818-47d5-9c85-fb6242318c7a\", \"unit_key\": \"permb\"}"
                },
                {
                    "id": "2ea0b0ae-506b-4536-8a52-ad0198710027",
                    "username": "admin",
                    "activity": "Project-specific rates configured successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:51:56",
                    "data": "{\"rate\": \"10\", \"type\": \"dynamic\", \"rate_id\": \"88800525-965d-4ab6-b1dc-33682875915e\", \"unit_key\": \"perkb\"}"
                },
                {
                    "id": "f79b78c7-54c6-4af9-beae-954d3c047eb1",
                    "username": "admin",
                    "activity": "Project-specific rates configured successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:51:56",
                    "data": "{\"rate\": \"10\", \"type\": \"dynamic\", \"rate_id\": \"cf7e1f75-b917-49c5-a7a8-17c095ec1edd\", \"unit_key\": \"perkbps\"}"
                },
                {
                    "id": "e28b2186-061e-4f3b-80ef-3e82ca4b6189",
                    "username": "admin",
                    "activity": "Project-specific rates configured successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:51:56",
                    "data": "{\"rate\": \"01\", \"type\": \"dynamic\", \"rate_id\": \"d32bdc2c-2105-489c-84b4-203c2aa76bd7\", \"unit_key\": \"perkbps\"}"
                },
                {
                    "id": "83a6160a-9b65-43ea-b914-302520db3dce",
                    "username": "admin",
                    "activity": "Default rate configured successfully..",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:52:33",
                    "data": "{\"rate\": \"100\", \"type\": \"dynamic\", \"status\": \"n\", \"rate_id\": \"15487597-b20e-429e-86a0-b35d26e9392b\", \"unit_key\": \"pergb\"}"
                },
                {
                    "id": "1571fae4-b99a-471d-863e-943611a5c5a9",
                    "username": "admin",
                    "activity": "Default rate configured successfully..",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:52:33",
                    "data": "{\"rate\": \"100\", \"type\": \"dynamic\", \"status\": \"n\", \"rate_id\": \"177b46dd-5818-47d5-9c85-fb6242318c7a\", \"unit_key\": \"perkb\"}"
                },
                {
                    "id": "b9309899-dfab-4de9-a2c4-5802e144586c",
                    "username": "admin",
                    "activity": "Default rate configured successfully..",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:52:33",
                    "data": "{\"rate\": \"100\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"88800525-965d-4ab6-b1dc-33682875915e\", \"unit_key\": \"perkb\"}"
                },
                {
                    "id": "e728a2f1-9ea0-4f34-b457-ca5fb91df4a1",
                    "username": "admin",
                    "activity": "Default rate configured successfully..",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:52:33",
                    "data": "{\"rate\": \"100\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"cf7e1f75-b917-49c5-a7a8-17c095ec1edd\", \"unit_key\": \"perkbps\"}"
                },
                {
                    "id": "27c210c0-08e9-4380-bf88-354994b251f6",
                    "username": "admin",
                    "activity": "Default rate configured successfully..",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:52:33",
                    "data": "{\"rate\": \"100\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"d32bdc2c-2105-489c-84b4-203c2aa76bd7\", \"unit_key\": \"permbps\"}"
                },
                {
                    "id": "de46d597-7009-4777-907e-e4f83184ac84",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:53:43",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"n\", \"rate_id\": \"15487597-b20e-429e-86a0-b35d26e9392b\", \"unit_key\": \"pergb\"}"
                },
                {
                    "id": "528d4c17-9a4b-4d2d-9c83-1c0f5919df6f",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:53:43",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"n\", \"rate_id\": \"177b46dd-5818-47d5-9c85-fb6242318c7a\", \"unit_key\": \"perkb\"}"
                },
                {
                    "id": "dccfc61e-e5eb-431d-a6cf-1b104915503c",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:53:43",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"88800525-965d-4ab6-b1dc-33682875915e\", \"unit_key\": \"perkb\"}"
                },
                {
                    "id": "51af4758-6aea-461d-9f98-264f102944f6",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:53:43",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"cf7e1f75-b917-49c5-a7a8-17c095ec1edd\", \"unit_key\": \"perkbps\"}"
                },
                {
                    "id": "87d56047-e42b-454f-8226-63ad50ccea0e",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:53:43",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"d32bdc2c-2105-489c-84b4-203c2aa76bd7\", \"unit_key\": \"permbps\"}"
                },
                {
                    "id": "175f6a38-8282-43bc-80ee-43310c3cfa22",
                    "username": "admin",
                    "activity": "Project-specific rates updated successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:54:17",
                    "data": "{\"rate\": \"10.00\", \"type\": \"dynamic\", \"rate_id\": \"15487597-b20e-429e-86a0-b35d26e9392b\", \"unit_key\": \"permb\"}"
                },
                {
                    "id": "10dc9255-1340-4570-b398-845a101a040b",
                    "username": "admin",
                    "activity": "Project-specific rates updated successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:54:17",
                    "data": "{\"rate\": \"10.00\", \"type\": \"dynamic\", \"rate_id\": \"177b46dd-5818-47d5-9c85-fb6242318c7a\", \"unit_key\": \"permb\"}"
                },
                {
                    "id": "8f0e848e-2830-4dd0-8ce5-349cce3b0128",
                    "username": "admin",
                    "activity": "Project-specific rates updated successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:54:17",
                    "data": "{\"rate\": \"10.00\", \"type\": \"dynamic\", \"rate_id\": \"88800525-965d-4ab6-b1dc-33682875915e\", \"unit_key\": \"perkb\"}"
                },
                {
                    "id": "44dd5836-e74f-424b-afe2-aa96a08c5fae",
                    "username": "admin",
                    "activity": "Project-specific rates updated successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:54:17",
                    "data": "{\"rate\": \"10.00\", \"type\": \"dynamic\", \"rate_id\": \"cf7e1f75-b917-49c5-a7a8-17c095ec1edd\", \"unit_key\": \"perkbps\"}"
                },
                {
                    "id": "6ebe98a1-7c92-4bef-b9ea-89b34cbaf2c0",
                    "username": "admin",
                    "activity": "Project-specific rates updated successfully.",
                    "type": "Rate Configure",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
                    "status": "y",
                    "date": "2024-12-20T13:54:17",
                    "data": "{\"rate\": \"1.00\", \"type\": \"dynamic\", \"rate_id\": \"d32bdc2c-2105-489c-84b4-203c2aa76bd7\", \"unit_key\": \"perkbps\"}"
                },
                {
                    "id": "6fe64e1d-f630-4a0c-8bbf-3154f5d28f22",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T15:28:25",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"n\", \"rate_id\": \"15487597-b20e-429e-86a0-b35d26e9392b\", \"unit_key\": \"pergb\"}"
                },
                {
                    "id": "bd9fb681-6a24-491e-ab8f-9449be3f26ea",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T15:28:25",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"n\", \"rate_id\": \"177b46dd-5818-47d5-9c85-fb6242318c7a\", \"unit_key\": \"perkb\"}"
                },
                {
                    "id": "d23cbcc2-e05c-4ee8-8f54-146ca657abae",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T15:28:25",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"88800525-965d-4ab6-b1dc-33682875915e\", \"unit_key\": \"perkb\"}"
                },
                {
                    "id": "eda0f301-ea2d-4def-9b1a-505f2f0c2f17",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T15:28:25",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"cf7e1f75-b917-49c5-a7a8-17c095ec1edd\", \"unit_key\": \"perkbps\"}"
                },
                {
                    "id": "b9f4a5d9-d506-490b-992e-dcb270d8e053",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T15:28:25",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"d32bdc2c-2105-489c-84b4-203c2aa76bd7\", \"unit_key\": \"permbps\"}"
                },
                {
                    "id": "31dc9526-8de9-4680-bbd7-636cd93fa0b5",
                    "username": "admin",
                    "activity": "Default rate configured successfully..",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T16:19:39",
                    "data": "{\"rate\": \"1200\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"6088bd5a-c990-4a42-be8d-72b68613c4ba\", \"unit_key\": \"permb\"}"
                },
                {
                    "id": "5a2167ea-44be-4305-a64f-61bf1fbef405",
                    "username": "admin",
                    "activity": "Default rate configured successfully..",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T16:19:39",
                    "data": "{\"rate\": \"1\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"c5d116a7-d457-4929-9f06-c526a2b60824\", \"unit_key\": \"permb\"}"
                },
                {
                    "id": "a5b47d7d-f8dc-4d55-8098-99de30a2e2d3",
                    "username": "admin",
                    "activity": "Default rate configured successfully..",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T16:19:39",
                    "data": "{\"rate\": \"1\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"c74da845-92d1-46b3-b0cd-f907e1a5e2ea\", \"unit_key\": \"permb\"}"
                },
                {
                    "id": "8d5c0a73-34a0-4b6b-83ac-b020c2ca64b1",
                    "username": "admin",
                    "activity": "Default rate updated successfully.",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T16:19:39",
                    "data": "{\"rate\": \"100.00\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"d32bdc2c-2105-489c-84b4-203c2aa76bd7\", \"unit_key\": \"permbps\"}"
                },
                {
                    "id": "3f0bc63c-ca60-47c2-867d-5a53d19db7a2",
                    "username": "admin",
                    "activity": "Default rate configured successfully..",
                    "type": "Rate Default",
                    "ip_address": "10.10.23.194",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "status": "y",
                    "date": "2024-12-20T16:19:39",
                    "data": "{\"rate\": \"23\", \"type\": \"dynamic\", \"status\": \"y\", \"rate_id\": \"f83ae2cb-33dc-4387-81f7-1c3bfe8f3261\", \"unit_key\": \"perkbps\"}"
                }
            ],
            "total_records": 34,
            "page_per_records": 34
        }
    }
    

### Show Discovered MetricesÂ¶

**Method: GET**

> 
>     {{billing_service_url}}/metrics_discovery
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Metrics fetched successfully.",
        "data": {
            "cost_analysis_usage": [
                "cpu-allocated",
                "disk-allocated",
                "iops-allocated",
                "memory-allocated"
            ],
            "cpu_usage": [
                "cpu_allocated",
                "cpu_usage_mhz",
                "cpu_usage_perc",
                "cpu_used"
            ],
            "disk_allocated": [
                "allocated"
            ],
            "disk_iops": [
                "allocated",
                "iop_read",
                "iop_write"
            ],
            "disk_throughput": [
                "in",
                "out"
            ],
            "hsm": [
                "encrypted"
            ],
            "interface-bw": [
                "bw_input",
                "bw_output"
            ],
            "memory_usage": [
                "guest_memory_used",
                "memory_allocated",
                "memory_used"
            ],
            "nic_packets": [
                "packets_in",
                "packets_out"
            ],
            "uptime": [
                "binuptime",
                "uptime",
                "vm_reboot"
            ]
        }
    }
    

### Shown Cost AnalysisÂ¶

**Method: GET**

> 
>     {{billing_service_url}}/cost_analysis?from_date=1735583400001&to_date=1751354264438&category=network
>     
> 
> **Query Params**

Param | value  
---|---  
from_date | 1735583400001  
to_date | 1751354264438  
category | network  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Cost analysis data fetched successfully.",
        "data": {
            "records": [
                {
                    "service_name": "Security Groups",
                    "category_name": "Network",
                    "metric_name": "Firewall Policy",
                    "metric_value": 0,
                    "rate": "0.00",
                    "total_cost": 0
                },
                {
                    "service_name": "Security Groups",
                    "category_name": "Network",
                    "metric_name": "Firewall Rule",
                    "metric_value": 0,
                    "rate": "0.00",
                    "total_cost": 0
                },
                {
                    "service_name": "Network",
                    "category_name": "Network",
                    "metric_name": "Network",
                    "metric_value": 0,
                    "rate": "0.00",
                    "total_cost": 0
                },
                {
                    "service_name": "Router",
                    "category_name": "Network",
                    "metric_name": "Router",
                    "metric_value": 0,
                    "rate": "0.00",
                    "total_cost": 0
                },
                {
                    "service_name": "Security Groups",
                    "category_name": "Network",
                    "metric_name": "Security Groups",
                    "metric_value": 0,
                    "rate": "0.00",
                    "total_cost": 0
                },
                {
                    "service_name": "Subnet",
                    "category_name": "Network",
                    "metric_name": "Subnet",
                    "metric_value": 0,
                    "rate": "0.00",
                    "total_cost": 0
                }
            ],
            "total_records": 6,
            "table_headers": [
                {
                    "service_name": "Service Name",
                    "category_name": "Category Name",
                    "metric_name": "Metric Name",
                    "metric_value": "Utilization",
                    "rate": "Rate",
                    "total_cost": "Cost (INR)"
                }
            ]
        }
    }
    
