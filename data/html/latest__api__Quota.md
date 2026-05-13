---
source_url: "https://docs.enlightcloud.com/latest/api/Quota/"
title: "Project: Quota ServiceÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:20.865679+00:00"
---

# Project: Quota ServiceÂ¶

### Get Default Quota dataÂ¶

**Method: GET**

> 
>     {{Quota_url}}/admin/default_quota
>     
> 
> **Body (** raw**)**
    
    
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Quota Default get successfully",
        "data": [
            {
                "id": "61501770-5888-11f0-9f7d-aa2e5175ac77",
                "name": "ad-service",
                "value": "20",
                "unit": "count",
                "status": "y",
                "date": "2025-07-04T09:08:41",
                "last_updated": "2025-10-07T16:44:31"
            },
            {
                "id": "615e655d-5888-11f0-9f7d-aa2e5175ac77",
                "name": "app_mon",
                "value": "20",
                "unit": "count",
                "status": "y",
                "date": "2025-07-04T09:08:42",
                "last_updated": "2025-07-25T14:02:18"
            },
            {
                "id": "607f8b34-5888-11f0-9f7d-aa2e5175ac77",
                "name": "cpu",
                "value": "5000000",
                "unit": "count",
                "status": "y",
                "date": "2025-07-04T09:08:40",
                "last_updated": "2025-08-28T15:33:38"
            },
            {
                "id": "61614097-5888-11f0-9f7d-aa2e5175ac77",
                "name": "db-service",
                "value": "11",
                "unit": "count",
                "status": "y",
                "date": "2025-07-04T09:08:42",
                "last_updated": "2025-07-24T18:53:04"
            },
            {
                "id": "616660bf-5888-11f0-9f7d-aa2e5175ac77",
                "name": "firewall_policy",
                "value": "10000",
                "unit": "count",
                "status": "y",
                "date": "2025-07-04T09:08:42",
                "last_updated": "2025-08-29T15:01:07"
            },
            {
                "id": "61668b7a-5888-11f0-9f7d-aa2e5175ac77",
                "name": "firewall_rule",
                "value": "100",
                "unit": "count",
                "status": "y",
                "date": "2025-07-04T09:08:42",
                "last_updated": "2025-07-04T09:08:42"
            },
            {
                "id": "60803063-5888-11f0-9f7d-aa2e5175ac77",
                "name": "floating-ip",
                "value": "100",
                "unit": "count",
                "status": "y",
                "date": "2025-07-04T09:08:40",
                "last_updated": "2025-07-04T09:08:42"
            },
        ]
    }
    

### Configure QuotaÂ¶

**Method: POST**

> 
>     {{Quota_url}}/admin/default_quota
>     
> 
> **Body (** raw**)**
    
    
    {"resources":{"ram": "1000","cpu":"1000"}}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Default Quota updated successfully."
    }
    

### Configure Quota StoreÂ¶

**Method: POST**

> 
>     {{Quota_url}}/admin/configurequota
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
project_id | {{project_id}} | text  
resource_names | {"instances":"420"} | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Quota Configured successfully."
    }
    

### Delete Configure QuotaÂ¶

**Method: DELETE**

> 
>     {{Quota_url}}/admin/configurequota?project_id={{project_id}}
>     
> 
> **Query Params**

Param | value  
---|---  
project_id | {{project_id}}  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Quota Configure deleted successfully."
    }
    

### Create Reservation StoreÂ¶

**Method: POST**

> 
>     {{Quota_url}}/reservation
>     
> 
> **Body (** raw**)**
    
    
    {"project_id":"{{project_id}}","resources":"{\"cpu\":12,\"ram\":100}"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Quota reserved successfully.",
        "data": "6be83a96-e7df-4e9d-a7d2-9c59b80be3b4"
    }
    

### Delete ReservationÂ¶

**Method: DELETE**

