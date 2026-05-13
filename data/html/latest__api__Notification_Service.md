---
source_url: "https://docs.enlightcloud.com/latest/api/Notification_Service/"
title: "Project: Notification ServiceÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:24.937378+00:00"
---

# Project: Notification ServiceÂ¶

### Get ConfigurationÂ¶

**Method: GET**

> 
>     {{ notification_service }}/configure_checks/652abf17-d3c7-11ef-8783-8ac37624cd06?entity_type=vm
>     
> 
> **Query Params**

Param | value  
---|---  
entity_uuid | 652abf17-d3c7-11ef-8783-8ac37624cd06  
type | Basic  
module_key | ENLIGHT360  
entity_type | vm  
  
**ð Authentication API Key**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Master get Successfully",
        "data": {
            "configuration": [
                {
                    "id": "d354f82d-612f-48d3-adef-ede13bb84982",
                    "title": "License Expiry",
                    "key": "license_expiry",
                    "unit": "",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "da458af5-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "CPU Percentage ",
                    "key": "adv-cpu-perc",
                    "unit": "%",
                    "type": "Insight",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "da46a43f-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "Memory Usage",
                    "key": "adv-mem-usage",
                    "unit": "%",
                    "type": "Insight",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "fa458af5-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "CPU Percentage",
                    "key": "cpu-perc",
                    "unit": "%",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "fa46a43f-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "Memory Usage",
                    "key": "mem-usage",
                    "unit": "%",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "fa479ca9-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "Available Memory  ",
                    "key": "mem-available",
                    "unit": "GB",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "fa4856a1-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "Network In Total",
                    "key": "nw-in-total",
                    "unit": "GB",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "fa4a3e25-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "Network Out Total",
                    "key": "nw-out-total",
                    "unit": "GB",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "fa4b81fb-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "Disk Read Bytes",
                    "key": "disk-read-total",
                    "unit": "GB",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "fa4c120d-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "Disk Write Bytes",
                    "key": "disk-write-total",
                    "unit": "GB",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "fa4cba92-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "throughtput(Avg)",
                    "key": "throughtput",
                    "unit": "",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                },
                {
                    "id": "fa4d2d1c-7baf-11ed-b6bd-ee4291ab17db",
                    "title": "VM Availability",
                    "key": "uptime-avg",
                    "unit": "%",
                    "type": "Basic",
                    "configuration": "",
                    "interval": "",
                    "offset": "",
                    "initial_alert_time": "",
                    "repeated_alert_time": "",
                    "endpointid": "",
                    "email": "",
                    "check_status": ""
                }
            ]
        }
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Get Configuration ListÂ¶

**Method: GET**

> 
>     {{ notification_service }}/checksconfig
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
        "message": "Checks Config get successfully",
        "data": [
            {
                "id": "2e771df5-c351-4a38-a71f-dae17649d4d4",
                "checks_id": "7e9e9827-0d0b-4218-9d0d-48ed2246baa3",
                "key": "cpu-perc",
                "query": "from(bucket: \"monitoring-bucket\") Â  |> range(start...",
                "config": null
            },
            {
                "id": "fa5821ea-c4a8-4273-bbc8-7f08370997be",
                "checks_id": "bb41cea4-6c72-47a5-baee-6a14a4b4a038",
                "key": "",
                "query": null,
                "config": null
            }
        ]
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Create ConfigurationÂ¶

**Method: POST**

> 
>     {{ notification_service }}/checksconfig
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
        "message": "ChecksConfig added successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "ChecksConfig added successfully."
    }
    

â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â â

### Update ConfigurationÂ¶

**Method: PUT**

> 
>     {{ notification_service }}/checksconfig/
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
        "message": "ChecksConfig updated successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "ChecksConfig updated successfully."
    }
    

### Delete ConfigurationÂ¶

**Method: DELETE**

> 
>     {{ notification_service }}/checksconfig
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
        "message": " ChecksConfig deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": " ChecksConfig deleted successfully."
    }
    

### Get Status ListÂ¶

**Method: GET**

> 
>     {{ notification_service }}/checksstatus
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
        "message": "Checks Status get successfully",
        "data": [
            {
                "id": "3d610ec6-fee9-448e-aaa9-759240127a3f",
                "check_id": "lopk",
                "lastrunstatus": "fail",
                "status": "error",
                "lastCompleted": "2022-12-05T12:08:04Z",
                "nextshceduled": null
            },
            {
                "id": "61981bc9-806c-4e91-9fba-c1e63df6ff40",
                "check_id": "gtdewsf",
                "lastrunstatus": "fail",
                "status": "error",
                "lastCompleted": "2022-12-05T12:28:01Z",
                "nextshceduled": null
            },
            {
                "id": "6c6e8f30-d6f6-4707-be60-aad2034797d5",
                "check_id": "test-gytrf-sred",
                "lastrunstatus": "success",
                "status": "error",
                "lastCompleted": "2022-12-05T12:30:26Z",
                "nextshceduled": null
            },
            {
                "id": "ae11b196-69fb-4cab-9004-08ddb2f920b8",
                "check_id": "hujtf-hyresd",
                "lastrunstatus": "fail",
                "status": "error",
                "lastCompleted": "2022-12-05T12:11:16Z",
                "nextshceduled": null
            }
        ]
    }
    

### Create StatusÂ¶

**Method: POST**

> 
>     {{ notification_service }}/checksstatus
>     
> 
> **Body (** raw**)**
    
    
    {
        "check_id":"hujtf-ftgy",
        "lastrunstatus":"fail"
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
        "message": "Checks Status added successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Status added successfully."
    }
    

### Update StatusÂ¶

**Method: PUT**

> 
>     {{ notification_service }}/checksstatus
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
        "message": "Checks Status updated successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Status updated successfully."
    }
    

