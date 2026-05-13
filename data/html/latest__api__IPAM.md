---
source_url: "https://docs.enlightcloud.com/latest/api/IPAM/"
title: "Project: IPAM ServiceÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:15.369548+00:00"
---

# Project: IPAM ServiceÂ¶

Cloud IP Management Service

### Get Project NetworksÂ¶

**Method: GET**

> 
>     {{ipam_url}}/nm_networks?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
pod_id | 1  
status | free  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Network details fetch successfully",
        "data": [
            {
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "id": "09ad21ac-0bc3-43cb-9bf4-0dad644c8740",
                "name": "test_123-400",
                "desc": "test",
                "vlan": 400,
                "vlan_name": "VLAN",
                "region_id": "74ed0b00-8264-11f0-93ae-26c613a488aa",
                "host_uuid": null,
                "status": "Yes",
                "is_free": "No",
                "last_updated": "2025-09-10T12:12:55",
                "date": "2025-09-10T06:42:14"
            },
            {
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "id": "43e09c9c-a4c8-40b8-9a48-e2b745d32330",
                "name": "test 6-66",
                "desc": "test6",
                "vlan": 66,
                "vlan_name": "test6",
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "host_uuid": null,
                "status": "Yes",
                "is_free": "No",
                "last_updated": "2025-08-29T13:48:44",
                "date": "2025-08-21T11:54:02"
            },
            {
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "id": "1b923e31-b95a-4f73-aee3-9bf9ad16e228",
                "name": "sys_testing-700",
                "desc": "sys",
                "vlan": 700,
                "vlan_name": "VLAN700",
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "host_uuid": null,
                "status": "Yes",
                "is_free": "No",
                "last_updated": "2025-09-10T12:19:26",
                "date": "2025-09-10T06:48:58"
            },
            {
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "id": "320f1595-e794-404b-879d-2d03a73e2c51",
                "name": "TEstt111-189",
                "desc": "TEst",
                "vlan": 189,
                "vlan_name": "TEst",
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "host_uuid": null,
                "status": "Yes",
                "is_free": "No",
                "last_updated": "2025-08-26T19:08:43",
                "date": "2025-08-21T11:30:59"
            },
            {
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "id": "8e1fabc4-ec44-4ed3-9c64-0f6955f96d6e",
                "name": "demo-ta-421",
                "desc": "demo",
                "vlan": 421,
                "vlan_name": "VLAN421",
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "host_uuid": null,
                "status": "Yes",
                "is_free": "No",
                "last_updated": "2025-08-01T17:05:18",
                "date": "2025-08-01T11:34:21"
            },
            {
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "id": "505077c5-2700-42b8-a753-363fb08a1bcc",
                "name": "Test -456",
                "desc": "TEst ",
                "vlan": 456,
                "vlan_name": "TEst ",
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "host_uuid": null,
                "status": "Yes",
                "is_free": "No",
                "last_updated": "2025-08-20T16:56:12",
                "date": "2025-08-11T08:53:14"
            },
            {
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "id": "1650138a-88c1-48cd-9cb7-47a90a773916",
                "name": "UI-Test-123",
                "desc": "UI-Test",
                "vlan": 123,
                "vlan_name": "UI-Test",
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "host_uuid": null,
                "status": "Yes",
                "is_free": "No",
                "last_updated": "2025-08-18T11:53:27",
                "date": "2025-08-11T07:19:11"
            }
        ]
    }
    

### Get Project IP PoolÂ¶

**Method: GET**

> 
>     {{ipam_url}}/nm_ippool?network_id=2
>     
> 
> **Query Params**

Param | value  
---|---  
network_id | 2  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Subnet details fetch successfully",
        "data": [
            {
                "id": "088d2ac3-0ece-436a-a362-4d36904feb87",
                "network_id": "09ad21ac-0bc3-43cb-9bf4-0dad644c8740",
                "name": "test2",
                "ip": "10.10.22.0",
                "prefix": "23",
                "subnet": "255.255.254.0",
                "gateway": "172.6.22.4",
                "total": 511,
                "free": 509,
                "used": 0,
                "reserve": 2,
                "ip_version": "IPv4",
                "is_public": "yes",
                "date_modified": "2025-09-17T18:22:46",
                "date": "2025-09-10T06:45:33"
            },
            {
                "id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "network_id": "09ad21ac-0bc3-43cb-9bf4-0dad644c8740",
                "name": "test123",
                "ip": "10.10.22.2",
                "prefix": "27",
                "subnet": "255.255.255.224",
                "gateway": "10.10.22.0",
                "total": 31,
                "free": 31,
                "used": 0,
                "reserve": 0,
                "ip_version": "IPv4",
                "is_public": "no",
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            }
        ]
    }
    

### Get Project IPsÂ¶

**Method: GET**

> 
>     {{ipam_url}}/nm_ips?pool_id=2
>     
> 
> **Query Params**

Param | value  
---|---  
pool_id | 2  
subnet_id | 2  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "IP details fetch successfully",
        "data": [
            {
                "inet_aton_ip": 2886735363,
                "id": "6d769b05-cd09-431b-a6b4-0705194a9a13",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.3",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735364,
                "id": "99e90365-d2cc-4cfb-ba3e-e7da3b4dfe9f",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.4",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735365,
                "id": "37e13b47-654c-4f32-8e0f-3342aa208b0a",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.5",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735366,
                "id": "74310a8b-ee61-436d-a6d9-2584548370ef",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.6",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735367,
                "id": "616cb5e3-a8ad-4f61-93cf-65cc0058f091",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.7",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735368,
                "id": "7f66c475-145f-49f5-b60f-bbd122e6a078",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.8",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735369,
                "id": "2afa0652-3df4-4a71-af2b-570880363cfd",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.9",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735370,
                "id": "c604f557-80f4-4809-888b-2c068d08503a",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.10",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735371,
                "id": "0e436684-629b-4b59-8d9d-38a8e5b59532",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.11",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735372,
                "id": "d108d395-393a-4833-9818-21c685d82089",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.12",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735373,
                "id": "aa1e56a0-239d-4868-9a6a-e03dd22a46d8",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.13",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735374,
                "id": "1918685e-e182-44e4-8e7f-8c13b3b377e5",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.14",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735375,
                "id": "c2737339-50fe-4e82-9253-d6a5488bba58",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.15",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735376,
                "id": "25eb6105-0f43-4209-b180-52251df72694",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.16",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735377,
                "id": "f628655e-2315-435f-a895-3140b7095f47",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.17",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735378,
                "id": "9917e327-7c2e-4911-9348-a2dc6cd4c5a4",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.18",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735379,
                "id": "c2bd25c7-9100-4912-8a7d-9317946f715b",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.19",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735380,
                "id": "a51aaf80-ac9e-40c1-aa18-913145e216a6",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.20",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735381,
                "id": "fe89e006-c6ca-4db0-9258-bab4a556e0bb",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.21",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735382,
                "id": "df8ebea0-5a4e-436b-ac38-11b6c15edd70",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.22",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735383,
                "id": "77011da2-0cc7-463b-9fb8-2e9cacd5906c",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.23",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735384,
                "id": "ee7f1af5-daf6-44e4-b8af-d67f22bae82b",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.24",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735385,
                "id": "7e40685c-3dba-4d23-9fe8-b5a1e5a73b5c",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.25",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735386,
                "id": "fcfe3af3-2bff-40a0-a3b1-37b5779e346c",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.26",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735387,
                "id": "802fb8cf-b5a8-49af-9fea-f28c96475119",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.27",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735388,
                "id": "61f5cf20-6686-4852-b0ad-64dcdd2c7e5d",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.28",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735389,
                "id": "61a8ebb3-2f8b-48ff-9141-e32967f91d8a",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.29",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735390,
                "id": "a89c3365-0f2a-4aa4-9bbc-5046b892b8d7",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.30",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735391,
                "id": "eac00ba4-fb8a-4908-a6cc-11ecb5161ad0",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.31",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735392,
                "id": "8e0612f3-bfea-46f4-8681-45afa2fda147",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.32",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            },
            {
                "inet_aton_ip": 2886735393,
                "id": "af1b35f4-8696-4edf-9e15-7842f151de08",
                "pool_id": "51c8562e-651b-4fbf-bc47-f16590183fdb",
                "ip": "10.10.22.33",
                "is_public": "no",
                "is_primary": "no",
                "is_free": "yes",
                "is_reserve": "no",
                "vm_uuid": null,
                "description": null,
                "date_modified": "2025-09-10T06:43:59",
                "date": "2025-09-10T06:43:59"
            }
        ]
    }
    