> 
>     {{Quota_url}}/reservation?project_id={{project_id}}&reserve_id={{reserve_id}}
>     
> 
> **Query Params**

Param | value  
---|---  
project_id | {{project_id}}  
reserve_id | {{reserve_id}}  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Quota reservation deleted successfully.",
        "data": "6be83a96-e7df-4e9d-a7d2-9c59b80be3b4"
    }
    

### Create Request QuotaÂ¶

**Method: POST**

> 
>     {{Quota_url}}/requestquota
>     
> 
> **Body (** raw**)**
    
    
    {"to_project":"{{project_id}}","resources":"{\"ram\":\"-1\",\"cpu\":\"-1\"}","request_description":"Test","description" : "Test"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Get Request QuotaÂ¶

**Method: GET**

> 
>     {{Quota_url}}/requestquota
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
        "message": "Requests get successfully",
        "data": [
            {
                "id": "0502ba19-f57e-484e-ac7e-8d2d06975df4",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Testing -1",
                "description": "Testing -1",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-29T12:05:21",
                "date": "2025-08-29T12:05:21"
            },
            {
                "id": "0be5c5de-e95d-470c-94bc-5aa4f276db83",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Test description for admin",
                "description": "Test description for admin",
                "approver_description": "Approved",
                "status": "granted",
                "last_updated": "2025-07-29T15:56:55",
                "date": "2025-07-29T10:21:45"
            },
            {
                "id": "248b1f45-042e-4b0f-9627-d28c71bf945d",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "asasasassasassasasasasasasasasasasasasasasasasasasasasasassasasdfdfdffddfdfdfdfdfdfdfdffdfrttrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrjhjhjhjjkkjkjjklklklllklklklklklklklklklkklklklklklklklklklklklklnbnbbnbnbnbbnbnbnnbnbnbnbnnbn",
                "description": "asasasassasassasasasasasasasasasasasasasasasasasasasasasassasasdfdfdffddfdfdfdfdfdfdfdffdfrttrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrjhjhjhjjkkjkjjklklklllklklklklklklklklklkklklklklklklklklklklklklnbnbbnbnbnbbnbnbnnbnbnbnbnnbn",
                "approver_description": "asasasassasassasasasasasasasasasasasasasasasasasasasasasassasasdfdfdffddfdfdfdfdfdfdfdffdfrttrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrjhjhjhjjkkjkjjklklklllklklklklklklklklklkklklklklklklklklklklklklnbnbbnbnbnbbnbnbnnbnbnbnbnnbn",
                "status": "denied",
                "last_updated": "2025-08-21T14:37:38",
                "date": "2025-08-20T12:42:54"
            },
            {
                "id": "27ec6c61-5895-4269-925f-1978b5ec6360",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Test",
                "description": "Test",
                "approver_description": "Grant the request",
                "status": "granted",
                "last_updated": "2025-08-25T10:40:22",
                "date": "2025-08-22T15:18:15"
            },
            {
                "id": "284e2a4f-ff0d-4b3c-8384-e5d2ec4f47df",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "VM",
                "description": "VM",
                "approver_description": "Approved",
                "status": "granted",
                "last_updated": "2025-08-05T12:26:37",
                "date": "2025-08-05T12:25:50"
            },
            {
                "id": "2e317423-c048-4ec7-ac12-9976836ed1ee",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "test",
                "description": "test",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-29T11:53:59",
                "date": "2025-08-29T11:53:59"
            },
            {
                "id": "36d37b72-aae0-467f-a1b8-b4320e23e4b7",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Test request resource",
                "description": "Test request resource",
                "approver_description": "Approved",
                "status": "granted",
                "last_updated": "2025-07-30T11:24:53",
                "date": "2025-07-28T10:14:38"
            },
            {
                "id": "3a27d99e-87a8-48b7-858b-ed2d8c6f2bf9",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Test",
                "description": "Test",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-29T12:58:04",
                "date": "2025-08-29T12:58:04"
            },
            {
                "id": "53882c94-c908-4020-afe5-6020c4b265e8",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Test':",
                "description": "Test':",
                "approver_description": "Deny the request",
                "status": "denied",
                "last_updated": "2025-08-25T11:01:06",
                "date": "2025-08-20T14:23:46"
            },
            {
                "id": "5d2e90da-8ccf-42ae-81cf-a31c2200f936",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Testing",
                "description": "Testing",
                "approver_description": "Testing API",
                "status": "granted",
                "last_updated": "2025-08-14T19:20:36",
                "date": "2025-07-31T18:44:04"
            },
            {
                "id": "63486aa5-0a5e-4798-b43e-fdad30789f85",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b9850444-6b7f-11f0-a05c-de015155049a",
                "to_project": "bcec3853-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Tenant owner description",
                "description": "Tenant owner description",
                "approver_description": "Testing API",
                "status": "granted",
                "last_updated": "2025-08-14T10:31:44",
                "date": "2025-07-29T11:37:04"
            },
            {
                "id": "64ac2dce-e951-442f-a1f5-735199cc91b3",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Test unit",
                "description": "Test unit",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-21T14:50:35",
                "date": "2025-08-21T14:50:35"
            },
            {
                "id": "67b4c872-421a-4d1e-99f7-30f79b8b6a6c",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2d53879-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Test notification",
                "description": "Test notification",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-19T16:06:30",
                "date": "2025-08-19T16:06:30"
            },
            {
                "id": "6b4fd212-0040-4ec2-98b4-d5c57a68e1e0",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "test",
                "description": "test",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-29T11:54:41",
                "date": "2025-08-29T11:54:41"
            },
            {
                "id": "701fccdc-af74-43ba-aab7-3dae752f7e98",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Test request",
                "description": "Test request",
                "approver_description": "Approved Request",
                "status": "granted",
                "last_updated": "2025-08-14T10:39:53",
                "date": "2025-07-30T16:58:27"
            },
            {
                "id": "7aa65bda-f905-441e-b67a-b2cd567212f9",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "test notification",
                "description": "test notification",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-19T14:35:34",
                "date": "2025-08-19T14:35:34"
            },
            {
                "id": "89920dc1-23b4-4fd4-b404-51c574688e75",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "asasasassasassasasasasasasasasasasasasasasasasasasasasasassasasdfdfdffddfdfdfdfdfdfdfdffdfrttrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrjhjhjhjjkkjkjjklklklllklklklklklklklklklkklklklklklklklklklklklklnbnbbnbnbnbbnbnbnnbnbnbnbnnbn",
                "description": "asasasassasassasasasasasasasasasasasasasasasasasasasasasassasasdfdfdffddfdfdfdfdfdfdfdffdfrttrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrtrjhjhjhjjkkjkjjklklklllklklklklklklklklklkklklklklklklklklklklklklnbnbbnbnbnbbnbnbnnbnbnbnbnnbn",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-20T12:22:12",
                "date": "2025-08-20T12:22:12"
            },
            {
                "id": "8d17da7e-4bdd-4316-aa1c-73286a39a2e9",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Test description",
                "description": "Test description",
                "approver_description": "Denied",
                "status": "denied",
                "last_updated": "2025-07-30T11:25:09",
                "date": "2025-07-29T18:38:04"
            },
            {
                "id": "aba5f426-eb9d-48bc-a5d4-a5e56bc64926",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "d",
                "description": "d",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-29T11:56:17",
                "date": "2025-08-29T11:56:17"
            },
            {
                "id": "b5c8e3bd-a558-4aa2-b1db-eae4448da2f3",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Test payload",
                "description": "Test payload",
                "approver_description": "Approved Request",
                "status": "granted",
                "last_updated": "2025-08-13T17:26:43",
                "date": "2025-07-30T16:59:57"
            },
            {
                "id": "b66914ac-90e5-4d52-8411-0f1d1baa367e",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Testing",
                "description": "Testing",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-07-31T15:48:13",
                "date": "2025-07-31T15:48:13"
            },
            {
                "id": "bb5928d8-53e1-4025-854d-8ce8e184b505",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "<h1>Test</h1>",
                "description": "<h1>Test</h1>",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-20T14:31:12",
                "date": "2025-08-20T14:31:12"
            },
            {
                "id": "bbd5eca0-ef16-42f6-b470-6f4639aaebd6",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Testing",
                "description": "Testing",
                "approver_description": "Denied request",
                "status": "denied",
                "last_updated": "2025-08-14T10:42:13",
                "date": "2025-08-07T12:09:53"
            },
            {
                "id": "be75f9e3-fbbe-4677-be12-d2ae98a4edc2",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Test",
                "description": "Test",
                "approver_description": "Denied request",
                "status": "denied",
                "last_updated": "2025-08-14T10:48:43",
                "date": "2025-08-07T11:53:38"
            },
            {
                "id": "c150392d-36e9-4b34-9ac3-ba1e5d500e03",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Testing....",
                "description": "Testing....",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-29T11:41:27",
                "date": "2025-08-29T11:41:27"
            },
            {
                "id": "c3491f48-66aa-4560-9c35-f40f189efd03",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Test",
                "description": "Test",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-07-31T15:03:48",
                "date": "2025-07-31T15:03:48"
            },
            {
                "id": "cc6d0bce-3fad-491b-bef0-26d4d64d91a7",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "n jhkh sfdjhdsjhfjfdjhs gjhbdsbfhjsdfjh gjdsghjfjsfgjh  hgjhagdsajg jh g gjsagjahd s hjdsagvjha",
                "description": "n jhkh sfdjhdsjhfjfdjhs gjhbdsbfhjsdfjh gjdsghjfjsfgjh  hgjhagdsajg jh g gjsagjahd s hjdsagvjha",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-19T14:58:20",
                "date": "2025-08-19T14:58:20"
            },
            {
                "id": "d8bf6e4a-e698-42c4-9525-9a1f073bc223",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Testing",
                "description": "Testing",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-29T11:29:54",
                "date": "2025-08-29T11:29:54"
            },
            {
                "id": "e6d1bd94-6fc0-4882-bd53-134e97ea8a81",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Testing notification...",
                "description": "Testing notification...",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-20T12:08:45",
                "date": "2025-08-20T12:08:45"
            },
            {
                "id": "e92d25d8-3566-4a5b-adb8-954d4aa308f5",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus. Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. Donec pede justo, fringilla vel",
                "description": "Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus. Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. Donec pede justo, fringilla vel",
                "approver_description": "Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus. Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. Donec pede justo, fringilla vel",
                "status": "granted",
                "last_updated": "2025-08-13T11:59:24",
                "date": "2025-08-13T11:57:49"
            },
            {
                "id": "efeede47-dbbe-4ef5-bc5e-175147831e73",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Test':",
                "description": "Test':",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-20T14:24:56",
                "date": "2025-08-20T14:24:56"
            },
            {
                "id": "f329d16c-b9e4-4250-9579-4a6a58527385",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "b96d1c3a-6b7f-11f0-99c9-de015155049a",
                "to_project": "bcc4110b-6b7f-11f0-8486-de015155049a",
                "request_type": "Add",
                "request_description": "Testing notification",
                "description": "Testing notification",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-21T15:56:10",
                "date": "2025-08-21T15:56:10"
            },
            {
                "id": "ffcf9da3-fe30-46ad-9525-47d360f47d7b",
                "from_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "from_user": "98dbaf06-58ae-11f0-861a-2235badad1de",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "request_type": "Add",
                "request_description": "testing",
                "description": "testing",
                "approver_description": "",
                "status": "pending",
                "last_updated": "2025-08-19T14:42:16",
                "date": "2025-08-19T14:42:16"
            }
        ]
    }
    

