---
source_url: "https://docs.enlightcloud.com/latest/api/IAM_API/"
title: "Project: IAM ServiceÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:19.091272+00:00"
---

# Project: IAM ServiceÂ¶

### Create Tag Details (Edit Tag)Â¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/edit/68f4fb68-6761-11ee-a6fe-6eda61441541
>     
> 
> **ð Authentication API key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":{"id":"68f4fb68-6761-11ee-a6fe-6eda61441541","namespace":"","tag":"","value":"test","status":"y","is_default":"no","user_id":"7117a498-41c3-11ea-9e9a-0242ac110003","created_at":"2023-10-10 17:07:36","updated_at":"2023-10-10 17:07:36","tag_type":"f"}},"message":{"success":"Tag records found."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Create Tags ListÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/list
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
statusfilter | all | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "id": "68f4fb68-6761-11ee-a6fe-6eda61441541",
                    "namespace": "",
                    "tag": "",
                    "value": "test",
                    "status": "y",
                    "is_default": "no",
                    "user_id": "7117a498-41c3-11ea-9e9a-0242ac110003",
                    "created_at": "2023-10-10 17:07:36",
                    "updated_at": "2023-10-10 17:07:36",
                    "tag_type": "f"
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Tags list"
        },
        "status": "success"
    }
    

### Create New Tag (Store API)Â¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/store
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
namespace | VM | text  
tag | os | text  
value | centos | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"insert_id":null},"message":{"success":"Tag created successfully."},"status":"success"}
    

### Update TagÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/update/42921f51-6762-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
namespace | client | text  
tag | name | text  
value | test | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Tag updated successfully."},"status":"success"}
    

### Delete TagÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/delete/{{id}}
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Tag deleted successfully."},"status":"success"}
    

### Update Status (Active/Inactive)Â¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/changestatus/b7afb1f1-6765-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
status | n | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"The Tag inactivated successfully ."},"status":"success"}
    

### User Suspend LinksÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/dashboard
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 7117a498-41c3-11ea-9e9a-0242ac110003 | text  
key | IP#INVENTORY#MONITOR#NETFLOW#APPMON#ENLIGHT360#SYSLOG#STORAGE#LDAP#CLIENT#CMS#BILLING#SSO#LMS#EMAGIC#VTMSCAN#ITAM#AGENT_BASE#LOGMON#SDN#WAF#SSO#IAM | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"0":{"module_id":"7c2fc9b7-41b2-11ea-9e9a-0242ac110003","module_name":"Monitoring","module_key":"EMAGIC","module_url":"https:\/\/10.10.23.35\/monitoring","module_login_url":"https:\/\/10.10.23.35\/monitoring\/index.php\/domainaccess\/manage\/callbacks?module_key=EMAGIC","module_logout_url":"https:\/\/10.10.23.35\/monitoring\/index.php\/domainaccess\/manage\/post_logout","module_description":"Health Check Monitoring","status":"y","modules_links":[{"id":12,"linkname":"Bare Metal Server","module_key":"EMAGIC","link":"https:\/\/10.10.23.35\/monitoring\/index.php\/monitor\/manage\/listdevices\/","status":"y"},{"id":14,"linkname":"Monitoring","module_key":"EMAGIC","link":"https:\/\/10.10.23.35\/monitoring\/index.php","status":"y"}]},"1":{"module_id":"8741b920-5626-11ee-962a-aaa5a0e5818b","module_name":"Cloud","module_key":"ENLIGHT360","module_url":"https:\/\/10.10.23.35\/cloud","module_login_url":"https:\/\/10.10.23.35\/cloud\/index.php\/domainaccess\/manage\/callbacks?module_key=ENLIGHT360","module_logout_url":"https:\/\/10.10.23.35\/cloud\/index.php\/domainaccess\/manage\/post_logout","module_description":"Provision And Manage Compute Instances","status":"y","modules_links":[{"id":15,"linkname":"Overview","module_key":"ENLIGHT360","link":"https:\/\/10.10.23.35\/cloud\/index.php\/v2\/overview\/listing","status":"y"},{"id":16,"linkname":"Virtual Machines","module_key":"ENLIGHT360","link":"https:\/\/10.10.23.35\/cloud\/index.php\/v2\/vm\/listing","status":"y"}]},"2":{"module_id":"874c4aa2-5626-11ee-ba2e-aaa5a0e5818b","module_name":"IPAM","module_key":"IPAM","module_url":"https:\/\/10.10.23.35\/ipam","module_login_url":"https:\/\/10.10.23.35\/ipam\/callbacks?module_key=IPAM","module_logout_url":"https:\/\/10.10.23.35\/ipam\/post_logout","module_description":"Centralized IP Visibility And Control","status":"y","modules_links":[{"id":19,"linkname":"Networks","module_key":"IPAM","link":"https:\/\/10.10.23.35\/ipam\/","status":"y"}]},"3":{"module_id":"87495342-5626-11ee-bc93-aaa5a0e5818b","module_name":"Quota","module_key":"QUOTA","module_url":"https:\/\/10.10.23.35\/quota","module_login_url":"https:\/\/10.10.23.35\/quota\/callbacks?module_key=QUOTA","module_logout_url":"https:\/\/10.10.23.35\/quota\/post_logout","module_description":"Control Usage And Availability Of Resources","status":"y","modules_links":[{"id":18,"linkname":"Quota","module_key":"QUOTA","link":"https:\/\/10.10.23.35\/quota\/view-quota","status":"y"},{"id":17,"linkname":"Usage","module_key":"QUOTA","link":"https:\/\/10.10.23.35\/quota\/quota-usage","status":"y"}]},"4":{"module_id":"ea361d10-5ec9-11ea-873f-0242ac110002","module_name":"SIEM","module_key":"LOGMON","module_url":"https:\/\/10.10.23.35\/logmon","module_login_url":"https:\/\/10.10.23.35\/logmon\/callbacks?module_key=LOGMON","module_logout_url":"https:\/\/10.10.23.35\/logmon\/post_logout","module_description":"Security Information And Event Management","status":"y","modules_links":[{"id":5,"linkname":"SIEM Dashboard","module_key":"LOGMON","link":"https:\/\/10.10.23.35\/logmon\/","status":"y"}]},"5":{"module_id":"a159c9e4-41b3-11ea-9e9a-0242ac110003","module_name":"Billing","module_key":"BILLING","module_url":"https:\/\/10.10.23.35\/billing","module_login_url":"https:\/\/10.10.23.35\/billing\/callbacks?module_key=BILLING","module_logout_url":"https:\/\/10.10.23.35\/billing\/post_logout","module_description":"Account Management","status":"y","modules_links":[{"id":2,"linkname":"Billing Dashboard","module_key":"BILLING","link":"https:\/\/10.10.23.35\/billing\/","status":"y"}]},"6":{"module_id":"85b12712-5626-11ee-93d2-aaa5a0e5818b","module_name":"Reports","module_key":"REPORTS","module_url":"https:\/\/10.10.23.35\/reports","module_login_url":"https:\/\/10.10.23.35\/reports\/callbacks?module_key=REPORTS","module_logout_url":"https:\/\/10.10.23.35\/reports\/post_logout","module_description":"Reporting And Scheduling","status":"y","modules_links":[{"id":8,"linkname":"Favourite Reports","module_key":"REPORTS","link":"https:\/\/10.10.23.35\/reports\/favreport","status":"y"},{"id":9,"linkname":"Reports Dashboard","module_key":"REPORTS","link":"https:\/\/10.10.23.35\/reports\/","status":"y"}]},"7":{"module_id":"8b2c7962-5626-11ee-8514-aaa5a0e5818b","module_name":"Helpdesk","module_key":"HELPDESK","module_url":"https:\/\/10.10.23.35\/helpdesk","module_login_url":"https:\/\/10.10.23.35\/helpdesk\/callbacks?module_key=HELPDESK","module_logout_url":"https:\/\/10.10.23.35\/helpdesk\/post_logout","module_description":"Helpdesk Ticketing App","status":"y","modules_links":[{"id":24,"linkname":"Submit Ticket","module_key":"HELPDESK","link":"https:\/\/10.10.23.35\/helpdesk\/ticketsubmit","status":"y"},{"id":23,"linkname":"Tickets","module_key":"HELPDESK","link":"https:\/\/10.10.23.35\/helpdesk\/tickets","status":"y"}]},"8":{"module_id":"f6e700b2-41b4-11ea-9e9a-0242ac110003","module_name":"LMS","module_key":"LMS","module_url":"https:\/\/10.10.23.35\/lms","module_login_url":"https:\/\/10.10.23.35\/lms\/callbacks?module_key=LMS","module_logout_url":"https:\/\/10.10.23.35\/lms\/post_logout","module_description":"Learning Management System","status":"y","modules_links":[{"id":4,"linkname":"LMS Dashboard","module_key":"LMS","link":"https:\/\/10.10.23.35\/lms\/","status":"y"}]},"9":{"module_id":"f0aaca69-41b1-11ea-9e9a-0242ac110003","module_name":"AIM","module_key":"ITAM","module_url":"https:\/\/10.10.23.35\/itam","module_login_url":"https:\/\/10.10.23.35\/itam\/callbacks?module_key=ITAM","module_logout_url":"https:\/\/10.10.23.35\/itam\/post_logout","module_description":"Asset Inventory Manager","status":"y","modules_links":[{"id":3,"linkname":"AIM Dashboard","module_key":"ITAM","link":"https:\/\/10.10.23.35\/itam\/","status":"y"}]},"10":{"module_id":"ebecc36e-41b4-11ea-9e9a-0242ac110003","module_name":"VTMScan","module_key":"VTMSCAN","module_url":"https:\/\/10.10.23.35\/vtm","module_login_url":"https:\/\/10.10.23.35\/vtm\/callbacks?module_key=VTMSCAN","module_logout_url":"https:\/\/10.10.23.35\/vtm\/post_logout","module_description":"Provision and Manage Security Services","status":"y","modules_links":[{"id":7,"linkname":"VTMScan Dashboard","module_key":"VTMSCAN","link":"https:\/\/10.10.23.35\/vtm\/vtmapp\/index.php\/spider\/dashboard","status":"y"}]},"11":{"module_id":"b70c30da-78d1-11ea-9a10-0242ac110003","module_name":"Agent Base Monitoring","module_key":"AGENT_BASE","module_url":"https:\/\/10.10.23.35\/abm","module_login_url":"https:\/\/10.10.23.35\/abm\/callbacks?module_key=AGENT_BASE","module_logout_url":"https:\/\/10.10.23.35\/abm\/post_logout","module_description":"Server agent for collecting and reporting metrics","status":"y","modules_links":[{"id":6,"linkname":"Dashboard","module_key":"AGENT_BASE","link":"https:\/\/10.10.23.35\/abm\/","status":"y"},{"id":20,"linkname":"Manage Agents","module_key":"AGENT_BASE","link":"https:\/\/10.10.23.35\/abm\/agents","status":"y"}]},"13":{"module_id":"8bdc8faa-5626-11ee-b39b-aaa5a0e5818b","module_name":"AD as a Service","module_key":"ADAAS","module_url":"https:\/\/10.10.23.35\/ad-aas","module_login_url":"https:\/\/10.10.23.35\/ad-aas\/callbacks?module_key=ADAAS","module_logout_url":"https:\/\/10.10.23.35\/ad-aas\/post_logout","module_description":"AD as a Service","status":"y","modules_links":[{"id":25,"linkname":"Directory List","module_key":"ADAAS","link":"https:\/\/10.10.23.35\/ad-aas\/dashboard","status":"y"}]},"14":{"module_id":"8b288e56-5626-11ee-ad6e-aaa5a0e5818b","module_name":"URLs","module_key":"URLMON","module_url":"https:\/\/10.10.23.35\/urlmon","module_login_url":"https:\/\/10.10.23.35\/urlmon\/callbacks?module_key=URLMON","module_logout_url":"https:\/\/10.10.23.35\/urlmon\/post_logout","module_description":"URL Monitoring","status":"y","modules_links":[{"id":22,"linkname":"Manage URLs","module_key":"URLMON","link":"https:\/\/10.10.23.35\/urlmon\/url-list","status":"y"},{"id":21,"linkname":"URL Dashboard","module_key":"URLMON","link":"https:\/\/10.10.23.35\/urlmon\/dashboard\/monitoring","status":"y"}]},"15":{"module_id":"85b6057a-5626-11ee-a56a-aaa5a0e5818b","module_name":"WAF","module_key":"WAF","module_url":"https:\/\/10.10.23.35\/waf","module_login_url":"https:\/\/10.10.23.35\/waf\/callbacks?module_key=WAF","module_logout_url":"https:\/\/10.10.23.35\/waf\/post_logout","module_description":"Web Application Firewall","status":"y","modules_links":[{"id":11,"linkname":"WAF Dashboard","module_key":"WAF","link":"https:\/\/10.10.23.35\/waf\/dashboard","status":"y"}]},"16":{"module_id":"85b3a528-5626-11ee-ac6c-aaa5a0e5818b","module_name":"Functions","module_key":"FAAS","module_url":"https:\/\/10.10.23.35\/faas","module_login_url":"https:\/\/10.10.23.35\/faas\/callbacks?module_key=FAAS","module_logout_url":"https:\/\/10.10.23.35\/faas\/post_logout","module_description":"Function As a Service","status":"y","modules_links":[{"id":10,"linkname":"FaaS Dashboard","module_key":"FAAS","link":"https:\/\/10.10.23.35\/faas\/faas","status":"y"}]},"17":{"module_id":"7ea7fd50-585c-11ee-9b23-0afc2248b445","module_name":"Application","module_key":"APPMON","module_url":null,"module_login_url":"https:\/\/10.10.23.35\/apm\/callbacks?module_key=APPMON","module_logout_url":"https:\/\/10.10.23.35\/apm\/post_logout","module_description":"Application Monitoring","status":"y","modules_links":[{"id":26,"linkname":"Application Host","module_key":"APPMON","link":"https:\/\/10.10.23.35\/apm\/apphost","status":"y"}]}},"message":{"success":"Dashboard records found."},"status":"success"}
    

### Projects ListÂ¶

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
                    "name": "Client-ENT",
                    "community": "ENT",
                    "description": "Client-ENT",
                    "status": "y",
                    "is_system": "n",
                    "created_at": "2023-09-20 12:16:45",
                    "updated_at": "2023-09-20 12:16:45"
                },
                {
                    "project_id": "dccf3be8-5911-11ee-bc6b-0afc2248b445",
                    "name": "demo",
                    "community": "ENT",
                    "description": "Demo company project",
                    "status": "y",
                    "is_system": "n",
                    "created_at": "2023-09-22 12:02:54",
                    "updated_at": "2023-09-22 12:02:54"
                },
                {
                    "project_id": "9d24ae86-5d33-11ee-af33-f689633a02b2",
                    "name": "ENT",
                    "community": "GOV",
                    "description": "ENTERPRISE",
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
    

### Projects StoreÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/store
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | Cloud Infra11 | text  
description | this is new project for cloud infra development | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"message":{"success":"Project created successfully."},"status":"success"}
    