### Allocate New NetworkÂ¶

**Method: POST**

> 
>     {{ipam_url}}/networks/allocate
>     

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Network allocated successfully.",
        "id": ""
    }
    

### Create Project IP ReservationÂ¶

**Method: POST**

> 
>     {{ipam_url}}/nm_ips_reservation
>     
> 
> **Body (** raw**)**
    
    
    {
        "entity" : "VM",
        "pool_id" : "d1ba5324-c2c9-4ef3-b067-b37783d86699",
        "subnet_id" : "2",
        "ip" : "10.1.1.5",
        "entity_id" : "",
        "description" : "Nor IP REVE Test"
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "IP reserved successfully.",
        "id": "c9ed2bb3-f3d4-4969-937e-8feb8390983a"
    }
    

### Update Project IP Reservation CommitÂ¶

**Method: PUT**

> 
>     {{ipam_url}}/nm_ips_reservation/91105d0f-9f6b-4afb-826c-8334dc19e073
>     
> 
> **Body (** raw**)**
    
    
    {    
        "entity_id" : "Demo trad ",
        "description" : "Tradition commit test 10.1.1.5"
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "IP reservation commited successfully.",
        "id": ""
    }
    

### Delete Project IP ReservationÂ¶

Delete IP Reservation 

**Method: DELETE**

> 
>     {{ipam_url}}/nm_ips_reservation/70053c76-b0cf-4200-b44e-a40948c81177
>     
> 
> **Query Params**

Param | value  
---|---  
pool_id | d1ba5324-c2c9-4ef3-b067-b37783d86699  
ip | 10.1.1.2  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Update Reservation Commit (Admin, No Auth)Â¶

**Method: PUT**

> 
>     {{ipam_url}}/admin/nm_ips_reservation/d9646214-809d-4a54-bc99-a758c7ac4e5a/09107e30-554a-11ef-b800-5eb3d9e3219e
>     
> 
> **Body (** raw**)**
    
    
    {    
        "entity_id" : "sssssssssssssssssssssssss",
        "description" : "Tradition commit test 1"
    }
    

### Create OpenStack Port (Backend Service)Â¶

**Method: POST**

> 
>     {{ipam_url}}/admin/nm_port_ip/21bec8a2-554a-11ef-b800-5eb3d9e3219e
>     
> 
> **Body (** raw**)**
    
    
    {
        "port_name": "Demo Test open stack port create",
        "subnet_id": 2,
        "sdn_ip": "10.11.1.20",
        "mac_addr": "00:03:60:4b:f4:96",
        "device_id":"123"
    }
    

### Delete OpenStack Port (Backend Service)Â¶

Delete Open stack Port

**Method: DELETE**

> 
>     {{ipam_url}}/admin/nm_port_ip/21bec8a2-554a-11ef-b800-5eb3d9e3219e?mac_addr=00:03:60:5d:b0:ff&device_id=123
>     
> 
> **Query Params**

Param | value  
---|---  
mac_addr | 00:03:60:5d:b0:ff  
device_id | 123  
  
### Delete Used Traditional IP (Backend Service)Â¶

**Method: DELETE**

> 
>     {{ipam_url}}/admin/nm_port_ip/09107e30-554a-11ef-b800-5eb3d9e3219e?ip=10.1.1.5&device_id=22b01935-62b2-11ef-9781-da7b39b4139d
>     
> 
> **Query Params**

Param | value  
---|---  
ip | 10.1.1.5  
device_id | 22b01935-62b2-11ef-9781-da7b39b4139d  
  
Firewall Rules

### Get Firewall RulesÂ¶

**Method: GET**