### Update Request QuotaÂ¶

**Method: PUT**

> 
>     {{Quota_url}}/requestquota/{{request_id}}
>     
> 
> **Body (** raw**)**
    
    
    {"status":"granted","approver_description":"Test"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Quota request granted successfully."
    }
    

### Delete Request QuotaÂ¶

**Method: DELETE**

> 
>     {{Quota_url}}/requestquota?request_id={{request_id}}&project_id={{project_id}}
>     
> 
> **Query Params**

Param | value  
---|---  
request_id | {{request_id}}  
project_id | {{project_id}}  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Shown QuotasÂ¶

**Method: GET**

> 
>     {{Quota_url}}/quotas?project_id={{project_id}}
>     
> 
> **Query Params**

Param | value  
---|---  
project_id | {{project_id}}  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "data": {
            "ram": "6999",
            "cpu": "4000",
            "instances": "5000000",
            "volume": "499999998",
            "floating-ip": "100",
            "network": "2",
            "router": "3",
            "url": "0",
            "ad-service": "20",
            "app_mon": "20",
            "db-service": "11",
            "subnet": "-1",
            "security_groups": "50",
            "firewall_policy": "10000",
            "firewall_rule": "100"
        },
        "message": "Get Quota successfully."
    }
    

### Shown Quota UsageÂ¶