### Projects EditÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/edit/{{project_id}}
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":{"project_id":"ad4cafd0-636a-11ee-a6fe-6eda61441541","name":"Cloud Infra","community":null,"description":"this is new project for cloud infra development","status":"y","is_system":"n","created_at":"2023-10-05 16:03:52","updated_at":"2023-10-05 16:03:52"}},"message":{"success":"Project records found."},"status":"success"}
    

### Projects UpdateÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/update/{{project_id}}
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | Cloud Infra New | text  
description | Cloud Infra | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Project updated successfully."},"status":"success"}
    

### Projects DeleteÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/delete/{{project_id}}
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Project deleted successfully."},"status":"success"}
    

### Projects Change StatusÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/changestatus/{{project_id}}
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
status | n | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"The Project inactivated successfully ."},"status":"success"}
    

### Users Get ListÂ¶

**Method: POST**

> 
>     {{iam_service}}/users
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
searchkeyword | parth | text  
  
**Query Params**

Param | value  
---|---  
| null  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | BUJ3uvdyu2vKTeLAYFzV2Q21vfUGN14-YTEAl6fFQVA.VBBRrQTg-Jq5JKvIX6crf_XqEfbYcmWhxN2I0BzxRH7ZMYDAK0QhX_wLMRwWIZr_H1QJx85WN-2V3QznX8v_Cg | string  
  
**Response: 200**

Response example:
    
    
    {"data":{"records":[{"user_id":"99715048-5c2e-11ee-9ab6-f689633a02b2","username":"Demo","last_login":"2023-09-26 11:11:32","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-26 11:06:10","updated_at":"2023-09-26 11:11:32","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"y","user_detail_id":"997370da-5c2e-11ee-be15-f689633a02b2","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Demo","lastname":"Trial","email":"Demo.Trial@esds.co.in","contactno":null,"role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":false,"role_name":["Platform Admin"],"role_key":["ADMIN"]},{"user_id":"be10a342-5911-11ee-8b55-0afc2248b445","username":"appleclient","last_login":"2023-09-22 13:56:13","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-22 12:02:03","updated_at":"2023-09-22 13:56:13","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"n","user_detail_id":"be130074-5911-11ee-a463-0afc2248b445","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"appleclientfn","lastname":"appleclientln","email":"appleclient@esds.co.in","contactno":null,"role_id":"[\"8a3b14d2-5626-11ee-b7b9-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Tenant Owner"],"role_key":["OWNER"]},{"user_id":"a5394dce-5781-11ee-b664-aaa5a0e5818b","username":"ClientGOV","last_login":"2023-09-20 12:19:38","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-20 12:18:02","updated_at":"2023-09-20 12:19:38","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"n","user_detail_id":"a53b4d86-5781-11ee-9ee2-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"ClientGOVFN","lastname":"ClientGOVLN","email":"client-gov@esds.co.in","contactno":null,"role_id":"[\"8a3b14d2-5626-11ee-b7b9-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Tenant Owner"],"role_key":["OWNER"]},{"user_id":"2bdf3236-7a4e-11ea-9355-5e4736b560da","username":"cloudconsumer","last_login":"2023-09-18 18:53:10","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:10","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"82fedcb3-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Cloud","lastname":"Consumer","email":"cloudconsumer@enlightcloud.com","contactno":"0000000000","role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":"0000-00-00 00:00:00","department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Platform Admin"],"role_key":["ADMIN"]},{"user_id":"4b0f7831-7a4e-11ea-9355-5e4736b560da","username":"cloud.operator","last_login":"2023-09-18 18:53:10","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:10","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"8300ee7b-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Cloud","lastname":"Operator","email":"cloudoperator@enlightcloud.com","contactno":"0000000000","role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":"0000-00-00 00:00:00","department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Platform Admin"],"role_key":["ADMIN"]},{"user_id":"7117a498-41c3-11ea-9e9a-0242ac110003","username":"admin","last_login":"2023-10-05 14:24:00","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-18 18:53:10","updated_at":"2023-10-05 14:24:00","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":"","masteradmin":"y","user_detail_id":"82fc79f7-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Master","lastname":"Admin","email":"admin@enlightcloud.com","contactno":"0000000000","role_id":"[\"f1258982-41c4-11ea-9e9a-0242ac110003\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":"0000-00-00 00:00:00","department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":false},{"user_id":"85ebc130-99ec-11ec-ae50-8e3c7cfcb691","username":"system","last_login":"2023-09-18 18:53:18","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:18","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"87c0615f-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"System","lastname":"User","email":"emagic@esds.co.in","contactno":"0000000000","role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Platform Admin"],"role_key":["ADMIN"]},{"user_id":"b6c0cb78-5d33-11ee-b5f1-f689633a02b2","username":"tclemployee","last_login":"2023-09-27 18:16:23","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-27 18:15:18","updated_at":"2023-09-27 18:16:23","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"n","user_detail_id":"b6c55058-5d33-11ee-ba5f-f689633a02b2","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"tclfn","lastname":"tclln","email":"tclemployee@esds.co.in","contactno":null,"role_id":"[\"8a3b14d2-5626-11ee-b7b9-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Tenant Owner"],"role_key":["OWNER"]},{"user_id":"0ef1cca1-bca4-11eb-adc9-76cc30216405","username":"wafappman","last_login":"2023-09-18 18:53:15","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:15","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"8681b3bd-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Waf","lastname":"appman","email":"wafappman@enlightcloud.com","contactno":"0000000000","role_id":"[\"40be8ebe-bca0-11eb-adc9-76cc30216405\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["WAF - Application Manager"],"role_key":["APPLICATION_MANAGER"]},{"user_id":"21f899a1-bca4-11eb-adc9-76cc30216405","username":"wafsecman","last_login":"2023-09-18 18:53:15","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:15","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"86845a79-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Waf","lastname":"secman","email":"wafsecman@enlightcloud.com","contactno":"0000000000","role_id":"[\"4af988c5-bca0-11eb-adc9-76cc30216405\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["WAF - Security Manager"],"role_key":["SECURITY_MANAGER"]},{"user_id":"3e667a2d-bca4-11eb-adc9-76cc30216405","username":"wafsysman","last_login":"2023-09-18 18:53:15","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:16","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"8686e3bd-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Waf","lastname":"sysman","email":"wafsysman@enlightcloud.com","contactno":"0000000000","role_id":"[\"574fb9d3-bca0-11eb-adc9-76cc30216405\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["WAF - System Manager"],"role_key":["SYSTEM_MANAGER"]},{"user_id":"ec496472-bca3-11eb-adc9-76cc30216405","username":"wafadmin","last_login":"2023-09-18 18:53:15","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:15","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"y","user_detail_id":"867ee2db-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Waf","lastname":"Admin","email":"wafadmin@enlightcloud.com","contactno":"0000000000","role_id":"[\"266b0ed0-bca0-11eb-adc9-76cc30216405\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":false,"role_name":["WAF - Administrator"],"role_key":["ADMINISTRATOR"]}],"totalrecords":12},"message":{"success":"User records found."},"status":"success"}
    

### Users StoreÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/users/add
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_tags | test | text  
role_id | 2ccc92d8-5920-11ee-a6a2-460b2de42f91 | text  
manager_id | 7117a498-41c3-11ea-9e9a-0242ac110003 | text  
username | raniTR | text  
email | RaniTR2@gmail.com | text  
firstname | Rani | text  
lastname | TR | text  
password | U3VwcDBydCRFU0RT | text  
password_confirmation | U3VwcDBydCRFU0RT | text  
designation_id | 6b21d406-4cab-11ea-8db0-c281e8a6eb02 | text  
user_type |  | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"insert_id":"b4b8fa10-6361-11ee-ba90-6eda61441541"},"message":{"success":"User created successfully, Please assign project to user to act."},"status":"success"}
    

### User EditÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/users/edit?user_id=5f12f936-674d-11ee-b4a7-460b2de42f91
>     
> 
> **Query Params**

Param | value  
---|---  
user_id | 5f12f936-674d-11ee-b4a7-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "dataJson": "4af988c5-bca0-11eb-adc9-76cc30216405",
        "data": [
            {
                "user_id": "5f12f936-674d-11ee-b4a7-460b2de42f91",
                "username": "jhgdfhdsfghdj",
                "last_login": null,
                "last_ip": null,
                "status": "y",
                "created_at": "2023-10-10 14:44:10",
                "updated_at": "2023-10-10 14:44:10",
                "allowed_ip": null,
                "allowed_subnets": null,
                "masteradmin": "n",
                "user_detail_id": "5f1a1a86-674d-11ee-8125-460b2de42f91",
                "parent_id": null,
                "firstname": "fdsfdsf",
                "lastname": "gvdfsgfdgfdg",
                "email": "jhgfhdsfg_dsf@gmaoil.com",
                "contactno": null,
                "role_id": "\"4af988c5-bca0-11eb-adc9-76cc30216405\"",
                "user_type": "",
                "client_type": null,
                "theme": null,
                "profile_photo": null,
                "expiry_date": null,
                "department_id": null,
                "designation_id": "6b21d406-4cab-11ea-8db0-c281e8a6eb02",
                "organization_id": "00000000-0000-0000-0000-000000000000",
                "acc_expiry_option": "n",
                "mgrfirstname": null,
                "mgrlastname": null,
                "client_id": "",
                "password_length": 12
            }
        ],
        "message": {
            "success": "Record Found."
        },
        "status": "success"
    }
    

### User SuspendÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/suspenduser
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
userid | 51d63562-6dbf-11ee-96a8-460b2de42f91 | text  
status | s | text  
  
**Query Params**

Param | value  
---|---  
user_id | 51d63562-6dbf-11ee-96a8-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"status":"success","message":{"success":"User suspended  successfully."},"data":null}
    

### User DeleteÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/suspenduser
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
userid | 51d63562-6dbf-11ee-96a8-460b2de42f91 | text  
status | s | text  
  
**Query Params**

Param | value  
---|---  
user_id | 51d63562-6dbf-11ee-96a8-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"status":"success","message":{"success":"User suspended  successfully."},"data":null}
    

### Projects get Users with modules and rolesÂ¶

Retrieve project users with user details, module details, and role details.

**Method: POST**

> 
>     {{iam_service_url}}/projects/get_users/{{project_id}}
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
        "data": {
            "records": [
                {
                    "id": "8ad464f7-5626-11ee-9de4-aaa5a0e5818b",
                    "user_id": "85ebc130-99ec-11ec-ae50-8e3c7cfcb691",
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "is_primary": "n",
                    "expire_at": null,
                    "user_details": {
                        "user_uuid": "85ebc130-99ec-11ec-ae50-8e3c7cfcb691",
                        "firstname": "System",
                        "lastname": "User",
                        "email": "emagic@esds.co.in"
                    },
                    "user_modules": [
                        {
                            "id": "8ad7db60-5626-11ee-9de4-aaa5a0e5818b",
                            "user_project_id": "8ad464f7-5626-11ee-9de4-aaa5a0e5818b",
                            "module_id": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                                "module_name": "Cloud",
                                "module_key": "ENLIGHT360"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "8adb0040-5626-11ee-9de4-aaa5a0e5818b",
                            "user_project_id": "8ad464f7-5626-11ee-9de4-aaa5a0e5818b",
                            "module_id": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                                "module_name": "Monitoring",
                                "module_key": "EMAGIC"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        }
                    ]
                },
                {
                    "id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                    "user_id": "99715048-5c2e-11ee-9ab6-f689633a02b2",
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "is_primary": "n",
                    "expire_at": null,
                    "user_details": {
                        "user_uuid": "99715048-5c2e-11ee-9ab6-f689633a02b2",
                        "firstname": "Demo",
                        "lastname": "Trial",
                        "email": "demo.trial@esds.co.in"
                    },
                    "user_modules": [
                        {
                            "id": "2f9313d4-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                                "module_name": "Monitoring",
                                "module_key": "EMAGIC"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "2fa1b051-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                                "module_name": "Cloud",
                                "module_key": "ENLIGHT360"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "2fa4f577-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "874c4aa2-5626-11ee-ba2e-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "874c4aa2-5626-11ee-ba2e-aaa5a0e5818b",
                                "module_name": "IPAM",
                                "module_key": "IPAM"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "2fa78a6d-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "87495342-5626-11ee-bc93-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "87495342-5626-11ee-bc93-aaa5a0e5818b",
                                "module_name": "Quota",
                                "module_key": "QUOTA"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "2faad899-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "8bdc8faa-5626-11ee-b39b-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "8bdc8faa-5626-11ee-b39b-aaa5a0e5818b",
                                "module_name": "AD as a Service",
                                "module_key": "ADAAS"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        }
                    ]
                }
            ],
            "totalrecords": 2,
            "project_name": "System"
        },
        "message": {
            "success": "Project users list"
        },
        "status": "success"
    }
    

### Projects Delete User / Remove users from projectÂ¶

This API is used to remove or delete user from project 

**Method: POST**

> 
>     {{iam_service_url}}/projects/remove_user
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
project_id | a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab | text  
user_id | 99715048-5c2e-11ee-9ab6-f689633a02b2 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"User removed from project successfully."},"status":"success"}
    

### Projects Remove User Module RoleÂ¶

This API call will user to emove user module role from project

**Method: POST**

> 
>     {{iam_service_url}}/projects/remove_user_module
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
id | 2f9313d4-5c2f-11ee-af33-f689633a02b2 | text  
user_project_id | 2f8f50d0-5c2f-11ee-af33-f689633a02b2 | text  
module_id | 7c2fc9b7-41b2-11ea-9e9a-0242ac110003 | text  
role_id | 8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Module removed from project successfully."},"status":"success"}
    

### Groups StoreÂ¶

This API is used to create or store a new group.

**Method: POST**

> 
>     {{iam_service_url}}/groups/store
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | PHP Dev test | text  
description | PHP developer group | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"message":{"success":"Group created successfully."},"status":"success"}
    

### Groups ListÂ¶

This API retrieves a list of groups with pagination (limit and offset). You can use the search keyword to search and filter by status.

**Method: POST**

> 
>     {{iam_service_url}}/groups
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
offset | 0 | text  
limit | 10 | text  
searchkeyword | Group-5 | text  
status | y | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "group_id": "8fac0758-637d-11ee-a6fe-6eda61441541",
                    "name": "PHP Dev test",
                    "description": "PHP developer group",
                    "status": "y",
                    "created_at": "2023-10-05 18:19:02",
                    "updated_at": "2023-10-05 18:19:02"
                },
                {
                    "group_id": "b4b883e6-637d-11ee-a6fe-6eda61441541",
                    "name": "Python",
                    "description": "Python developer group",
                    "status": "y",
                    "created_at": "2023-10-05 18:20:04",
                    "updated_at": "2023-10-05 18:20:04"
                }
            ],
            "totalrecords": 2
        },
        "message": {
            "success": "Groups list"
        },
        "status": "success"
    }
    