> 
>     {{ipam_url}}/sdn/firewall_rules?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
name | Demo  
action | deny/allow  
enabled | true/false  
pod_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall rules fetched successfully",
        "data": [
            {
                "id": "176e8885-6774-4446-b721-be7b917a224c",
                "controller_id": "8fb2d23a-056b-4f85-81e6-fb2d6844eed0",
                "project_mapping_id": "ad0e35bd-f63c-4aaf-bd7f-fcd1da97862f",
                "action": "deny",
                "description": "Test Rule 1",
                "destination_firewall_group_id": null,
                "destination_ip_address": null,
                "destination_port": null,
                "enabled": true,
                "ip_version": 4,
                "name": "Test Rule 1",
                "project_id": "be203489084641fea5b6bbe34b6cd57b",
                "protocol": "tcp",
                "shared": true,
                "source_firewall_group_id": null,
                "source_ip_address": null,
                "source_port": null,
                "tenant_id": "be203489084641fea5b6bbe34b6cd57b",
                "created_at": "2025-09-17T06:05:45",
                "updated_at": "2025-09-17T06:06:17"
            },
            {
                "id": "39ae9a3d-983a-4b60-9895-bdcae2336a89",
                "controller_id": "8fb2d23a-056b-4f85-81e6-fb2d6844eed0",
                "project_mapping_id": "ad0e35bd-f63c-4aaf-bd7f-fcd1da97862f",
                "action": "deny",
                "description": "xcxvx",
                "destination_firewall_group_id": null,
                "destination_ip_address": null,
                "destination_port": null,
                "enabled": true,
                "ip_version": 4,
                "name": "Test1",
                "project_id": "be203489084641fea5b6bbe34b6cd57b",
                "protocol": null,
                "shared": true,
                "source_firewall_group_id": null,
                "source_ip_address": null,
                "source_port": null,
                "tenant_id": "be203489084641fea5b6bbe34b6cd57b",
                "created_at": "2025-09-17T05:41:47",
                "updated_at": "2025-09-17T09:12:02"
            },
            {
                "id": "fb86ce60-5ddd-4bfc-b151-5a4a2f649ca1",
                "controller_id": "8fb2d23a-056b-4f85-81e6-fb2d6844eed0",
                "project_mapping_id": "d9d9ca76-37ee-4be5-8dbf-503d9a64a170",
                "action": "allow",
                "description": "Test-2",
                "destination_firewall_group_id": null,
                "destination_ip_address": null,
                "destination_port": null,
                "enabled": true,
                "ip_version": 4,
                "name": "Test-2",
                "project_id": "d890083da95b46be8678db0f83dfa1ee",
                "protocol": "udp",
                "shared": false,
                "source_firewall_group_id": null,
                "source_ip_address": null,
                "source_port": null,
                "tenant_id": "d890083da95b46be8678db0f83dfa1ee",
                "created_at": "2025-08-29T10:24:09",
                "updated_at": "2025-08-29T11:59:41"
            },
            {
                "id": "0b8829af-e5a4-45ca-9290-cf9b8624baa5",
                "controller_id": "8fb2d23a-056b-4f85-81e6-fb2d6844eed0",
                "project_mapping_id": "d9d9ca76-37ee-4be5-8dbf-503d9a64a170",
                "action": "allow",
                "description": "",
                "destination_firewall_group_id": null,
                "destination_ip_address": null,
                "destination_port": null,
                "enabled": true,
                "ip_version": 4,
                "name": "Test1-demo",
                "project_id": "d890083da95b46be8678db0f83dfa1ee",
                "protocol": null,
                "shared": false,
                "source_firewall_group_id": null,
                "source_ip_address": null,
                "source_port": null,
                "tenant_id": "d890083da95b46be8678db0f83dfa1ee",
                "created_at": "2025-08-29T09:40:00",
                "updated_at": "2025-08-29T09:40:00"
            }
        ]
    }
    

### Show Firewall DetailsÂ¶

**Method: GET**

> 
>     {{ipam_url}}/sdn/firewall_rules/124da3ec-5029-4183-a921-77e8464f1f8f?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
pod_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall rule fetched successfully",
        "data": {
            "id": "176e8885-6774-4446-b721-be7b917a224c",
            "controller_id": "8fb2d23a-056b-4f85-81e6-fb2d6844eed0",
            "project_mapping_id": "ad0e35bd-f63c-4aaf-bd7f-fcd1da97862f",
            "action": "deny",
            "description": "Test Rule 1",
            "destination_firewall_group_id": null,
            "destination_ip_address": null,
            "destination_port": null,
            "enabled": true,
            "ip_version": 4,
            "name": "Test Rule 1",
            "project_id": "be203489084641fea5b6bbe34b6cd57b",
            "protocol": "tcp",
            "shared": true,
            "source_firewall_group_id": null,
            "source_ip_address": null,
            "source_port": null,
            "tenant_id": "be203489084641fea5b6bbe34b6cd57b",
            "created_at": "2025-09-17T06:05:45",
            "updated_at": "2025-09-17T06:06:17"
        }
    }
    

### Create Firewall RuleÂ¶

**Method: POST**

> 
>     {{ipam_url}}/sdn/firewall_rules
>     
> 
> **Body (** raw**)**
    
    
    {
        "pod_id": 1,
        "name": "Allow-Test-11",
        "description": "Allow-Test-11",
        "action": "allow",
        "protocol": "tcp",
        "ip_version": "4",
        "source_ip_address": "0.0.0.0/0",
        "destination_ip_address": "0.0.0.0/0",
        "source_port": 80,
        "destination_port": 8080,
        "enabled": true,
        "shared": false
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall rule created successfully.",
        "data": ""
    }
    

### Update Firewall RuleÂ¶

**Method: PUT**

> 
>     {{ipam_url}}/sdn/firewall_rules/199e9336-57f3-431f-ac70-5a2159f915c5
>     
> 
> **Body (** raw**)**
    
    
    {
        "pod_id": 1,
        "name": "Allow-web",
        "description": "Allow-web",
        "action": "allow",
        "protocol": "tcp",
        //"ip_version": "4",
        "source_ip_address": "11.11.11.4",
        "destination_ip_address": "0.0.0.0/0",
        //"source_port": 80,
        "destination_port": 80,
        "enabled": true,
        "shared": false    
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall rule updated successfully.",
        "data": ""
    }
    

### Delete Firewall RuleÂ¶

**Method: DELETE**

> 
>     {{ipam_url}}/sdn/firewall_rules/9411cca0-5f15-4ef3-aff7-2f9c5057a30b?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
pod_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall rule deleted successfully."
    }
    

### Get Firewall PoliciesÂ¶

**Method: GET**

> 
>     {{ipam_url}}/sdn/firewall_policies?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
name | delete  
audited | false  
shared | false  
pod_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall policies fetched successfully",
        "data": [
            {
                "id": "7da40ccf-0838-495c-9654-7eb50c7ee810",
                "audited": true,
                "description": "this is policies 2",
                "firewall_rules": "['5bad0ed1-49b0-40ce-a6f4-9e9acdd7e3f3']",
                "name": "policie 2",
                "project_id": "be203489084641fea5b6bbe34b6cd57b",
                "shared": false,
                "tenant_id": "be203489084641fea5b6bbe34b6cd57b",
                "created_at": "2025-06-16T10:14:43Z",
                "updated_at": "2025-06-16T10:14:43Z"
            },
            {
                "id": "de241438-c45f-4540-87df-e913bfc6a01a",
                "audited": false,
                "description": "this is policies 1",
                "firewall_rules": "['b707b694-7b11-4d6b-b5de-9f16049480af']",
                "name": "policie 1",
                "project_id": "be203489084641fea5b6bbe34b6cd57b",
                "shared": false,
                "tenant_id": "be203489084641fea5b6bbe34b6cd57b",
                "created_at": "2025-06-16T10:09:59Z",
                "updated_at": "2025-06-16T10:09:59Z"
            }
        ]
    }
    

### Create Firewall PoliciesÂ¶

**Method: POST**

