---
source_url: "https://docs.enlightcloud.com/latest/api/Authentication/"
title: "Authentication and API Request WorkflowÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:06.797644+00:00"
---

# Authentication and API Request WorkflowÂ¶

### API EndpointsÂ¶

Endpoint Name | Service URL | Variables  
---|---|---  
IAM Auth Service | `https://<your-api-endpoint>/iam-service` | {{ iam_service_url }}  
Cloud Service URL | `https://<your-api-endpoint>/cloud-service` | {{ cloud_service_url }}  
IPAM Service URL | `https://<your-api-endpoint>/ipam-service` | {{ ipam_url }}  
Quota Service URL | `https://<your-api-endpoint>/quota-service` | {{ quota_url }}  
Billing Service URL | `https://<your-api-endpoint>/billing-service` | {{ billing_service_url }}  
Notification Service URL | `https://<your-api-endpoint>/alert-service` | {{ notification_service }}  
  
* * *

### Response HTTPS Status CodesÂ¶

Status Code | Details  
---|---  
**200** | **OK** â The request was successful, and the server returned the expected data.  
**400** | **Bad Request** â The request is malformed or missing required parameters.  
**401** | **Unauthorized** â The request requires valid authentication credentials.  
**403** | **Forbidden** â The user is authenticated but does not have permission to access the resource.  
**404** | **Not Found** â The requested resource could not be found on the server.  
**422** | **Unprocessable Entity** â The request was well-formed but contains invalid or incomplete data.  
**429** | **Too Many Requests** â The user has sent too many requests in a given time period.  
**500** | **Internal Server Error** â An unexpected condition occurred on the server.  
**503** | **Service Unavailable** â The server is temporarily unable to handle the request.  
  
### Authentication and API Request WorkflowÂ¶

Follow the steps below to authenticate and begin using the APIs securely.

* * *

### **1\. Request a Personal Access Token(PAT)**Â¶

  * Log in to the **IAM Portal**.
  * Head towards âUser Management > Personal Access Tokensâ
  * The **Personal Access Token** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/api/image%20%2824%29.png)](https://docs.enlightcloud.com/latest/api/image%20%2824%29.png)

  * Click the Options menu located at the top right corner of the page and click on Add a personal access token
  * Upon clicking,the **Add a personal access token** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/api/image%20%2827%29.png)](https://docs.enlightcloud.com/latest/api/image%20%2827%29.png)

  * Enter the token name.
  * Click the **Submit** button.



> Keep your PAT token secure. Treat it like a password.

[![alt text](https://docs.enlightcloud.com/latest/api/image%20%2826%29.png)](https://docs.enlightcloud.com/latest/api/image%20%2826%29.png)

  * User gets the message as "Your new personal access token has been created".



## [![alt text](https://docs.enlightcloud.com/latest/api/image%20%2810%29.jpg)](https://docs.enlightcloud.com/latest/api/image%20%2810%29.jpg)Â¶

### **2\. Authenticate API Requests**Â¶

Include the PAT token in the **Authorization header** using the **Bearer** scheme for all API requests.

**Header format:**
    
    
    Authorization: Bearer <your_pat_token>
    

### **3\. Get Projects**Â¶

Use this endpoint to retrieve the list of projects available to your account. This helps identify which project landscapes you can work on.

**Endpoint:**

Project: API Authentication

### Get Projects ListÂ¶

offset:0 limit:10 searchkeyword:Project-3 status:n

**Method: POST**

> 
>     {{iam_service_url}}/projects
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
offset | 0 | text  
limit | 10 | text  
searchkeyword | sys | text  
status | n | text  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{pat_bearer_token}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "project_id": "76ea63eb-5781-11ee-9de4-aaa5a0e5818b",
                    "name": "Client-GOV",
                    "community": "GOV",
                    "description": "Client-GOV",
                    "status": "y",
                    "is_system": "n",
                    "created_at": "2023-09-20 12:16:45",
                    "updated_at": "2023-09-20 12:16:45"
                },
                {
                    "project_id": "dccf3be8-5911-11ee-bc6b-0afc2248b445",
                    "name": "client- ENT",
                    "community": "GOV",
                    "description": "Client-ENT",
                    "status": "y",
                    "is_system": "n",
                    "created_at": "2023-09-22 12:02:54",
                    "updated_at": "2023-09-22 12:02:54"
                },
                {
                    "project_id": "9d24ae86-5d33-11ee-af33-f689633a02b2",
                    "name": "CORP",
                    "community": "GOV",
                    "description": "CORP",
                    "status": "y",
                    "is_system": "n",
                    "created_at": "2023-09-27 18:14:35",
                    "updated_at": "2023-09-27 18:14:35"
                },
                {
                    "project_id": "43efee69-61cb-11ee-a6fe-6eda61441541",
                    "name": "BA",
                    "community": "GOV",
                    "description": "BA project",
                    "status": "y",
                    "is_system": "n",
                    "created_at": "2023-10-03 14:30:14",
                    "updated_at": "2023-10-03 14:30:14"
                }
            ],
            "totalrecords": 4
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

### **4\. Set Active Project**Â¶

Once you've selected a project, set it as the active project to define your working landscape. All subsequent service API calls will execute securely under the selected project context.

**Endpoint:**

### Set Active Project for Current Login UserÂ¶

URL : http://{{ iam_service_url }}/set_active_project

Type : POST

Param: 

project_id : {project_uuid}

**Method: POST**

> 
>     {{iam_service_url}}/set_active_project
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
project_id | a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab | text  
module_key | ENLIGHT360 | text  
  
**Query Params**

Param | value  
---|---  
project_id | a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
After setting your active project, you can start calling various **Service APIs** (e.g., compute, storage, billing, monitoring, etc.). Each API will respect the project scope and your authorization settings.