### Groups Edit / Get detailsÂ¶

This API retrieves group details by group ID.

**Method: POST**

> 
>     {{iam_service_url}}/groups/edit/8fac0758-637d-11ee-a6fe-6eda61441541
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":{"group_id":"8fac0758-637d-11ee-a6fe-6eda61441541","name":"PHP Dev test","description":"PHP developer group","status":"y","created_at":"2023-10-05 18:19:02","updated_at":"2023-10-05 18:19:02"}},"message":{"success":"Group records found."},"status":"success"}
    

### Groups UpdateÂ¶

This API updates group details.

**Method: POST**

> 
>     {{iam_service_url}}/groups/update/8fac0758-637d-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | PHP Dev 1 | text  
description | This is ESD PHP dev group | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Group updated successfully."},"status":"success"}
    

### Groups Change StatusÂ¶

Group change status from active to inactive and vice versa

**Method: POST**

> 
>     {{iam_service_url}}/groups/changestatus/8fac0758-637d-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
status | n | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"The Group inactivated successfully ."},"status":"success"}
    

### Groups DeleteÂ¶

This API deletes a group. 

**Method: POST**

> 
>     {{iam_service_url}}/groups/delete/8fac0758-637d-11ee-a6fe-6eda61441541
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Group deleted successfully."},"status":"success"}
    

### Groups Add or Update UsersÂ¶

This API adds or updates users assigned to a group.

**Method: POST**

> 
>     {{iam_service_url}}/groups/update_users/b4b883e6-637d-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
users[] | 8bfe633a-5031-11eb-befc-b6fb3c9bc32b | text  
users[] | 158586ea-6302-11ec-86e4-02e53f249d7f | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Groups users updated successfully."},"status":"success"}
    

### Remove User from GroupÂ¶

API to remove user from group

**Method: POST**

> 
>     {{iam_service_url}}/groups/remove_user
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
group_id | b4b883e6-637d-11ee-a6fe-6eda61441541 | text  
user_id | 8bfe633a-5031-11eb-befc-b6fb3c9bc32b | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"User removed from group successfully."},"status":"success"}
    

### Projects Add / Update GroupsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/update_groups/a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
groups[] | da52cd45-6d21-11ec-bb9c-02e53f249d7f | text  
modules[] | 9ab73a0f-41b0-11ea-9e9a-0242ac110003 | text  
modules[] | ea361d10-5ec9-11ea-873f-0242ac110002 | text  
role | 5bba0c2c-8ddd-11ea-86ec-fad31af52385 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Groups updated successfully."},"status":"success"}
    

### Projects Get Groups details with Module and RoleÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/get_groups/67921d05-5df8-11ee-a27c-460b2de42f91
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [],
            "totalrecords": 0,
            "project_name": "Cloud Infra"
        },
        "message": {
            "success": "Project groups list"
        },
        "status": "success"
    }
    

### Projects Remove Group from projectÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/remove_group
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
project_id | a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab | text  
group_id | da52cd45-6d21-11ec-bb9c-02e53f249d7f | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Group removed from project successfully."},"status":"success"}
    

### Projects Remove Group ModuleÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/remove_group_module
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
id | 2fa1b051-5c2f-11ee-af33-f689633a02b2 | text  
user_project_id | 2f8f50d0-5c2f-11ee-af33-f689633a02b2 | text  
module_id | 8741b920-5626-11ee-962a-aaa5a0e5818b | text  
role_id | 8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Group module removed from project successfully."},"status":"success"}
    

### Project : Get Users Projects ListÂ¶

**Method: POST**

> 
>     http://<your-api-endpoint>/get_user_projects
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
offset | 0 | text  
limit | 1 | text  
searchkeyword | project | text  
module_key | ENLIGHT360 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "id": "277ac48c-7374-11ec-bb9c-02e53f249d7f",
                    "project_id": "0d232ab7-7374-11ec-bb9c-02e53f249d7f",
                    "user_modules": [
                        {
                            "user_project_id": "277ac48c-7374-11ec-bb9c-02e53f249d7f",
                            "module_id": "ea361d10-5ec9-11ea-873f-0242ac110002",
                            "role_id": "43b4ad3a-8ddd-11ea-aa48-fad31af52385",
                            "module_details": {
                                "module_uuid": "ea361d10-5ec9-11ea-873f-0242ac110002",
                                "module_name": "SIEM",
                                "module_key": "LOGMON"
                            },
                            "role_details": {
                                "role_uuid": "43b4ad3a-8ddd-11ea-aa48-fad31af52385",
                                "role_name": "Cloud Admin",
                                "role_key": "CLOUD_ADMIN"
                            }
                        }
                    ],
                    "project_details": {
                        "project_id": "0d232ab7-7374-11ec-bb9c-02e53f249d7f",
                        "name": "Test Trial",
                        "description": "Test Trial"
                    }
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Project groups list"
        },
        "status": "success"
    }
    

### Project Users : Get User GroupsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/groups/get_user_groups
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 0fefdf16-4ce4-11ec-8ab5-923c278ad824 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [],
            "totalrecords": 0
        },
        "message": {
            "success": "Groups list"
        },
        "status": "success"
    }
    

### Dashboard Get User ModulesÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/dashboard/get_user_modules
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 2d5ed208-7aa4-11ec-bfa1-02e53f249d7f | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":[{"module_id":"7c2fc9b7-41b2-11ea-9e9a-0242ac110003","module_uuid":"7c2fc9b7-41b2-11ea-9e9a-0242ac110003","module_name":"Monitoring","module_key":"EMAGIC","module_url":"https:\/\/10.10.23.35\/monitoring","module_login_url":"https:\/\/10.10.23.35\/monitoring\/index.php\/domainaccess\/manage\/callbacks?module_key=EMAGIC","module_logout_url":"https:\/\/10.10.23.35\/monitoring\/index.php\/domainaccess\/manage\/post_logout","module_description":"Health Check Monitoring","status":"y","modules_links":[{"id":12,"linkname":"Bare Metal Server","module_key":"EMAGIC","link":"https:\/\/10.10.23.35\/monitoring\/index.php\/monitor\/manage\/listdevices\/","status":"y","created_at":"2023-09-18 18:53:16","updated_at":"2023-09-20 10:59:38"},{"id":14,"linkname":"Monitoring","module_key":"EMAGIC","link":"https:\/\/10.10.23.35\/monitoring\/index.php","status":"y","created_at":"2023-09-18 18:53:16","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"8741b920-5626-11ee-962a-aaa5a0e5818b","module_uuid":"8741b920-5626-11ee-962a-aaa5a0e5818b","module_name":"Cloud","module_key":"ENLIGHT360","module_url":"https:\/\/10.10.23.35\/cloud","module_login_url":"https:\/\/10.10.23.35\/cloud\/index.php\/domainaccess\/manage\/callbacks?module_key=ENLIGHT360","module_logout_url":"https:\/\/10.10.23.35\/cloud\/index.php\/domainaccess\/manage\/post_logout","module_description":"Provision And Manage Compute Instances","status":"y","modules_links":[{"id":15,"linkname":"Overview","module_key":"ENLIGHT360","link":"https:\/\/10.10.23.35\/cloud\/index.php\/v2\/overview\/listing","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"},{"id":16,"linkname":"Virtual Machines","module_key":"ENLIGHT360","link":"https:\/\/10.10.23.35\/cloud\/index.php\/v2\/vm\/listing","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"874c4aa2-5626-11ee-ba2e-aaa5a0e5818b","module_uuid":"874c4aa2-5626-11ee-ba2e-aaa5a0e5818b","module_name":"IPAM","module_key":"IPAM","module_url":"https:\/\/10.10.23.35\/ipam","module_login_url":"https:\/\/10.10.23.35\/ipam\/callbacks?module_key=IPAM","module_logout_url":"https:\/\/10.10.23.35\/ipam\/post_logout","module_description":"Centralized IP Visibility And Control","status":"y","modules_links":[{"id":19,"linkname":"Networks","module_key":"IPAM","link":"https:\/\/10.10.23.35\/ipam\/","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"87495342-5626-11ee-bc93-aaa5a0e5818b","module_uuid":"87495342-5626-11ee-bc93-aaa5a0e5818b","module_name":"Quota","module_key":"QUOTA","module_url":"https:\/\/10.10.23.35\/quota","module_login_url":"https:\/\/10.10.23.35\/quota\/callbacks?module_key=QUOTA","module_logout_url":"https:\/\/10.10.23.35\/quota\/post_logout","module_description":"Control Usage And Availability Of Resources","status":"y","modules_links":[{"id":17,"linkname":"Usage","module_key":"QUOTA","link":"https:\/\/10.10.23.35\/quota\/quota-usage","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"},{"id":18,"linkname":"Quota","module_key":"QUOTA","link":"https:\/\/10.10.23.35\/quota\/view-quota","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"ea361d10-5ec9-11ea-873f-0242ac110002","module_uuid":"ea361d10-5ec9-11ea-873f-0242ac110002","module_name":"SIEM","module_key":"LOGMON","module_url":"https:\/\/10.10.23.35\/logmon","module_login_url":"https:\/\/10.10.23.35\/logmon\/callbacks?module_key=LOGMON","module_logout_url":"https:\/\/10.10.23.35\/logmon\/post_logout","module_description":"Security Information And Event Management","status":"y","modules_links":[{"id":5,"linkname":"SIEM Dashboard","module_key":"LOGMON","link":"https:\/\/10.10.23.35\/logmon\/","status":"y","created_at":"2023-09-18 18:53:06","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"a159c9e4-41b3-11ea-9e9a-0242ac110003","module_uuid":"a159c9e4-41b3-11ea-9e9a-0242ac110003","module_name":"Billing","module_key":"BILLING","module_url":"https:\/\/10.10.23.35\/billing","module_login_url":"https:\/\/10.10.23.35\/billing\/callbacks?module_key=BILLING","module_logout_url":"https:\/\/10.10.23.35\/billing\/post_logout","module_description":"Account Management","status":"y","modules_links":[{"id":2,"linkname":"Billing Dashboard","module_key":"BILLING","link":"https:\/\/10.10.23.35\/billing\/","status":"y","created_at":"2023-09-18 18:53:06","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"85b12712-5626-11ee-93d2-aaa5a0e5818b","module_uuid":"85b12712-5626-11ee-93d2-aaa5a0e5818b","module_name":"Reports","module_key":"REPORTS","module_url":"https:\/\/10.10.23.35\/reports","module_login_url":"https:\/\/10.10.23.35\/reports\/callbacks?module_key=REPORTS","module_logout_url":"https:\/\/10.10.23.35\/reports\/post_logout","module_description":"Reporting And Scheduling","status":"y","modules_links":[{"id":8,"linkname":"Favourite Reports","module_key":"REPORTS","link":"https:\/\/10.10.23.35\/reports\/favreport","status":"y","created_at":"2023-09-18 18:53:14","updated_at":"2023-09-20 10:59:38"},{"id":9,"linkname":"Reports Dashboard","module_key":"REPORTS","link":"https:\/\/10.10.23.35\/reports\/","status":"y","created_at":"2023-09-18 18:53:14","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"7ea7fd50-585c-11ee-9b23-0afc2248b445","module_uuid":"7ea7fd50-585c-11ee-9b23-0afc2248b445","module_name":"Application","module_key":"APPMON","module_url":null,"module_login_url":"https:\/\/10.10.23.35\/apm\/callbacks?module_key=APPMON","module_logout_url":"https:\/\/10.10.23.35\/apm\/post_logout","module_description":"Application Monitoring","status":"y","modules_links":[{"id":26,"linkname":"Application Host","module_key":"APPMON","link":"https:\/\/10.10.23.35\/apm\/apphost","status":"y","created_at":"2023-09-21 14:25:51","updated_at":"2023-09-21 14:25:51"}]},{"module_id":"8b288e56-5626-11ee-ad6e-aaa5a0e5818b","module_uuid":"8b288e56-5626-11ee-ad6e-aaa5a0e5818b","module_name":"URLs","module_key":"URLMON","module_url":"https:\/\/10.10.23.35\/urlmon","module_login_url":"https:\/\/10.10.23.35\/urlmon\/callbacks?module_key=URLMON","module_logout_url":"https:\/\/10.10.23.35\/urlmon\/post_logout","module_description":"URL Monitoring","status":"y","modules_links":[{"id":21,"linkname":"URL Dashboard","module_key":"URLMON","link":"https:\/\/10.10.23.35\/urlmon\/dashboard\/monitoring","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"},{"id":22,"linkname":"Manage URLs","module_key":"URLMON","link":"https:\/\/10.10.23.35\/urlmon\/url-list","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"8b2c7962-5626-11ee-8514-aaa5a0e5818b","module_uuid":"8b2c7962-5626-11ee-8514-aaa5a0e5818b","module_name":"Helpdesk","module_key":"HELPDESK","module_url":"https:\/\/10.10.23.35\/helpdesk","module_login_url":"https:\/\/10.10.23.35\/helpdesk\/callbacks?module_key=HELPDESK","module_logout_url":"https:\/\/10.10.23.35\/helpdesk\/post_logout","module_description":"Helpdesk Ticketing App","status":"y","modules_links":[{"id":23,"linkname":"Tickets","module_key":"HELPDESK","link":"https:\/\/10.10.23.35\/helpdesk\/tickets","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"},{"id":24,"linkname":"Submit Ticket","module_key":"HELPDESK","link":"https:\/\/10.10.23.35\/helpdesk\/ticketsubmit","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"8bdc8faa-5626-11ee-b39b-aaa5a0e5818b","module_uuid":"8bdc8faa-5626-11ee-b39b-aaa5a0e5818b","module_name":"AD as a Service","module_key":"ADAAS","module_url":"https:\/\/10.10.23.35\/ad-aas","module_login_url":"https:\/\/10.10.23.35\/ad-aas\/callbacks?module_key=ADAAS","module_logout_url":"https:\/\/10.10.23.35\/ad-aas\/post_logout","module_description":"AD as a Service","status":"y","modules_links":[{"id":25,"linkname":"Directory List","module_key":"ADAAS","link":"https:\/\/10.10.23.35\/ad-aas\/dashboard","status":"y","created_at":"2023-09-18 18:53:25","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"b70c30da-78d1-11ea-9a10-0242ac110003","module_uuid":"b70c30da-78d1-11ea-9a10-0242ac110003","module_name":"Agent Base Monitoring","module_key":"AGENT_BASE","module_url":"https:\/\/10.10.23.35\/abm","module_login_url":"https:\/\/10.10.23.35\/abm\/callbacks?module_key=AGENT_BASE","module_logout_url":"https:\/\/10.10.23.35\/abm\/post_logout","module_description":"Server agent for collecting and reporting metrics","status":"y","modules_links":[{"id":6,"linkname":"Dashboard","module_key":"AGENT_BASE","link":"https:\/\/10.10.23.35\/abm\/","status":"y","created_at":"2023-09-18 18:53:06","updated_at":"2023-09-20 10:59:38"},{"id":20,"linkname":"Manage Agents","module_key":"AGENT_BASE","link":"https:\/\/10.10.23.35\/abm\/agents","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"}]}],"message":{"success":"Dashboard records found."},"status":"success"}
    

### Get User Details from EmailÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_user_details
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
email | admin@enlightcloud.com | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
            "username": "admin",
            "email": "admin@enlightcloud.com"
        },
        "message": {
            "success": "User details."
        },
        "status": "success"
    }
    

### Get User Projects By User IDÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_user_projects_by_user_id
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 99715048-5c2e-11ee-9ab6-f689633a02b2 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "created_at": "2023-09-26 11:10:22",
                    "project_details": {
                        "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                        "name": "System",
                        "description": "System"
                    }
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

### Get Projects Details By Project NameÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_projects_details
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
project_name | system | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
            "name": "System",
            "community": null,
            "description": "System",
            "status": "y",
            "is_system": "y",
            "created_at": "2023-09-18 18:53:18",
            "updated_at": "2023-09-18 18:53:18"
        },
        "message": {
            "success": "Project Details."
        },
        "status": "success"
    }
    

### Set Active Project for Currently Logged-In User in RedisÂ¶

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
  
### Regions ListÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/regions
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                    "region_name": "Default Region",
                    "region_description": "Default Region",
                    "status": "y"
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Regions get successfully"
        },
        "status": "success"
    }
    

### Get User TagsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/list/getusertags
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
username | system | text  
entity | Users | text  
tagtypefilter | f | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [],
            "totalrecords": 0
        },
        "message": {
            "success": "Tags list"
        },
        "status": "success"
    }
    

### User All Project ListÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/users/get_projects
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 59657106-9586-11ed-9468-8a90dd77e783 | text  
module_key | all | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "project_id": "c7711408-9585-11ed-be2d-8a90dd77e783",
                    "name": "Demo",
                    "description": "Demo",
                    "project_users": [
                        {
                            "id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                            "user_id": "59657106-9586-11ed-9468-8a90dd77e783",
                            "group_id": null,
                            "project_id": "c7711408-9585-11ed-be2d-8a90dd77e783",
                            "user_modules": [
                                {
                                    "id": "6b5c1abc-9586-11ed-be2d-8a90dd77e783",
                                    "user_project_id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                                    "module_id": "d4f52982-9343-11ed-b681-8a90dd77e783",
                                    "role_id": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                    "module_details": {
                                        "module_uuid": "d4f52982-9343-11ed-b681-8a90dd77e783",
                                        "module_name": "Cloud",
                                        "module_key": "ENLIGHT360"
                                    },
                                    "role_details": {
                                        "role_uuid": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                },
                                {
                                    "id": "6b5c8668-9586-11ed-be2d-8a90dd77e783",
                                    "user_project_id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                                    "module_id": "d4fb966e-9343-11ed-a21d-8a90dd77e783",
                                    "role_id": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                    "module_details": {
                                        "module_uuid": "d4fb966e-9343-11ed-a21d-8a90dd77e783",
                                        "module_name": "IPAM",
                                        "module_key": "IPAM"
                                    },
                                    "role_details": {
                                        "role_uuid": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                },
                                {
                                    "id": "6b5cf340-9586-11ed-be2d-8a90dd77e783",
                                    "user_project_id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                                    "module_id": "d4fa4552-9343-11ed-ad7e-8a90dd77e783",
                                    "role_id": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                    "module_details": {
                                        "module_uuid": "d4fa4552-9343-11ed-ad7e-8a90dd77e783",
                                        "module_name": "Quota",
                                        "module_key": "QUOTA"
                                    },
                                    "role_details": {
                                        "role_uuid": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                },
                                {
                                    "id": "6b5d56cd-9586-11ed-be2d-8a90dd77e783",
                                    "user_project_id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                                    "module_id": "b70c30da-78d1-11ea-9a10-0242ac110003",
                                    "role_id": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                    "module_details": {
                                        "module_uuid": "b70c30da-78d1-11ea-9a10-0242ac110003",
                                        "module_name": "Agent Base Monitoring",
                                        "module_key": "AGENT_BASE"
                                    },
                                    "role_details": {
                                        "role_uuid": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                }
                            ]
                        }
                    ]
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

### Get User ProjectsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_user_projects?module_key=ENLIGHT360
>     
> 
> **Query Params**

Param | value  
---|---  
module_key | ENLIGHT360  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Admin",
                    "community": null,
                    "description": "Admin"
                },
                {
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "System",
                    "community": null,
                    "description": "System"
                },
                {
                    "project_id": "76ea63eb-5781-11ee-9de4-aaa5a0e5818b",
                    "name": "Demo-GOV",
                    "community": "GOV",
                    "description": "Demo-GOV"
                },
                {
                    "project_id": "43efee69-61cb-11ee-a6fe-6eda61441541",
                    "name": "BA",
                    "community": "GOV",
                    "description": "BA project"
                },
                {
                    "project_id": "a9b8f57c-636c-11ee-a6fe-6eda61441541",
                    "name": "Infra",
                    "community": null,
                    "description": "this is new project for cloud infra development"
                }
            ],
            "totalrecords": 5
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

### Roles listÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/roles
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":[{"role_id":"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b","role_name":"Platform Admin","role_key":"ADMIN","role_description":"Platform Admin","role_type":"staff","status":"y"},{"role_id":"8a389784-5626-11ee-9031-aaa5a0e5818b","role_name":"Platform Reader","role_key":"READONLY","role_description":"Platform Reader","role_type":"staff","status":"y"},{"role_id":"8a356ad2-5626-11ee-9b4e-aaa5a0e5818b","role_name":"Platform User","role_key":"USER","role_description":"Platform User","role_type":"staff","status":"y"},{"role_id":"43b4ad3a-8ddd-11ea-aa48-fad31af52385","role_name":"Tenant Admin","role_key":"CLOUD_ADMIN","role_description":"Tenant Admin","role_type":"client","status":"y"},{"role_id":"8a3b14d2-5626-11ee-b7b9-aaa5a0e5818b","role_name":"Tenant Owner","role_key":"OWNER","role_description":"Tenant Owner","role_type":"staff","status":"y"},{"role_id":"8a3d7524-5626-11ee-b9e3-aaa5a0e5818b","role_name":"Tenant Reader","role_key":"TENANT_READER","role_description":"Tenant Reader","role_type":"staff","status":"y"},{"role_id":"5bba0c2c-8ddd-11ea-86ec-fad31af52385","role_name":"Tenant User","role_key":"CLOUD_USER","role_description":"Tenant User","role_type":"client","status":"y"},{"role_id":"266b0ed0-bca0-11eb-adc9-76cc30216405","role_name":"WAF - Administrator","role_key":"ADMINISTRATOR","role_description":"WAF - Administrator","role_type":"staff","status":"y"},{"role_id":"40be8ebe-bca0-11eb-adc9-76cc30216405","role_name":"WAF - Application Manager","role_key":"APPLICATION_MANAGER","role_description":"WAF - Application Manager","role_type":"staff","status":"y"},{"role_id":"4af988c5-bca0-11eb-adc9-76cc30216405","role_name":"WAF - Security Manager","role_key":"SECURITY_MANAGER","role_description":"WAF - Security Manager","role_type":"staff","status":"y"},{"role_id":"574fb9d3-bca0-11eb-adc9-76cc30216405","role_name":"WAF - System Manager","role_key":"SYSTEM_MANAGER","role_description":"WAF - System Manager","role_type":"staff","status":"y"}],"totalrecords":11},"message":{"success":"Role records found."},"status":"success"}
    

### Get Users DetailsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/users/?user_id=99715048-5c2e-11ee-9ab6-f689633a02b2
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
searchkeyword | parth | text  
  
**Query Params**

Param | value  
---|---  
user_id | 99715048-5c2e-11ee-9ab6-f689633a02b2  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":[{"user_id":"99715048-5c2e-11ee-9ab6-f689633a02b2","username":"Demo","last_login":"2023-09-26 11:11:32","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-26 11:06:10","updated_at":"2023-09-26 11:11:32","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"y","user_detail_id":"997370da-5c2e-11ee-be15-f689633a02b2","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Demo","lastname":"Trial","email":"Demo.Trial@esds.co.in","contactno":null,"role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":false,"role_name":["Platform Admin"],"role_key":["ADMIN"]}],"totalrecords":1},"message":{"success":"User records found."},"status":"success"}
    