> 
>     {{ipam_url}}/sdn/firewall_policies
>     
> 
> **Body (** raw**)**
    
    
    {
        "pod_id": 1,
        "name": "policie to 03 -delete",
        "description": "this is policies 02",
        "firewall_rules" :["124da3ec-5029-4183-a921-77e8464f1f8f"],
        "audited" : true,    
        "shared": false    
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall policy created successfully.",
        "data": ""
    }
    

### Update Firewall PolicyÂ¶

**Method: PUT**

> 
>     {{ipam_url}}/sdn/firewall_policies/6c75f76b-af33-456e-a8fa-c76380fa2440
>     
> 
> **Body (** raw**)**
    
    
    {
        "pod_id": 1,
        "name": "policy-Allow-Web",
        "description": "this is policy for allow web 01",
        "firewall_rules" :["199e9336-57f3-431f-ac70-5a2159f915c5","762eb6e9-0e0a-48dc-b551-d34e712462a0"],
        "audited" : true,    
        "shared": false    
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall policy updated successfully.",
        "data": ""
    }
    

### Delete Firewall PolicyÂ¶

**Method: DELETE**

> 
>     {{ipam_url}}/sdn/firewall_policies/d2f79dd9-3e4f-4692-8c1d-80a78afdf637?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
pod_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall policy deleted successfully."
    }
    

### Show Firewall Policy DetailsÂ¶

**Method: GET**

> 
>     {{ipam_url}}/sdn/firewall_policies/32f53162-e919-4da3-9464-e5effc38463d?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
pod_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall policy fetched successfully",
        "data": {
            "id": "7da40ccf-0838-495c-9654-7eb50c7ee810",
            "audited": true,
            "description": "this is policies 2",
            "firewall_rules": "['5bad0ed1-49b0-40ce-a6f4-9e9acdd7e3f3']",
            "name": "policie 2",
            "project_id": "be203489084641fea5b6bbe34b6cd57b",
            "shared": false,
            "tenant_id": "be203489084641fea5b6bbe34b6cd57b",
            "created_at": "2025-06-16T10:14:43Z",
            "updated_at": "2025-06-16T10:14:43Z"
        }
    }
    

### Show Firewall Group DetailsÂ¶

**Method: GET**

> 
>     {{ipam_url}}/sdn/firewall_groups/45b36803-56b3-46c2-bb30-32a47ef34885?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
pod_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall group fetched successfully",
        "data": {
            "id": "d7b8eda6-fe8e-4b74-9515-5348c417d0fc",
            "admin_state_up": true,
            "description": "FGroup-2",
            "egress_firewall_policy_id": "7da40ccf-0838-495c-9654-7eb50c7ee810",
            "ingress_firewall_policy_id": "7da40ccf-0838-495c-9654-7eb50c7ee810",
            "name": "FGroup-3",
            "ports": "[]",
            "project_id": "be203489084641fea5b6bbe34b6cd57b",
            "shared": false,
            "status": "INACTIVE",
            "tenant_id": "be203489084641fea5b6bbe34b6cd57b",
            "created_at": "2025-06-16T11:53:26Z",
            "updated_at": "2025-06-16T11:53:26Z"
        }
    }
    

### Get Firewall GroupÂ¶

**Method: GET**

> 
>     {{ipam_url}}/sdn/firewall_groups?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
name | FGroup-1  
admin_state_up | true  
shared | true  
pod_id | 1  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall groups fetched successfully",
        "data": [
            {
                "id": "ac3556db-4bd8-490e-b2af-7d3d3c29c61f",
                "controller_id": "8fb2d23a-056b-4f85-81e6-fb2d6844eed0",
                "project_mapping_id": "8d4476a3-c576-4ca7-bacd-4e5d4d77c9b4",
                "admin_state_up": true,
                "description": "Group for policy allow web",
                "egress_firewall_policy_id": "8560c24c-da81-4466-8f7e-227c79d1fd3a",
                "ingress_firewall_policy_id": "8560c24c-da81-4466-8f7e-227c79d1fd3a",
                "name": "eNGroup-allow-Web",
                "routers": null,
                "ports": "[]",
                "project_id": "4086724750d548a29bd90f248a439b74",
                "shared": false,
                "status": "ACTIVE",
                "tenant_id": "4086724750d548a29bd90f248a439b74",
                "created_at": "2025-10-10T10:49:50",
                "updated_at": "2025-10-10T10:49:50"
            }
        ]
    }
    

### Create Firewall GroupÂ¶

**Method: POST**

> 
>     {{ipam_url}}/sdn/firewall_groups
>     
> 
> **Body (** raw**)**
    
    
    {
        "pod_id": 1,
        "name": "eNGroup-allow-Web",
        "description": "Group for policy allow web",
        "admin_state_up" : true,
        "egress_firewall_policy_id" : "6c75f76b-af33-456e-a8fa-c76380fa2440",
        "ingress_firewall_policy_id": "6c75f76b-af33-456e-a8fa-c76380fa2440",
        "routers" : ["a2d64a30-bd34-4286-88da-a080fe1bc6d0"],
        "ports" : ["a2d64a30-bd34-4286-88da-a080fe1bc6d0"],
        "shared": false
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall group created successfully.",
        "data": ""
    }
    

### Update Firewall GroupÂ¶

**Method: PUT**

> 
>     {{ipam_url}}/sdn/firewall_groups/30381ba5-1d91-4d4f-9324-6c54e5584a19
>     
> 
> **Body (** raw**)**
    
    
    {
        "pod_id": 1,
        "name": "eNGroup-allow-Web",
        "description": "Group for policy allow web",
        "admin_state_up" : true,
        "egress_firewall_policy_id" : "",
        "ingress_firewall_policy_id": "",
        "ports" : ["a2d64a30-bd34-4286-88da-a080fe1bc6d0"],
        "shared": false
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall group updated successfully.",
        "data": ""
    }
    

### Delete Firewall GroupÂ¶

**Method: DELETE**

> 
>     {{ipam_url}}/sdn/firewall_groups/ecc53f48-48fa-4a1c-bc85-a40f920c2f90?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
pod_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Firewall group deleted successfully."
    }
    

### Get Router PortsÂ¶

**Method: GET**