**Method: GET**

> 
>     {{Quota_url}}/quotausage?project_id={{project_id}}
>     
> 
> **Query Params**

Param | value  
---|---  
project_id | {{project_id}}  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "data": {
            "cpu": 3450,
            "instances": 1581,
            "ram": 6315,
            "volume": 45514,
            "firewall_policy": 5,
            "firewall_rule": 2,
            "floating-ip": 3,
            "network": 10,
            "router": 2,
            "subnet": 11
        },
        "message": "Get Quota usage successfully."
    }
    

### Shown Quota ResourceÂ¶

**Method: GET**

> 
>     {{Quota_url}}/quotaresourceusage?project_id={{project_id}}
>     
> 
> **Query Params**

Param | value  
---|---  
project_id | {{project_id}}  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "data": {
            "max": {
                "ad-service": "20",
                "app_mon": "20",
                "cpu": "4000",
                "db-service": "11",
                "firewall_policy": "10000",
                "firewall_rule": "100",
                "floating-ip": "100",
                "instances": "5000000",
                "network": "2",
                "ram": "6999",
                "router": "3",
                "security_groups": "50",
                "subnet": "-1",
                "url": "0",
                "volume": "499999998"
            },
            "use": {
                "total": {
                    "cpu": 3450,
                    "instances": 1581,
                    "ram": 6315,
                    "volume": 45514,
                    "firewall_policy": 5,
                    "firewall_rule": 2,
                    "floating-ip": 3,
                    "network": 10,
                    "router": 2,
                    "subnet": 11
                },
                "use": {
                    "cpu": 3432,
                    "firewall_policy": 5,
                    "firewall_rule": 2,
                    "floating-ip": 3,
                    "instances": 1575,
                    "network": 10,
                    "ram": 6281,
                    "router": 2,
                    "security_groups": 0,
                    "subnet": 11,
                    "volume": 45394
                },
                "reserve": {
                    "cpu": 18,
                    "instances": 6,
                    "ram": 34,
                    "volume": 120
                }
            }
        },
        "message": "Get Quota Resorces and usage successfully."
    }
    