### Users Get Assigned ProjectsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_user_projects/?user_id=2bdf3236-7a4e-11ea-9355-5e4736b560da
>     
> 
> **Query Params**

Param | value  
---|---  
user_id | 2bdf3236-7a4e-11ea-9355-5e4736b560da  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | UsFdiIIgmVV1LQg5dq_G0NcGrTPt3_UWjfHd33ZLztg.ErwExLt3-NOSzRjMwOx1XPuk1EPSjvj3RiZXoW82eInr55t53iCkw5GmsQmzXYrlztbSD-7MvweqD6_P9zdT-A | string  
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Cloud Consumer",
                    "community": null,
                    "description": "Cloud Consumer",
                    "project_users": [
                        {
                            "id": "8abf45ed-5626-11ee-9de4-aaa5a0e5818b",
                            "user_id": "2bdf3236-7a4e-11ea-9355-5e4736b560da",
                            "group_id": null,
                            "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                            "user_modules": []
                        }
                    ]
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

### Users Get Assigned ProjectÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/users/get_projects?user_id=2bdf3236-7a4e-11ea-9355-5e4736b560da
>     
> 
> **Query Params**

Param | value  
---|---  
user_id | 2bdf3236-7a4e-11ea-9355-5e4736b560da  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Cloud Consumer",
                    "community": null,
                    "description": "Cloud Consumer",
                    "project_users": [
                        {
                            "id": "8abf45ed-5626-11ee-9de4-aaa5a0e5818b",
                            "user_id": "2bdf3236-7a4e-11ea-9355-5e4736b560da",
                            "group_id": null,
                            "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                            "user_modules": [
                                {
                                    "id": "8ac30ac4-5626-11ee-9de4-aaa5a0e5818b",
                                    "user_project_id": "8abf45ed-5626-11ee-9de4-aaa5a0e5818b",
                                    "module_id": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                                    "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                    "module_details": {
                                        "module_uuid": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                                        "module_name": "Cloud",
                                        "module_key": "ENLIGHT360"
                                    },
                                    "role_details": {
                                        "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                },
                                {
                                    "id": "8ac6632d-5626-11ee-9de4-aaa5a0e5818b",
                                    "user_project_id": "8abf45ed-5626-11ee-9de4-aaa5a0e5818b",
                                    "module_id": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                                    "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                    "module_details": {
                                        "module_uuid": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                                        "module_name": "Monitoring",
                                        "module_key": "EMAGIC"
                                    },
                                    "role_details": {
                                        "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                }
                            ]
                        }
                    ]
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

### Users GetfieldsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/getfields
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
    
    
    []
    

### Users Save FieldsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/savefields
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
selected_fields | role_name,manager | text  
type | user | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "setting_count_already": 0,
            "setting_ids": true
        },
        "message": {
            "success": "Display Columns created successfully."
        },
        "status": "success"
    }
    

### Region StoreÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions/add/
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
region_name | TestDemo1 | text  
region_description | This is test | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"insert_id":"e651401a-6e46-11ee-92cb-460b2de42f91"},"message":{"success":"Region created successfully."},"status":"success"}
    

### Region ListÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                    "region_name": "Default Region",
                    "region_description": "Default Region",
                    "status": "y"
                },
                {
                    "region_id": "7602aa02-6daf-11ee-84a2-460b2de42f91",
                    "region_name": "dfdf",
                    "region_description": "dfdfd",
                    "status": "y"
                },
                {
                    "region_id": "e651401a-6e46-11ee-92cb-460b2de42f91",
                    "region_name": "TestDemo1",
                    "region_description": "This is test",
                    "status": "y"
                }
            ],
            "totalrecords": 3
        },
        "message": {
            "success": "Region get successfully"
        },
        "status": "success"
    }
    

### Region EditÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions/edit/?region_id=7602aa02-6daf-11ee-84a2-460b2de42f91
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**Query Params**

Param | value  
---|---  
region_id | 7602aa02-6daf-11ee-84a2-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":[{"region_id":"7602aa02-6daf-11ee-84a2-460b2de42f91","region_name":"dfdf","region_description":"dfdfd","status":"y"}],"message":{"success":"Region records found."},"status":"success"}
    

### Region UpdateÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions/update/
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
region_id | 7602aa02-6daf-11ee-84a2-460b2de42f91 | text  
region_name | Test1 | text  
region_description | demo | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"status":"success","message":{"success":"Region updated successfully."}}
    

### Region DeleteÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions/update/
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
region_id | 7602aa02-6daf-11ee-84a2-460b2de42f91 | text  
action | delete | text  
  
**Query Params**

Param | value  
---|---  
region_id | 7602aa02-6daf-11ee-84a2-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"status":"success","message":{"success":"Region deleted successfully."}}
    

### Region EditÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions/edit/?region_id=7602aa02-6daf-11ee-84a2-460b2de42f91
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**Query Params**

Param | value  
---|---  
region_id | 7602aa02-6daf-11ee-84a2-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":[{"region_id":"7602aa02-6daf-11ee-84a2-460b2de42f91","region_name":"dfdf","region_description":"dfdfd","status":"y"}],"message":{"success":"Region records found."},"status":"success"}
    

### Projects get Users with modules and rolesÂ¶

Get Project User with user details , module details and role details

**Method: POST**