> 
>     {{ipam_url}}/sdn/router_ports?pod_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
pod_id | 1  
device_id | 45362f6b-e1ab-4bc0-b564-e116787de5ec  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Router port details fetched successfully.",
        "data": {
            "ports": [
                {
                    "id": "950adb62-06f8-4485-a31f-3449492ce9ce",
                    "name": "",
                    "network_id": "4428a7b5-454e-4a5a-89f1-20489d3a746c",
                    "tenant_id": "",
                    "mac_address": "fa:16:3e:40:c3:45",
                    "admin_state_up": true,
                    "status": "N/A",
                    "device_id": "ad1b21bd-dbc9-4701-b99c-021b6aff334a",
                    "device_owner": "network:floatingip",
                    "fixed_ips": [
                        {
                            "subnet_id": "9feecd1b-6539-484f-960f-c3cfdd476072",
                            "ip_address": "10.10.21.142"
                        }
                    ],
                    "allowed_address_pairs": [],
                    "extra_dhcp_opts": [],
                    "security_groups": [],
                    "description": "",
                    "binding:vnic_type": "normal",
                    "binding:profile": {},
                    "binding:host_id": "",
                    "binding:vif_type": "unbound",
                    "binding:vif_details": {},
                    "port_security_enabled": false,
                    "tags": [],
                    "created_at": "2025-06-16T09:13:22Z",
                    "updated_at": "2025-06-16T09:13:23Z",
                    "revision_number": 2,
                    "project_id": ""
                },
                {
                    "id": "f6c3c704-fbe4-4f83-93d9-a396cc267444",
                    "name": "",
                    "network_id": "4428a7b5-454e-4a5a-89f1-20489d3a746c",
                    "tenant_id": "be203489084641fea5b6bbe34b6cd57b",
                    "mac_address": "fa:16:3e:24:be:7e",
                    "admin_state_up": true,
                    "status": "ACTIVE",
                    "device_id": "dhcp724fc160-2b2e-597e-b9ed-7f65313cd73f-4428a7b5-454e-4a5a-89f1-20489d3a746c",
                    "device_owner": "network:dhcp",
                    "fixed_ips": [
                        {
                            "subnet_id": "9feecd1b-6539-484f-960f-c3cfdd476072",
                            "ip_address": "10.10.21.2"
                        }
                    ],
                    "allowed_address_pairs": [],
                    "extra_dhcp_opts": [],
                    "security_groups": [],
                    "description": "",
                    "binding:vnic_type": "normal",
                    "binding:profile": {},
                    "binding:host_id": "ubuntu",
                    "binding:vif_type": "bridge",
                    "binding:vif_details": {
                        "connectivity": "l2",
                        "port_filter": true,
                        "bound_drivers": {
                            "0": "linuxbridge"
                        }
                    },
                    "port_security_enabled": false,
                    "tags": [],
                    "created_at": "2025-06-16T09:11:45Z",
                    "updated_at": "2025-06-16T09:11:47Z",
                    "revision_number": 5,
                    "project_id": "be203489084641fea5b6bbe34b6cd57b"
                }
            ]
        }
    }
    

### Get VLAN ListÂ¶

**Method: GET**

> 
>     {{ipam_url}}/vlans
>     
> 
> **Query Params**