### Shown Manage QuotaÂ¶

**Method: GET**

> 
>     {{Quota_url}}/quotamanage?project_id={{project_id}}
>     
> 
> **Query Params**

Param | value  
---|---  
project_id | {{project_id}}  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "data": {
            "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab": [
                {
                    "resource": "ad-service",
                    "use": 0,
                    "max": "20",
                    "reserve": 0,
                    "total_use": 0,
                    "free": 20
                },
                {
                    "resource": "app_mon",
                    "use": 0,
                    "max": "20",
                    "reserve": 0,
                    "total_use": 0,
                    "free": 20
                },
                {
                    "resource": "cpu",
                    "use": 3432,
                    "max": "4000",
                    "reserve": 18,
                    "total_use": 3450,
                    "free": 550
                },
                {
                    "resource": "db-service",
                    "use": 0,
                    "max": "11",
                    "reserve": 0,
                    "total_use": 0,
                    "free": 11
                },
                {
                    "resource": "firewall_policy",
                    "use": 5,
                    "max": "10000",
                    "reserve": 0,
                    "total_use": 5,
                    "free": 9995
                },
                {
                    "resource": "firewall_rule",
                    "use": 2,
                    "max": "100",
                    "reserve": 0,
                    "total_use": 2,
                    "free": 98
                },
                {
                    "resource": "floating-ip",
                    "use": 3,
                    "max": "100",
                    "reserve": 0,
                    "total_use": 3,
                    "free": 97
                },
                {
                    "resource": "instances",
                    "use": 1575,
                    "max": "5000000",
                    "reserve": 6,
                    "total_use": 1581,
                    "free": 4998419
                },
                {
                    "resource": "network",
                    "use": 10,
                    "max": "2",
                    "reserve": 0,
                    "total_use": 10,
                    "free": -8
                },
                {
                    "resource": "ram",
                    "use": 6281,
                    "max": "6999",
                    "reserve": 34,
                    "total_use": 6315,
                    "free": 684
                },
                {
                    "resource": "router",
                    "use": 2,
                    "max": "3",
                    "reserve": 0,
                    "total_use": 2,
                    "free": 1
                },
                {
                    "resource": "security_groups",
                    "use": 0,
                    "max": "50",
                    "reserve": 0,
                    "total_use": 0,
                    "free": 50
                },
                {
                    "resource": "subnet",
                    "use": 11,
                    "max": "-1",
                    "reserve": 0,
                    "total_use": 11,
                    "free": -12
                },
                {
                    "resource": "url",
                    "use": 0,
                    "max": "0",
                    "reserve": 0,
                    "total_use": 0,
                    "free": 0
                },
                {
                    "resource": "volume",
                    "use": 45394,
                    "max": "499999998",
                    "reserve": 120,
                    "total_use": 45514,
                    "free": 499954484
                }
            ]
        },
        "message": "Get Quota Resorces and usage successfully."
    }
    