> 
>     {{iam_service_url}}/projects/get_users/{{project_id}}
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
        "data": {
            "records": [
                {
                    "id": "8ad464f7-5626-11ee-9de4-aaa5a0e5818b",
                    "user_id": "85ebc130-99ec-11ec-ae50-8e3c7cfcb691",
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "is_primary": "n",
                    "expire_at": null,
                    "user_details": {
                        "user_uuid": "85ebc130-99ec-11ec-ae50-8e3c7cfcb691",
                        "firstname": "System",
                        "lastname": "User",
                        "email": "emagic@esds.co.in"
                    },
                    "user_modules": [
                        {
                            "id": "8ad7db60-5626-11ee-9de4-aaa5a0e5818b",
                            "user_project_id": "8ad464f7-5626-11ee-9de4-aaa5a0e5818b",
                            "module_id": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                                "module_name": "Cloud",
                                "module_key": "ENLIGHT360"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "8adb0040-5626-11ee-9de4-aaa5a0e5818b",
                            "user_project_id": "8ad464f7-5626-11ee-9de4-aaa5a0e5818b",
                            "module_id": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                                "module_name": "Monitoring",
                                "module_key": "EMAGIC"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        }
                    ]
                },
                {
                    "id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                    "user_id": "99715048-5c2e-11ee-9ab6-f689633a02b2",
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "is_primary": "n",
                    "expire_at": null,
                    "user_details": {
                        "user_uuid": "99715048-5c2e-11ee-9ab6-f689633a02b2",
                        "firstname": "Demo",
                        "lastname": "Trial",
                        "email": "Demo.Trial@esds.co.in"
                    },
                    "user_modules": [
                        {
                            "id": "2f9313d4-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                                "module_name": "Monitoring",
                                "module_key": "EMAGIC"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "2fa1b051-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                                "module_name": "Cloud",
                                "module_key": "ENLIGHT360"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "2fa4f577-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "874c4aa2-5626-11ee-ba2e-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "874c4aa2-5626-11ee-ba2e-aaa5a0e5818b",
                                "module_name": "IPAM",
                                "module_key": "IPAM"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "2fa78a6d-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "87495342-5626-11ee-bc93-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "87495342-5626-11ee-bc93-aaa5a0e5818b",
                                "module_name": "Quota",
                                "module_key": "QUOTA"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        },
                        {
                            "id": "2faad899-5c2f-11ee-af33-f689633a02b2",
                            "user_project_id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                            "module_id": "8bdc8faa-5626-11ee-b39b-aaa5a0e5818b",
                            "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                            "module_details": {
                                "module_uuid": "8bdc8faa-5626-11ee-b39b-aaa5a0e5818b",
                                "module_name": "AD as a Service",
                                "module_key": "ADAAS"
                            },
                            "role_details": {
                                "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                "role_name": "Platform Admin",
                                "role_key": "ADMIN"
                            }
                        }
                    ]
                }
            ],
            "totalrecords": 2,
            "project_name": "System"
        },
        "message": {
            "success": "Project users list"
        },
        "status": "success"
    }
    

### Update TagÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/update/42921f51-6762-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
namespace | client | text  
tag | name | text  
value | test | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Tag updated successfully."},"status":"success"}
    

### Get User Projects By User IDÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_user_projects_by_user_id
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 99715048-5c2e-11ee-9ab6-f689633a02b2 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "id": "2f8f50d0-5c2f-11ee-af33-f689633a02b2",
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "created_at": "2023-09-26 11:10:22",
                    "project_details": {
                        "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                        "name": "System",
                        "description": "System"
                    }
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

### Projects Get Groups details with Module and RoleÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/get_groups/67921d05-5df8-11ee-a27c-460b2de42f91
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [],
            "totalrecords": 0,
            "project_name": "Cloud Infra"
        },
        "message": {
            "success": "Project groups list"
        },
        "status": "success"
    }
    

### Users GetfieldsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/getfields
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
    
    
    []
    

### User EditÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/users/edit?user_id=5f12f936-674d-11ee-b4a7-460b2de42f91
>     
> 
> **Query Params**

Param | value  
---|---  
user_id | 5f12f936-674d-11ee-b4a7-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "dataJson": "4af988c5-bca0-11eb-adc9-76cc30216405",
        "data": [
            {
                "user_id": "5f12f936-674d-11ee-b4a7-460b2de42f91",
                "username": "jhgdfhdsfghdj",
                "last_login": null,
                "last_ip": null,
                "status": "y",
                "created_at": "2023-10-10 14:44:10",
                "updated_at": "2023-10-10 14:44:10",
                "allowed_ip": null,
                "allowed_subnets": null,
                "masteradmin": "n",
                "user_detail_id": "5f1a1a86-674d-11ee-8125-460b2de42f91",
                "parent_id": null,
                "firstname": "fdsfdsf",
                "lastname": "gvdfsgfdgfdg",
                "email": "jhgfhdsfg_dsf@gmaoil.com",
                "contactno": null,
                "role_id": "\"4af988c5-bca0-11eb-adc9-76cc30216405\"",
                "user_type": "",
                "client_type": null,
                "theme": null,
                "profile_photo": null,
                "expiry_date": null,
                "department_id": null,
                "designation_id": "6b21d406-4cab-11ea-8db0-c281e8a6eb02",
                "organization_id": "00000000-0000-0000-0000-000000000000",
                "acc_expiry_option": "n",
                "mgrfirstname": null,
                "mgrlastname": null,
                "client_id": "",
                "password_length": 12
            }
        ],
        "message": {
            "success": "Record Found."
        },
        "status": "success"
    }
    

### Tag : Create new tag (store api)Â¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/store
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
namespace | VM | text  
tag | os | text  
value | centos | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"insert_id":null},"message":{"success":"Tag created successfully."},"status":"success"}
    

### User All Project ListÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/users/get_projects
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 59657106-9586-11ed-9468-8a90dd77e783 | text  
module_key | all | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "project_id": "c7711408-9585-11ed-be2d-8a90dd77e783",
                    "name": "Demo",
                    "description": "Demo",
                    "project_users": [
                        {
                            "id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                            "user_id": "59657106-9586-11ed-9468-8a90dd77e783",
                            "group_id": null,
                            "project_id": "c7711408-9585-11ed-be2d-8a90dd77e783",
                            "user_modules": [
                                {
                                    "id": "6b5c1abc-9586-11ed-be2d-8a90dd77e783",
                                    "user_project_id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                                    "module_id": "d4f52982-9343-11ed-b681-8a90dd77e783",
                                    "role_id": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                    "module_details": {
                                        "module_uuid": "d4f52982-9343-11ed-b681-8a90dd77e783",
                                        "module_name": "Cloud",
                                        "module_key": "ENLIGHT360"
                                    },
                                    "role_details": {
                                        "role_uuid": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                },
                                {
                                    "id": "6b5c8668-9586-11ed-be2d-8a90dd77e783",
                                    "user_project_id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                                    "module_id": "d4fb966e-9343-11ed-a21d-8a90dd77e783",
                                    "role_id": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                    "module_details": {
                                        "module_uuid": "d4fb966e-9343-11ed-a21d-8a90dd77e783",
                                        "module_name": "IPAM",
                                        "module_key": "IPAM"
                                    },
                                    "role_details": {
                                        "role_uuid": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                },
                                {
                                    "id": "6b5cf340-9586-11ed-be2d-8a90dd77e783",
                                    "user_project_id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                                    "module_id": "d4fa4552-9343-11ed-ad7e-8a90dd77e783",
                                    "role_id": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                    "module_details": {
                                        "module_uuid": "d4fa4552-9343-11ed-ad7e-8a90dd77e783",
                                        "module_name": "Quota",
                                        "module_key": "QUOTA"
                                    },
                                    "role_details": {
                                        "role_uuid": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                },
                                {
                                    "id": "6b5d56cd-9586-11ed-be2d-8a90dd77e783",
                                    "user_project_id": "6b5a9b93-9586-11ed-be2d-8a90dd77e783",
                                    "module_id": "b70c30da-78d1-11ea-9a10-0242ac110003",
                                    "role_id": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                    "module_details": {
                                        "module_uuid": "b70c30da-78d1-11ea-9a10-0242ac110003",
                                        "module_name": "Agent Base Monitoring",
                                        "module_key": "AGENT_BASE"
                                    },
                                    "role_details": {
                                        "role_uuid": "d63f0024-9343-11ed-a106-8a90dd77e783",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                }
                            ]
                        }
                    ]
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

### Tag : Tags listÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/list
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
statusfilter | all | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "id": "68f4fb68-6761-11ee-a6fe-6eda61441541",
                    "namespace": "",
                    "tag": "",
                    "value": "test",
                    "status": "y",
                    "is_default": "no",
                    "user_id": "7117a498-41c3-11ea-9e9a-0242ac110003",
                    "created_at": "2023-10-10 17:07:36",
                    "updated_at": "2023-10-10 17:07:36",
                    "tag_type": "f"
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Tags list"
        },
        "status": "success"
    }
    

### Groups Edit / Get detailsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/groups/edit/8fac0758-637d-11ee-a6fe-6eda61441541
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":{"group_id":"8fac0758-637d-11ee-a6fe-6eda61441541","name":"PHP Dev test","description":"PHP developer group","status":"y","created_at":"2023-10-05 18:19:02","updated_at":"2023-10-05 18:19:02"}},"message":{"success":"Group records found."},"status":"success"}
    

### Projects UpdateÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/update/{{project_id}}
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | Cloud Infra New | text  
description | Cloud Infra | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Project updated successfully."},"status":"success"}
    

### Groups UpdateÂ¶

This API is used to update group details

**Method: POST**

> 
>     {{iam_service_url}}/groups/update/8fac0758-637d-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | PHP Dev 1 | text  
description | This is ESD PHP dev group | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Group updated successfully."},"status":"success"}
    

### Users SaveFieldsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/savefields
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
selected_fields | role_name,manager | text  
type | user | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "setting_count_already": 0,
            "setting_ids": true
        },
        "message": {
            "success": "Display Columns created successfully."
        },
        "status": "success"
    }
    

### Groups ListÂ¶

This is APi for get list of Groups with limit and offset also you can user serachkeyword to search and filter of status

**Method: POST**

> 
>     {{iam_service_url}}/groups
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
offset | 0 | text  
limit | 10 | text  
searchkeyword | Group-5 | text  
status | y | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "group_id": "8fac0758-637d-11ee-a6fe-6eda61441541",
                    "name": "PHP Dev test",
                    "description": "PHP developer group",
                    "status": "y",
                    "created_at": "2023-10-05 18:19:02",
                    "updated_at": "2023-10-05 18:19:02"
                },
                {
                    "group_id": "b4b883e6-637d-11ee-a6fe-6eda61441541",
                    "name": "Python",
                    "description": "Python developer group",
                    "status": "y",
                    "created_at": "2023-10-05 18:20:04",
                    "updated_at": "2023-10-05 18:20:04"
                }
            ],
            "totalrecords": 2
        },
        "message": {
            "success": "Groups list"
        },
        "status": "success"
    }
    