Param | value  
---|---  
vlan | 443  
region_id | 0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c  
pod_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Vlans fetched successfully",
        "data": [
            {
                "id": "0b489b7c-4c8a-4c60-87e8-af8e830a50f7",
                "vlan": "774",
                "description": "test 774",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T12:59:26",
                "updated_at": "2025-09-10T12:59:26",
                "project_id": "f6a1efd6-8e45-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "0baba6c9-1894-43ae-ae70-af7a297c1d3b",
                "vlan": "173",
                "description": "Vlan-173",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-30T15:54:19",
                "updated_at": "2025-09-30T15:54:19",
                "project_id": "3efe6436-58bf-11f0-aa2a-2235badad1de"
            },
            {
                "id": "168971eb-7fba-4c13-b789-d82ae302c64e",
                "vlan": "776",
                "description": "test 776",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T13:01:13",
                "updated_at": "2025-09-10T13:01:13",
                "project_id": "2118400a-8e46-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "19a44025-8ad3-4e7a-9a87-0b52775232fa",
                "vlan": "800",
                "description": "test 800",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T08:55:36",
                "updated_at": "2025-09-11T08:55:36",
                "project_id": "0e4dace4-8eed-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "19cd2919-a809-4c8b-95b0-a608302f630f",
                "vlan": "550",
                "description": "test 550",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-10T11:43:18",
                "updated_at": "2025-09-10T11:43:18",
                "project_id": "54ccb680-8e3b-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "1a975856-58e9-4837-9e38-b95e2851d701",
                "vlan": "88",
                "description": "tan-881",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-15T12:53:19",
                "updated_at": "2025-08-04T06:17:41",
                "project_id": "c79e5e4c-6175-11f0-aa2a-2235badad1de"
            },
            {
                "id": "28b060df-121f-419f-bfde-4d3691e8ec20",
                "vlan": "431",
                "description": "test 431",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-10T11:28:41",
                "updated_at": "2025-09-10T11:28:41",
                "project_id": "4acf6d08-8e39-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "2914d48d-0c23-47c6-b79e-3e3605aee067",
                "vlan": "500",
                "description": "test 500",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-10T11:28:40",
                "updated_at": "2025-09-10T11:28:40",
                "project_id": "4aa183fd-8e39-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "2d32db1b-84ac-4783-95a9-7f3d7c898a45",
                "vlan": "0",
                "description": "description",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-07-15T07:04:29",
                "updated_at": "2025-07-15T09:56:54",
                "project_id": "3efe6436-58bf-11f0-aa2a-2235badad1de"
            },
            {
                "id": "2febc3f6-e115-4015-b2f1-fdd0c35bd6e2",
                "vlan": "888",
                "description": "test 888",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-11T11:49:30",
                "updated_at": "2025-09-11T11:49:30",
                "project_id": "5a70e116-8f05-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "330f8253-a6dc-4953-bb69-b189ecd285d5",
                "vlan": "44",
                "description": "wwwww",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-22T11:14:43",
                "updated_at": "2025-07-22T11:14:43",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "346a5d4c-233a-414f-a6dd-317ac4e00fbc",
                "vlan": "412",
                "description": "412",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-08-27T07:06:40",
                "updated_at": "2025-08-27T07:06:40",
                "project_id": "b1575de7-8e2a-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "37b88124-d214-4c4a-a66d-b4857eef42eb",
                "vlan": "773",
                "description": "test 773",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "no",
                "created_at": "2025-09-11T07:22:40",
                "updated_at": "2025-09-11T07:22:40",
                "project_id": null
            },
            {
                "id": "3a9283be-f283-49f0-888d-4f86a49f9066",
                "vlan": "551",
                "description": "test 551",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T11:39:09",
                "updated_at": "2025-09-10T11:39:09",
                "project_id": "3943f193-a503-11f0-bbb7-72439a82739c"
            },
            {
                "id": "3afb7278-67b6-44e1-94d2-d926a9d660b0",
                "vlan": "889",
                "description": "test 889",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "no",
                "created_at": "2025-09-11T11:54:27",
                "updated_at": "2025-09-11T11:54:27",
                "project_id": null
            },
            {
                "id": "3c317949-c13d-4b65-84cf-57a022ab74ec",
                "vlan": "421",
                "description": "test 421",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-10T09:54:24",
                "updated_at": "2025-09-10T09:54:24",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "3d1a4768-49db-4c0f-9460-6ffb2178c6ee",
                "vlan": "56",
                "description": "56",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-15T12:22:41",
                "updated_at": "2025-07-15T12:22:41",
                "project_id": "c79e5e4c-6175-11f0-aa2a-2235badad1de"
            },
            {
                "id": "433a9e00-f87f-46cd-b9d3-cbbb2dd1ea06",
                "vlan": "172",
                "description": "172",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-30T15:49:49",
                "updated_at": "2025-09-30T15:49:49",
                "project_id": "93b59b1b-58bf-11f0-aa2a-2235badad1de"
            },
            {
                "id": "4542cf4e-016d-46d6-85e8-4107f509478d",
                "vlan": "1",
                "description": "Test edit",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-15T07:00:47",
                "updated_at": "2025-07-15T09:46:41",
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "4614b1fc-1d66-4d81-b0c5-2a3d1f536a29",
                "vlan": "901",
                "description": "test 901",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T11:09:02",
                "updated_at": "2025-09-11T11:09:02",
                "project_id": "b486361c-8eff-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "4d19d960-04d3-4776-bd3d-0fd97f46b351",
                "vlan": "188",
                "description": "VLAN for IoT Devices",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-08-26T04:29:22",
                "updated_at": "2025-08-26T04:58:17",
                "project_id": "a30bf112-6166-11f0-aa2a-2235badad1de"
            },
            {
                "id": "509894ad-fd42-4bcf-add1-c0f0d5c31d4b",
                "vlan": "422",
                "description": "test 422",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-11T11:48:36",
                "updated_at": "2025-09-11T11:48:36",
                "project_id": "369c84e0-8f05-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "5341f790-610a-4581-9681-ce0e0342e7a8",
                "vlan": "21",
                "description": "Test 1",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-07-14T05:12:49",
                "updated_at": "2025-07-14T05:12:49",
                "project_id": "3efe6436-58bf-11f0-aa2a-2235badad1de"
            },
            {
                "id": "59450189-769a-4b2b-9d44-bcf3ee6dde17",
                "vlan": "413",
                "description": "test 413",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-10T11:41:25",
                "updated_at": "2025-09-10T11:41:25",
                "project_id": "0ae69f09-8e3b-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "5c07afa9-8926-4db9-9a5a-fbf52fadac1f",
                "vlan": "411",
                "description": "test 411",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T09:48:15",
                "updated_at": "2025-09-10T09:48:15",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "5f5eb27c-99f3-49f2-820e-67d39b0a6c1c",
                "vlan": "900",
                "description": "test 900",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T11:09:07",
                "updated_at": "2025-09-11T11:09:07",
                "project_id": "b4b09a22-8eff-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "62260579-a72c-4e77-93fd-0af22d80cef5",
                "vlan": "45",
                "description": "Test 45",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-15T09:12:29",
                "updated_at": "2025-07-15T09:12:29",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "68e2bc58-4dc3-4b6d-abcb-e843091e2713",
                "vlan": "20",
                "description": "Test VLAN",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-11T06:30:15",
                "updated_at": "2025-07-11T06:30:15",
                "project_id": "3efe6436-58bf-11f0-aa2a-2235badad1de"
            },
            {
                "id": "699c3224-e254-4e1b-9e9c-8b1384d9f361",
                "vlan": "999",
                "description": "test 999",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T10:19:42",
                "updated_at": "2025-09-10T10:19:42",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "69f0c54b-5300-4ecb-ac6d-60f911927871",
                "vlan": "136",
                "description": "test",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-15T12:57:30",
                "updated_at": "2025-07-15T12:57:30",
                "project_id": "c79e5e4c-6175-11f0-aa2a-2235badad1de"
            },
            {
                "id": "72120240-d7d4-4a6e-9f08-1c97189726a4",
                "vlan": "200",
                "description": "test 200",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-10T09:51:21",
                "updated_at": "2025-09-10T09:51:21",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "76f623d0-9838-42f6-a1a8-4d2b08aea6c9",
                "vlan": "884",
                "description": "test 884",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T10:29:40",
                "updated_at": "2025-09-11T10:29:40",
                "project_id": "30e56d4f-8efa-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "7e19e0d4-eacd-4035-8076-710e08f4574c",
                "vlan": "881",
                "description": "test 881",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T08:57:36",
                "updated_at": "2025-09-11T08:57:36",
                "project_id": "55b84690-8eed-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "848a18a4-f057-4585-9ab8-79e1a2eea34a",
                "vlan": "55",
                "description": "55",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-15T12:27:39",
                "updated_at": "2025-07-15T12:27:39",
                "project_id": "93b59b1b-58bf-11f0-aa2a-2235badad1de"
            },
            {
                "id": "92b477c2-bd03-4404-acc7-8a29b9e735f8",
                "vlan": "771",
                "description": "test 771",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-10T11:43:20",
                "updated_at": "2025-09-10T11:43:20",
                "project_id": "5503491b-8e3b-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "93ebde5e-2ac3-43a9-87be-d12329dc7939",
                "vlan": "400",
                "description": "test 400",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T10:07:55",
                "updated_at": "2025-09-10T10:07:55",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "96848752-4b31-4839-addc-13f875e39c5a",
                "vlan": "414",
                "description": "test 414",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T11:41:28",
                "updated_at": "2025-09-10T11:41:28",
                "project_id": "0b45a356-8e3b-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "9f0f8618-bda8-4694-afbd-1b422fd13976",
                "vlan": "883",
                "description": "test 883",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T11:08:04",
                "updated_at": "2025-09-11T11:08:04",
                "project_id": "93094ddc-8eff-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "a53e0963-ba00-4c42-9e36-85eeba5cd25b",
                "vlan": "416",
                "description": "416",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-08-05T11:23:38",
                "updated_at": "2025-08-05T11:23:38",
                "project_id": "475464a4-71ed-11f0-baa4-ae0f3a8de102"
            },
            {
                "id": "a69873bd-3822-40ba-8f57-4e0cafd4ac17",
                "vlan": "25",
                "description": "test 35",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-15T06:01:11",
                "updated_at": "2025-07-15T06:01:11",
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "adb0fe35-a545-45c5-9692-50158361c6af",
                "vlan": "1111",
                "description": "11111",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-08-04T06:17:10",
                "updated_at": "2025-08-04T06:17:10",
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "b331d45f-e7f7-4bbd-8b30-52cc944a53bf",
                "vlan": "26",
                "description": "test 26",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-15T06:29:03",
                "updated_at": "2025-07-15T06:29:03",
                "project_id": "93b59b1b-58bf-11f0-aa2a-2235badad1de"
            },
            {
                "id": "b502d2c8-e295-4b74-8338-990b7641e063",
                "vlan": "1989",
                "description": "1989",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-08-13T08:49:59",
                "updated_at": "2025-08-13T08:49:59",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "b60366f0-6a7a-4405-aa45-f1dd95cd42b4",
                "vlan": "175",
                "description": "175",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-08-13T09:34:33",
                "updated_at": "2025-08-13T09:34:33",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "b91ea635-9620-4c77-9c97-c919ead15498",
                "vlan": "887",
                "description": "test 887",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-11T11:49:36",
                "updated_at": "2025-09-11T11:49:36",
                "project_id": "5a9e09ce-8f05-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "bd39490a-054c-4bd6-8fea-d380cfc72bce",
                "vlan": "300",
                "description": "test 300",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T11:09:25",
                "updated_at": "2025-09-10T11:09:25",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "bf8cac4e-2d96-4b34-81c6-d039221fdb63",
                "vlan": "104",
                "description": "xcxvx",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-22T11:15:01",
                "updated_at": "2025-07-22T11:15:01",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "bfc84722-90d6-47cc-a05d-18cc2b2d5809",
                "vlan": "424",
                "description": "test 424",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "no",
                "created_at": "2025-09-10T11:39:07",
                "updated_at": "2025-09-10T11:39:07",
                "project_id": null
            },
            {
                "id": "c0d00b90-bbf1-43d1-aa25-cd81434dd60b",
                "vlan": "775",
                "description": "test 775",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T13:01:00",
                "updated_at": "2025-09-10T13:01:00",
                "project_id": "2023aac7-8e46-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "c1d7c9f5-b776-4f7e-ae3f-44ffd68b49af",
                "vlan": "700",
                "description": "test 700",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-10T10:18:41",
                "updated_at": "2025-09-10T10:18:41",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "c3c0a7dd-132c-4d54-885b-a758bb211d11",
                "vlan": "22",
                "description": "test 2",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-07-14T05:12:57",
                "updated_at": "2025-07-14T05:12:57",
                "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "c9511aca-434c-4f6c-ac29-3290080a8b93",
                "vlan": "885",
                "description": "test 885",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T10:29:37",
                "updated_at": "2025-09-11T10:29:37",
                "project_id": "30a63d75-8efa-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "cb26982a-2cfe-4c68-bafb-c7ae3d8c984d",
                "vlan": "778",
                "description": "test 778",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "no",
                "created_at": "2025-09-11T07:22:46",
                "updated_at": "2025-09-11T07:22:46",
                "project_id": null
            },
            {
                "id": "cbb13e4d-d9ce-462b-b126-cab4aefb3753",
                "vlan": "23",
                "description": "test 3",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-07-14T05:13:07",
                "updated_at": "2025-07-14T05:13:07",
                "project_id": "0ad12bbc-616c-11f0-aa2a-2235badad1de"
            },
            {
                "id": "de3fd1a5-098c-404a-b7ef-70d63a9a5bc3",
                "vlan": "100",
                "description": "test 100",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-10T09:48:56",
                "updated_at": "2025-09-10T09:48:56",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab"
            },
            {
                "id": "de6e5454-b67c-48b0-b61b-111ad66b0edd",
                "vlan": "902",
                "description": "test 902",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-11T11:48:29",
                "updated_at": "2025-09-11T11:48:29",
                "project_id": "3653e38b-8f05-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "e15a3aec-28f3-48c5-8720-6e590bbccde7",
                "vlan": "882",
                "description": "test 882",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T11:08:10",
                "updated_at": "2025-09-11T11:08:10",
                "project_id": "9335227e-8eff-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "f404803a-919f-4ee4-b4f9-389a23f37f62",
                "vlan": "779",
                "description": "test 779",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T08:57:31",
                "updated_at": "2025-09-11T08:57:31",
                "project_id": "55916dd5-8eed-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "f9b27cc7-afe6-45fa-921e-2ee422bd4ddd",
                "vlan": "772",
                "description": "test 772",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "yes",
                "is_assigned": "yes",
                "created_at": "2025-09-10T12:59:23",
                "updated_at": "2025-09-10T12:59:23",
                "project_id": "f65ecf14-8e45-11f0-a615-b25a5dbdbe8f"
            },
            {
                "id": "fba7bd49-6621-4ada-b52b-8a749c1e40fd",
                "vlan": "89",
                "description": "test",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-07-11T09:14:31",
                "updated_at": "2025-07-11T09:14:31",
                "project_id": "93b59b1b-58bf-11f0-aa2a-2235badad1de"
            },
            {
                "id": "fd66358f-1ba0-4936-af2e-8551f04d39c7",
                "vlan": "777",
                "description": "test 777",
                "pod_id": 1,
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "is_free": "no",
                "is_assigned": "yes",
                "created_at": "2025-09-11T08:55:33",
                "updated_at": "2025-09-11T08:55:33",
                "project_id": "0dff28d3-8eed-11f0-a615-b25a5dbdbe8f"
            }
        ]
    }
    