### Shown Quota Data SetÂ¶

**Method: GET**

> 
>     {{Quota_url}}/quotaset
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
        "message": "Quotaset get successfully",
        "data": [
            {
                "id": "614e83aa-5888-11f0-9f7d-aa2e5175ac77",
                "name": "ad-service",
                "title": "AD Service",
                "unit": "",
                "description": "Number of AD Server allowed per project.",
                "status": "y"
            },
            {
                "id": "615cf28a-5888-11f0-9f7d-aa2e5175ac77",
                "name": "app_mon",
                "title": "Application Monitoring",
                "unit": "",
                "description": "Number of host allowed per project.",
                "status": "y"
            },
            {
                "id": "60de76cf-5888-11f0-9f7d-aa2e5175ac77",
                "name": "cpu",
                "title": "CPU",
                "unit": "",
                "description": "Number of instance cores (VCPUs) allowed per project.",
                "status": "y"
            },
            {
                "id": "616170e1-5888-11f0-9f7d-aa2e5175ac77",
                "name": "db-service",
                "title": "DB Service",
                "unit": "",
                "description": "Number of DB Server allowed per project.",
                "status": "y"
            },
            {
                "id": "61670715-5888-11f0-9f7d-aa2e5175ac77",
                "name": "firewall_policy",
                "title": "Firewall Policy",
                "unit": "",
                "description": "Number of Firewall policies allowed per project.",
                "status": "y"
            },
            {
                "id": "61672e8a-5888-11f0-9f7d-aa2e5175ac77",
                "name": "firewall_rule",
                "title": "Firewall Rule",
                "unit": "",
                "description": "Number of Firewall rules allowed per project.",
                "status": "y"
            },
            {
                "id": "60dfa2d6-5888-11f0-9f7d-aa2e5175ac77",
                "name": "floating-ip",
                "title": "Public IP",
                "unit": "",
                "description": "Number of Floating IP addresses allowed per project.",
                "status": "y"
            },
            {
                "id": "60df4574-5888-11f0-9f7d-aa2e5175ac77",
                "name": "instances",
                "title": "VM",
                "unit": "",
                "description": "Number of VMs allowed per project.",
                "status": "y"
            },
            {
                "id": "6139c319-5888-11f0-9f7d-aa2e5175ac77",
                "name": "network",
                "title": "Network",
                "unit": "",
                "description": "Number of Networks allowed per project.",
                "status": "y"
            },
            {
                "id": "60de9f74-5888-11f0-9f7d-aa2e5175ac77",
                "name": "ram",
                "title": "RAM",
                "unit": "GB",
                "description": "Megabytes of instance ram allowed per project.",
                "status": "y"
            },
            {
                "id": "61428e29-5888-11f0-9f7d-aa2e5175ac77",
                "name": "router",
                "title": "Router",
                "unit": "",
                "description": "Number of Routers allowed per project",
                "status": "y"
            },
            {
                "id": "6166de84-5888-11f0-9f7d-aa2e5175ac77",
                "name": "security_groups",
                "title": "Security Groups",
                "unit": "",
                "description": "Number of Security groups allowed per project.",
                "status": "y"
            },
            {
                "id": "6166b5e1-5888-11f0-9f7d-aa2e5175ac77",
                "name": "subnet",
                "title": "Subnet",
                "unit": "",
                "description": "Number of Subnet allowed per project.",
                "status": "y"
            },
            {
                "id": "614819ac-5888-11f0-9f7d-aa2e5175ac77",
                "name": "url",
                "title": "URL",
                "unit": "",
                "description": "Number of urls allowed per project.",
                "status": "y"
            },
            {
                "id": "60df774b-5888-11f0-9f7d-aa2e5175ac77",
                "name": "volume",
                "title": "Disk",
                "unit": "GB",
                "description": "Storage in Gigabytes allowed per project.",
                "status": "y"
            }
        ]
    }
    