### Get Dashboard Module linksÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/dashboard
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 7117a498-41c3-11ea-9e9a-0242ac110003 | text  
key | IP#INVENTORY#MONITOR#NETFLOW#APPMON#ENLIGHT360#SYSLOG#STORAGE#LDAP#CLIENT#CMS#BILLING#SSO#LMS#EMAGIC#VTMSCAN#ITAM#AGENT_BASE#LOGMON#SDN#WAF#SSO#IAM | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"0":{"module_id":"7c2fc9b7-41b2-11ea-9e9a-0242ac110003","module_name":"Monitoring","module_key":"EMAGIC","module_url":"https:\/\/10.10.23.35\/monitoring","module_login_url":"https:\/\/10.10.23.35\/monitoring\/index.php\/domainaccess\/manage\/callbacks?module_key=EMAGIC","module_logout_url":"https:\/\/10.10.23.35\/monitoring\/index.php\/domainaccess\/manage\/post_logout","module_description":"Health Check Monitoring","status":"y","modules_links":[{"id":12,"linkname":"Bare Metal Server","module_key":"EMAGIC","link":"https:\/\/10.10.23.35\/monitoring\/index.php\/monitor\/manage\/listdevices\/","status":"y"},{"id":14,"linkname":"Monitoring","module_key":"EMAGIC","link":"https:\/\/10.10.23.35\/monitoring\/index.php","status":"y"}]},"1":{"module_id":"8741b920-5626-11ee-962a-aaa5a0e5818b","module_name":"Cloud","module_key":"ENLIGHT360","module_url":"https:\/\/10.10.23.35\/cloud","module_login_url":"https:\/\/10.10.23.35\/cloud\/index.php\/domainaccess\/manage\/callbacks?module_key=ENLIGHT360","module_logout_url":"https:\/\/10.10.23.35\/cloud\/index.php\/domainaccess\/manage\/post_logout","module_description":"Provision And Manage Compute Instances","status":"y","modules_links":[{"id":15,"linkname":"Overview","module_key":"ENLIGHT360","link":"https:\/\/10.10.23.35\/cloud\/index.php\/v2\/overview\/listing","status":"y"},{"id":16,"linkname":"Virtual Machines","module_key":"ENLIGHT360","link":"https:\/\/10.10.23.35\/cloud\/index.php\/v2\/vm\/listing","status":"y"}]},"2":{"module_id":"874c4aa2-5626-11ee-ba2e-aaa5a0e5818b","module_name":"IPAM","module_key":"IPAM","module_url":"https:\/\/10.10.23.35\/ipam","module_login_url":"https:\/\/10.10.23.35\/ipam\/callbacks?module_key=IPAM","module_logout_url":"https:\/\/10.10.23.35\/ipam\/post_logout","module_description":"Centralized IP Visibility And Control","status":"y","modules_links":[{"id":19,"linkname":"Networks","module_key":"IPAM","link":"https:\/\/10.10.23.35\/ipam\/","status":"y"}]},"3":{"module_id":"87495342-5626-11ee-bc93-aaa5a0e5818b","module_name":"Quota","module_key":"QUOTA","module_url":"https:\/\/10.10.23.35\/quota","module_login_url":"https:\/\/10.10.23.35\/quota\/callbacks?module_key=QUOTA","module_logout_url":"https:\/\/10.10.23.35\/quota\/post_logout","module_description":"Control Usage And Availability Of Resources","status":"y","modules_links":[{"id":18,"linkname":"Quota","module_key":"QUOTA","link":"https:\/\/10.10.23.35\/quota\/view-quota","status":"y"},{"id":17,"linkname":"Usage","module_key":"QUOTA","link":"https:\/\/10.10.23.35\/quota\/quota-usage","status":"y"}]},"4":{"module_id":"ea361d10-5ec9-11ea-873f-0242ac110002","module_name":"SIEM","module_key":"LOGMON","module_url":"https:\/\/10.10.23.35\/logmon","module_login_url":"https:\/\/10.10.23.35\/logmon\/callbacks?module_key=LOGMON","module_logout_url":"https:\/\/10.10.23.35\/logmon\/post_logout","module_description":"Security Information And Event Management","status":"y","modules_links":[{"id":5,"linkname":"SIEM Dashboard","module_key":"LOGMON","link":"https:\/\/10.10.23.35\/logmon\/","status":"y"}]},"5":{"module_id":"a159c9e4-41b3-11ea-9e9a-0242ac110003","module_name":"Billing","module_key":"BILLING","module_url":"https:\/\/10.10.23.35\/billing","module_login_url":"https:\/\/10.10.23.35\/billing\/callbacks?module_key=BILLING","module_logout_url":"https:\/\/10.10.23.35\/billing\/post_logout","module_description":"Account Management","status":"y","modules_links":[{"id":2,"linkname":"Billing Dashboard","module_key":"BILLING","link":"https:\/\/10.10.23.35\/billing\/","status":"y"}]},"6":{"module_id":"85b12712-5626-11ee-93d2-aaa5a0e5818b","module_name":"Reports","module_key":"REPORTS","module_url":"https:\/\/10.10.23.35\/reports","module_login_url":"https:\/\/10.10.23.35\/reports\/callbacks?module_key=REPORTS","module_logout_url":"https:\/\/10.10.23.35\/reports\/post_logout","module_description":"Reporting And Scheduling","status":"y","modules_links":[{"id":8,"linkname":"Favourite Reports","module_key":"REPORTS","link":"https:\/\/10.10.23.35\/reports\/favreport","status":"y"},{"id":9,"linkname":"Reports Dashboard","module_key":"REPORTS","link":"https:\/\/10.10.23.35\/reports\/","status":"y"}]},"7":{"module_id":"8b2c7962-5626-11ee-8514-aaa5a0e5818b","module_name":"Helpdesk","module_key":"HELPDESK","module_url":"https:\/\/10.10.23.35\/helpdesk","module_login_url":"https:\/\/10.10.23.35\/helpdesk\/callbacks?module_key=HELPDESK","module_logout_url":"https:\/\/10.10.23.35\/helpdesk\/post_logout","module_description":"Helpdesk Ticketing App","status":"y","modules_links":[{"id":24,"linkname":"Submit Ticket","module_key":"HELPDESK","link":"https:\/\/10.10.23.35\/helpdesk\/ticketsubmit","status":"y"},{"id":23,"linkname":"Tickets","module_key":"HELPDESK","link":"https:\/\/10.10.23.35\/helpdesk\/tickets","status":"y"}]},"8":{"module_id":"f6e700b2-41b4-11ea-9e9a-0242ac110003","module_name":"LMS","module_key":"LMS","module_url":"https:\/\/10.10.23.35\/lms","module_login_url":"https:\/\/10.10.23.35\/lms\/callbacks?module_key=LMS","module_logout_url":"https:\/\/10.10.23.35\/lms\/post_logout","module_description":"Learning Management System","status":"y","modules_links":[{"id":4,"linkname":"LMS Dashboard","module_key":"LMS","link":"https:\/\/10.10.23.35\/lms\/","status":"y"}]},"9":{"module_id":"f0aaca69-41b1-11ea-9e9a-0242ac110003","module_name":"AIM","module_key":"ITAM","module_url":"https:\/\/10.10.23.35\/itam","module_login_url":"https:\/\/10.10.23.35\/itam\/callbacks?module_key=ITAM","module_logout_url":"https:\/\/10.10.23.35\/itam\/post_logout","module_description":"Asset Inventory Manager","status":"y","modules_links":[{"id":3,"linkname":"AIM Dashboard","module_key":"ITAM","link":"https:\/\/10.10.23.35\/itam\/","status":"y"}]},"10":{"module_id":"ebecc36e-41b4-11ea-9e9a-0242ac110003","module_name":"VTMScan","module_key":"VTMSCAN","module_url":"https:\/\/10.10.23.35\/vtm","module_login_url":"https:\/\/10.10.23.35\/vtm\/callbacks?module_key=VTMSCAN","module_logout_url":"https:\/\/10.10.23.35\/vtm\/post_logout","module_description":"Provision and Manage Security Services","status":"y","modules_links":[{"id":7,"linkname":"VTMScan Dashboard","module_key":"VTMSCAN","link":"https:\/\/10.10.23.35\/vtm\/vtmapp\/index.php\/spider\/dashboard","status":"y"}]},"11":{"module_id":"b70c30da-78d1-11ea-9a10-0242ac110003","module_name":"Agent Base Monitoring","module_key":"AGENT_BASE","module_url":"https:\/\/10.10.23.35\/abm","module_login_url":"https:\/\/10.10.23.35\/abm\/callbacks?module_key=AGENT_BASE","module_logout_url":"https:\/\/10.10.23.35\/abm\/post_logout","module_description":"Server agent for collecting and reporting metrics","status":"y","modules_links":[{"id":6,"linkname":"Dashboard","module_key":"AGENT_BASE","link":"https:\/\/10.10.23.35\/abm\/","status":"y"},{"id":20,"linkname":"Manage Agents","module_key":"AGENT_BASE","link":"https:\/\/10.10.23.35\/abm\/agents","status":"y"}]},"13":{"module_id":"8bdc8faa-5626-11ee-b39b-aaa5a0e5818b","module_name":"AD as a Service","module_key":"ADAAS","module_url":"https:\/\/10.10.23.35\/ad-aas","module_login_url":"https:\/\/10.10.23.35\/ad-aas\/callbacks?module_key=ADAAS","module_logout_url":"https:\/\/10.10.23.35\/ad-aas\/post_logout","module_description":"AD as a Service","status":"y","modules_links":[{"id":25,"linkname":"Directory List","module_key":"ADAAS","link":"https:\/\/10.10.23.35\/ad-aas\/dashboard","status":"y"}]},"14":{"module_id":"8b288e56-5626-11ee-ad6e-aaa5a0e5818b","module_name":"URLs","module_key":"URLMON","module_url":"https:\/\/10.10.23.35\/urlmon","module_login_url":"https:\/\/10.10.23.35\/urlmon\/callbacks?module_key=URLMON","module_logout_url":"https:\/\/10.10.23.35\/urlmon\/post_logout","module_description":"URL Monitoring","status":"y","modules_links":[{"id":22,"linkname":"Manage URLs","module_key":"URLMON","link":"https:\/\/10.10.23.35\/urlmon\/url-list","status":"y"},{"id":21,"linkname":"URL Dashboard","module_key":"URLMON","link":"https:\/\/10.10.23.35\/urlmon\/dashboard\/monitoring","status":"y"}]},"15":{"module_id":"85b6057a-5626-11ee-a56a-aaa5a0e5818b","module_name":"WAF","module_key":"WAF","module_url":"https:\/\/10.10.23.35\/waf","module_login_url":"https:\/\/10.10.23.35\/waf\/callbacks?module_key=WAF","module_logout_url":"https:\/\/10.10.23.35\/waf\/post_logout","module_description":"Web Application Firewall","status":"y","modules_links":[{"id":11,"linkname":"WAF Dashboard","module_key":"WAF","link":"https:\/\/10.10.23.35\/waf\/dashboard","status":"y"}]},"16":{"module_id":"85b3a528-5626-11ee-ac6c-aaa5a0e5818b","module_name":"Functions","module_key":"FAAS","module_url":"https:\/\/10.10.23.35\/faas","module_login_url":"https:\/\/10.10.23.35\/faas\/callbacks?module_key=FAAS","module_logout_url":"https:\/\/10.10.23.35\/faas\/post_logout","module_description":"Function As a Service","status":"y","modules_links":[{"id":10,"linkname":"FaaS Dashboard","module_key":"FAAS","link":"https:\/\/10.10.23.35\/faas\/faas","status":"y"}]},"17":{"module_id":"7ea7fd50-585c-11ee-9b23-0afc2248b445","module_name":"Application","module_key":"APPMON","module_url":null,"module_login_url":"https:\/\/10.10.23.35\/apm\/callbacks?module_key=APPMON","module_logout_url":"https:\/\/10.10.23.35\/apm\/post_logout","module_description":"Application Monitoring","status":"y","modules_links":[{"id":26,"linkname":"Application Host","module_key":"APPMON","link":"https:\/\/10.10.23.35\/apm\/apphost","status":"y"}]}},"message":{"success":"Dashboard records found."},"status":"success"}
    

### Roles listÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/roles
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":[{"role_id":"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b","role_name":"Platform Admin","role_key":"ADMIN","role_description":"Platform Admin","role_type":"staff","status":"y"},{"role_id":"8a389784-5626-11ee-9031-aaa5a0e5818b","role_name":"Platform Reader","role_key":"READONLY","role_description":"Platform Reader","role_type":"staff","status":"y"},{"role_id":"8a356ad2-5626-11ee-9b4e-aaa5a0e5818b","role_name":"Platform User","role_key":"USER","role_description":"Platform User","role_type":"staff","status":"y"},{"role_id":"43b4ad3a-8ddd-11ea-aa48-fad31af52385","role_name":"Tenant Admin","role_key":"CLOUD_ADMIN","role_description":"Tenant Admin","role_type":"client","status":"y"},{"role_id":"8a3b14d2-5626-11ee-b7b9-aaa5a0e5818b","role_name":"Tenant Owner","role_key":"OWNER","role_description":"Tenant Owner","role_type":"staff","status":"y"},{"role_id":"8a3d7524-5626-11ee-b9e3-aaa5a0e5818b","role_name":"Tenant Reader","role_key":"TENANT_READER","role_description":"Tenant Reader","role_type":"staff","status":"y"},{"role_id":"5bba0c2c-8ddd-11ea-86ec-fad31af52385","role_name":"Tenant User","role_key":"CLOUD_USER","role_description":"Tenant User","role_type":"client","status":"y"},{"role_id":"266b0ed0-bca0-11eb-adc9-76cc30216405","role_name":"WAF - Administrator","role_key":"ADMINISTRATOR","role_description":"WAF - Administrator","role_type":"staff","status":"y"},{"role_id":"40be8ebe-bca0-11eb-adc9-76cc30216405","role_name":"WAF - Application Manager","role_key":"APPLICATION_MANAGER","role_description":"WAF - Application Manager","role_type":"staff","status":"y"},{"role_id":"4af988c5-bca0-11eb-adc9-76cc30216405","role_name":"WAF - Security Manager","role_key":"SECURITY_MANAGER","role_description":"WAF - Security Manager","role_type":"staff","status":"y"},{"role_id":"574fb9d3-bca0-11eb-adc9-76cc30216405","role_name":"WAF - System Manager","role_key":"SYSTEM_MANAGER","role_description":"WAF - System Manager","role_type":"staff","status":"y"}],"totalrecords":11},"message":{"success":"Role records found."},"status":"success"}
    

### Groups DeleteÂ¶

This API is used to delete a group.

**Method: POST**

> 
>     {{iam_service_url}}/groups/delete/8fac0758-637d-11ee-a6fe-6eda61441541
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Group deleted successfully."},"status":"success"}
    

### Projects Delete User / Remove users from projectÂ¶

This API is used to remove or delete user from project **Method: POST**

> 
>     {{iam_service_url}}/projects/remove_user
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
project_id | a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab | text  
user_id | 99715048-5c2e-11ee-9ab6-f689633a02b2 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"User removed from project successfully."},"status":"success"}
    

### Projects EditÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/edit/{{project_id}}
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":{"project_id":"ad4cafd0-636a-11ee-a6fe-6eda61441541","name":"Cloud Infra","community":null,"description":"this is new project for cloud infra development","status":"y","is_system":"n","created_at":"2023-10-05 16:03:52","updated_at":"2023-10-05 16:03:52"}},"message":{"success":"Project records found."},"status":"success"}
    

### Get User TagsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/list/getusertags
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
username | system | text  
entity | Users | text  
tagtypefilter | f | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [],
            "totalrecords": 0
        },
        "message": {
            "success": "Tags list"
        },
        "status": "success"
    }
    

### Groups Remove UserÂ¶

API to remove user from group

**Method: POST**

> 
>     {{iam_service_url}}/groups/remove_user
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
group_id | b4b883e6-637d-11ee-a6fe-6eda61441541 | text  
user_id | 8bfe633a-5031-11eb-befc-b6fb3c9bc32b | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"User removed from group successfully."},"status":"success"}
    

### Groups Add Update UsersÂ¶

This API is used to add or update group users

**Method: POST**

> 
>     {{iam_service_url}}/groups/update_users/b4b883e6-637d-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
users[] | 8bfe633a-5031-11eb-befc-b6fb3c9bc32b | text  
users[] | 158586ea-6302-11ec-86e4-02e53f249d7f | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Groups users updated successfully."},"status":"success"}
    

### Groups ChangestatusÂ¶

Changes a group's status from active to inactive, or vice versa.

**Method: POST**

> 
>     {{iam_service_url}}/groups/changestatus/8fac0758-637d-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
status | n | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"The group inactivated successfully ."},"status":"success"}
    

### Region UpdateÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions/update/
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
region_id | 7602aa02-6daf-11ee-84a2-460b2de42f91 | text  
region_name | Test1 | text  
region_description | demo | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"status":"success","message":{"success":"Region updated successfully."}}
    

### Projects Remove Group from projectÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/remove_group
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
project_id | a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab | text  
group_id | da52cd45-6d21-11ec-bb9c-02e53f249d7f | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Group removed from project successfully."},"status":"success"}
    

### Get Tag details (Edit Tag)Â¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/edit/68f4fb68-6761-11ee-a6fe-6eda61441541
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":{"id":"68f4fb68-6761-11ee-a6fe-6eda61441541","namespace":"","tag":"","value":"test","status":"y","is_default":"no","user_id":"7117a498-41c3-11ea-9e9a-0242ac110003","created_at":"2023-10-10 17:07:36","updated_at":"2023-10-10 17:07:36","tag_type":"f"}},"message":{"success":"Tag records found."},"status":"success"}
    

### Users Get ListÂ¶

**Method: POST**

> 
>     {{iam_service}}/users
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
searchkeyword | parth | text  
  
**Query Params**

Param | value  
---|---  
| null  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | BUJ3uvdyu2vKTeLAYFzV2Q21vfUGN14-YTEAl6fFQVA.VBBRrQTg-Jq5JKvIX6crf_XqEfbYcmWhxN2I0BzxRH7ZMYDAK0QhX_wLMRwWIZr_H1QJx85WN-2V3QznX8v_Cg | string  
  
**Response: 200**