### Create VLANÂ¶

**Method: POST**

> 
>     {{ipam_url}}/vlans
>     
> 
> **Body (** raw**)**
    
    
    {"vlan":"552","description":"test 552","pod_id":1,"region_id":"0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VLAN created successfully.",
        "data": {
            "id": "a1df0dd6-13c5-40a3-a28d-969dbcc3e22c"
        }
    }
    

### Create VLAN AllocationÂ¶

**Method: POST**

> 
>     {{ipam_url}}/assign_vlans
>     
> 
> **Body (** raw**)**
    
    
    {"vlan":"555","project_id":"dcb8beda-4697-11f0-b662-1e0a0974c94f"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VLAN assigned to project successfully.",
        "data": {
            "id": "1f86b066-649d-42c0-8126-285e9721131e"
        }
    }
    

### Update VLANÂ¶

**Method: PUT**

> 
>     {{ipam_url}}/vlans/481fd969-3a61-4874-8170-f13066b855fd
>     
> 
> **Body (** raw**)**
    
    
    {"vlan":"499","description":"test1-updated","pod_id":1,"region_id":"0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VLAN updated successfully.",
        "data": {
            "id": "0b489b7c-4c8a-4c60-87e8-af8e830a50f7"
        }
    }
    

### Delete VLANÂ¶

**Method: DELETE**

> 
>     {{ipam_url}}/vlans/faad92f6-23e5-453f-a44b-946696425049
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Show VLAN DetailsÂ¶

**Method: GET**

> 
>     {{ipam_url}}/vlans/28832a0a-1f7f-4d41-b1ba-34f135f18891
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Get OpenStack Controller ListÂ¶

**Method: GET**