### Shown Quota Activity LogsÂ¶

**Method: GET**

> 
>     {{Quota_url}}/logsquota
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "Status": "success",
        "error_code": "0",
        "Message": "Logs fetch successfully",
        "data": [
            {
                "id": 336,
                "user_id": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "description": "Quota Configured successfully.",
                "json": "{'ad-service': '20'}",
                "date": "2025-10-07T18:17:23"
            },
            {
                "id": 328,
                "user_id": "",
                "project_id": "",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "description": "Quota usage updated successfully.",
                "json": "",
                "date": "2025-09-30T13:53:35"
            },
            {
                "id": 327,
                "user_id": "",
                "project_id": "",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "description": "Quota usage updated successfully.",
                "json": "",
                "date": "2025-09-30T12:47:06"
            },
            {
                "id": 326,
                "user_id": "",
                "project_id": "",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "description": "Quota usage updated successfully.",
                "json": "",
                "date": "2025-09-30T12:46:53"
            },
            {
                "id": 325,
                "user_id": "",
                "project_id": "",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "description": "Quota usage updated successfully.",
                "json": "",
                "date": "2025-09-30T12:32:06"
            },
            {
                "id": 324,
                "user_id": "",
                "project_id": "",
                "to_project": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "description": "Quota usage updated successfully.",
                "json": "",
                "date": "2025-09-26T17:44:11"
            },
    
        ]
    }
    