Response example:
    
    
    {"data":{"records":[{"user_id":"99715048-5c2e-11ee-9ab6-f689633a02b2","username":"Demo","last_login":"2023-09-26 11:11:32","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-26 11:06:10","updated_at":"2023-09-26 11:11:32","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"y","user_detail_id":"997370da-5c2e-11ee-be15-f689633a02b2","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Demo","lastname":"Trial","email":"Demo.Trial@esds.co.in","contactno":null,"role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":false,"role_name":["Platform Admin"],"role_key":["ADMIN"]},{"user_id":"be10a342-5911-11ee-8b55-0afc2248b445","username":"appleclient","last_login":"2023-09-22 13:56:13","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-22 12:02:03","updated_at":"2023-09-22 13:56:13","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"n","user_detail_id":"be130074-5911-11ee-a463-0afc2248b445","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"appleclientfn","lastname":"appleclientln","email":"appleclient@esds.co.in","contactno":null,"role_id":"[\"8a3b14d2-5626-11ee-b7b9-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Tenant Owner"],"role_key":["OWNER"]},{"user_id":"a5394dce-5781-11ee-b664-aaa5a0e5818b","username":"ClientGOV","last_login":"2023-09-20 12:19:38","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-20 12:18:02","updated_at":"2023-09-20 12:19:38","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"n","user_detail_id":"a53b4d86-5781-11ee-9ee2-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"ClientGOVFN","lastname":"ClientGOVLN","email":"client-gov@esds.co.in","contactno":null,"role_id":"[\"8a3b14d2-5626-11ee-b7b9-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Tenant Owner"],"role_key":["OWNER"]},{"user_id":"2bdf3236-7a4e-11ea-9355-5e4736b560da","username":"cloudconsumer","last_login":"2023-09-18 18:53:10","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:10","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"82fedcb3-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Cloud","lastname":"Consumer","email":"cloudconsumer@enlightcloud.com","contactno":"0000000000","role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":"0000-00-00 00:00:00","department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Platform Admin"],"role_key":["ADMIN"]},{"user_id":"4b0f7831-7a4e-11ea-9355-5e4736b560da","username":"cloud.operator","last_login":"2023-09-18 18:53:10","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:10","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"8300ee7b-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Cloud","lastname":"Operator","email":"cloudoperator@enlightcloud.com","contactno":"0000000000","role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":"0000-00-00 00:00:00","department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Platform Admin"],"role_key":["ADMIN"]},{"user_id":"7117a498-41c3-11ea-9e9a-0242ac110003","username":"admin","last_login":"2023-10-05 14:24:00","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-18 18:53:10","updated_at":"2023-10-05 14:24:00","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":"","masteradmin":"y","user_detail_id":"82fc79f7-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Master","lastname":"Admin","email":"admin@enlightcloud.com","contactno":"0000000000","role_id":"[\"f1258982-41c4-11ea-9e9a-0242ac110003\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":"0000-00-00 00:00:00","department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":false},{"user_id":"85ebc130-99ec-11ec-ae50-8e3c7cfcb691","username":"system","last_login":"2023-09-18 18:53:18","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:18","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"87c0615f-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"System","lastname":"User","email":"emagic@esds.co.in","contactno":"0000000000","role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Platform Admin"],"role_key":["ADMIN"]},{"user_id":"b6c0cb78-5d33-11ee-b5f1-f689633a02b2","username":"tclemployee","last_login":"2023-09-27 18:16:23","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-27 18:15:18","updated_at":"2023-09-27 18:16:23","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"n","user_detail_id":"b6c55058-5d33-11ee-ba5f-f689633a02b2","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"tclfn","lastname":"tclln","email":"tclemployee@esds.co.in","contactno":null,"role_id":"[\"8a3b14d2-5626-11ee-b7b9-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["Tenant Owner"],"role_key":["OWNER"]},{"user_id":"0ef1cca1-bca4-11eb-adc9-76cc30216405","username":"wafappman","last_login":"2023-09-18 18:53:15","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:15","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"8681b3bd-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Waf","lastname":"appman","email":"wafappman@enlightcloud.com","contactno":"0000000000","role_id":"[\"40be8ebe-bca0-11eb-adc9-76cc30216405\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["WAF - Application Manager"],"role_key":["APPLICATION_MANAGER"]},{"user_id":"21f899a1-bca4-11eb-adc9-76cc30216405","username":"wafsecman","last_login":"2023-09-18 18:53:15","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:15","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"86845a79-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Waf","lastname":"secman","email":"wafsecman@enlightcloud.com","contactno":"0000000000","role_id":"[\"4af988c5-bca0-11eb-adc9-76cc30216405\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["WAF - Security Manager"],"role_key":["SECURITY_MANAGER"]},{"user_id":"3e667a2d-bca4-11eb-adc9-76cc30216405","username":"wafsysman","last_login":"2023-09-18 18:53:15","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:16","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"n","user_detail_id":"8686e3bd-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Waf","lastname":"sysman","email":"wafsysman@enlightcloud.com","contactno":"0000000000","role_id":"[\"574fb9d3-bca0-11eb-adc9-76cc30216405\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":true,"role_name":["WAF - System Manager"],"role_key":["SYSTEM_MANAGER"]},{"user_id":"ec496472-bca3-11eb-adc9-76cc30216405","username":"wafadmin","last_login":"2023-09-18 18:53:15","last_ip":"00.00.00.00","status":"y","created_at":"2023-09-18 18:53:15","updated_at":"2023-09-18 18:53:22","allowed_ip":"","allowed_subnets":"","masteradmin":"y","user_detail_id":"867ee2db-5626-11ee-9de4-aaa5a0e5818b","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Waf","lastname":"Admin","email":"wafadmin@enlightcloud.com","contactno":"0000000000","role_id":"[\"266b0ed0-bca0-11eb-adc9-76cc30216405\"]","user_type":"staff","client_type":"","theme":"XXXX","profile_photo":"","expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":8,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":false,"role_name":["WAF - Administrator"],"role_key":["ADMINISTRATOR"]}],"totalrecords":12},"message":{"success":"User records found."},"status":"success"}
    

### Get User ProjectsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_user_projects?module_key=ENLIGHT360
>     
> 
> **Query Params**

Param | value  
---|---  
module_key | ENLIGHT360  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Admin",
                    "community": null,
                    "description": "Admin"
                },
                {
                    "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Cloud Consumer",
                    "community": null,
                    "description": "Cloud Consumer"
                },
                {
                    "project_id": "a2d53879-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Cloud Operator",
                    "community": null,
                    "description": "Cloud Operator"
                },
                {
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "System",
                    "community": null,
                    "description": "System"
                },
                {
                    "project_id": "76ea63eb-5781-11ee-9de4-aaa5a0e5818b",
                    "name": "Demo-GOV",
                    "community": "GOV",
                    "description": "Demo-GOV"
                },
                {
                    "project_id": "43efee69-61cb-11ee-a6fe-6eda61441541",
                    "name": "BA",
                    "community": "GOV",
                    "description": "BA project"
                },
                {
                    "project_id": "a9b8f57c-636c-11ee-a6fe-6eda61441541",
                    "name": "Cloud Infra",
                    "community": null,
                    "description": "this is new project for cloud infra development"
                }
            ],
            "totalrecords": 9
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Region DeleteÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions/update/
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
region_id | 7602aa02-6daf-11ee-84a2-460b2de42f91 | text  
action | delete | text  
  
**Query Params**

Param | value  
---|---  
region_id | 7602aa02-6daf-11ee-84a2-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"status":"success","message":{"success":"Region deleted successfully."}}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Set Active Project for Currently Logged-In User inÂ¶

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
  
â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Projects Remove User Module RoleÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/remove_user_module
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
id | 2f9313d4-5c2f-11ee-af33-f689633a02b2 | text  
user_project_id | 2f8f50d0-5c2f-11ee-af33-f689633a02b2 | text  
module_id | 7c2fc9b7-41b2-11ea-9e9a-0242ac110003 | text  
role_id | 8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Module removed from project successfully."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Users StoreÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/users/add
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_tags | test | text  
role_id | 2ccc92d8-5920-11ee-a6a2-460b2de42f91 | text  
manager_id | 7117a498-41c3-11ea-9e9a-0242ac110003 | text  
username | raniTR | text  
email | RaniTR2@gmail.com | text  
firstname | Rani | text  
lastname | TR | text  
password | U3VwcDBydCRFU0RT | text  
password_confirmation | U3VwcDBydCRFU0RT | text  
designation_id | 6b21d406-4cab-11ea-8db0-c281e8a6eb02 | text  
user_type |  | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"insert_id":"b4b8fa10-6361-11ee-ba90-6eda61441541"},"message":{"success":"User created successfully, Please assign a project to the user."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### User DeleteÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/suspenduser
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
userid | 51d63562-6dbf-11ee-96a8-460b2de42f91 | text  
status | s | text  
  
**Query Params**

Param | value  
---|---  
user_id | 51d63562-6dbf-11ee-96a8-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"status":"success","message":{"success":"User suspended  successfully."},"data":null}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Tag : Delete TagÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/delete/{{id}}
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Tag deleted successfully."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Get Users DetailÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/users/?user_id=99715048-5c2e-11ee-9ab6-f689633a02b2
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
searchkeyword | parth | text  
  
**Query Params**