### Delete StatusÂ¶

**Method: DELETE**

> 
>     {{ notification_service }}/checksstatus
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
        "message": " Checks Status deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": " Checks Status deleted successfully."
    }
    

### Get Check ListÂ¶

**Method: GET**

> 
>     {{ notification_service }}/checks
>     
> 
> **Query Params**

Param | value  
---|---  
entity_id |   
status | active  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks get successfully",
        "data": [
            {
                "id": "bb41cea4-6c72-47a5-baee-6a14a4b4a038",
                "entity_id": "912",
                "userid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "Test",
                "type": "query",
                "dbtype": "influxdb",
                "checktype": "threshold",
                "interval": "5",
                "offset": "5",
                "entity_type": "test",
                "status": "active",
                "last_updated": "2022-12-15T05:35:35Z",
                "date": "2022-12-15T05:35:35Z",
                "checksconfig__query": null,
                "checksconfig__config": null,
                "checksstatus__lastrunstatus": "fail"
            },
            {
                "id": "7e9e9827-0d0b-4218-9d0d-48ed2246baa3",
                "entity_id": "912",
                "userid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "Test002",
                "type": "query",
                "dbtype": "influxdb",
                "checktype": "threshold",
                "interval": "5",
                "offset": "5",
                "entity_type": "test",
                "status": "active",
                "last_updated": "2022-12-15T08:02:28Z",
                "date": "2022-12-15T08:02:28Z",
                "checksconfig__query": "from(bucket: \"monitoring-bucket\") Â  |> range(start...",
                "checksconfig__config": null,
                "checksstatus__lastrunstatus": "fail"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks get successfully",
        "data": [
            {
                "id": "54db2d94-f3df-4374-8070-0567b8d86007",
                "entity_id": "11641a5a-7aa2-11ed-8e2d-62a619c2acce",
                "userid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "Test001",
                "type": "query",
                "dbtype": "influxdb",
                "checktype": "threshold",
                "interval": "5m",
                "offset": "0s",
                "entity_type": "license",
                "status": "active",
                "last_updated": "2023-07-05T12:31:13",
                "date": "2023-07-05T12:31:13",
                "checksconfig__query": "from(bucket: \"monitoring-bucket\")|> range(start: -${starttime}, stop: ${stoptime})|> filter(fn: (r) => r._measurement == \"memory_usage\" and r._field =~ /memory_/ and r._value != 0) |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\")|> pivot(rowKey:[\"_time\"], columnKey: [\"_field\"], valueColumn: \"_value\") |> map(fn: (r) => ({_time: r._time,_measurement: r._measurement,_field: \"used_percent\",_value: float(v: r.memory_used) / float(v: r.memory_allocated) * 100.0}),) |> last()",
                "checksconfig__config": "{\"thresholds\": [{\"type\": \"greater\", \"value\": 100, \"level\": \"INFO\"}, {\"type\": \"lesser\", \"value\": 100, \"level\": \"CRIT\"}]}",
                "checksstatus__lastrunstatus": "success"
            },
            {
                "id": "0d08d0c5-d233-4e28-ac48-654b750fc59b",
                "entity_id": "11641a5a-7aa2-11ed-8e2d-62a619c2acce",
                "userid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "Test001",
                "type": "query",
                "dbtype": "influxdb",
                "checktype": "threshold",
                "interval": "5m",
                "offset": "0s",
                "entity_type": "license",
                "status": "active",
                "last_updated": "2023-07-05T12:31:13",
                "date": "2023-07-05T12:31:13",
                "checksconfig__query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn:(r)=>r[\"_measurement\"]==\"cpu_usage\")|> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> filter(fn:(r)=>r[\"_field\"]==\"cpu_usage_perc\")|> last()",
                "checksconfig__config": "{\"thresholds\": [{\"type\": \"greater\", \"value\": 100, \"level\": \"INFO\"}, {\"type\": \"lesser\", \"value\": 100, \"level\": \"CRIT\"}]}",
                "checksstatus__lastrunstatus": "success"
            }
        ]
    }
    

### Create Check ListÂ¶

**Method: POST**

> 
>     {{ notification_service }}/checks
>     
> 
> **Body (** raw**)**
    
    
    {
        "entity_id": "652abf17-d3c7-11ef-8783-8ac37624cd06",
        "entity_type": "vm",
        "endpointid": "",
        "email": "test@gmail.com",
        "initial_alert_time": "1d",
        "repeated_alert_time": "1d",
        "type": "   ",
        "configuration": [
            {
                "interval": "5m",
                "offset": "0s",
                "key": "mem-usage",
                "config": {
                    "thresholds": [
                        {
                            "type": "greater",
                            "value": 100,
                            "level": "INFO"
                        },
                        {
                            "type": "lesser",
                            "value": 100,
                            "level": "CRIT"
                        }
                    ]
                }
            },
            {
                "interval": "5m",
                "offset": "0s",
                "key": "cpu-perc",
                "config": {
                    "thresholds": [
                        {
                            "type": "greater",
                            "value": 100,
                            "level": "INFO"
                        },
                        {
                            "type": "lesser",
                            "value": 100,
                            "level": "CRIT"
                        }
                    ]
                }
            }
        ]   
    }
    

**Query Params**

Param | value  
---|---  
name | abc  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks added successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Monitoring configurations updated successfully."
    }
    

### Delete VMÂ¶

**Method: DELETE**

> 
>     {{ notification_service }}/vmdelete/11641a5a-7aa2-11ed-8e2d-62a619c2acce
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
        "data": "11641a5a-7aa2-11ed-8e2d-62a619c2acce",
        "message": "Entity ID Data deleted successfully."
    }
    

### Check Delete StatusÂ¶