> 
>     {{ipam_url}}/controller
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "SDN Controller fetch successfully",
        "data": [
            {
                "id": "17c9493e-2e61-4b1a-abea-5b12b2c2b717",
                "controller_name": "OPST-1",
                "main_url": "http://10.10.23.61:5000",
                "token_username": "admin",
                "token_password": "A0ezsXdawOyVqE2kiFnrnlq3WEsWPsdc6M8h6ZHx",
                "domain": "default",
                "vlan_nw_name": "extnet",
                "ext_nw_name": "vlannet",
                "last_updated": "2025-08-11T12:44:08Z",
                "date": "2025-08-11T12:44:08Z",
                "pod_data": {
                    "pod_id": "1",
                    "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c"
                },
                "endpoints": [
                    {
                        "type": "identity",
                        "name": "keystone",
                        "url": "http://10.10.23.61:5000"
                    },
                    {
                        "type": "network",
                        "name": "neutron",
                        "url": "http://10.10.23.61:9696"
                    }
                ]
            }
        ]
    }
    

### Create OpenStack ControllerÂ¶

**Method: POST**

> 
>     {{ipam_url}}/controller
>     
> 
> **Body (** raw**)**
    
    
    {
        "controller_name":"OPST-1",
        "identity_url": "http://10.10.23.61:5000",
        "username": "admin",
        "password": "QTBlenNYZGF3T3lWcUUya2lGbnJubHEzV0VzV1BzZGM2TThoNlpIeA==",
        "domain": "default",
        "vlan_nw_name":"extnet",
        "ext_nw_name":"vlannet",
        "region_id":"0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
        "pod_id":"1"
    
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Controller added successfully.",
        "id": "17c9493e-2e61-4b1a-abea-5b12b2c2b717"
    }
    

### Verify OpenStack Platform ControllerÂ¶

**Method: POST**

> 
>     http://<your-api-endpoint>/controllerverify
>     
> 
> **Body (** raw**)**
    
    
    {
        "identity_url": "http://10.10.23.61:5000",
        "username": "admin",
        "password": "QTBlenNYZGF3T3lWcUUya2lGbnJubHEzV0VzV1BzZGM2TThoNlpIeA==",
        "domain": "default"
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Controller verified successfully.",
        "data": {
            "endpoints": [
                {
                    "service_name": "neutron",
                    "service_type": "network",
                    "region": "RegionOne",
                    "url": "http://10.10.23.61:9696"
                },
                {
                    "service_name": "keystone",
                    "service_type": "identity",
                    "region": "RegionOne",
                    "url": "http://10.10.23.61:5000"
                }
            ]
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Failed to verify controller: Authentication failed or URL not reachable."
    }
    

### Update OpenStack ControllerÂ¶

**Method: PUT**

> 
>     {{ipam_url}}/controller/17c9493e-2e61-4b1a-abea-5b12b2c2b717
>     
> 
> **Body (** raw**)**
    
    
    {
        "controller_name":"OPST-up-1",
        "identity_url": "http://10.10.23.61:5000",
        "username": "admin",
        "password": "A0ezsXdawOyVqE2kiFnrnlq3WEsWPsdc6M8h6ZHx",
        "domain": "default",
        "vlan_nw_name":"extnet",
        "ext_nw_name":"vlannet",
        "region_id":"0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
        "pod_id":"1"
    
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Controller updated successfully."
    }
    

### Delete Openstack ControllerÂ¶

**Method: DELETE**

> 
>     {{ipam_url}}/controller/17c9493e-2e61-4b1a-abea-5b12b2c2b717
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Controller deleted successfully."
    }
    

### Show Openstack Controller DetailsÂ¶

**Method: GET**

> 
>     {{ipam_url}}/controller/17c9493e-2e61-4b1a-abea-5b12b2c2b717
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "SDN Controller fetch successfully",
        "data": [
            {
                "id": "17c9493e-2e61-4b1a-abea-5b12b2c2b717",
                "controller_name": "OPST-1",
                "main_url": "http://10.10.23.61:5000",
                "token_username": "admin",
                "token_password": "A0ezsXdawOyVqE2kiFnrnlq3WEsWPsdc6M8h6ZHx",
                "domain": "default",
                "vlan_nw_name": "extnet",
                "ext_nw_name": "vlannet",
                "last_updated": "2025-08-11T12:44:08Z",
                "date": "2025-08-11T12:44:08Z",
                "pod_data": {
                    "pod_id": "1",
                    "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c"
                },
                "endpoints": [
                    {
                        "type": "identity",
                        "name": "keystone",
                        "url": "http://10.10.23.61:5000"
                    },
                    {
                        "type": "network",
                        "name": "neutron",
                        "url": "http://10.10.23.61:9696"
                    }
                ]
            }
        ]
    }
    

### Get Default SDN ConfigurationÂ¶

**Method: GET**

> 
>     {{ipam_url}}/default_sdn
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "SDN configuration type fetched successfully",
        "data": {
            "sdn_type": "normal"
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SDN configuration type not found",
        "data": {}
    }
    

### Get Tenant SDN ConfigurationÂ¶

**Method: GET**

> 
>     {{ipam_url}}/project_sdn
>     
> 
> **Query Params**

Param | value  
---|---  
project_id | a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab  
sdn_type | openstack  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Project SDN configurations fetched successfully.",
        "data": [
            {
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "sdn_type": "openstack",
                "status": "y",
                "updated_at": "2024-08-12T10:33:11Z",
                "created_at": "2024-08-12T10:23:32Z"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Project SDN configurations not found.",
        "data": []
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Project SDN configuration details fetched successfully.",
        "data": {
            "project_id": "43591d2a-561a-11ef-ac1b-c6104fa83724",
            "sdn_type": "openstack",
            "status": "y"
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Project SDN configuration details not found.",
        "data": {}
    }
    

### Create or Update Tenant SDNÂ¶

**Method: POST**

> 
>     {{ipam_url}}/project_sdn
>     
> 
> **Body (** raw**)**
    
    
    {
        "project_id": ["a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab", "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aac"],
        "sdn_type": "openstack"
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 0,
        "message": "No SDN configurations were updated or The provided project_id does not exist in user projects."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Project SDN configuration updated successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": [
            "Project_id : Project ID must be provided as a list."
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": [
            "Project_id : This field is required.",
            "Sdn_type : Invalid value 'openstack123' for SDN. Must be one of: normal, openstack."
        ]
    }
    

### Update Default SDN ConfigurationÂ¶

**Method: PUT**

> 
>     {{ipam_url}}/default_sdn
>     
> 
> **Body (** raw**)**
    
    
    {
        "sdn_type":"normal"
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SDN configuration updated successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "SDN configuration not found, failed to update SDN configuration."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": [
            "Sdn_type : Invalid value 'nsx-t' for SDN. Must be one of: normal, openstack."
        ]
    }
    

### Update SDN Allocation Network / Get New NetworkÂ¶

Allocate network / get new Network 

**Method: POST**

> 
>     {{ipam_url}}/sdn/networks/allocate
>     
> 
> **Body (** raw**)**
    
    
    {
        "pod_id" : 1
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  | 