Param | value  
---|---  
user_id | 99715048-5c2e-11ee-9ab6-f689633a02b2  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"records":[{"user_id":"99715048-5c2e-11ee-9ab6-f689633a02b2","username":"Demo","last_login":"2023-09-26 11:11:32","last_ip":"10.32.0.1","status":"y","created_at":"2023-09-26 11:06:10","updated_at":"2023-09-26 11:11:32","allowed_ip":"[\"10.32.0.1\"]","allowed_subnets":null,"masteradmin":"y","user_detail_id":"997370da-5c2e-11ee-be15-f689633a02b2","parent_id":"7117a498-41c3-11ea-9e9a-0242ac110003","firstname":"Demo","lastname":"Trial","email":"Demo.Trial@esds.co.in","contactno":null,"role_id":"[\"8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b\"]","user_type":"client","client_type":"client_admin","theme":null,"profile_photo":null,"expiry_date":null,"department_id":null,"designation_id":"6b21d406-4cab-11ea-8db0-c281e8a6eb02","organization_id":null,"acc_expiry_option":"n","mgrfirstname":"Master","mgrlastname":"Admin","client_id":"","password_length":16,"department_name":null,"entity_ids":null,"designation_name":"Manager","organization_name":null,"reactive":false,"delete":false,"suspend":false,"role_name":["Platform Admin"],"role_key":["ADMIN"]}],"totalrecords":1},"message":{"success":"User records found."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Project Change StatusÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/changestatus/{{project_id}}
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
status | n | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"The Project inactivated successfully ."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Projects StoreÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/store
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | Cloud Infra11 | text  
description | this is new project for cloud infra development | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"message":{"success":"Project created successfully."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Dashboard Get User ModulesÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/dashboard/get_user_modules
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 2d5ed208-7aa4-11ec-bfa1-02e53f249d7f | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":[{"module_id":"7c2fc9b7-41b2-11ea-9e9a-0242ac110003","module_uuid":"7c2fc9b7-41b2-11ea-9e9a-0242ac110003","module_name":"Monitoring","module_key":"EMAGIC","module_url":"https:\/\/10.10.23.35\/monitoring","module_login_url":"https:\/\/10.10.23.35\/monitoring\/index.php\/domainaccess\/manage\/callbacks?module_key=EMAGIC","module_logout_url":"https:\/\/10.10.23.35\/monitoring\/index.php\/domainaccess\/manage\/post_logout","module_description":"Health Check Monitoring","status":"y","modules_links":[{"id":12,"linkname":"Bare Metal Server","module_key":"EMAGIC","link":"https:\/\/10.10.23.35\/monitoring\/index.php\/monitor\/manage\/listdevices\/","status":"y","created_at":"2023-09-18 18:53:16","updated_at":"2023-09-20 10:59:38"},{"id":14,"linkname":"Monitoring","module_key":"EMAGIC","link":"https:\/\/10.10.23.35\/monitoring\/index.php","status":"y","created_at":"2023-09-18 18:53:16","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"8741b920-5626-11ee-962a-aaa5a0e5818b","module_uuid":"8741b920-5626-11ee-962a-aaa5a0e5818b","module_name":"Cloud","module_key":"ENLIGHT360","module_url":"https:\/\/10.10.23.35\/cloud","module_login_url":"https:\/\/10.10.23.35\/cloud\/index.php\/domainaccess\/manage\/callbacks?module_key=ENLIGHT360","module_logout_url":"https:\/\/10.10.23.35\/cloud\/index.php\/domainaccess\/manage\/post_logout","module_description":"Provision And Manage Compute Instances","status":"y","modules_links":[{"id":15,"linkname":"Overview","module_key":"ENLIGHT360","link":"https:\/\/10.10.23.35\/cloud\/index.php\/v2\/overview\/listing","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"},{"id":16,"linkname":"Virtual Machines","module_key":"ENLIGHT360","link":"https:\/\/10.10.23.35\/cloud\/index.php\/v2\/vm\/listing","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"874c4aa2-5626-11ee-ba2e-aaa5a0e5818b","module_uuid":"874c4aa2-5626-11ee-ba2e-aaa5a0e5818b","module_name":"IPAM","module_key":"IPAM","module_url":"https:\/\/10.10.23.35\/ipam","module_login_url":"https:\/\/10.10.23.35\/ipam\/callbacks?module_key=IPAM","module_logout_url":"https:\/\/10.10.23.35\/ipam\/post_logout","module_description":"Centralized IP Visibility And Control","status":"y","modules_links":[{"id":19,"linkname":"Networks","module_key":"IPAM","link":"https:\/\/10.10.23.35\/ipam\/","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"87495342-5626-11ee-bc93-aaa5a0e5818b","module_uuid":"87495342-5626-11ee-bc93-aaa5a0e5818b","module_name":"Quota","module_key":"QUOTA","module_url":"https:\/\/10.10.23.35\/quota","module_login_url":"https:\/\/10.10.23.35\/quota\/callbacks?module_key=QUOTA","module_logout_url":"https:\/\/10.10.23.35\/quota\/post_logout","module_description":"Control Usage And Availability Of Resources","status":"y","modules_links":[{"id":17,"linkname":"Usage","module_key":"QUOTA","link":"https:\/\/10.10.23.35\/quota\/quota-usage","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"},{"id":18,"linkname":"Quota","module_key":"QUOTA","link":"https:\/\/10.10.23.35\/quota\/view-quota","status":"y","created_at":"2023-09-18 18:53:17","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"ea361d10-5ec9-11ea-873f-0242ac110002","module_uuid":"ea361d10-5ec9-11ea-873f-0242ac110002","module_name":"SIEM","module_key":"LOGMON","module_url":"https:\/\/10.10.23.35\/logmon","module_login_url":"https:\/\/10.10.23.35\/logmon\/callbacks?module_key=LOGMON","module_logout_url":"https:\/\/10.10.23.35\/logmon\/post_logout","module_description":"Security Information And Event Management","status":"y","modules_links":[{"id":5,"linkname":"SIEM Dashboard","module_key":"LOGMON","link":"https:\/\/10.10.23.35\/logmon\/","status":"y","created_at":"2023-09-18 18:53:06","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"a159c9e4-41b3-11ea-9e9a-0242ac110003","module_uuid":"a159c9e4-41b3-11ea-9e9a-0242ac110003","module_name":"Billing","module_key":"BILLING","module_url":"https:\/\/10.10.23.35\/billing","module_login_url":"https:\/\/10.10.23.35\/billing\/callbacks?module_key=BILLING","module_logout_url":"https:\/\/10.10.23.35\/billing\/post_logout","module_description":"Account Management","status":"y","modules_links":[{"id":2,"linkname":"Billing Dashboard","module_key":"BILLING","link":"https:\/\/10.10.23.35\/billing\/","status":"y","created_at":"2023-09-18 18:53:06","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"85b12712-5626-11ee-93d2-aaa5a0e5818b","module_uuid":"85b12712-5626-11ee-93d2-aaa5a0e5818b","module_name":"Reports","module_key":"REPORTS","module_url":"https:\/\/10.10.23.35\/reports","module_login_url":"https:\/\/10.10.23.35\/reports\/callbacks?module_key=REPORTS","module_logout_url":"https:\/\/10.10.23.35\/reports\/post_logout","module_description":"Reporting And Scheduling","status":"y","modules_links":[{"id":8,"linkname":"Favourite Reports","module_key":"REPORTS","link":"https:\/\/10.10.23.35\/reports\/favreport","status":"y","created_at":"2023-09-18 18:53:14","updated_at":"2023-09-20 10:59:38"},{"id":9,"linkname":"Reports Dashboard","module_key":"REPORTS","link":"https:\/\/10.10.23.35\/reports\/","status":"y","created_at":"2023-09-18 18:53:14","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"7ea7fd50-585c-11ee-9b23-0afc2248b445","module_uuid":"7ea7fd50-585c-11ee-9b23-0afc2248b445","module_name":"Application","module_key":"APPMON","module_url":null,"module_login_url":"https:\/\/10.10.23.35\/apm\/callbacks?module_key=APPMON","module_logout_url":"https:\/\/10.10.23.35\/apm\/post_logout","module_description":"Application Monitoring","status":"y","modules_links":[{"id":26,"linkname":"Application Host","module_key":"APPMON","link":"https:\/\/10.10.23.35\/apm\/apphost","status":"y","created_at":"2023-09-21 14:25:51","updated_at":"2023-09-21 14:25:51"}]},{"module_id":"8b288e56-5626-11ee-ad6e-aaa5a0e5818b","module_uuid":"8b288e56-5626-11ee-ad6e-aaa5a0e5818b","module_name":"URLs","module_key":"URLMON","module_url":"https:\/\/10.10.23.35\/urlmon","module_login_url":"https:\/\/10.10.23.35\/urlmon\/callbacks?module_key=URLMON","module_logout_url":"https:\/\/10.10.23.35\/urlmon\/post_logout","module_description":"URL Monitoring","status":"y","modules_links":[{"id":21,"linkname":"URL Dashboard","module_key":"URLMON","link":"https:\/\/10.10.23.35\/urlmon\/dashboard\/monitoring","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"},{"id":22,"linkname":"Manage URLs","module_key":"URLMON","link":"https:\/\/10.10.23.35\/urlmon\/url-list","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"8b2c7962-5626-11ee-8514-aaa5a0e5818b","module_uuid":"8b2c7962-5626-11ee-8514-aaa5a0e5818b","module_name":"Helpdesk","module_key":"HELPDESK","module_url":"https:\/\/10.10.23.35\/helpdesk","module_login_url":"https:\/\/10.10.23.35\/helpdesk\/callbacks?module_key=HELPDESK","module_logout_url":"https:\/\/10.10.23.35\/helpdesk\/post_logout","module_description":"Helpdesk Ticketing App","status":"y","modules_links":[{"id":23,"linkname":"Tickets","module_key":"HELPDESK","link":"https:\/\/10.10.23.35\/helpdesk\/tickets","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"},{"id":24,"linkname":"Submit Ticket","module_key":"HELPDESK","link":"https:\/\/10.10.23.35\/helpdesk\/ticketsubmit","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"8bdc8faa-5626-11ee-b39b-aaa5a0e5818b","module_uuid":"8bdc8faa-5626-11ee-b39b-aaa5a0e5818b","module_name":"AD as a Service","module_key":"ADAAS","module_url":"https:\/\/10.10.23.35\/ad-aas","module_login_url":"https:\/\/10.10.23.35\/ad-aas\/callbacks?module_key=ADAAS","module_logout_url":"https:\/\/10.10.23.35\/ad-aas\/post_logout","module_description":"AD as a Service","status":"y","modules_links":[{"id":25,"linkname":"Directory List","module_key":"ADAAS","link":"https:\/\/10.10.23.35\/ad-aas\/dashboard","status":"y","created_at":"2023-09-18 18:53:25","updated_at":"2023-09-20 10:59:38"}]},{"module_id":"b70c30da-78d1-11ea-9a10-0242ac110003","module_uuid":"b70c30da-78d1-11ea-9a10-0242ac110003","module_name":"Agent Base Monitoring","module_key":"AGENT_BASE","module_url":"https:\/\/10.10.23.35\/abm","module_login_url":"https:\/\/10.10.23.35\/abm\/callbacks?module_key=AGENT_BASE","module_logout_url":"https:\/\/10.10.23.35\/abm\/post_logout","module_description":"Server agent for collecting and reporting metrics","status":"y","modules_links":[{"id":6,"linkname":"Dashboard","module_key":"AGENT_BASE","link":"https:\/\/10.10.23.35\/abm\/","status":"y","created_at":"2023-09-18 18:53:06","updated_at":"2023-09-20 10:59:38"},{"id":20,"linkname":"Manage Agents","module_key":"AGENT_BASE","link":"https:\/\/10.10.23.35\/abm\/agents","status":"y","created_at":"2023-09-18 18:53:23","updated_at":"2023-09-20 10:59:38"}]}],"message":{"success":"Dashboard records found."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Region StoreÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions/add/
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
region_name | TestDemo1 | text  
region_description | This is test | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":{"insert_id":"e651401a-6e46-11ee-92cb-460b2de42f91"},"message":{"success":"Region created successfully."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Get User Details from EmailÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_user_details
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
email | admin@enlightcloud.com | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
            "username": "admin",
            "email": "admin@enlightcloud.com"
        },
        "message": {
            "success": "User details."
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Users Get Assigned ProjectÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/users/get_projects?user_id=2bdf3236-7a4e-11ea-9355-5e4736b560da
>     
> 
> **Query Params**

Param | value  
---|---  
user_id | 2bdf3236-7a4e-11ea-9355-5e4736b560da  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Cloud Consumer",
                    "community": null,
                    "description": "Cloud Consumer",
                    "project_users": [
                        {
                            "id": "8abf45ed-5626-11ee-9de4-aaa5a0e5818b",
                            "user_id": "2bdf3236-7a4e-11ea-9355-5e4736b560da",
                            "group_id": null,
                            "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                            "user_modules": [
                                {
                                    "id": "8ac30ac4-5626-11ee-9de4-aaa5a0e5818b",
                                    "user_project_id": "8abf45ed-5626-11ee-9de4-aaa5a0e5818b",
                                    "module_id": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                                    "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                    "module_details": {
                                        "module_uuid": "8741b920-5626-11ee-962a-aaa5a0e5818b",
                                        "module_name": "Cloud",
                                        "module_key": "ENLIGHT360"
                                    },
                                    "role_details": {
                                        "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                },
                                {
                                    "id": "8ac6632d-5626-11ee-9de4-aaa5a0e5818b",
                                    "user_project_id": "8abf45ed-5626-11ee-9de4-aaa5a0e5818b",
                                    "module_id": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                                    "role_id": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                    "module_details": {
                                        "module_uuid": "7c2fc9b7-41b2-11ea-9e9a-0242ac110003",
                                        "module_name": "Monitoring",
                                        "module_key": "EMAGIC"
                                    },
                                    "role_details": {
                                        "role_uuid": "8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b",
                                        "role_name": "Platform Admin",
                                        "role_key": "ADMIN"
                                    }
                                }
                            ]
                        }
                    ]
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Tag : Changes status (Active|Inactive)Â¶

**Method: POST**

> 
>     {{iam_service_url}}/tags/changestatus/b7afb1f1-6765-11ee-a6fe-6eda61441541
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
status | n | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"The Tag inactivated successfully ."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Project Users : Get User GroupsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/groups/get_user_groups
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 0fefdf16-4ce4-11ec-8ab5-923c278ad824 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [],
            "totalrecords": 0
        },
        "message": {
            "success": "Groups list"
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Users Get Assigned ProjectsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_user_projects/?user_id=2bdf3236-7a4e-11ea-9355-5e4736b560da
>     
> 
> **Query Params**

Param | value  
---|---  
user_id | 2bdf3236-7a4e-11ea-9355-5e4736b560da  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | UsFdiIIgmVV1LQg5dq_G0NcGrTPt3_UWjfHd33ZLztg.ErwExLt3-NOSzRjMwOx1XPuk1EPSjvj3RiZXoW82eInr55t53iCkw5GmsQmzXYrlztbSD-7MvweqD6_P9zdT-A | string  
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Cloud Consumer",
                    "community": null,
                    "description": "Cloud Consumer",
                    "project_users": [
                        {
                            "id": "8abf45ed-5626-11ee-9de4-aaa5a0e5818b",
                            "user_id": "2bdf3236-7a4e-11ea-9355-5e4736b560da",
                            "group_id": null,
                            "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                            "user_modules": []
                        }
                    ]
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Get Projects Details By Project NameÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/get_projects_details
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
project_name | system | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
            "name": "System",
            "community": null,
            "description": "System",
            "status": "y",
            "is_system": "y",
            "created_at": "2023-09-18 18:53:18",
            "updated_at": "2023-09-18 18:53:18"
        },
        "message": {
            "success": "Project Details."
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Region ListÂ¶

**Method: POST**

> 
>     {{iam_auth_service}}/regions
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                    "region_name": "Default Region",
                    "region_description": "Default Region",
                    "status": "y"
                },
                {
                    "region_id": "7602aa02-6daf-11ee-84a2-460b2de42f91",
                    "region_name": "dfdf",
                    "region_description": "dfdfd",
                    "status": "y"
                },
                {
                    "region_id": "e651401a-6e46-11ee-92cb-460b2de42f91",
                    "region_name": "TestDemo1",
                    "region_description": "This is test",
                    "status": "y"
                }
            ],
            "totalrecords": 3
        },
        "message": {
            "success": "Region get successfully"
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Projects Remove Group ModuleÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/remove_group_module
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
id | 2fa1b051-5c2f-11ee-af33-f689633a02b2 | text  
user_project_id | 2f8f50d0-5c2f-11ee-af33-f689633a02b2 | text  
module_id | 8741b920-5626-11ee-962a-aaa5a0e5818b | text  
role_id | 8a32c4e4-5626-11ee-9ba0-aaa5a0e5818b | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Group module removed from project successfully."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Projects Add / Update GroupsÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/update_groups/a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
groups[] | da52cd45-6d21-11ec-bb9c-02e53f249d7f | text  
modules[] | 9ab73a0f-41b0-11ea-9e9a-0242ac110003 | text  
modules[] | ea361d10-5ec9-11ea-873f-0242ac110002 | text  
role | 5bba0c2c-8ddd-11ea-86ec-fad31af52385 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Groups updated successfully."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### User SuspendÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/suspenduser
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
userid | 51d63562-6dbf-11ee-96a8-460b2de42f91 | text  
status | s | text  
  
**Query Params**

Param | value  
---|---  
user_id | 51d63562-6dbf-11ee-96a8-460b2de42f91  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"status":"success","message":{"success":"User suspended  successfully."},"data":null}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Groups StoreÂ¶

This API creates or stores a new group. 

**Method: POST**

> 
>     {{iam_service_url}}/groups/store
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | PHP Dev test | text  
description | PHP developer group | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"message":{"success":"Group created successfully."},"status":"success"}
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Region ListÂ¶

Get Region list

**Method: POST**

> 
>     {{iam_service_url}}/regions
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                    "region_name": "Default Region",
                    "region_description": "Default Region",
                    "status": "y"
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Region get successfully"
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Set User Module Projects To RedisÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/set_user_module_projects_to_redis
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
module_key | ENLIGHT360 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": null,
        "message": {
            "success": "Module projects set successfully to redis."
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Projects ListÂ¶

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
                    "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Admin",
                    "community": null,
                    "description": "Admin",
                    "status": "y",
                    "is_system": "y",
                    "created_at": "2023-09-18 18:53:18",
                    "updated_at": "2023-09-18 18:53:18"
                },
                {
                    "project_id": "a2d141c3-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Cloud Consumer",
                    "community": null,
                    "description": "Cloud Consumer",
                    "status": "y",
                    "is_system": "y",
                    "created_at": "2023-09-18 18:53:18",
                    "updated_at": "2023-09-18 18:53:18"
                },
                {
                    "project_id": "a2d53879-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "Cloud Operator",
                    "community": null,
                    "description": "Cloud Operator",
                    "status": "y",
                    "is_system": "y",
                    "created_at": "2023-09-18 18:53:18",
                    "updated_at": "2023-09-18 18:53:18"
                },
                {
                    "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                    "name": "System",
                    "community": null,
                    "description": "System",
                    "status": "y",
                    "is_system": "y",
                    "created_at": "2023-09-18 18:53:18",
                    "updated_at": "2023-09-18 18:53:18"
                },
                {
                    "project_id": "76ea63eb-5781-11ee-9de4-aaa5a0e5818b",
                    "name": "Client-ENT",
                    "community": "ENT",
                    "description": "Client-ENT",
                    "status": "y",
                    "is_system": "n",
                    "created_at": "2023-09-20 12:16:45",
                    "updated_at": "2023-09-20 12:16:45"
                },
                {
                    "project_id": "43efee69-61cb-11ee-a6fe-6eda61441541",
                    "name": "BA",
                    "community": "ENT",
                    "description": "BA project",
                    "status": "y",
                    "is_system": "n",
                    "created_at": "2023-10-03 14:30:14",
                    "updated_at": "2023-10-03 14:30:14"
                }
            ],
            "totalrecords": 8
        },
        "message": {
            "success": "Projects list"
        },
        "status": "success"
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Projects DeleteÂ¶

**Method: POST**

> 
>     {{iam_service_url}}/projects/delete/{{project_id}}
>     
> 
> **ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {"data":null,"message":{"success":"Project deleted successfully."},"status":"success"}
    

### Project : Get Users Projects ListÂ¶

**Method: POST**

> 
>     http://<your-api-endpoint>/get_user_projects
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
offset | 0 | text  
limit | 1 | text  
searchkeyword | project | text  
module_key | ENLIGHT360 | text  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "data": {
            "records": [
                {
                    "id": "277ac48c-7374-11ec-bb9c-02e53f249d7f",
                    "project_id": "0d232ab7-7374-11ec-bb9c-02e53f249d7f",
                    "user_modules": [
                        {
                            "user_project_id": "277ac48c-7374-11ec-bb9c-02e53f249d7f",
                            "module_id": "ea361d10-5ec9-11ea-873f-0242ac110002",
                            "role_id": "43b4ad3a-8ddd-11ea-aa48-fad31af52385",
                            "module_details": {
                                "module_uuid": "ea361d10-5ec9-11ea-873f-0242ac110002",
                                "module_name": "SIEM",
                                "module_key": "LOGMON"
                            },
                            "role_details": {
                                "role_uuid": "43b4ad3a-8ddd-11ea-aa48-fad31af52385",
                                "role_name": "Cloud Admin",
                                "role_key": "CLOUD_ADMIN"
                            }
                        }
                    ],
                    "project_details": {
                        "project_id": "0d232ab7-7374-11ec-bb9c-02e53f249d7f",
                        "name": "Test Trial",
                        "description": "Test Trial"
                    }
                }
            ],
            "totalrecords": 1
        },
        "message": {
            "success": "Project groups list"
        },
        "status": "success"
    }
    