**Method: DELETE**

> 
>     {{ notification_service }}/checks/76e3399e-142d-469b-9568-40b615989fda
>     
> 
> **ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Get Notification Rule By Checking IdÂ¶

**Method: GET**

> 
>     {{ notification_service }}/notifyrule/c23741d5-efa6-4351-b32c-7bafd8acb439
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
        "message": "Notification rule fetch successfully.",
        "data": [
            {
                "id": "07d0d7ee-059d-4241-9cb2-7e6c6d123324",
                "checks_id": "2d408971-5cc6-4b93-8bfd-cc304234f830",
                "email": ".chaudhari@esds.co.in",
                "endpointid": "7c16d965-580c-4f82-8c24-0ba6b495b0a7",
                "initial_alert_time": "15m",
                "repeated_alert_time": "30m",
                "next_alert_time": null,
                "description": "",
                "status": "active",
                "updated_date": "2022-12-21T07:42:28",
                "date": "2022-12-21T07:42:28"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Notification rule fetch successfully.",
        "data": [
            {
                "id": "07d0d7ee-059d-4241-9cb2-7e6c6d123324",
                "checks_id": "2d408971-5cc6-4b93-8bfd-cc304234f830",
                "email": "demo.ent@esds.co.in",
                "endpointid": "7c16d965-580c-4f82-8c24-0ba6b495b0a7",
                "initial_alert_time": "15m",
                "repeated_alert_time": "30m",
                "next_alert_time": null,
                "description": "",
                "status": "active",
                "updated_date": "2022-12-21T07:42:28",
                "date": "2022-12-21T07:42:28"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Notification rule fetch successfully.",
        "data": [
            {
                "id": "2f6758aa-ea2f-4c17-898d-882acab99298",
                "checks_id": "c23741d5-efa6-4351-b32c-7bafd8acb439",
                "email": "gs@gmail.com",
                "endpointid": "test",
                "initial_alert_time": "1d",
                "repeated_alert_time": "1d",
                "next_alert_time": "2022-12-28T19:45:12",
                "description": "",
                "status": "active",
                "updated_date": "2022-12-28T19:45:12",
                "date": "2022-12-28T19:45:12"
            }
        ]
    }
    

### Create Notification RuleÂ¶

**Method: POST**

> 
>     {{ notification_service }}/notifyrule
>     
> 
> **Headers**

Content-Type | Value  
---|---  
application/json | forHTTPHeaderField: "Accept-Encoding"  
  
**Body (** raw**)**
    
    
    {
    
        "name":"Test005",
        "checks_id":"cfed8f4d-50d5-4f7e-b1a6-6d5585128b4c",
        "endpointid":"asdasd-asd-ade",
        "initial_alert_time":"15m",
        "repeated_alert_time":"1d",
        "description":"testing",
        "conditions":[
                        {
                            "field": "status",
                            "condition": "equal to",
                            "value": "active"
                        },
                        {
                                "field": "status",
                                "condition": "equal to",
                                "value": "active"
                        }
                    ]
    
    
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
        "message": "Notifiaction rule added successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notifiaction rule added successfully."
    }
    

### Delete Notification RuleÂ¶

**Method: DELETE**

> 
>     {{ notification_service }}/notifyrule/8491f292-73b1-4ab0-ae71-43d46413243e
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
        "message": "Notification rule deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notification rule deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notification rule deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notification rule deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notification rule deleted successfully."
    }
    

### Get Notification EndpointÂ¶

**Method: GET**

> 
>     {{ notification_service }}/notifyendpoint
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
        "message": "Notification endpoint fetch successfully.",
        "data": [
            {
                "id": "c9844e00-a5e5-49a0-92f9-34ced437918e",
                "name": "Test",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "endpoint_type": "email",
                "default": "private",
                "config": "{'http': 'json', 'authMethod': 'none', 'method': 'post', 'password': 'Test', 'token': 'token', 'url': 'url', 'username': 'username'}",
                "description": "Test",
                "status": "active"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Notification endpoint fetch successfully.",
        "data": [
            {
                "id": "70807dc6-4149-4e27-ba8e-dd64919db9da",
                "name": "Test",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "endpoint_type": "email",
                "default": "private",
                "config": "{'http': 'json', 'authMethod': 'none', 'method': 'post', 'password': 'Test', 'token': 'token', 'url': 'url', 'username': 'username'}",
                "description": "Test",
                "status": "active"
            },
            {
                "id": "7c16d965-580c-4f82-8c24-0ba6b495b0a7",
                "name": "Test2",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "endpoint_type": "http",
                "default": "private",
                "config": "{\"http\": \"json\", \"authMethod\": \"none\", \"method\": \"post\", \"password\": \"Test\", \"token\": \"token\", \"url\": \"url\", \"username\": \"username\"}",
                "description": "Test",
                "status": "active"
            },
            {
                "id": "a84d78e9-cdcc-4ef5-aad4-29491f2a11ef",
                "name": "Test1",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "endpoint_type": "email",
                "default": "private",
                "config": "{'http': 'json', 'authMethod': 'none', 'method': 'post', 'password': 'Test', 'token': 'token', 'url': 'url', 'username': 'username'}",
                "description": "Test",
                "status": "active"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Notification endpoint fetch successfully.",
        "data": [
            {
                "id": "2728b979-8e9f-4a01-92e7-8b451b0af89a",
                "name": "Test4",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "endpoint_type": "email",
                "default": "private",
                "config": "{'http': 'json', 'authMethod': 'none', 'method': 'post', 'password': 'Test', 'token': 'token', 'url': 'url', 'username': 'username'}",
                "description": "Test",
                "status": "active"
            }
        ]
    }
    

### Create Notification EndpointÂ¶

**Method: POST**

> 
>     {{ notification_service }}/notifyendpoint
>     
> 
> **Body (** raw**)**
    
    
    {
        "name":"Test5",
        "endpoint_type":"email",
        "description":"Test",
        "config":{
            "http":"json",
            "authMethod":"none",
            "method":"post",
            "password":"Test",
            "token":"token",
            "url":"url",
            "username":"username"
        }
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
        "message": "Notifiaction endpoint added successfully.",
        "data": {
            "id": "c9844e00-a5e5-49a0-92f9-34ced437918e"
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notifiaction endpoint added successfully.",
        "data": {
            "id": "5eaabc55-b88f-4b69-a6c1-3da02d51e6e3"
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notifiaction endpoint added successfully.",
        "data": {
            "id": "2728b979-8e9f-4a01-92e7-8b451b0af89a"
        }
    }
    

### Update Notification EndpointÂ¶

**Method: PUT**

> 
>     {{ notification_service }}/notifyendpoint/e4951b3e-332e-4ec9-b863-cc5de8109cfc
>     
> 
> **Body (** raw**)**
    
    
    {
        "name":"Test4",
        "endpoint_type":"email",
        "description":"Testing",
        "status":"inactive",
        "default":"public",
        "config":{
            "http":"json",
            "authMethod":"none",
            "method":"post",
            "password":"Test",
            "token":"token",
            "url":"url",
            "username":"username"
        }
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
        "message": "Notification endpoint updated successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notification endpoint updated successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notification endpoint updated successfully."
    }
    

### Delete Notification EndpointÂ¶

**Method: DELETE**

> 
>     {{ notification_service }}/notifyendpoint/2728b979-8e9f-4a01-92e7-8b451b0af89a
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notification endpoint deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notification endpoint deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notification endpoint deleted successfully."
    }
    

### Get Check MasterÂ¶

**Method: GET**

> 
>     {{ notification_service }}/checksmasters?type=Basic&module_key=ENLIGHT360&entity_type=vm&fields=id,title,key,billing_query&keys=cpu-allocated,memory-allocated,iops-allocated,disk-allocated,public-ip
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**Query Params**

Param | value  
---|---  
type | Basic  
module_key | ENLIGHT360  
entity_type | vm  
fields | id,title,key,billing_query  
keys | cpu-allocated,memory-allocated,iops-allocated,disk-allocated,public-ip  
  
**ð Authentication Bearer**

Param | value | Type  
---|---|---  
token | iy-FJTjufb13PcXl5jod2KR26n7aaA9Jx0BZItGINGU.6K-0y9NqE2gd41r76wu7tC_eI5QZjWVy3lXEIwfF9CiGpx9bh4JVj9y6ejO5UwE0rGNhTUS5UEKid6ZzDXlwrw | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Master get successfully",
        "data": [
            {
                "id": "aa13c40d-7b6e-11ed-b6bd-ee4291ab17db",
                "title": "CPU Percentage ",
                "key": "cpu-perc",
                "unit": "%",
                "type": "Basic",
                "query": "",
                "status": "active"
            },
            {
                "id": "aa15bb63-7b6e-11ed-b6bd-ee4291ab17db",
                "title": "Memory Usage",
                "key": "mem-usage",
                "unit": "%",
                "type": "Basic",
                "query": "",
                "status": "active"
            },
            {
                "id": "aa17db72-7b6e-11ed-b6bd-ee4291ab17db",
                "title": "Available Memory  ",
                "key": "mem-available",
                "unit": "GB",
                "type": "Basic",
                "query": "",
                "status": "active"
            },
            {
                "id": "aa19c947-7b6e-11ed-b6bd-ee4291ab17db",
                "title": "Network In Total",
                "key": "nw-in-total",
                "unit": "GB",
                "type": "Basic",
                "query": "",
                "status": "active"
            },
            {
                "id": "aa1c8266-7b6e-11ed-b6bd-ee4291ab17db",
                "title": "Network Out Total",
                "key": "nw-out-total",
                "unit": "GB",
                "type": "Basic",
                "query": "",
                "status": "active"
            },
            {
                "id": "aa1d7b9c-7b6e-11ed-b6bd-ee4291ab17db",
                "title": "Disk Read Bytes",
                "key": "disk-read-total",
                "unit": "GB",
                "type": "Basic",
                "query": "",
                "status": "active"
            },
            {
                "id": "aa1f012a-7b6e-11ed-b6bd-ee4291ab17db",
                "title": "Disk Write Bytes",
                "key": "disk-write-total",
                "unit": "GB",
                "type": "Basic",
                "query": "",
                "status": "active"
            },
            {
                "id": "aa235fd9-7b6e-11ed-b6bd-ee4291ab17db",
                "title": "throughtput(Avg)",
                "key": "throughtput",
                "unit": "",
                "type": "Basic",
                "query": "",
                "status": "active"
            },
            {
                "id": "aa2651d4-7b6e-11ed-b6bd-ee4291ab17db",
                "title": "VM Availability",
                "key": "uptime-avg",
                "unit": "%",
                "type": "Basic",
                "query": "",
                "status": "active"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Master get Successfully",
        "data": [
            {
                "id": "fa458af5-7baf-11ed-b6bd-ee4291ab17db",
                "title": "CPU Percentage ",
                "key": "cpu-perc",
                "unit": "%",
                "type": "Basic",
                "status": "active"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Master get successfully",
        "data": [
            {
                "id": "f8b7d1f4-1a22-11ee-9219-1e44feff5dec",
                "title": "CPU Usage",
                "key": "cpu-perc",
                "unit": "%",
                "data_unit": "",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn:(r)=>r[\"_measurement\"]==\"cpu_usage\")|> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> filter(fn:(r)=>r[\"_field\"]==\"cpu_usage_perc\")|> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn:(r)=>r[\"_measurement\"]==\"cpu_usage\")|> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> filter(fn:(r)=>r[\"_field\"]==\"cpu_usage_perc\")|> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8b83ab5-1a22-11ee-9219-1e44feff5dec",
                "title": "Memory Usage",
                "key": "mem-usage",
                "unit": "%",
                "data_unit": "",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\")|> range(start: -${starttime}, stop: ${stoptime})|> filter(fn: (r) => r._measurement == \"memory_usage\" and r._field =~ /memory_/ and r._value != 0) |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\")|> pivot(rowKey:[\"_time\"], columnKey: [\"_field\"], valueColumn: \"_value\") |> map(fn: (r) => ({_time: r._time,_measurement: r._measurement,_field: \"used_percent\",_value: float(v: r.memory_used) / float(v: r.memory_allocated) * 100.0}),) |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\")|> range(start: -${starttime}, stop: ${stoptime})|> filter(fn: (r) => r._measurement == \"memory_usage\" and r._field =~ /memory_/ and r._value != 0) |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\")|> pivot(rowKey:[\"_time\"], columnKey: [\"_field\"], valueColumn: \"_value\") |> map(fn: (r) => ({_time: r._time,_measurement: r._measurement,_field: \"used_percent\",_value: float(v: r.memory_used) / float(v: r.memory_allocated) * 100.0}),) |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8b89f8f-1a22-11ee-9219-1e44feff5dec",
                "title": "Available Memory",
                "key": "mem-available",
                "unit": "GB",
                "data_unit": "MB",
                "type": "Basic",
                "query": "import \"math\" from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r._measurement == \"memory_usage\" and r._field =~ /memory_/) |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> pivot(rowKey:[\"_time\"], columnKey: [\"_field\"], valueColumn: \"_value\") |> map( fn: (r) => ({ _time: r._time, _measurement: r._measurement, _field: \"available_memory\", _value: math.round(x: float(v: r.memory_allocated) - float(v: r.memory_used)) }), ) |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "import \"math\" from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r._measurement == \"memory_usage\" and r._field =~ /memory_/) |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> pivot(rowKey:[\"_time\"], columnKey: [\"_field\"], valueColumn: \"_value\") |> map( fn: (r) => ({ _time: r._time, _measurement: r._measurement, _field: \"available_memory\", _value: math.round(x: float(v: r.memory_allocated) - float(v: r.memory_used)) }), ) |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8b8e263-1a22-11ee-9219-1e44feff5dec",
                "title": "Network In Total",
                "key": "nw-in-total",
                "unit": "",
                "data_unit": "",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"nic_packets\") |> filter(fn: (r) => r[\"_field\"] == \"packets_in\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> cumulativeSum(columns: [\"_value\"]) |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"nic_packets\") |> filter(fn: (r) => r[\"_field\"] == \"packets_in\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> cumulativeSum(columns: [\"_value\"]) |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8b92865-1a22-11ee-9219-1e44feff5dec",
                "title": "Network Out Total",
                "key": "nw-out-total",
                "unit": "",
                "data_unit": "",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"nic_packets\") |> filter(fn: (r) => r[\"_field\"] == \"packets_out\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> cumulativeSum(columns: [\"_value\"]) |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"nic_packets\") |> filter(fn: (r) => r[\"_field\"] == \"packets_out\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> cumulativeSum(columns: [\"_value\"]) |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8b96f4e-1a22-11ee-9219-1e44feff5dec",
                "title": "Disk Read Bytes",
                "key": "disk-read-total",
                "unit": "KBps",
                "data_unit": "KBps",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"disk_throughput\") |> filter(fn: (r) => r[\"_field\"] == \"in\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> cumulativeSum(columns: [\"_value\"]) |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"disk_throughput\") |> filter(fn: (r) => r[\"_field\"] == \"in\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> cumulativeSum(columns: [\"_value\"]) |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8b99dc9-1a22-11ee-9219-1e44feff5dec",
                "title": "Disk Write Bytes",
                "key": "disk-write-total",
                "unit": "KBps",
                "data_unit": "KBps",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"disk_throughput\") |> filter(fn: (r) => r[\"_field\"] == \"out\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> cumulativeSum(columns: [\"_value\"]) |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"disk_throughput\") |> filter(fn: (r) => r[\"_field\"] == \"out\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> cumulativeSum(columns: [\"_value\"]) |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8b9f61e-1a22-11ee-9219-1e44feff5dec",
                "title": "Throughput(Avg)",
                "key": "throughtput",
                "unit": "KBps",
                "data_unit": "KBps",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"disk_throughput\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"disk_throughput\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> cumulativeSum(columns: [\"_value\"]) |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8ba4046-1a22-11ee-9219-1e44feff5dec",
                "title": "VM Availability",
                "key": "uptime-avg",
                "unit": "%",
                "data_unit": "",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"uptime\") |> filter(fn: (r) => r[\"_field\"] == \"binuptime\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"uptime\") |> filter(fn: (r) => r[\"_field\"] == \"binuptime\") |> filter(fn: (r) => r[\"vm_uuid\"] == \"${vm_uuid}\") |> highestAverage(n: 10, groupColumns: [\"host\"]) |> map(fn: (r) => ({r with _value: float(v: r._value) * 100.0}))",
                "status": "active"
            },
            {
                "id": "f8bc8b72-1a22-11ee-9219-1e44feff5dec",
                "title": "CPU Usage",
                "key": "cpu-usage-mhz",
                "unit": "Mhz",
                "data_unit": "",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"cpu_usage\") |> filter(fn: (r) => r[\"_field\"] == \"cpu_usage_mhz\") |> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"cpu_usage\") |> filter(fn: (r) => r[\"_field\"] == \"cpu_usage_mhz\") |> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8bcdcf6-1a22-11ee-9219-1e44feff5dec",
                "title": "Guest Memory Used",
                "key": "guest-memory-used",
                "unit": "MB",
                "data_unit": "",
                "type": "Basic",
                "query": "from(bucket:\"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn:(r)=>r[\"_measurement\"]==\"memory_usage\") |> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> filter(fn:(r)=>r[\"_field\"]==\"guest_memory_used\") |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket:\"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn:(r)=>r[\"_measurement\"]==\"memory_usage\") |> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> filter(fn:(r)=>r[\"_field\"]==\"guest_memory_used\") |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8bd3151-1a22-11ee-9219-1e44feff5dec",
                "title": "CPU Allocated",
                "key": "cpu-allocated",
                "unit": "",
                "data_unit": "",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"cpu_usage\")|> filter(fn: (r) => r[\"_field\"] == \"cpu_allocated\")|> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"cpu_usage\")|> filter(fn: (r) => r[\"_field\"] == \"cpu_allocated\")|> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8bd79d9-1a22-11ee-9219-1e44feff5dec",
                "title": "CPU Used",
                "key": "cpu-used",
                "unit": "",
                "data_unit": "",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"cpu_usage\")|> filter(fn: (r) => r[\"_field\"] == \"cpu_used\")|> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"cpu_usage\")|> filter(fn: (r) => r[\"_field\"] == \"cpu_used\")|> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8be14f2-1a22-11ee-9219-1e44feff5dec",
                "title": "Memory Allocated",
                "key": "memory-allocated",
                "unit": "GB",
                "data_unit": "MB",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"memory_usage\")|> filter(fn: (r) => r[\"_field\"] == \"memory_allocated\")|> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"memory_usage\")|> filter(fn: (r) => r[\"_field\"] == \"memory_allocated\")|> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            },
            {
                "id": "f8be91bf-1a22-11ee-9219-1e44feff5dec",
                "title": "Memory Used",
                "key": "memory-used",
                "unit": "GB",
                "data_unit": "MB",
                "type": "Basic",
                "query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"memory_usage\")|> filter(fn: (r) => r[\"_field\"] == \"memory_used\")|> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> last()",
                "module": "ENLIGHT360",
                "entity_type": "vm",
                "report_query": "from(bucket: \"monitoring-bucket\") |> range(start: -${starttime}, stop: ${stoptime}) |> filter(fn: (r) => r[\"_measurement\"] == \"memory_usage\")|> filter(fn: (r) => r[\"_field\"] == \"memory_used\")|> filter(fn:(r)=>r[\"vm_uuid\"]==\"${vm_uuid}\") |> highestAverage(n:1, groupColumns: [])",
                "status": "active"
            }
        ]
    }
    

### Create Check MasterÂ¶

**Method: POST**

> 
>     {{ notification_service }}/checksmaster
>     
> 
> **Body (** raw**)**
    
    
    {
        "title":"Test",
        "key":"Test",
        "unit":"GB",
        "type":"Basic",
        "query":"Test",
        "data_unit":"MB"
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
        "message": "Checks Master added successfully.",
        "data": {
            "id": "2801289b-573f-4d72-9d0a-844f09b4edbc"
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Master added successfully.",
        "data": {
            "id": "fc81af6e-9aff-4b5f-b3d5-14eff7cef766"
        }
    }
    

### Update Check MasterÂ¶

**Method: PUT**

> 
>     {{ notification_service }}/checksmaster/fc81af6e-9aff-4b5f-b3d5-14eff7cef766
>     
> 
> **Body (** raw**)**
    
    
    {
        "title":"Testing",
        "key":"Test",
        "unit":"GB",
        "type":"Basic",
        "query":" ",
        "status":"inactive"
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
        "message": "Checks Master updated successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Master updated successfully."
    }
    

### Delete Check MasterÂ¶

**Method: DELETE**

> 
>     {{ notification_service }}/checksmaster/fc81af6e-9aff-4b5f-b3d5-14eff7cef766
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
        "message": "Checks Master deleted successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Master deleted successfully."
    }
    

### Show Report Cluster UtilizationÂ¶

**Method: GET**

> 
>     {{ notification_service }}/reports/cluster_utilization
>     
> 
> **Query Params**

Param | value  
---|---  
vm_guid | 4c4c4544-0052-5010-804d-b8c04f383832  
entity_type | vm  
checks | cpu-allocated,cpu-used,mem-usage,mem-available/  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Cluster utilization report get successfully",
        "data": {
            "total_count": 3,
            "records": [
                {
                    "compute_name": "Xen34",
                    "huuid": "a36acd02-3b7b-4c9c-9069-f99956977873",
                    "pod_name": "Default_POD",
                    "hypervisor": "xens",
                    "url": "http://10.10.21.34",
                    "compute-cpu": "2.36",
                    "compute-memory": "3.62"
                },
                {
                    "compute_name": "VMware62",
                    "huuid": "c34a24a9-0313-4498-ab6a-ac4e44245086",
                    "pod_name": "Default_POD",
                    "hypervisor": "vmware",
                    "url": "10.10.21.62",
                    "compute-cpu": "2.66",
                    "compute-memory": "6.81"
                },
                {
                    "compute_name": "xen",
                    "huuid": "ef217514-7a28-4167-aa48-7647dba6eeb6",
                    "pod_name": "Default_POD",
                    "hypervisor": "xens",
                    "url": "http://10.10.21.17",
                    "compute-cpu": "1.97",
                    "compute-memory": "6.58"
                }
            ],
            "columns": {
                "compute_name": "Name",
                "huuid": "HUUID",
                "pod_name": "Cloud POD",
                "hypervisor": "Hypervisor",
                "url": "URL",
                "compute-cpu": "CPU Usage (%)",
                "compute-memory": "Memory Usage (%)"
            }
        }
    }
    

### Show Report VM UtilizationÂ¶

**Method: GET**

> 
>     http://10.10.24.14:30106/reports/vm_utilization_hv?from_date=2023-10-25 10:00&to_date=2023-10-26 16:59&limit=10&offset=0
>     
> 
> **Query Params**

Param | value  
---|---  
from_date | 2023-10-25 10:00  
to_date | 2023-10-26 16:59  
limit | 10  
offset | 0  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM utilization report get successfully",
        "data": {
            "total_count": 0,
            "records": [],
            "columns": {
                "vm_guid": "VM GUID",
                "vm_name": "VM Name"
            }
        }
    }
    

### Shown Report Insight VM UtilizationÂ¶

**Method: GET**

> 
>     {{ notification_service }}/reports/insight_vm_utilization?limit=5&offset=0
>     
> 
> **Query Params**

Param | value  
---|---  
from_date | 2022-12-20 10:00  
to_date | 2023-01-03 11:59  
limit | 5  
offset | 0  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM utilization report get successfully",
        "data": {
            "total_count": 0,
            "records": [],
            "columns": {
                "vm_guid": "VM GUID",
                "vm_name": "VM Name",
                "adv-disk-usage": "Disk Usage (%)",
                "adv-cpu-perc": "CPU Percentage (%)",
                "adv-mem-usage": "Memory Usage (%)"
            }
        }
    }
    

### Get Notification LogÂ¶

**Method: GET**

> 
>     {{ notification_service }}/notificationlogs/76714293-c4d3-11ee-901e-fe488c3f514a?limit=10
>     
> 
> **Query Params**

Param | value  
---|---  
limit | 10  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Notify Log get successfully",
        "data": [
            {
                "id": "53b593ee-257e-45eb-84c9-947fb91bb650",
                "checks_id": "18c32b8a-7b68-498f-80c2-2395d9a66609",
                "endpointid": "hujy-ujiuy-jiuy",
                "message": "Notify Log",
                "sent_time": "2022-12-22T13:11:28",
                "log": "Successfully Logged in"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Notify Log get Successfully",
        "data": [
            [
                "Memory Usage",
                "error",
                "2024-02-08T17:41:49",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ],
            [
                "Memory Usage",
                "error",
                "2024-02-08T17:35:48",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ],
            [
                "Memory Usage",
                "error",
                "2024-02-08T17:29:49",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ],
            [
                "Memory Usage",
                "error",
                "2024-02-08T17:23:47",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ],
            [
                "Memory Usage",
                "error",
                "2024-02-08T17:17:46",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ],
            [
                "Memory Usage",
                "error",
                "2024-02-08T17:11:45",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ],
            [
                "Memory Usage",
                "error",
                "2024-02-08T17:05:44",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ],
            [
                "Memory Usage",
                "error",
                "2024-02-08T16:59:43",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ],
            [
                "Memory Usage",
                "error",
                "2024-02-08T16:53:42",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ],
            [
                "Memory Usage",
                "error",
                "2024-02-08T16:47:41",
                "query",
                null,
                "demo.ent@esds.co.in",
                "dial tcp: address ssl://server.teamgrowth.net:465: too many colons in address"
            ]
        ],
        "total_count": 61,
        "limit": "10"
    }
    

### Create Notify LogÂ¶

**Method: POST**

> 
>     {{ notification_service }}/notificationlogs
>     
> 
> **Body (** raw**)**
    
    
    {
        "checks_id":"0d08d0c5-d233-4e28-ac48-654b750fc59b",
        "endpointid":"hujy-ujiuy-jiuy",
        "message":"Notify Log",
        "log":"Successfully Logged in"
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
        "message": "Checks Log added successfully.",
        "data": {
            "id": "53b593ee-257e-45eb-84c9-947fb91bb650"
        }
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks Log added successfully.",
        "data": {
            "id": "978dba23-1338-421e-9ab8-35b4bc93f84c"
        }
    }
    

### Get Notification AlertsÂ¶

**Method: GET**

> 
>     {{ notification_service }}/alerts?entity_id=e876fb66-d6fc-11ef-99aa-8a0408c15342&entity_type=VM&offset=0&limit=10&level=CRIT&from_date=2025-01-01 14:17&to_date=2025-02-07 18:16
>     
> 
> **Query Params**

Param | value  
---|---  
entity_id | e876fb66-d6fc-11ef-99aa-8a0408c15342  
entity_type | VM  
offset | 0  
limit | 10  
level | CRIT  
from_date | 2025-01-01 14:17  
to_date | 2025-02-07 18:16  
search_text | Time: 2022-12-19 18:58:01  
  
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
        "message": "Alerts get successfully",
        "data": {
            "alerts": [
                {
                    "id": "fde84d81-8016-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(7) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-20 09:02:51 | Threshold break time: 2022-12-20 03:31:32 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-20T09:02:55",
                    "date": "2022-12-20T09:02:51"
                },
                {
                    "id": "fb913c5e-7f9e-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(8) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-19 18:43:48 | Threshold break time: 2022-12-19 13:11:47 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-19T18:43:52",
                    "date": "2022-12-19T18:43:48"
                },
                {
                    "id": "f9ffb102-7fa0-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(7) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-19 18:58:01 | Threshold break time: 2022-12-19 13:26:55 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-19T18:58:08",
                    "date": "2022-12-19T18:58:01"
                },
                {
                    "id": "f63f05cb-801c-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(6) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-20 09:45:36 | Threshold break time: 2022-12-20 04:11:24 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-20T09:45:39",
                    "date": "2022-12-20T09:45:36"
                },
                {
                    "id": "f5fa1067-7f9f-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(7) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-19 18:50:43 | Threshold break time: 2022-12-19 13:20:15 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-19T18:50:52",
                    "date": "2022-12-19T18:50:43"
                },
                {
                    "id": "f56e8985-8017-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(6) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-20 09:09:48 | Threshold break time: 2022-12-20 03:39:15 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-20T09:09:50",
                    "date": "2022-12-20T09:09:48"
                },
                {
                    "id": "f34eea6a-7f9e-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(8) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-19 18:43:35 | Threshold break time: 2022-12-19 13:11:47 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-19T18:43:38",
                    "date": "2022-12-19T18:43:35"
                },
                {
                    "id": "f34bca47-7f9a-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(15) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-19 18:14:57 | Threshold break time: 2022-12-19 12:43:53 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-19T18:15:00",
                    "date": "2022-12-19T18:14:57"
                },
                {
                    "id": "ef9b2ba5-7fa0-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(7) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-19 18:57:47 | Threshold break time: 2022-12-19 13:26:55 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-19T18:57:51",
                    "date": "2022-12-19T18:57:47"
                },
                {
                    "id": "eddd8403-8042-11ed-8e2d-62a619c2acce",
                    "key": "mem-usage",
                    "level": "CRIT",
                    "message": "Alert:[CRIT] sagar(VM): mem-usage value(3) is lesser threshold(100.00) | CheckID:7e9e9827-0d0b-4218-9d0d-48ed2246baa3 Generated Time: 2022-12-20 14:17:25 | Threshold break time: 2022-12-20 08:47:07 +0000 UTC",
                    "entity_id": "00b4e43d-7aa2-11ed-8e2d-62a619c2acce",
                    "entity_type": "VM",
                    "status": "active",
                    "last_updated": "2022-12-20T14:17:26",
                    "date": "2022-12-20T14:17:25"
                }
            ],
            "total_count": 166,
            "count": 10
        }
    }
    

### Show UtilizationÂ¶

**Method: GET**

> 
>     {{ notification_service }}/utilization?vm_guid=4c4c4544-0052-5010-804d-b8c04f383832&entity_type=vm&checks=cpu-allocated,cpu-used,mem-usage,mem-available
>     
> 
> **Query Params**

Param | value  
---|---  
entity_id |   
status | active  
vm_guid | 4c4c4544-0052-5010-804d-b8c04f383832  
entity_type | vm  
checks | cpu-allocated,cpu-used,mem-usage,mem-available  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Checks get successfully",
        "data": [
            {
                "id": "bb41cea4-6c72-47a5-baee-6a14a4b4a038",
                "entity_id": "912",
                "userid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "Test",
                "type": "query",
                "dbtype": "influxdb",
                "checktype": "threshold",
                "interval": "5",
                "offset": "5",
                "entity_type": "test",
                "status": "active",
                "last_updated": "2022-12-15T05:35:35Z",
                "date": "2022-12-15T05:35:35Z",
                "checksconfig__query": null,
                "checksconfig__config": null,
                "checksstatus__lastrunstatus": "fail"
            },
            {
                "id": "7e9e9827-0d0b-4218-9d0d-48ed2246baa3",
                "entity_id": "912",
                "userid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "Test002",
                "type": "query",
                "dbtype": "influxdb",
                "checktype": "threshold",
                "interval": "5",
                "offset": "5",
                "entity_type": "test",
                "status": "active",
                "last_updated": "2022-12-15T08:02:28Z",
                "date": "2022-12-15T08:02:28Z",
                "checksconfig__query": "from(bucket: \"monitoring-bucket\") Â  |> range(start...",
                "checksconfig__config": null,
                "checksstatus__lastrunstatus": "fail"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM utilization report get successfully",
        "data": [
            {
                "key": "mem-usage",
                "title": "Memory Usage",
                "value": ""
            },
            {
                "key": "mem-available",
                "title": "Available Memory",
                "value": ""
            },
            {
                "key": "cpu-allocated",
                "title": "CPU Allocated",
                "value": ""
            },
            {
                "key": "cpu-used",
                "title": "CPU Used",
                "value": ""
            }
        ]
    }
    

### Show Alert StatsÂ¶

**Method: GET**

> 
>     {{ notification_service }}/alerts_stats?entity_type=VM&entity_id=00641a5a-7aa2-11ed-8e2d-62a619c2acce&from_date=2022-12-28 11:38&to_date=2022-12-29 11:38
>     
> 
> **Query Params**

Param | value  
---|---  
entity_type | VM  
entity_id | 00641a5a-7aa2-11ed-8e2d-62a619c2acce  
from_date | 2022-12-28 11:38  
to_date | 2022-12-29 11:38  
  
**ð Authentication oauth2**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Alert stats not found",
        "data": [],
        "total_count": 0
    }
    

### Shown VM UtilizationÂ¶

**Method: GET**

> 
>     {{ notification_service }}/utilization?vm_guid=6b9a4056-09a4-11ee-8008-3afef116621a&entity_type=vm&checks=cpu-allocated,cpu-used,mem-usage,memory-allocated
>     
> 
> **Query Params**

Param | value  
---|---  
vm_guid | 6b9a4056-09a4-11ee-8008-3afef116621a  
entity_type | vm  
checks | cpu-allocated,cpu-used,mem-usage,memory-allocated  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM utilization report get successfully",
        "data": [
            {
                "key": "mem-usage",
                "title": "Memory Usage",
                "value": ""
            },
            {
                "key": "cpu-allocated",
                "title": "CPU Allocated",
                "value": ""
            },
            {
                "key": "cpu-used",
                "title": "CPU Used",
                "value": ""
            },
            {
                "key": "memory-allocated",
                "title": "Memory Allocated",
                "value": ""
            }
        ]
    }
    
