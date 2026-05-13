---
source_url: "https://docs.enlightcloud.com/latest/api/Cloud_Services/"
title: "Project: Cloud ServiceÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:12.835088+00:00"
---

# Project: Cloud ServiceÂ¶

### Create VMÂ¶

**Method: POST**

> 
>     cloud_service_url/vms
>     
> 
> **Body (** raw**)**
    
    
    {   "scale_type": "auto-vertical-scale",
        "vmm_id": "1",
        "compute": "10.10.21.133",
        "name": "Test_vm",
        "additional_vm_name": "Test_vm",
        "network": "VLAN504",
        "network_id": "76e07ecb-772b-4a5b-90e5-8d0bb7ba2fc6",
        "sr_uuid": "6598a810-8b039169-c208-ecf4bbe73828",
        "template": "http://10.10.21.103/templates/cloud-init/final_templates/vmware/Ubuntu-Template/Ubuntu-Template.ovf",
        "template_size": "53248",
        "group": null,
        "group_user": null,
        "password": ">Mz-T11$Zi+3J?",
        "sshkey": "",
        "min_cpu": "2",
        "max_cpu": "2",
        "min_ram": "2",
        "max_ram": "2",
        "ippool_id": "a5b77583-72f4-4bf6-92b0-c6ea934eb2a1",
        "ip": "10.10.22.25",
        "vlan": "504",
        "gateway": "10.10.22.1",
        "subnet": "255.255.255.224",
        "schedule": "08-10-2025 05:48 PM",
        "policy": "ram",
        "template_name": "Ubun-Template",
        "vmdisksize": "52",
        "os_name": "Other Linux",
        "multiple_vm_names": "Test_vm",
        "vm_tag": [],
        "template_uuid": "cd7f5275-1cef-4c40-b189-6aee63603149",
        "command": "None",
        "metadata": "genericLinuxGuest",
        "recipe_name": "",
        "recipe_data": "",
        "REQUESTID": "9u4whofj7vh57",
        "create_from": "wizard",
        "diskqos": "07bbac7c-db0a-11ea-ba92-daaef248d57f",
        "mac_addr": "",
        "pv": "true"
    }
    

**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM create job added successfully",
        "data": 77925
    }
    

### Update VMÂ¶

**Method: PUT**

> 
>     cloud_service_url/vms/3e6915f1-3b95-11f0-a85c-4af0f2a1282d
>     
> 
> **Body (** raw**)**
    
    
    {
        "vmm_id": "1",
        "vm_uuid": "3e6915f1-3b95-11f0-a85c-4af0f2a1282d",
        "url": "10.10.21.122",
        "name": "vmware-hsg-clone_Clone1",
        "additional_vm_name": "xyz",
        "min_cpu": "2",
        "max_cpu": "2",
        "min_ram": "2",
        "max_ram": "2",
        "schedule": "12-04-2022 02:01 PM",
        "primary_ip": "-",
        "vm_edit": 1,
        "status": "active",
        "callfrom": "",
        "advisor_action": "",
        "REQUESTID": "625538d1c5e5f"
    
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
        "message": "VM update job added successfully",
        "data": 151
    }
    

### Delete VMÂ¶

**Method: DELETE**

> 
>     cloud_service_url/vms/41f2009a-30b4-11f0-a85c-4af0f2a1282d?delete_mode=delete_vm_only&REQUESTID=625e4b52205e7&schedule=19-04-2022+11%3A10+AM
>     
> 
> **Query Params**

Param | value  
---|---  
delete_mode | delete_vm_only  
REQUESTID | 625e4b52205e7  
schedule | 19-04-2022+11%3A10+AM  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM delete job added successfully",
        "data": 110
    }
    

### Get VM DetailsÂ¶

**Method: GET**

> 
>     cloud_service_url/vms
>     
> 
> **ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "VMs get successfully",
        "data": [
            {
                "vm_guid": "5d7f98ee-8efe-11f0-9b1c-be5443755d5c",
                "vm_uuid": "420ea44c-a60c-02c0-5d02-914f74a94657",
                "host_id": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
                "host_uuid": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
                "vmm_id": 1,
                "vm_name": "Test-123",
                "additional_vm_name": "Test-Add-123",
                "gid": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab,",
                "uid": "7117a498-41c3-11ea-9e9a-0242ac110003,",
                "vm_group": null,
                "vm_user": null,
                "type": "VM",
                "is_suspend": "No",
                "is_deleted": "No",
                "creation_time": "Thu Sep 11 16:30:18 2025",
                "storage": "66c4a155-591ca487-45ed-d06726b6a748",
                "template": "Red Hat Enterprise Linux 7 (64-bit)",
                "min_cpu": 2,
                "max_cpu": 2,
                "min_ram": 2048,
                "max_ram": 2048,
                "cpu_used": "0",
                "cpu_allocated": "2",
                "cpu_usage_perc": null,
                "memory_used": "594",
                "memory_allocated": "2048",
                "guest_memory_used": null,
                "bandwidth": "",
                "compute_status": "active",
                "compute_type": "vmware",
                "compute_name": "VMware-122",
                "os_type": "",
                "power_state": "Running",
                "primary_ip": "192.168.30.1",
                "disk_size": 20480,
                "vmm_status": "active",
                "url": "10.10.21.122",
                "uptime": "414612",
                "total_uptime": "414612",
                "monthly_uptime": "0925_414612",
                "hsg_uuid": "",
                "is_hsg_vm": "No",
                "is_base_vm": "No",
                "vm_ip": "192.168.30.1",
                "vlan": "999",
                "subnet": "255.255.255.0",
                "gateway": "192.168.30.1",
                "ipv4s": "192.168.30.1",
                "ipv6s": "fe80::203:60ff:fed0:df83",
                "vm_vlanid": "VLAN999",
                "hostname": "Test-123",
                "status": "unsynced",
                "datacenter": "",
                "vm_path": "[HPE-VOL0006] Test-123/Test-123.vmx",
                "template_uuid": "cd7f5275-1cef-4c40-b189-6aee63603149",
                "template_size": "",
                "sort_creation_time": 1757588418,
                "tools_installed": "Yes",
                "tools_version": "11269",
                "vmm_name": "DefaultPOD",
                "vmm_ip": "10.10.22.78:30154",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "resource_update_time": null,
                "last_updated": "2025-09-16T17:01:06",
                "deletion_date": null,
                "snapshot_count": "0",
                "vmencrypted": "no",
                "enc_policy": "yes",
                "scale_type": null
            }
        ],
        "total_count": 1,
        "count": 1
    }
    

### Get VM Details with UtilizationÂ¶

**Method: GET**

> 
>     cloud_service_url/vms/3e6915f1-3b95-11f0-a85c-4af0f2a1282d?get_utilization=True
>     
> 
> **Query Params**

Param | value  
---|---  
get_utilization | True  
  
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
        "message": "VM details fetch successfully",
        "data": {
            "vm_guid": "3e6915f1-3b95-11f0-a85c-4af0f2a1282d",
            "vm_uuid": "420eeae7-2380-2932-b50e-80d1a200fd12",
            "host_id": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
            "host_uuid": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
            "vmm_id": 1,
            "vm_name": "dfghjnk_Clone1",
            "additional_vm_name": "xyz",
            "gid": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab,",
            "uid": "7117a498-41c3-11ea-9e9a-0242ac110003,",
            "vm_group": null,
            "vm_user": null,
            "type": "VM",
            "is_suspend": "No",
            "is_deleted": "No",
            "creation_time": "Wed May 28 12:56:13 2025",
            "storage": "66c4a155-591ca487-45ed-d06726b6a748",
            "template": "Ubuntu Linux (64-bit)",
            "min_cpu": 4,
            "max_cpu": 4,
            "min_ram": 8192,
            "max_ram": 8192,
            "cpu_used": "-",
            "cpu_allocated": "-",
            "cpu_usage_perc": null,
            "memory_used": "-",
            "memory_allocated": "-",
            "guest_memory_used": null,
            "bandwidth": "-",
            "compute_status": "active",
            "compute_type": "vmware",
            "compute_name": "vmware-122",
            "os_type": "",
            "power_state": "Running",
            "primary_ip": "22.22.22.1",
            "disk_size": 30720,
            "vmm_status": "active",
            "url": "10.10.21.122",
            "uptime": "13263",
            "total_uptime": "13263",
            "monthly_uptime": "0525_13263",
            "hsg_uuid": "",
            "is_hsg_vm": "No",
            "is_base_vm": "No",
            "vm_ip": "22.22.22.1",
            "vlan": "551",
            "subnet": "255.255.255.0",
            "gateway": "22.22.22.1",
            "ipv4s": "22.22.22.1",
            "ipv6s": "",
            "vm_vlanid": "VLAN551",
            "hostname": "ubuntu",
            "status": "active",
            "datacenter": "",
            "vm_path": "[HPE-VOL0006] dfghjnk_Clone1/dfghjnk_Clone1.vmx",
            "template_uuid": "",
            "template_size": "",
            "sort_creation_time": 1748417173,
            "tools_installed": "Yes",
            "tools_version": "10346",
            "vmm_name": "Default_POD",
            "vmm_ip": "10.10.21.70:30154",
            "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
            "resource_update_time": null,
            "last_updated": "2025-05-28T16:40:04",
            "deletion_date": null,
            "snapshot_count": "1",
            "vmencrypted": "no",
            "enc_policy": "yes",
            "utilization": [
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
                },
                {
                    "key": "memory-used",
                    "title": "Memory Used",
                    "value": ""
                }
            ]
        }
    }
    

### VM Actions - start, stop, restart, suspend, unsuspendÂ¶

**Method: PUT**

> 
>     cloud_service_url/vms/actions/0f939e42-2b1f-11f0-b63a-42360712b6e0
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
schedule | 11-04-2022 06:35 PM | text  
action | start | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM start job added successfully",
        "data": 8
    }
    

### Create VM CloneÂ¶

**Method: POST**

> 
>     cloud_service_url/vms/clone
>     
> 
> **Body (** raw**)**
    
    
    {
        "vmm_id": "1",
        "vmm_status": "active",
        "additional_vm_name": "xyz",
        "base_vm": "test-web-vm",
        "vm_guid": "49d02a5e-a36b-11f0-bb70-feb90b612b6a",
        "vm_name": "test-web-vm-clone",
        "host_id": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
        "gid": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
        "uid": "7117a498-41c3-11ea-9e9a-0242ac110003",
        "userid": "4",
        "vm_group": "System",
        "vm_user": "System",
        "clone_count": "1",
        "issdn": "false",
        "ippool": false,
        "ip": "10.10.11.89",
        "computes": {
            "1d65dfcc-41d9-40c3-9990-8af031c19c1c": {
                "ip": "10.10.11.89",
                "mac_addr": ""
            }
        },
        "compute": "1d65dfcc-41d9-40c3-9990-8af031c19c1c",
        "clone_vmname": "sagar-test-clone_Clone1",
        "url": "10.10.21.61",
        "os_type": "",
        "min_cpu": "2",
        "max_cpu": "2",
        "min_ram": "",
        "max_ram": "",
        "template": "CentOS 7 (64-bit)",
        "template_uuid": "",
        "template_size": "",
        "client_id": "",
        "mac_addr": "00:03:60:8c:ef:a5",
        "sshkey": "",
        "ippool_id": "5410cd00-af0b-4e33-8bee-262868a307af",
        "subnet_id": "2",
        "network_id": "bbb7c114-d718-4311-8dfd-26238cc11f4c",
        "vlan": "200",
        "network": "VLAN-100-100",
        "subnet": "255.255.255.0",
        "gateway": "11.11.11.1"
    }
    

**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM clone job added successfully",
        "data": 77925
    }
    

### Create VM SnapshotÂ¶

**Method: POST**

> 
>     cloud_service_url/vm_snapshot
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
vm_guid | 86f29594-3adb-11f0-a85c-4af0f2a1282d | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM snapshot job added successfully",
        "data": 143
    }
    

### Revert VM SnapshotÂ¶

**Method: PUT**

> 
>     cloud_service_url/vm_snapshot/3e6915f1-3b95-11f0-a85c-4af0f2a1282d
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
snapshot_name | Snapshot-Wed May 28 14:45:56 2025 | text  
  
**Query Params**

Param | value  
---|---  
snapshot_name | Snapshot-Wed May 28 14:45:56 2025  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM snapshot revert job added successfully",
        "data": 145
    }
    

### Delete VM SnapshotÂ¶

**Method: DELETE**

> 
>     cloud_service_url/vm_snapshot/3e6915f1-3b95-11f0-a85c-4af0f2a1282d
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
        "message": "VM snapshot delete job added successfully",
        "data": 63
    }
    

### VM EncryptionÂ¶

**Method: PUT**

> 
>     cloud_service_url/vm/encryption
>     
> 
> **Body (** raw**)**
    
    
    {
        "vm_guid": "10a23eea-3ad0-11f0-a85c-4af0f2a1282d",
        "schedule": "03-06-2024 03:42 PM",
        "vm_home": "yes",
        "encrypt": ["58", "95"],
        "decrypt": []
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
        "message": "VM Encryption job added successfully",
        "data": 66
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": [
            "Vm_guid : This field is required.",
            "Schedule : This field is required.",
            "Vm_home : This field is required."
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM Encryption job added successfully",
        "data": 70
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 101,
        "message": "Error: time data 'edrfgth' does not match format '%d-%m-%Y %I:%M %p'"
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 101,
        "message": "Error: time data 'edrfgth' does not match format '%d-%m-%Y %I:%M %p'"
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 0,
        "message": "VM details not found."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Access Denied."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": [
            "Decrypt : The 'decrypt' field must be a list."
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": [
            "Decrypt : The 'decrypt' field must be a list."
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Encryption Policy is not applicable for this VM."
    }
    

### VM Operations MoveÂ¶

**Method: PUT**

> 
>     cloud_service_url/vms/operations/c54494d9-3aba-11f0-a85c-4af0f2a1282d
>     
> 
> **Body (** raw**)**
    
    
    {
        "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
        "project_users": [
            "7117a498-41c3-11ea-9e9a-0242ac110003"
        ],
        "schedule": "14-04-2022 02:44 PM"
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
        "message": "VM update job added successfully",
        "data": 109
    }
    

### Get DisksÂ¶

Retrieves a list of available disks

**Method: GET**

> 
>     cloud_service_url/disks/cf25b829-f2c3-11ec-a153-d224cf6ab5b4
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
        "message": "Disk get successfully",
        "data": [
            {
                "url": "-",
                "name_label": "2e2649c2-ac05-474a-8c6f-0da1ae9825b0",
                "sr_uuid": "24b9394a-f66b-4bec-a2f7-a9d3dee4474e",
                "device": "ide.3",
                "disk_size": "0.365234375",
                "vdi_uuid": "8a528b2f-9048-4112-af24-82ccbca21b9f"
            },
            {
                "url": "-",
                "name_label": "c5b9a8a5-40c8-4460-ba82-43983401c638",
                "sr_uuid": "314e11a3-723a-4487-9523-cb94c482995c",
                "device": "ide.0",
                "disk_size": "2252.0",
                "vdi_uuid": "a017abc1-dfea-4ffa-a8da-4a6575e7cceb"
            }
        ]
    }
    

### Get Disks DetailsÂ¶

Fetches detailed information related to all disks

**Method: GET**

> 
>     cloud_service_url/vmdiskdata?vm_guid=d3591e4c-3ac6-11f0-a85c-4af0f2a1282d&device_cnt=0&disk_name=Hard disk 1
>     
> 
> **Query Params**

Param | value  
---|---  
vm_guid | d3591e4c-3ac6-11f0-a85c-4af0f2a1282d  
device_cnt | 0  
disk_name | Hard disk 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Disk data get successfully",
        "data": [
            {
                "id": 216,
                "vm_guid": "d3591e4c-3ac6-11f0-a85c-4af0f2a1282d",
                "disk_device": 0,
                "disk_name": "Hard disk 1",
                "diskqos_type": "",
                "diskiops": 100000,
                "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                "disk_size": 30720,
                "is_update": "y",
                "disk_uuid": "6000C29a-0aa5-7a4c-3156-c3e3c81752d8",
                "encrypted": "no",
                "date": "2025-05-27T12:20:07",
                "typeid": "Other"
            }
        ]
    }
    

### Get Disk List With VolumeÂ¶

Retrieves a list of disks along with their associated volume details

**Method: GET**

> 
>     cloud_service_url/report/disklist
>     
> 
> **Body (** raw**)**
    
    
    {
        "vm_guid": '6dcd22a5-de0d-4cd2-a614-b4e65509afae',
        "disk_uuid": '54d19f01-e1f9-499c-8d2c-44e22ce57a37',
    }
    

**Query Params**

Param | value  
---|---  
limit | 1  
offset | 3  
vm_guid | '6dcd22a5-de0d-4cd2-a614-b4e65509afae'  
vm_guid | fb7708fe-cc1a-11ef-8b7a-2a538e7da70b  
  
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
        "message": "",
        "data": [
            {
                "id": 97,
                "disk_device": 0,
                "disk_name": "Hard disk 1",
                "sr_uuid": "62fb5460-dc16e284-248a-5cf3fcdb2868",
                "disk_size": 30,
                "disk_uuid": "6000C298-4f1e-5d9c-0473-bb1d6a03078c",
                "vm_guid": "eac2ff37-d6fc-11ef-99aa-8a0408c15342",
                "vm_name": "Photon-VM_hsg_clone_20056",
                "volume": {}
            },
            {
                "id": 109,
                "disk_device": 2,
                "disk_name": "Hard disk 3",
                "sr_uuid": "66c58a13-e6f99810-3d69-d06726b6a748",
                "disk_size": 2,
                "disk_uuid": "6000C29a-5273-e377-451a-22c2fd780eca",
                "vm_guid": "ea4bb446-d6fc-11ef-99aa-8a0408c15342",
                "vm_name": "Check-VM-Actions",
                "volume": {
                    "id": 49916,
                    "uuid": "9670e39f-6e63-421d-8384-b89b2f4cfe10",
                    "volume_uuid": "510676ee-5f84-11ef-beb3-0050568e2feb",
                    "volume_name": "test_lun0_vol",
                    "serial_number": "ZPev3+X0fN0d",
                    "status_state": "online"
                }
            },
            {
                "id": 130,
                "disk_device": 1,
                "disk_name": "Hard disk 2",
                "sr_uuid": "66c58a13-e6f99810-3d69-d06726b6a748",
                "disk_size": 1,
                "disk_uuid": "6000C29d-a201-9b7b-1ace-55c2baa6ea60",
                "vm_guid": "ea4bb446-d6fc-11ef-99aa-8a0408c15342",
                "vm_name": "Check-VM-Actions",
                "volume": {
                    "id": 49916,
                    "uuid": "9670e39f-6e63-421d-8384-b89b2f4cfe10",
                    "volume_uuid": "510676ee-5f84-11ef-beb3-0050568e2feb",
                    "volume_name": "test_lun0_vol",
                    "serial_number": "ZPev3+X0fN0d",
                    "status_state": "online"
                }
            },
        ],
        "total_count": 72,
        "count": 72
    }
    

### Create DisksÂ¶

**Method: POST**

> 
>     cloud_service_url/disks
>     
> 
> **Body (** raw**)**
    
    
    {
        "vm_uuid" : "bec57163-36f0-11f0-a85c-4af0f2a1282d",
        "sr_uuid" : "62e17019-54f9ee27-2eae-a0369f7e10f8",
        "size" : "50",
        "schedule" : "20-08-2024 05:30 PM",
        "diskqos" : "600"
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
        "message": "Disk add job added successfully",
        "data": 84
    }
    

### Update DisksÂ¶

**Method: PUT**

> 
>     cloud_service_url/disks
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
diskqos | 07bbac7c-db0a-11ea-ba92-daaef248d57f | text  
vm_guid | e7e8112a-d6fc-11ef-99aa-8a0408c15342 | text  
device | 0 | text  
schedule | 29-01-2025 03:27 PM | text  
disk_name | Hard disk 1 | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Disk edit job added successfully",
        "data": 165
    }
    

### Delete DisksÂ¶

**Method: DELETE**

> 
>     cloud_service_url/disks?device=1&vm_guid=86f29594-3adb-11f0-a85c-4af0f2a1282d&name_label=Hard disk 2&schedule=29-01-2025 03:43 PM
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
device | 1 | text  
vm_guid | e7e8112a-d6fc-11ef-99aa-8a0408c15342 | text  
name_label | Hard disk 2 | text  
schedule | 29-01-2025 03:43 PM | text  
  
**Query Params**

Param | value  
---|---  
device | 1  
vm_guid | 86f29594-3adb-11f0-a85c-4af0f2a1282d  
name_label | Hard disk 2  
schedule | 29-01-2025 03:43 PM  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Disk delete job added successfully",
        "data": 134
    }
    

### Get StoragesÂ¶

**Method: GET**

> 
>     cloud_service_url/storages
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
url |  | text  
get_graph_data | true | text  
  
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
        "message": "Storage details fetch successfully",
        "data": [
            {
                "huuid": "a36acd02-3b7b-4c9c-9069-f99956977873",
                "sr_uuid": "100be028-ced3-f525-9642-159532b5c9c7",
                "name_label": "LUN0",
                "physical_utilisation": "90.21",
                "physical_size": "931.31",
                "lun_name": "LUN0",
                "storage_disk_type": "NA",
                "sr_type": "lvmoiscsi",
                "create_vm": "yes",
                "vmm_id": "1",
                "update_date": "2023-07-05T11:10:22",
                "create_date": null,
                "compute_name": "Xen34",
                "url": "http://10.10.21.34",
                "podname": "Default_POD"
            },
            {
                "huuid": "c34a24a9-0313-4498-ab6a-ac4e44245086",
                "sr_uuid": "5fbc54d4-67c90a90-9482-6cae8b2f7388",
                "name_label": "datastore1",
                "physical_utilisation": "49.51",
                "physical_size": "550.25",
                "lun_name": "Local LSI Disk (naa.600508e00000000008a1a2fd0a5a710a)",
                "storage_disk_type": "HDD",
                "sr_type": "VMFS 6",
                "create_vm": "yes",
                "vmm_id": "1",
                "update_date": "2023-07-05T10:50:33",
                "create_date": null,
                "compute_name": "VMware62",
                "url": "10.10.21.62",
                "podname": "Default_POD"
            },
            {
                "huuid": "c34a24a9-0313-4498-ab6a-ac4e44245086",
                "sr_uuid": "5fbc55e7-46caa840-c1e2-6cae8b2f7088",
                "name_label": "datastore1 (1)",
                "physical_utilisation": "56.16",
                "physical_size": "550.25",
                "lun_name": "Local LSI Disk (naa.600508e000000000c18a3f093170e005)",
                "storage_disk_type": "HDD",
                "sr_type": "VMFS 6",
                "create_vm": "yes",
                "vmm_id": "1",
                "update_date": "2023-07-05T11:10:23",
                "create_date": null,
                "compute_name": "VMware62",
                "url": "10.10.21.62",
                "podname": "Default_POD"
            },
            {
                "huuid": "e53c37e2-1a7e-44e5-9461-cce3edf7cb82",
                "sr_uuid": "100be028-ced3-f525-9642-159532b5c9c7",
                "name_label": "LUN0",
                "physical_utilisation": "90.21",
                "physical_size": "931.31",
                "lun_name": "LUN0",
                "storage_disk_type": "NA",
                "sr_type": "lvmoiscsi",
                "create_vm": "yes",
                "vmm_id": "1",
                "update_date": "2023-07-05T11:10:23",
                "create_date": null,
                "compute_name": "stsbr02s22-n14",
                "url": "http://10.10.21.35",
                "podname": "Default_POD"
            },
            {
                "huuid": "ef217514-7a28-4167-aa48-7647dba6eeb6",
                "sr_uuid": "ce7d9945-023a-36f7-7912-649129d6b6c9",
                "name_label": "NEW_LUN01",
                "physical_utilisation": "967.74",
                "physical_size": "1023.99",
                "lun_name": "NEW_LUN01",
                "storage_disk_type": "NA",
                "sr_type": "lvmoiscsi",
                "create_vm": "yes",
                "vmm_id": "1",
                "update_date": "2023-07-04T17:10:27",
                "create_date": null,
                "compute_name": "xen",
                "url": "http://10.10.21.17",
                "podname": "Default_POD"
            },
            {
                "huuid": "ef217514-7a28-4167-aa48-7647dba6eeb6",
                "sr_uuid": "3112a850-2585-fbc0-8b67-e378f81c9a73",
                "name_label": "Local storage",
                "physical_utilisation": "154.03",
                "physical_size": "233.51",
                "lun_name": "Local storage",
                "storage_disk_type": "NA",
                "sr_type": "ext",
                "create_vm": "yes",
                "vmm_id": "1",
                "update_date": "2023-07-04T17:20:31",
                "create_date": null,
                "compute_name": "xen",
                "url": "http://10.10.21.17",
                "podname": "Default_POD"
            }
        ],
        "computes": {
            "http://10.10.21.34": {
                "name": "Xen34",
                "usage": 90.21
            },
            "10.10.21.62": {
                "name": "VMware62",
                "usage": 105.66999999999999
            },
            "http://10.10.21.35": {
                "name": "stsbr02s22-n14",
                "usage": 90.21
            },
            "http://10.10.21.17": {
                "name": "xen",
                "usage": 1121.77
            }
        },
        "storages": {
            "LUN0": {
                "name": "LUN0",
                "usage": 180.42
            },
            "datastore1": {
                "name": "datastore1",
                "usage": 49.51
            },
            "datastore1 (1)": {
                "name": "datastore1 (1)",
                "usage": 56.16
            },
            "NEW_LUN01": {
                "name": "NEW_LUN01",
                "usage": 967.74
            },
            "Local storage": {
                "name": "Local storage",
                "usage": 154.03
            }
        }
    }
    

### Get Storages for VM ProvisioningÂ¶

**Method: GET**

> 
>     cloud_service_url/vmdata?vmm_id=1&compute=10.10.21.122&fetch=storage
>     
> 
> **Query Params**

Param | value  
---|---  
vmm_id | 1  
compute | 10.10.21.122  
fetch | storage  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Get storage successful",
        "data": [
            {
                "sr_uuid": "62e17019-54f9ee27-2eae-a0369f7e10f8",
                "name_label": "datastore1",
                "physical_utilisation": "301.75",
                "physical_size": "550.75",
                "url": "10.10.21.122",
                "compute_name": "compute_122",
                "status": "active"
            },
            {
                "sr_uuid": "626b0fbe-2c3af2f7-1641-d0431e164403",
                "name_label": "LUN0",
                "physical_utilisation": "4323.25",
                "physical_size": "4656.5",
                "url": "10.10.21.122",
                "compute_name": "compute_122",
                "status": "active"
            },
            {
                "sr_uuid": "62fb5460-dc16e284-248a-5cf3fcdb2868",
                "name_label": "Disk Test",
                "physical_utilisation": "2047.92",
                "physical_size": "9313.0",
                "url": "10.10.21.122",
                "compute_name": "compute_122",
                "status": "active"
            },
            {
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "name_label": "HPE-vol002-QAONLY",
                "physical_utilisation": "388.24",
                "physical_size": "1907.25",
                "url": "10.10.21.122",
                "compute_name": "compute_122",
                "status": "active"
            },
            {
                "sr_uuid": "66c58a13-e6f99810-3d69-d06726b6a748",
                "name_label": "SVM-replication-test",
                "physical_utilisation": "77.79",
                "physical_size": "499.75",
                "url": "10.10.21.122",
                "compute_name": "compute_122",
                "status": "active"
            },
            {
                "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                "name_label": "HPE-VOL0006",
                "physical_utilisation": "9701.82",
                "physical_size": "12107.0",
                "url": "10.10.21.122",
                "compute_name": "compute_122",
                "status": "active"
            }
        ]
    }
    

### Update StorageÂ¶

**Method: PUT**

> 
>     cloud_service_url/storage/640f3c61-91810c8f-b62e-d06726b6a748
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
status | active | text  
huuid |  | text  
provisioned_threshold |  | text  
resource_utilization_threshold |  | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Storage record updated successfully."
    }
    

### Show Storage SummaryÂ¶

**Method: GET**

> 
>     cloud_service_url/storagesummery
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
        "message": "Get storage summary data successfully",
        "data": {
            "storage_capacity": 2515,
            "storage_used": 1697.62
        }
    }
    

### Get VM Storage DetailsÂ¶

**Method: GET**

> 
>     cloud_service_url/vm_storagedata
>     
> 
> **Query Params**

Param | value  
---|---  
fetch | storage  
vmm_id | 1  
compute | 10.10.21.122  
vm_guid | 3e6915f1-3b95-11f0-a85c-4af0f2a1282d  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
### Get DiskQoSÂ¶

**Method: GET**

> 
>     cloud_service_url/diskqos
>     
> 
> **ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Disk QOS get successfully",
        "data": [
            {
                "id": "07bbac7c-db0a-11ea-ba92-daaef248d57f",
                "tier": "Platinum",
                "iops": 5120,
                "is_default": "y",
                "status": "y",
                "create_date": null,
                "update_date": "2020-08-10T18:34:31"
            },
            {
                "id": "a9fe396c-db05-11ea-ba92-daaef248d57f",
                "tier": "Silver",
                "iops": 1024,
                "is_default": "y",
                "status": "y",
                "create_date": null,
                "update_date": "2020-08-10T18:03:16"
            },
            {
                "id": "d8861930-db05-11ea-ba92-daaef248d57f",
                "tier": "Gold",
                "iops": 3072,
                "is_default": "y",
                "status": "y",
                "create_date": null,
                "update_date": "2020-08-10T18:04:34"
            }
        ]
    }
    

### Create DiskQoSÂ¶

DiskQoS added sucessfully

**Method: POST**

> 
>     cloud_service_url/diskqos
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
qos_name | newdel | text  
iops | 1525 | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Disk QOS added successfully."
    }
    

### Update DiskQoSÂ¶

Updates existing Disk QoS by ID

**Method: PUT**

> 
>     cloud_service_url/diskqos/e27b468b-508b-4cdd-aa82-0b85dcf1882f
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
qos_name | Platinum Edited | text  
iops | 5200 | text  
  
**Query Params**

Param | value  
---|---  
id | 07bbac7c-db0a-11ea-ba92-daaef248d57f  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Disk QOS updated successfully."
    }
    

### Delete DiskQoSÂ¶

Deletes Disk QoS by ID

**Method: DELETE**

> 
>     cloud_service_url/diskqos/07bbac7c-db0a-11ea-ba92-daaef248d57f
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
        "message": "Disk QOS  deleted successfully."
    }
    

### Get VIFÂ¶

Retrieves details of Virtual Interface (VIF) configurations and status.

**Method: GET**

> 
>     cloud_service_url/v3/vif?compute_url=10.10.21.122&vmm_id=1&nw_uuid=b5cc752e6b09dba0d145b848f8c8ef20
>     
> 
> **Query Params**

Param | value  
---|---  
vmm_ip | 10.10.24.54:30154  
compute_url | 10.10.21.122  
vmm_id | 1  
nw_uuid | b5cc752e6b09dba0d145b848f8c8ef20  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VIF fetched successfully",
        "data": [
            {
                "nw_uuid": "-",
                "name_label": "VM Network",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "0"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN400",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "400"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN500",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "500"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN999",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "999"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN424",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "424"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN100",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "100"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN200",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "200"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN550",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "550"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN412",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "412"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN551",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "551"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN421",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "421"
            },
            {
                "nw_uuid": "-",
                "name_label": "DPortGroup",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "0"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN300",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "300"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN700",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "700"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN413",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "413"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN411",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "411"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN431",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "431"
            },
            {
                "nw_uuid": "-",
                "name_label": "VLAN414",
                "mtu": "1500",
                "url": "10.10.21.122",
                "bridge": "",
                "compute_name": "VMware-122",
                "device": "-",
                "mac_addr": "-",
                "vlan_id": "414"
            }
        ]
    }
    

**Response: 500**

Response example:
    
    
    {
        "status": "error",
        "error_code": 104,
        "message": "Failed to fetch VIF."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VIF fetched successfully",
        "data": [
            {
                "device": "0",
                "mac_addr": "00:03:60:e0:f1:4d",
                "name_label": "VLAN-911",
                "ip": "None",
                "limit": "NA",
                "url": "http://10.10.21.31",
                "ipv4_allowed": "",
                "ipv6_allowed": ""
            },
            {
                "device": "0",
                "mac_addr": "00:03:60:d4:14:51",
                "name_label": "VLAN-911",
                "ip": "None",
                "limit": "NA",
                "url": "http://10.10.21.31",
                "ipv4_allowed": "",
                "ipv6_allowed": ""
            },
            {
                "device": "0",
                "mac_addr": "00:03:60:cf:2f:b9",
                "name_label": "VLAN-911",
                "ip": "None",
                "limit": "NA",
                "url": "http://10.10.21.31",
                "ipv4_allowed": "",
                "ipv6_allowed": ""
            },
            {
                "device": "0",
                "mac_addr": "00:03:60:1c:bf:e9",
                "name_label": "VLAN-911",
                "ip": "None",
                "limit": "1048576 Kbps",
                "url": "http://10.10.21.31",
                "ipv4_allowed": "",
                "ipv6_allowed": ""
            },
            {
                "device": "0",
                "mac_addr": "00:03:60:1c:bf:e9",
                "name_label": "VLAN-911",
                "ip": "None",
                "limit": "1048576 Kbps",
                "url": "http://10.10.21.31",
                "ipv4_allowed": "",
                "ipv6_allowed": ""
            },
            {
                "device": "0",
                "mac_addr": "00:03:60:1c:bf:e9",
                "name_label": "VLAN-911",
                "ip": "None",
                "limit": "NA",
                "url": "http://10.10.21.31",
                "ipv4_allowed": "",
                "ipv6_allowed": ""
            },
            {
                "device": "0",
                "mac_addr": "00:03:60:3b:34:db",
                "name_label": "VLAN-911",
                "ip": "None",
                "limit": "NA",
                "url": "http://10.10.21.31",
                "ipv4_allowed": "",
                "ipv6_allowed": ""
            },
            {
                "device": "0",
                "mac_addr": "00:03:60:2b:02:8a",
                "name_label": "VLAN-911",
                "ip": "None",
                "limit": "NA",
                "url": "http://10.10.21.31",
                "ipv4_allowed": "",
                "ipv6_allowed": ""
            },
            {
                "device": "0",
                "mac_addr": "00:03:60:2b:02:8a",
                "name_label": "VLAN-911",
                "ip": "None",
                "limit": "NA",
                "url": "http://10.10.21.31",
                "ipv4_allowed": "",
                "ipv6_allowed": ""
            }
        ]
    }
    

### Create VIFÂ¶

**Method: POST**

> 
>     cloud_service_url/vif
>     
> 
> **Body (** raw**)**
    
    
    {
        "vm_guid": "652abf17-d3c7-11ef-8783-8ac37624cd06",
        "ippool": "f4d1189b-b2d8-464b-87e6-44a582d08f54",
        "ip": "10.1.1.23",
        "network": "VLAN413",
        "network_id": "88283115-b3d9-4be1-a384-864b466c9b6d",
        "vlan": "413",
        "mac_address": "00:03:60:16:4b:ce",
        "schedule": "11-02-2025 06:59 PM"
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
        "message": "VIF job added successfully",
        "data": 43
    }
    

### Delete VIFÂ¶

**Method: DELETE**

> 
>     cloud_service_url/vif?device= 4002&mac_address=00:03:60:88:96:5a&vm_guid=86f29594-3adb-11f0-a85c-4af0f2a1282d&schedule=11-02-2025 07:04 PM&vif_ip=
>     
> 
> **Query Params**

Param | value  
---|---  
device | 4002  
mac_address | 00:03:60:88:96:5a  
vm_guid | 86f29594-3adb-11f0-a85c-4af0f2a1282d  
schedule | 11-02-2025 07:04 PM  
vif_ip |   
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VIF job Deleted successfully",
        "data": 131
    }
    

### Get SSH keys ListÂ¶

**Method: GET**

> 
>     cloud_service_url/ssh_keys
>     
> 
> **Body (** raw**)**
    
    
    

**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SSH Keys get successfully",
        "data": [
            {
                "id": 1,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "Test",
                "fingerprint": "d0:a6:89:52:f9:a6:ad:40:45:55:9d:c7:eb:56:66:69",
                "sshkey": "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAICdummyPUBLICKEYxxxxxxYHkW9tg6Gp test@example.com\n",
                "date": "2025-09-02T17:32:46",
                "date_modified": "2025-09-02T17:32:46"
            },
            {
                "id": 2,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "dssd",
                "fingerprint": "35:20:a2:80:9f:66:dd:3f:9e:a8:a1:b7:4a:93:c0:77",
                "sshkey": "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQDvASJjKegAxsn6oVzM7jcY3MUrF8WTM+ua212FdtcXxg2GmYyi3+ZhmkiGurkrah4+3FoshkcMr9TKtbniNEXRB0rWpYb4nsVIEj5RKx6munl8xEzvw2UPK43TRHpMQI+orvPHadNHjoz7Rk7ebCj2wnKKxd2Q96CYnWh6kyjqjIcHkRRxikKOdVffaYrM7ZdGpvLqyZjaFHkNT02J+u5mMEC6iW/dfGBHAx/UlOHz8pmkjLCbpcPeglTTLL99MmuktLA+/ZAfssPhu5t10Pje+wJw+nW6l0KdvzOYytOjsJKuz/8gRfVR8KdOHBOFfVJc4IZNz1ONzku99ohwmNTO83NdsUTvjIViN4GqKtO+qURW6J+GKhSLJ9+iqp/6Vi8ncxaxsQCj/N0HGwDH4+GCct2TD87Q2lReJIw72o1YAjc+crHJX3SdWy1Jt/UBC5inZNVByPz4xZCBpc3HiMAJGQZpSM85IVjGn2XZtlYACq5/GyLnkZKbi1MDDzw+43U= corp\\swapnil.bhusal@ESDS002699SB",
                "date": "2025-09-22T14:58:51",
                "date_modified": "2025-09-22T14:58:51"
            },
            {
                "id": 3,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "RSA (2048-bit)",
                "fingerprint": "d5:72:52:84:84:bc:6e:a6:1c:4a:1a:dd:ab:e5:74:7c",
                "sshkey": "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQC7qFTsmRPyz2Pgze8/wXNntDof28/ezrHUnaRfR0X6A/uQvlWsXapOqcLX linux-demo\n",
                "date": "2025-09-22T15:05:23",
                "date_modified": "2025-09-22T15:05:23"
            },
            {
                "id": 4,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "TestSix",
                "fingerprint": "cf:2d:15:77:ec:bd:6d:5b:d8:df:72:f9:40:c8:c0:75",
                "sshkey": "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAICG8+7l2b2V8fM1C5kL1P6sQ2R4J8XvQ1tH9 ed25519-demo",
                "date": "2025-09-23T15:34:53",
                "date_modified": "2025-09-23T15:34:53"
            },
            {
                "id": 5,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "TestTwo",
                "fingerprint": "ff:e7:5e:79:71:f5:d4:65:93:40:b5:a2:63:19:b0:fc",
                "sshkey": "ecdsa-sha2-nistp521 AAAAE2VjZHNhLXNoYTItbmlzdHA1MjEAAAAIbmlzdHA1...dXbJwrGRvuJeeWLTrcXyiXCJGUmg9R1S2gkzC7HC8pIyQleg== ecdsa521-demo",
                "date": "2025-09-23T15:59:09",
                "date_modified": "2025-09-23T15:59:09"
            },
            {
                "id": 6,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "RSA",
                "fingerprint": "7e:f4:49:70:ff:01:75:10:16:c2:b1:f1:16:c5:f8:de",
                "sshkey": "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQCXqCS97pTXDwmT9OeJoa6dFAxhiJFfIMpBLhe/xsNwT2VqJhpdzieGiGyND+FsWiH3lze54p243WHtOsIXzyJuENBAO/zLJ3g1BVhn9PKU88QT9OygRLh10KosCvygriUQZDsXbV4TEnKwQuebc9gqAXefmrzvsR6qsG6ZHo2cydaAgIfavTe8J6bMPxHpqjR+kLrai++Bi38f28VdhonwCxmlcie113BqcUho+XKjLR3wRrcL2EtIJJwOzT8UQel0zyy02GKGMdWoHzKbuRGZA95pOWBcXZC2CwjW8SFKGDx2v6imxQYi5KqHXLs3yFMyviOW8tDs6hQ0tcD3/EeR rsa-demo",
                "date": "2025-09-23T18:31:40",
                "date_modified": "2025-09-23T18:31:40"
            },
            {
                "id": 7,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "DSA",
                "fingerprint": "2f:ef:77:3b:17:f2:53:c1:d2:6b:b1:eb:e0:25:6c:98",
                "sshkey": "ssh-dss AAAAB3NzaC1kc3MAAACBAI5fW5HjPtEnT+6lcGq8XjiTlUXGIB90XMLNhgx3yfK9g5R/gIahtMb6Erx62xr0G0r0cnJL/uBQ1tetxc63i2eXYFxNCVY58rRZzYSZRU6gt59cNUty71gukgunmK5sE+AVik0wuDqEUOpop/t4jJoItGh4Xj+owZzDJpOwdH0/AAAAFQD4ykyFCOHjJt20C7bSDi2wNOoYbwAAAIB9mIvvqoizbIkW5s8TnZ/Fqsu4svBmQoHgozywKMBvOV7NeQVvdmeXI3WAKVN7EtKzbLXdI5poE0wXrvSs8lUTZEYZ2HokQkw1DhnQ4NUBddzH+b2JGf4M7iZaX2vRdijLVACwIxl9A9ijm0pbAWlGz8QyLyyn5zliBOfg/umQ+gAAAIBQ2JNbVH9AbKUm9x0MpJ+D0azrA/lAAHVyq7BwxHU9b2NVCq5IdmEMvJ1RnwNVHfMnafMtx13H8zllpmlC20jL54bvN6DqKMticLKY458L/WIxxlRA3kq0KkEJbfDEzy0fXg5W64cPgjc9EHKoGcXPIlTeKoCshFmhI8OVv1WT/g== dsa-demo",
                "date": "2025-09-23T18:31:57",
                "date_modified": "2025-09-23T18:31:57"
            },
            {
                "id": 8,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "ECDSA nistp256",
                "fingerprint": "58:86:2b:7b:ab:fe:f9:4d:3f:be:42:1b:97:06:b8:0a",
                "sshkey": "ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBCCUrpoELYAdVUBqyo8z68xBEj0ngHnwtIRyQR30uWyBOJ+C9I7acGtIXcEsmdgxT9BdYEZ3Fr1UFtMzgqn/AY8= ecdsa256-demo",
                "date": "2025-09-23T18:32:29",
                "date_modified": "2025-09-23T18:32:29"
            },
            {
                "id": 9,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "ECDSA nistp384",
                "fingerprint": "be:9b:66:a8:b3:26:64:59:50:5f:f2:a4:78:55:a6:2c",
                "sshkey": "ecdsa-sha2-nistp384 AAAAE2VjZHNhLXNoYTItbmlzdHAzODQAAAAIbmlzdHAzODQAAABhBIo5kYHLjSPqoRo/hrYhsAHHmCtAGfwBZnrpPFW6wFFyFx7rKqbpM3MiHAAXQaO9aCNgPuGvtb9Gsd3wRIQcMvrTSPfek4kumua8eKLxBpvQ9IEz72bC8Km5CGp5KJkfgg== ecdsa384-demo",
                "date": "2025-09-23T18:32:48",
                "date_modified": "2025-09-23T18:32:48"
            },
            {
                "id": 10,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "ECDSA nistp521",
                "fingerprint": "96:3e:75:8f:82:83:d4:0b:03:7f:b8:2c:d3:30:98:03",
                "sshkey": "ecdsa-sha2-nistp521 AAAAE2VjZHNhLXNoYTItbmlzdHA1MjEAAAAIbmlzdHA1MjEAAACFBAGEEU1dpDEMso7ma+UMh82RVxYqEhbqs+uvzDnnS9I9FmfMrKSP7LMErKpMkX+APxvbs4QN/92JCbZ30+SetCbd7wE+2i5swDWFg0GynxHQsOLVPH5Tme67VkyBh2m7i4wWgiNAG40bOgTS4ZXXgHKWfO7WHK44HJNGr9bQlIgzIhhIxA== ecdsa521-demo",
                "date": "2025-09-23T18:33:05",
                "date_modified": "2025-09-23T18:33:05"
            },
            {
                "id": 11,
                "uid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "name": "Ed25519 modern",
                "fingerprint": "80:44:f7:81:69:56:97:5d:f8:26:d8:9d:e7:3e:6a:35",
                "sshkey": "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDPZBHeifjQbdYjAfh2irhuObkKWgOwBDaEPB7mNSC3V ed25519-demo",
                "date": "2025-09-23T18:33:23",
                "date_modified": "2025-09-23T18:33:23"
            }
        ],
        "count": 11
    }
    

### Create SSH KeyÂ¶

**Method: POST**

> 
>     cloud_service_url/ssh_keys
>     
> 
> **Body (** raw**)**
    
    
    {"name":"sagartest123","sshkey":"ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQC1kjGYOTpoSJss+zaqlxgJ7vnjNglSYKt1Sa4uRA2RQI6NQwUIP7+SyptcUQhBiNy\/i\/9JJ2Al+MRnl\/FLzZaW3DBpa1uXxndIMnCvJ5JUrlRBoFpN4vv\/guYKUgNti7oLE2QV8A0ZEhyYsmwvLT2FohAYhjTx\/B09k7r9hNyisbkwSx5rXfRPtNHckwc5Xu7WSOA\/k0XqKbhWiv8crtr1niUpoNajDT2oeY7omtuJUh0LTy+1JcG+tgtuNioWBYcreS6pQN6ayz+sjk3i6oTlaBgkJIeXalr2AhHKibfYmTOXpgEOua2zgU4ZVrTPPc3Rd46IpKYY0Ij9h+Xjigsx root@k8s-master-temp"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SSH Key added successfully."
    }
    

### Delete SSH KeyÂ¶

**Method: DELETE**

> 
>     cloud_service_url/ssh_keys/1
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
        "message": "SSH Key  deleted successfully."
    }
    

### Create HSGÂ¶

**Method: POST**

> 
>     cloud_service_url/hsgs
>     
> 
> **Body (** raw**)**
    
    
    {
        "name":"Test_HSG_1",
        "vmm_id": 1,
        "entity_uuid": "3e6915f1-3b95-11f0-a85c-4af0f2a1282d",
        "network_id" : "",
        "subnet_id" : "5d42e0b3-b7af-44ee-bacd-07536ce005dc",
        "ips": ["10.10.10.106","10.10.10.107"],
        "vlan":"",
        "network":"",
        "gateway":"",
        "min_ram": 1,
        "max_ram": 2,
        "min_cpu": 1,
        "max_cpu": 2,
        "min_vms": 1,
        "max_vms": 2,
        "scale_up_cpu":2,
        "scale_down_cpu":1,
        "scale_up_ram":2,
        "scale_down_ram":1,
        "scale_type":1,
        "hsg_enable":0,
        "is_sdn":"no",
        "vm_network": "54e0353d-da7b-4ade-93f3-732987b3ef2f",
        "subnet_mask":""
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Update HSGÂ¶

**Method: PUT**

> 
>     cloud_service_url/hsgs/86f29594-3adb-11f0-a85c-4af0f2a1282d
>     
> 
> **Body (** raw**)**
    
    
    {
        "hsg_name":"Test_HSG_1",
        "vmm_id": 1,
        "entity_id": "4234063c-a6d1-b1b8-809f-1f107d194ef2",
        "network_id" : "",
        "subnet_id" : "5d42e0b3-b7af-44ee-bacd-07536ce005dc",
        "ips": ["10.10.10.108","10.10.10.109"],
        "vlan":"421",
        "network":"vlan-421",
        "gateway":"10.10.10.0",
        "min_ram": 1,
        "max_ram": 2,
        "min_cpu": 1,
        "max_cpu": 2,
        "min_vms": 1,
        "max_vms": 2,
        "scale_up_cpu":2,
        "scale_down_cpu":1,
        "scale_up_ram":2,
        "scale_down_ram":1,
        "scale_type":1,
        "hsg_enable":0,
        "is_sdn":"no",
        "vm_network": "54e0353d-da7b-4ade-93f3-732987b3ef2f",
        "subnet":""
    }
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Delete HSGÂ¶

**Method: DELETE**

> 
>     cloud_service_url/hsgs/227dafde-0bab-48b6-848d-976d2037930f
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
vmm_id | 1 | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Get HSGÂ¶

**Method: GET**

> 
>     cloud_service_url/hsgs/7c034b1a-0b8d-45c9-a328-aa087b3cacfe?vmm_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
vmm_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "No records found for HSG"
    }
    

### Get HSG list POD wiseÂ¶

**Method: GET**

> 
>     cloud_service_url/hsgs?vmm_id=1
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**Query Params**

Param | value  
---|---  
vmm_id | 1  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "HSGs get successfully",
        "data": [
            {
                "hsg_uuid": "269322da-ebf8-4df2-8a35-2341fd074eba",
                "name": "demo777",
                "entity_uuid": "420e5256-5970-9f25-2b7c-260b8c7d2ece",
                "min_cpu": "9",
                "max_cpu": "9",
                "min_ram": "12288",
                "max_ram": "12288",
                "min_vms": 2,
                "max_vms": 5,
                "scale_up_cpu": 2,
                "scale_up_ram": 2048,
                "scale_down_cpu": 1,
                "scale_down_ram": 1024,
                "scale_type": "Clone",
                "hsg_enable": 1,
                "lb_enable": 0,
                "creation_date": "2025-09-11 10:55:47",
                "modify_date": "None",
                "curr_vms": 7,
                "ips": [
                    {
                        "ip": "10.10.22.11",
                        "subnet": "255.255.255.128",
                        "gateway": "10.10.22.5",
                        "vlan": "700",
                        "mac_addr": "00:03:60:91:ab:b1",
                        "is_used": 1
                    },
                    {
                        "ip": "10.10.22.12",
                        "subnet": "255.255.255.128",
                        "gateway": "10.10.22.5",
                        "vlan": "700",
                        "mac_addr": "00:03:60:6a:3f:65",
                        "is_used": 1
                    },
                    {
                        "ip": "10.10.22.13",
                        "subnet": "255.255.255.128",
                        "gateway": "10.10.22.5",
                        "vlan": "700",
                        "mac_addr": "00:03:60:bd:6c:6a",
                        "is_used": 1
                    },
                    {
                        "ip": "10.10.22.14",
                        "subnet": "255.255.255.128",
                        "gateway": "10.10.22.5",
                        "vlan": "700",
                        "mac_addr": "00:03:60:8b:91:a7",
                        "is_used": 1
                    },
                    {
                        "ip": "10.10.22.42",
                        "subnet": "255.255.255.128",
                        "gateway": "10.10.22.5",
                        "vlan": "700",
                        "mac_addr": "00:03:60:ef:e3:cd",
                        "is_used": 1
                    }
                ],
                "vmm_id": "1",
                "vmm_name": "test-update"
            },
            {
                "hsg_uuid": "6f1e00fb-bf1b-4183-b34d-e2e2fae80807",
                "name": "HSG",
                "entity_uuid": "420ee14e-d14d-f7e4-7457-12d85caed865",
                "min_cpu": "4",
                "max_cpu": "4",
                "min_ram": "4096",
                "max_ram": "8192",
                "min_vms": 2,
                "max_vms": 2,
                "scale_up_cpu": 2,
                "scale_up_ram": 2,
                "scale_down_cpu": 1,
                "scale_down_ram": 1,
                "scale_type": "Clone",
                "hsg_enable": 1,
                "lb_enable": 0,
                "creation_date": "2025-08-29 19:13:06",
                "modify_date": "2025-08-29 19:13:06",
                "curr_vms": 2,
                "ips": [
                    {
                        "ip": "10.10.22.64",
                        "subnet": "255.255.254.0",
                        "gateway": "10.10.22.1",
                        "vlan": "421",
                        "mac_addr": "00:03:60:66:4a:05",
                        "is_used": 1
                    },
                    {
                        "ip": "10.10.22.73",
                        "subnet": "255.255.254.0",
                        "gateway": "10.10.22.1",
                        "vlan": "421",
                        "mac_addr": "00:03:60:d7:78:6b",
                        "is_used": 1
                    }
                ],
                "vmm_id": "1",
                "vmm_name": "test-update"
            },
            {
                "hsg_uuid": "77596f2e-21d1-4ef8-a208-c1004b370db5",
                "name": "test",
                "entity_uuid": "420e4675-8889-4c0f-0d81-dfb6c3f968b5",
                "min_cpu": "16",
                "max_cpu": "16",
                "min_ram": "29696",
                "max_ram": "29696",
                "min_vms": 2,
                "max_vms": 3,
                "scale_up_cpu": 3,
                "scale_up_ram": 1800,
                "scale_down_cpu": 2.5,
                "scale_down_ram": 1500,
                "scale_type": "Clone",
                "hsg_enable": 0,
                "lb_enable": 0,
                "creation_date": "2025-08-29 21:36:05",
                "modify_date": "None",
                "curr_vms": 0,
                "ips": [
                    {
                        "ip": "10.10.22.70",
                        "subnet": "255.255.254.0",
                        "gateway": "10.10.22.1",
                        "vlan": "421",
                        "mac_addr": "00:03:60:43:27:59",
                        "is_used": 0
                    },
                    {
                        "ip": "10.10.22.71",
                        "subnet": "255.255.254.0",
                        "gateway": "10.10.22.1",
                        "vlan": "421",
                        "mac_addr": "00:03:60:b3:d7:c9",
                        "is_used": 0
                    },
                    {
                        "ip": "10.10.22.76",
                        "subnet": "255.255.254.0",
                        "gateway": "10.10.22.1",
                        "vlan": "421",
                        "mac_addr": "00:03:60:98:90:dc",
                        "is_used": 0
                    }
                ],
                "vmm_id": "1",
                "vmm_name": "test-update"
            },
            {
                "hsg_uuid": "a56b9160-3e9b-418b-b022-00034ec9a62d",
                "name": "Test1",
                "entity_uuid": "420e1c9f-bda8-6a34-0ed8-ab5b414c3699",
                "min_cpu": "2",
                "max_cpu": "2",
                "min_ram": "4096",
                "max_ram": "4096",
                "min_vms": 2,
                "max_vms": 2,
                "scale_up_cpu": 2,
                "scale_up_ram": 2,
                "scale_down_cpu": 1,
                "scale_down_ram": 1,
                "scale_type": "Clone",
                "hsg_enable": 1,
                "lb_enable": 0,
                "creation_date": "2025-08-28 15:35:12",
                "modify_date": "2025-08-28 15:35:12",
                "curr_vms": 2,
                "ips": [
                    {
                        "ip": "10.10.22.80",
                        "subnet": "255.255.255.0",
                        "gateway": "10.10.22.1",
                        "vlan": "421",
                        "mac_addr": "00:03:60:f5:97:97",
                        "is_used": 1
                    },
                    {
                        "ip": "10.10.22.86",
                        "subnet": "255.255.255.0",
                        "gateway": "10.10.22.1",
                        "vlan": "421",
                        "mac_addr": "00:03:60:98:c7:6a",
                        "is_used": 1
                    }
                ],
                "vmm_id": "1",
                "vmm_name": "test-update"
            }
        ]
    }
    

### Get HSG Project-wiseÂ¶

**Method: GET**

> 
>     cloud_service_url/hsgs?vmm_id=1&project_wise=true
>     
> 
> **Query Params**

Param | value  
---|---  
vmm_id | 1  
project_wise | true  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "No records found for HSG"
    }
    

### Get VM BackupsÂ¶

**Method: GET**

> 
>     cloud_service_url/vmbackups/fa154d28-3c6b-11f0-a85c-4af0f2a1282d
>     
> 
> **Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Veeam backup data successfully retrieved.",
        "data": [
            {
                "type": "Incremental",
                "cnt": 9,
                "bk": "2024-04-07 22:07:30"
            },
            {
                "type": "Full",
                "cnt": 8,
                "bk": "2024-04-06 22:07:09"
            },
            {
                "type": "Incremental",
                "cnt": 5,
                "bk": "2024-04-05 22:06:59"
            },
            {
                "type": "Incremental",
                "cnt": 7,
                "bk": "2024-04-04 22:06:33"
            },
            {
                "type": "Incremental",
                "cnt": 2,
                "bk": "2024-04-03 22:06:05"
            },
            {
                "type": "Incremental",
                "cnt": 4,
                "bk": "2024-04-02 22:06:21"
            },
            {
                "type": "Incremental",
                "cnt": 6,
                "bk": "2024-04-01 22:05:54"
            },
            {
                "type": "Incremental",
                "cnt": 3,
                "bk": "2024-03-31 22:07:46"
            },
            {
                "type": "Full",
                "cnt": 1,
                "bk": "2024-03-30 22:07:18"
            }
        ]
    }
    

### Get VM BackupÂ¶

**Method: GET**

> 
>     cloud_service_url/vmbackups/fa154d28-3c6b-11f0-a85c-4af0f2a1282d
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
        "message": "Veeam backup data successfully retrieved.",
        "data": [
            {
                "type": "Incremental",
                "cnt": 9,
                "bk": "2024-04-07 22:07:30"
            },
            {
                "type": "Full",
                "cnt": 8,
                "bk": "2024-04-06 22:07:09"
            },
            {
                "type": "Incremental",
                "cnt": 5,
                "bk": "2024-04-05 22:06:59"
            },
            {
                "type": "Incremental",
                "cnt": 7,
                "bk": "2024-04-04 22:06:33"
            },
            {
                "type": "Incremental",
                "cnt": 2,
                "bk": "2024-04-03 22:06:05"
            },
            {
                "type": "Incremental",
                "cnt": 4,
                "bk": "2024-04-02 22:06:21"
            },
            {
                "type": "Incremental",
                "cnt": 6,
                "bk": "2024-04-01 22:05:54"
            },
            {
                "type": "Incremental",
                "cnt": 3,
                "bk": "2024-03-31 22:07:46"
            },
            {
                "type": "Full",
                "cnt": 1,
                "bk": "2024-03-30 22:07:18"
            }
        ]
    }
    

### Get Veeam SettingÂ¶

**Method: GET**

> 
>     cloud_service_url/veeamsettings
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
        "message": "Veeam settings fetch successfully",
        "data": [
            {
                "setting_id": 3,
                "configuration": {
                    "veeam_api_url": "http://veeamsettings.url",
                    "veeam_username": "test",
                    "veeam_password": "test@123"
                },
                "status": "y",
                "type": "veeam_api"
            }
        ]
    }
    

### Create Veeam SettingÂ¶

**Method: POST**

> 
>     cloud_service_url/veeamsettings
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
veeam_api_url | https://10.10.21.81:9443/api | text  
veeam_username | administrator | text  
veeam_password | supp0rt$ESDS | text  
type | veeam_api | text  
status | y | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VeeamSetting added successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VeeamSetting updated successfully."
    }
    

### Get Cloud AdvisorÂ¶

Retrieves a list of cloud optimization recommendations for cost, performance, and security

**Method: GET**

> 
>     cloud_service_url/cloud_advisor
>     
> 
> **ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Cloud advisor get successfully",
        "data": [
            {
                "id": 54,
                "vm_guid": "2d7a9786-76a5-11f0-9a40-2af85a36bdd1",
                "vm_name": "VM_CLONE_Clone1",
                "vm_uuid": "420ee17b-b79f-51d8-4e80-f7ab7114605b",
                "disk_id": 433,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:22"
            },
            {
                "id": 53,
                "vm_guid": "2c6eaa3c-76a5-11f0-9a40-2af85a36bdd1",
                "vm_name": "VM_CLONE_Clone2",
                "vm_uuid": "420edfb3-c63e-8866-f37e-708276ba1faf",
                "disk_id": 432,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:22"
            },
            {
                "id": 49,
                "vm_guid": "3c9330da-769e-11f0-9a40-2af85a36bdd1",
                "vm_name": "Test-Multiple-IP_VM9",
                "vm_uuid": "420e95ec-44aa-3404-fbbe-f0079c7936de",
                "disk_id": 424,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:22"
            },
            {
                "id": 45,
                "vm_guid": "3becbce3-769e-11f0-9a40-2af85a36bdd1",
                "vm_name": "Test-Multiple-IP_VM2",
                "vm_uuid": "420e7bbd-330e-85b5-4e18-32e21a9af4e0",
                "disk_id": 423,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:21"
            },
            {
                "id": 43,
                "vm_guid": "3b9ed65e-769e-11f0-9a40-2af85a36bdd1",
                "vm_name": "Test-Multiple-IP_VM3",
                "vm_uuid": "420e7471-f1b4-dd21-5e5f-1baed8432508",
                "disk_id": 422,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:21"
            },
            {
                "id": 42,
                "vm_guid": "1ac39c22-769c-11f0-9a40-2af85a36bdd1",
                "vm_name": "Test-IP",
                "vm_uuid": "420e5308-2bd8-cbe2-7975-c45940ee1d19",
                "disk_id": 421,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:21"
            },
            {
                "id": 41,
                "vm_guid": "00af3c59-7139-11f0-9a40-2af85a36bdd1",
                "vm_name": "Multi_VMs",
                "vm_uuid": "420ef935-dca9-affe-fda2-439f6c6b7ad9",
                "disk_id": 401,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 1000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 1000, \"old_min_iops\": 1000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "7117a498-41c3-11ea-9e9a-0242ac110003,",
                "gid": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab,",
                "last_updated": "2025-09-11T00:01:19"
            },
            {
                "id": 40,
                "vm_guid": "c39b073b-712e-11f0-9a40-2af85a36bdd1",
                "vm_name": "VMware-Multiple-VM",
                "vm_uuid": "420e8e35-dcf8-5336-38d0-3e4badb0f925",
                "disk_id": 399,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:19"
            },
            {
                "id": 39,
                "vm_guid": "2203abcc-6ece-11f0-9a40-2af85a36bdd1",
                "vm_name": "demo-ta-bug-old",
                "vm_uuid": "420eac03-a967-a01b-b12a-6e633e607c05",
                "disk_id": 398,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 502 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 502, \"old_min_iops\": 502}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "035647a2-6eca-11f0-b52f-ae0f3a8de102,",
                "gid": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab,",
                "last_updated": "2025-09-11T00:01:19"
            },
            {
                "id": 38,
                "vm_guid": "04990934-6e0b-11f0-9a40-2af85a36bdd1",
                "vm_name": "integration-test-vm-a8da453f-2",
                "vm_uuid": "420ed2ce-7f59-b35c-9dec-6062db265a43",
                "disk_id": 389,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 502 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 502, \"old_min_iops\": 502}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:18"
            },
            {
                "id": 37,
                "vm_guid": "a2f6aa65-6dd3-11f0-9a40-2af85a36bdd1",
                "vm_name": "Sagar_clone_Clone2",
                "vm_uuid": "420e0f4e-7478-198f-bd55-9f60d995eb3d",
                "disk_id": 381,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 10240 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 10240, \"old_min_iops\": 10240}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:18"
            },
            {
                "id": 36,
                "vm_guid": "a237811e-6dd3-11f0-9a40-2af85a36bdd1",
                "vm_name": "Sagar_clone_Clone1",
                "vm_uuid": "420ea88c-93bb-0472-ac34-dd7002862dc0",
                "disk_id": 380,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 10240 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 10240, \"old_min_iops\": 10240}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:17"
            },
            {
                "id": 35,
                "vm_guid": "d2fc096b-6dd0-11f0-9a40-2af85a36bdd1",
                "vm_name": "Sagar-Test-VM-1",
                "vm_uuid": "420ec207-af0d-0f89-d3e7-925258ed627a",
                "disk_id": 379,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 10240 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 10240, \"old_min_iops\": 10240}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:17"
            },
            {
                "id": 34,
                "vm_guid": "103399ba-6d23-11f0-97bc-7eaf8bff816c",
                "vm_name": "Static_VM",
                "vm_uuid": "420e4711-a436-80c3-349a-f00411b80a7d",
                "disk_id": 374,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 501 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 501, \"old_min_iops\": 501}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:17"
            },
            {
                "id": 33,
                "vm_guid": "2cdd33aa-6d21-11f0-97bc-7eaf8bff816c",
                "vm_name": "Dynamic_VM",
                "vm_uuid": "420e7034-8069-6bd8-0234-7c72479ebe0d",
                "disk_id": 370,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:17"
            },
            {
                "id": 32,
                "vm_guid": "2f6db573-6d12-11f0-97bc-7eaf8bff816c",
                "vm_name": "sdn-vm-internal-net1-subnet2",
                "vm_uuid": "420e1a33-2859-de60-cd0a-bac205875ced",
                "disk_id": 367,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:15"
            },
            {
                "id": 31,
                "vm_guid": "3de15cac-6d0d-11f0-97bc-7eaf8bff816c",
                "vm_name": "sdn-vm-internal-net2",
                "vm_uuid": "420e908a-0c1a-8733-4aa3-38242259657e",
                "disk_id": 363,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:14"
            },
            {
                "id": 30,
                "vm_guid": "db4428db-6d0b-11f0-97bc-7eaf8bff816c",
                "vm_name": "sdn-vm-internal-net1",
                "vm_uuid": "420e3aeb-f8f0-36b1-de71-b6f3d5c25436",
                "disk_id": 360,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:14"
            },
            {
                "id": 29,
                "vm_guid": "dc45e3a3-6d04-11f0-97bc-7eaf8bff816c",
                "vm_name": "Swapnil_SDN_VM2",
                "vm_uuid": "420e59f1-8d0a-fece-11cf-26b68ad0ec50",
                "disk_id": 359,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:14"
            },
            {
                "id": 28,
                "vm_guid": "4689c4a9-6c74-11f0-97bc-7eaf8bff816c",
                "vm_name": "testlqi",
                "vm_uuid": "420e802e-2bc1-153a-6f8b-df6bd62f02f2",
                "disk_id": 355,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:14"
            },
            {
                "id": 26,
                "vm_guid": "2cfeac2e-6c72-11f0-97bc-7eaf8bff816c",
                "vm_name": "testzwy",
                "vm_uuid": "420eabd4-664c-e7f4-ee13-4049f1495d68",
                "disk_id": 354,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:13"
            },
            {
                "id": 25,
                "vm_guid": "16580987-6c70-11f0-97bc-7eaf8bff816c",
                "vm_name": "testqkl",
                "vm_uuid": "420efe7f-ce5c-d44a-7785-1f144e955d97",
                "disk_id": 353,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:13"
            },
            {
                "id": 24,
                "vm_guid": "6069c6bb-6c6f-11f0-97bc-7eaf8bff816c",
                "vm_name": "testqmp",
                "vm_uuid": "420e9355-f2c0-ac5e-d7e7-d8e0caa87c78",
                "disk_id": 352,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:13"
            },
            {
                "id": 23,
                "vm_guid": "48bd5af8-6c6d-11f0-97bc-7eaf8bff816c",
                "vm_name": "testljd",
                "vm_uuid": "420e56a3-36f1-007c-5dd8-dc58b513b5fb",
                "disk_id": 351,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:13"
            },
            {
                "id": 22,
                "vm_guid": "3b396870-6ba6-11f0-97bc-7eaf8bff816c",
                "vm_name": "testapx",
                "vm_uuid": "4216ac0d-99d5-735f-e073-39bad7a0f0ff",
                "disk_id": 339,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:01:08"
            },
            {
                "id": 20,
                "vm_guid": "03ac2ee4-6158-11f0-9839-a21906181b0f",
                "vm_name": "Swapnil_VM_hsg_clone_57898",
                "vm_uuid": "420e239a-3a07-d202-d228-f94ec17bddf8",
                "disk_id": 191,
                "notification": "Disk IOPS Recommendation for 'Hard disk 2': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:00:49"
            },
            {
                "id": 19,
                "vm_guid": "01ce8d06-6158-11f0-9839-a21906181b0f",
                "vm_name": "Swapnil_VM_hsg_clone_42583",
                "vm_uuid": "420e7ade-0d8a-269c-ffe0-18a2d89cc3ce",
                "disk_id": 189,
                "notification": "Disk IOPS Recommendation for 'Hard disk 2': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:00:49"
            },
            {
                "id": 18,
                "vm_guid": "71a5f357-614b-11f0-9839-a21906181b0f",
                "vm_name": "Clone1_Clone1_hsg_clone_24933",
                "vm_uuid": "420ea9b0-7829-e9cd-1bc2-a38a356c413a",
                "disk_id": 184,
                "notification": "Disk IOPS Recommendation for 'Hard disk 2': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:00:48"
            },
            {
                "id": 16,
                "vm_guid": "c7f02af8-614a-11f0-9839-a21906181b0f",
                "vm_name": "Clone1_Clone1_hsg_clone_74723",
                "vm_uuid": "420ea90a-e401-9aeb-d477-d54df54272cf",
                "disk_id": 180,
                "notification": "Disk IOPS Recommendation for 'Hard disk 2': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:00:48"
            },
            {
                "id": 15,
                "vm_guid": "c9180d42-614a-11f0-9839-a21906181b0f",
                "vm_name": "Clone1_Clone1_hsg_clone_49186",
                "vm_uuid": "420ee17f-75fb-ba6c-4236-f0637b188584",
                "disk_id": 182,
                "notification": "Disk IOPS Recommendation for 'Hard disk 2': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:00:48"
            },
            {
                "id": 14,
                "vm_guid": "c38fb6cd-6143-11f0-9839-a21906181b0f",
                "vm_name": "Check-SSH-Key",
                "vm_uuid": "420ec0b8-ea7f-7c76-4599-390fae25c55a",
                "disk_id": 172,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 100000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 100000, \"old_min_iops\": 100000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:00:47"
            },
            {
                "id": 13,
                "vm_guid": "a9624175-6141-11f0-9839-a21906181b0f",
                "vm_name": "Clone1_Clone2",
                "vm_uuid": "420eb17f-d7ab-70af-5988-e0633a2488a6",
                "disk_id": 166,
                "notification": "Disk IOPS Recommendation for 'Hard disk 2': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:00:46"
            },
            {
                "id": 11,
                "vm_guid": "8d3d91b0-5d4d-11f0-9839-a21906181b0f",
                "vm_name": "Swapnil_VM",
                "vm_uuid": "420eb45a-618e-f5f9-76de-73d2f2dc24f5",
                "disk_id": 164,
                "notification": "Disk IOPS Recommendation for 'Hard disk 2': You may adjust Disk IOPS from 50000 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 50000, \"old_min_iops\": 50000}",
                "status": "y",
                "actionstatus": "pending",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-09-11T00:00:45"
            },
            {
                "id": 6,
                "vm_guid": "acde1831-58cb-11f0-9839-a21906181b0f",
                "vm_name": "Web-Server-1",
                "vm_uuid": "420eb284-8092-2066-cab7-2d897258e46e",
                "disk_id": 19,
                "notification": "Disk IOPS Recommendation for 'Hard disk 1': You may adjust Disk IOPS from 10240 to 500 to better match actual demand.",
                "action": "disk_iops_resize",
                "action_details": "{\"min_iops\": 500, \"max_iops\": 500, \"old_max_iops\": 10240, \"old_min_iops\": 10240}",
                "status": "y",
                "actionstatus": "completed",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-08-04T16:30:18"
            },
            {
                "id": 5,
                "vm_guid": "acde1831-58cb-11f0-9839-a21906181b0f",
                "vm_name": "Web-Server-1",
                "vm_uuid": "420eb284-8092-2066-cab7-2d897258e46e",
                "disk_id": 0,
                "notification": "RAM and CPU Recommendation: You may resize RAM from 16 GB to 2 GB and CPU from 8 CPUs to 2 CPU based on current usage.",
                "action": "vm_resize",
                "action_details": "{\"min_ram\": 2, \"max_ram\": 2, \"min_cpu\": 2, \"max_cpu\": 2, \"old_max_ram\": 16, \"old_min_ram\": 16, \"old_max_cpu\": 8, \"old_min_cpu\": 8}",
                "status": "y",
                "actionstatus": "completed",
                "uid": "4,",
                "gid": "4,",
                "last_updated": "2025-08-04T14:02:00"
            }
        ],
        "total_count": 35,
        "count": 35
    }
    

### Get VM PoliciesÂ¶

**Method: GET**

> 
>     cloud_service_url/vm_policies
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**Query Params**

Param | value  
---|---  
description | Mac OS 1  
  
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
        "message": "VM Policies fetched successfully.",
        "data": {
            "ram": "Memory intensive",
            "cpu": "CPU intensive",
            "random": "General"
        },
        "count": 3
    }
    

### Get VM Activity DataÂ¶

**Method: GET**

> 
>     cloud_service_url/v3/vmactivitydata?vm_guid=fa154d28-3c6b-11f0-a85c-4af0f2a1282d
>     
> 
> **Query Params**

Param | value  
---|---  
vm_guid | fa154d28-3c6b-11f0-a85c-4af0f2a1282d  
  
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
        "message": "Activity log fetched successfully",
        "data": [
            {
                "id": 1,
                "vm_guid": null,
                "uno": 1,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "executing",
                "error": 3,
                "schedule_time": 1688459520,
                "schedule_status": "y",
                "uid": "['404d1956-1a44-11ee-9fec-c60f671f5f1b']",
                "gid": "['5aaa526b-1a44-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 14:05:58",
                "date": "2023-07-04T14:05:58",
                "vmm_name": "Default_POD"
            },
            {
                "id": 2,
                "vm_guid": null,
                "uno": 2,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "executing",
                "error": 3,
                "schedule_time": 1688459640,
                "schedule_status": "y",
                "uid": "['6e4791e2-1a44-11ee-a75a-c60f671f5f1b']",
                "gid": "['2ba957a6-1a44-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 14:05:58",
                "date": "2023-07-04T14:05:58",
                "vmm_name": "Default_POD"
            },
            {
                "id": 4,
                "vm_guid": null,
                "uno": 4,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "Initiated",
                "error": 2,
                "schedule_time": 1688461800,
                "schedule_status": "y",
                "uid": "['4ee1092a-1a47-11ee-93b2-c60f671f5f1b']",
                "gid": "['a1e77e53-1a47-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 14:42:32",
                "date": "2023-07-04T14:42:23",
                "vmm_name": "Default_POD"
            },
            {
                "id": 5,
                "vm_guid": null,
                "uno": 5,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "Initiated",
                "error": 2,
                "schedule_time": 1688463120,
                "schedule_status": "y",
                "uid": "['3c704c22-1a44-11ee-af3e-c60f671f5f1b']",
                "gid": "['6888285c-1a44-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 15:04:53",
                "date": "2023-07-04T15:04:51",
                "vmm_name": "Default_POD"
            },
            {
                "id": 6,
                "vm_guid": null,
                "uno": 6,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "Initiated",
                "error": 2,
                "schedule_time": 1688467200,
                "schedule_status": "y",
                "uid": "['7fbb9dfe-1a55-11ee-9f93-c60f671f5f1b']",
                "gid": "['41f999e4-1a55-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 16:15:36",
                "date": "2023-07-04T16:15:35",
                "vmm_name": "Default_POD"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Activity log fetched successfully",
        "data": [
            {
                "id": 1,
                "vm_guid": null,
                "uno": 1,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "executing",
                "error": 3,
                "schedule_time": 1688459520,
                "schedule_status": "y",
                "uid": "['404d1956-1a44-11ee-9fec-c60f671f5f1b']",
                "gid": "['5aaa526b-1a44-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 14:05:58",
                "date": "2023-07-04T14:05:58",
                "vmm_name": "Default_POD"
            },
            {
                "id": 2,
                "vm_guid": null,
                "uno": 2,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "executing",
                "error": 3,
                "schedule_time": 1688459580,
                "schedule_status": "y",
                "uid": "['2c4233e2-1a44-11ee-ab7c-c60f671f5f1b']",
                "gid": "['5aaa526b-1a44-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 14:05:58",
                "date": "2023-07-04T14:05:58",
                "vmm_name": "Default_POD"
            },
            {
                "id": 3,
                "vm_guid": null,
                "uno": 3,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "executing",
                "error": 3,
                "schedule_time": 1688459640,
                "schedule_status": "y",
                "uid": "['6e4791e2-1a44-11ee-a75a-c60f671f5f1b']",
                "gid": "['2ba957a6-1a44-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 14:05:58",
                "date": "2023-07-04T14:05:58",
                "vmm_name": "Default_POD"
            },
            {
                "id": 4,
                "vm_guid": null,
                "uno": 4,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "Initiated",
                "error": 2,
                "schedule_time": 1688461800,
                "schedule_status": "y",
                "uid": "['4ee1092a-1a47-11ee-93b2-c60f671f5f1b']",
                "gid": "['a1e77e53-1a47-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 14:42:32",
                "date": "2023-07-04T14:42:23",
                "vmm_name": "Default_POD"
            },
            {
                "id": 5,
                "vm_guid": null,
                "uno": 5,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "Initiated",
                "error": 2,
                "schedule_time": 1688463120,
                "schedule_status": "y",
                "uid": "['3c704c22-1a44-11ee-af3e-c60f671f5f1b']",
                "gid": "['6888285c-1a44-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 15:04:53",
                "date": "2023-07-04T15:04:51",
                "vmm_name": "Default_POD"
            },
            {
                "id": 6,
                "vm_guid": null,
                "uno": 6,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJwYXJhbXMiOiAie1widm1tX2lkXCI6IFwiMVwiLCBcImhvc3RfdXVpZFwiOiBcImMzNGEyNGE5LTAzMTMtNDQ5OC1hYjZhLWFjNGU0NDI0NTA4NlwiLCBcInZtX25hbWVcIjogXCJSYWh1bFBBX3ZtXzA0MDcwMjAzXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwidWlkXCI6IFtcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYlwiXSwgXCJnaWRcIjogW1wiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCJdLCBcInVpZF9zdHJcIjogXCIyYzQyMzNlMi0xYTQ0LTExZWUtYWI3Yy1jNjBmNjcxZjVmMWJcIiwgXCJnaWRfc3RyXCI6IFwiNWFhYTUyNmItMWE0NC0xMWVlLTliNTEtYzYwZjY3MWY1ZjFiXCIsIFwidXNlclwiOiBcIjJjNDIzM2UyLTFhNDQtMTFlZS1hYjdjLWM2MGY2NzFmNWYxYjpSYWh1bCBQQVwiLCBcInVybFwiOiBcIjEwLjEwLjEwLjEwXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjEwLjEwLjEwL3RlbXBsYXRlcy9DZW50T1MtVGVtcGxhdGUub3ZmXCIsIFwic3JfdXVpZFwiOiBcIjVmYmM1NGQ0LTY3YzkwYTkwLTk0ODItNmNhZThiMmY3Mzg4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDIwNDgsIFwibWF4X3JhbVwiOiAyMDQ4fQ==",
                "status": "Initiated",
                "error": 2,
                "schedule_time": 1688467200,
                "schedule_status": "y",
                "uid": "['7fbb9dfe-1a55-11ee-9f93-c60f671f5f1b']",
                "gid": "['41f999e4-1a55-11ee-9b51-c60f671f5f1b']",
                "hsg_uno": null,
                "is_resources_free": null,
                "last_updated": "2023-07-04 16:15:36",
                "date": "2023-07-04T16:15:35",
                "vmm_name": "Default_POD"
            }
        ]
    }
    

### Get VM Uptime ReportÂ¶

**Method: GET**

> 
>     cloud_service_url/reports/vm/uptime?vm_guid=fa154d28-3c6b-11f0-a85c-4af0f2a1282d&from_date=2025-05-27 15:35:59&to_date=2025-05-28 15:45:59
>     
> 
> **Query Params**

Param | value  
---|---  
vm_guid | fa154d28-3c6b-11f0-a85c-4af0f2a1282d  
from_date | 2025-05-27 15:35:59  
to_date | 2025-05-28 15:45:59  
  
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
        "message": "VM uptime get successfully.",
        "data": {
            "vm_guid": "fa154d28-3c6b-11f0-a85c-4af0f2a1282d",
            "vm_uuid": "420e2106-47eb-5b03-c417-86a8e42cb9ac",
            "vm_name": "TestVMMS",
            "creation_time": "Thu May 29 14:32:26 2025",
            "records": []
        }
    }
    

### Get VM Disk ReportÂ¶

**Method: GET**

> 
>     cloud_service_url/report/vmdisk?limit=5&offset=0
>     
> 
> **Query Params**

Param | value  
---|---  
limit | 5  
offset | 0  
search_text | e7e8112a-d6fc-11ef-99aa-8a0408c15342  
vm_guid | 46557e90-25fa-11ee-8e9e-36de45bbb37b  
  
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
        "message": "",
        "data": [
            {
                "vm_guid": "3e6915f1-3b95-11f0-a85c-4af0f2a1282d",
                "vm_uuid": "420eeae7-2380-2932-b50e-80d1a200fd12",
                "vmm_id": 1,
                "vm_name": "dfghjnk_Clone1",
                "additional_vm_name": "xyz",
                "compute_type": "vmware",
                "url": "10.10.21.122",
                "vmencrypted": "no",
                "disk_data": [
                    {
                        "id": 227,
                        "disk_device": 0,
                        "disk_name": "Hard disk 1",
                        "diskiops": 500,
                        "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                        "disk_size": 30,
                        "disk_uuid": "6000C29e-2d95-5735-8a91-ab6ebf6caaa2",
                        "iops_class": "Fixed",
                        "encrypted": "no"
                    }
                ]
            },
            {
                "vm_guid": "07d9bed1-3b93-11f0-a85c-4af0f2a1282d",
                "vm_uuid": "420ea714-e119-efc9-48a1-15cf3a767711",
                "vmm_id": 1,
                "vm_name": "test-web-vm-clone_Clone1",
                "additional_vm_name": "",
                "compute_type": "vmware",
                "url": "10.10.21.122",
                "vmencrypted": "no",
                "disk_data": [
                    {
                        "id": 226,
                        "disk_device": 0,
                        "disk_name": "Hard disk 1",
                        "diskiops": 500,
                        "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                        "disk_size": 30,
                        "disk_uuid": "6000C29e-5f64-d1e0-1413-ee389f103f7b",
                        "iops_class": "Fixed",
                        "encrypted": "no"
                    }
                ]
            },
            {
                "vm_guid": "86f29594-3adb-11f0-a85c-4af0f2a1282d",
                "vm_uuid": "420e2004-081b-5f11-4b5a-62e9b890ccf8",
                "vmm_id": 1,
                "vm_name": "test-db-vm",
                "additional_vm_name": "test-db-vm",
                "compute_type": "vmware",
                "url": "10.10.21.122",
                "vmencrypted": "no",
                "disk_data": [
                    {
                        "id": 223,
                        "disk_device": 0,
                        "disk_name": "Hard disk 1",
                        "diskiops": 500,
                        "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                        "disk_size": 30,
                        "disk_uuid": "6000C29a-f059-41aa-872d-101426ed691b",
                        "iops_class": "Fixed",
                        "encrypted": "no"
                    }
                ]
            },
            {
                "vm_guid": "639f2e61-3adb-11f0-a85c-4af0f2a1282d",
                "vm_uuid": "420e88c2-d4f5-7806-2854-2be5dcb18ec9",
                "vmm_id": 1,
                "vm_name": "test-app-vm",
                "additional_vm_name": "test-app-vm",
                "compute_type": "vmware",
                "url": "10.10.21.122",
                "vmencrypted": "no",
                "disk_data": [
                    {
                        "id": 222,
                        "disk_device": 0,
                        "disk_name": "Hard disk 1",
                        "diskiops": 500,
                        "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                        "disk_size": 30,
                        "disk_uuid": "6000C298-81bd-a836-703e-e5b30594de30",
                        "iops_class": "Fixed",
                        "encrypted": "no"
                    }
                ]
            },
            {
                "vm_guid": "10a23eea-3ad0-11f0-a85c-4af0f2a1282d",
                "vm_uuid": "420ee303-c465-d97d-f2c1-21b6f7eb7ba6",
                "vmm_id": 1,
                "vm_name": "test-web-vm",
                "additional_vm_name": "test-web-vm",
                "compute_type": "vmware",
                "url": "10.10.21.122",
                "vmencrypted": "no",
                "disk_data": [
                    {
                        "id": 218,
                        "disk_device": 0,
                        "disk_name": "Hard disk 1",
                        "diskiops": 500,
                        "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                        "disk_size": 30,
                        "disk_uuid": "6000C296-873e-7c48-3c0a-1df305b5a1b0",
                        "iops_class": "Fixed",
                        "encrypted": "no"
                    }
                ]
            }
        ],
        "total_count": 29,
        "count": 5
    }
    

### Get VM OutageÂ¶

**Method: GET**

> 
>     cloud_service_url/vmavailability?from_date=2024-07-10 17:44:19&to_date=2024-08-14 12:01:01&vm_guid[0]=a53dc77c-531a-11ef-b3a8-2a32c87fa475&vm_guid[1]=aa4bdfa9-531a-11ef-b3a8-2a32c87fa475&vm_guid[2]=aac23671-531a-11ef-b3a8-2a32c87fa475&vm_guid[3]=aa75fe71-531a-11ef-b3a8-2a32c87fa475&vm_guid[4]=a3e91459-531a-11ef-b3a8-2a32c87fa475&vm_guid[5]=a4604ec0-531a-11ef-b3a8-2a32c87fa475&vm_guid[6]=a4ae49e2-531a-11ef-b3a8-2a32c87fa475&vm_guid[7]=a53dc77c-531a-11ef-b3a8-2a32c87fa475&vm_guid[8]=a667d0ea-531a-11ef-b3a8-2a32c87fa475&vm_guid[9]=a69f18c9-531a-11ef-b3a8-2a32c87fa472
>     
> 
> **Body (** raw**)**
    
    
    

**Query Params**

Param | value  
---|---  
from_date | 2024-07-10 17:44:19  
to_date | 2024-08-14 12:01:01  
vm_guid[0] | a53dc77c-531a-11ef-b3a8-2a32c87fa475  
vm_guid[1] | aa4bdfa9-531a-11ef-b3a8-2a32c87fa475  
vm_guid[2] | aac23671-531a-11ef-b3a8-2a32c87fa475  
vm_guid[3] | aa75fe71-531a-11ef-b3a8-2a32c87fa475  
vm_guid[4] | a3e91459-531a-11ef-b3a8-2a32c87fa475  
vm_guid[5] | a4604ec0-531a-11ef-b3a8-2a32c87fa475  
vm_guid[6] | a4ae49e2-531a-11ef-b3a8-2a32c87fa475  
vm_guid[7] | a53dc77c-531a-11ef-b3a8-2a32c87fa475  
vm_guid[8] | a667d0ea-531a-11ef-b3a8-2a32c87fa475  
vm_guid[9] | a69f18c9-531a-11ef-b3a8-2a32c87fa472  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM Outage Report retrieved successfully.",
        "data": {
            "5e9acda9-66ab-11ef-a557-32f5d36692bb": {
                "percentage": "96.81",
                "outages": [
                    {
                        "id": "65d3b697-66ab-11ef-a557-32f5d36692bb",
                        "vm_guid": "5e9acda9-66ab-11ef-a557-32f5d36692bb",
                        "vm_uuid": "420ef684-afda-e7df-817a-134f50d9547d",
                        "vm_name": "SSS-VM-OpSt-QA-1_hsg_clone_30940",
                        "start_time": "2024-08-30T13:43:26",
                        "end_time": "2024-08-30T13:51:43",
                        "downtime": 497,
                        "vmx_file": "SSS-VM-OpSt-QA-1_hsg_clone_30940.vmx",
                        "host_uuid": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
                        "vm_status": "up",
                        "is_deleted": "no",
                        "date": "2024-08-30T14:09:40",
                        "last_updated": "2024-08-30T14:09:40"
                    }
                ]
            },
            "5faf7f08-66ab-11ef-a557-32f5d36692bb": {
                "percentage": "96.57",
                "outages": [
                    {
                        "id": "675bb6b5-66ab-11ef-a557-32f5d36692bb",
                        "vm_guid": "5faf7f08-66ab-11ef-a557-32f5d36692bb",
                        "vm_uuid": "420ec98c-3d82-be83-cf72-ec8b83c9f6b4",
                        "vm_name": "SSS-VM-OpSt-QA-1_hsg_clone_85972",
                        "start_time": "2024-08-30T13:43:26",
                        "end_time": "2024-08-30T13:51:34",
                        "downtime": 488,
                        "vmx_file": "SSS-VM-OpSt-QA-1_hsg_clone_85972.vmx",
                        "host_uuid": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
                        "vm_status": "up",
                        "is_deleted": "no",
                        "date": "2024-08-30T14:09:43",
                        "last_updated": "2024-08-30T14:09:43"
                    }
                ]
            },
            "70ea069f-6697-11ef-a557-32f5d36692bb": {
                "percentage": "69.61",
                "outages": [
                    {
                        "id": "8607d3f2-6697-11ef-a557-32f5d36692bb",
                        "vm_guid": "70ea069f-6697-11ef-a557-32f5d36692bb",
                        "vm_uuid": "420e8265-dc2c-b8e2-a5a9-d819ca935330",
                        "vm_name": "SSS-VM-OpSt-QA-1",
                        "start_time": "2024-08-30T11:47:24",
                        "end_time": "2024-08-30T12:02:34",
                        "downtime": 877,
                        "vmx_file": "SSS-VM-OpSt-QA-1.vmx",
                        "host_uuid": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
                        "vm_status": "up",
                        "is_deleted": "no",
                        "date": "2024-08-30T11:47:24",
                        "last_updated": "2024-08-30T12:02:34"
                    },
                    {
                        "id": "c50e1154-66a7-11ef-a557-32f5d36692bb",
                        "vm_guid": "70ea069f-6697-11ef-a557-32f5d36692bb",
                        "vm_uuid": "420e8265-dc2c-b8e2-a5a9-d819ca935330",
                        "vm_name": "SSS-VM-OpSt-QA-1",
                        "start_time": "2024-08-30T13:43:42",
                        "end_time": "2024-08-30T18:38:20",
                        "downtime": 17678,
                        "vmx_file": "SSS-VM-OpSt-QA-1.vmx",
                        "host_uuid": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
                        "vm_status": "down",
                        "is_deleted": "no",
                        "date": "2024-08-30T13:43:42",
                        "last_updated": "2024-08-30T18:38:20"
                    }
                ]
            },
            "7f967020-6690-11ef-a557-32f5d36692bb": {
                "percentage": "73.10",
                "outages": [
                    {
                        "id": "90dcdde3-6690-11ef-a557-32f5d36692bb",
                        "vm_guid": "7f967020-6690-11ef-a557-32f5d36692bb",
                        "vm_uuid": "420e62aa-a858-d87f-ef1b-8be740dbaf0e",
                        "vm_name": "ADProject-DB-DBwithIOPS2000",
                        "start_time": "2024-08-30T10:57:36",
                        "end_time": "2024-08-30T11:52:21",
                        "downtime": 3228,
                        "vmx_file": "ADProject-DB-DBwithIOPS2000.vmx",
                        "host_uuid": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
                        "vm_status": "up",
                        "is_deleted": "no",
                        "date": "2024-08-30T10:57:36",
                        "last_updated": "2024-08-30T11:52:21"
                    }
                ]
            },
            "a3e91459-531a-11ef-b3a8-2a32c87fa475": {
                "percentage": null,
                "outages": []
            },
            "a4604ec0-531a-11ef-b3a8-2a32c87fa475": {
                "percentage": null,
                "outages": []
            },
            "a4ae49e2-531a-11ef-b3a8-2a32c87fa475": {
                "percentage": null,
                "outages": []
            },
            "a53dc77c-531a-11ef-b3a8-2a32c87fa475": {
                "percentage": null,
                "outages": []
            },
            "a667d0ea-531a-11ef-b3a8-2a32c87fa475": {
                "percentage": null,
                "outages": []
            },
            "a69f18c9-531a-11ef-b3a8-2a32c87fa472": {
                "percentage": null,
                "outages": []
            }
        }
    }
    

### Get VM Outage ReportÂ¶

**Method: GET**

> 
>     cloud_service_url/vmavailabilitygraph?from_date=1719915259&to_date=1722852859&vm_guid=a53dc77c-531a-11ef-b3a8-2a32c87fa475
>     
> 
> **Query Params**

Param | value  
---|---  
from_date | 1719915259  
to_date | 1722852859  
vm_guid | a53dc77c-531a-11ef-b3a8-2a32c87fa475  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM Outage Report retrieved successfully.",
        "data": {
            "5e9acda9-66ab-11ef-a557-32f5d36692bb": {
                "percentage": "99.74",
                "outages": [
                    {
                        "id": "65d3b697-66ab-11ef-a557-32f5d36692bb",
                        "vm_guid": "5e9acda9-66ab-11ef-a557-32f5d36692bb",
                        "vm_uuid": "420ef684-afda-e7df-817a-134f50d9547d",
                        "vm_name": "SSS-VM-OpSt-QA-1_hsg_clone_30940",
                        "start_time": "2024-08-30T13:43:26",
                        "end_time": "2024-08-30T13:51:43",
                        "downtime": 497,
                        "vmx_file": "SSS-VM-OpSt-QA-1_hsg_clone_30940.vmx",
                        "host_uuid": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
                        "vm_status": "up",
                        "is_deleted": "no",
                        "date": "2024-08-30T14:09:40",
                        "last_updated": "2024-08-30T14:09:40"
                    }
                ]
            }
        }
    }
    

### Delete VM OutageÂ¶

**Method: DELETE**

> 
>     cloud_service_url/vmavailability?id=2e341285-48b1-11ef-bb2b-e2ac724ef8cf&description=This is demo
>     
> 
> **Query Params**

Param | value  
---|---  
id | 2e341285-48b1-11ef-bb2b-e2ac724ef8cf  
description | This is demo  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
### Get VM AvailabilityÂ¶

**Method: GET**

> 
>     cloud_service_url/vmavailability?vm_guid=eed6ca37-30bc-11f0-a85c-4af0f2a1282d
>     
> 
> **Query Params**

Param | value  
---|---  
vm_guid | eed6ca37-30bc-11f0-a85c-4af0f2a1282d  
from_date |   
to_date |   
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VM Outage Report retrieved successfully.",
        "data": {
            "eed6ca37-30bc-11f0-a85c-4af0f2a1282d": {
                "percentage": 100,
                "outages": []
            }
        }
    }
    

### Show ComputeÂ¶

Retrieves a list of compute resources

**Method: GET**

> 
>     cloud_service_url/compute?url=10.10.21.133&vmm_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
get_cluster_sum | 0  
is_master | 0  
hv | vmware  
url | 10.10.21.133  
vmm_id | 1  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "computes get successfully",
        "data": {
            "huuid": null,
            "compute": null,
            "get_cluster_sum": false,
            "get_graph_data": false,
            "hv": null,
            "cpu_capacity": 0,
            "cpu_used": 0,
            "memory_capacity": 0,
            "memory_used": 0,
            "hypervisor": [],
            "computes": [
                {
                    "id": 1,
                    "huuid": "7091e0e5-b5e2-4662-b09e-97ce53f08633",
                    "name": "vmware-122",
                    "url": "10.10.21.122",
                    "user": "administrator@vsphere.local",
                    "password": "supp0rt$ESDS@24",
                    "hypervisor": "vmware",
                    "is_master": "1",
                    "memory_used": "79893",
                    "memory_total": "98207.24",
                    "cpu_used": "1.12",
                    "cpu_total": "12",
                    "uptime": "8 Months 18 Days 15 Hours 58 Minutes 54 Seconds ",
                    "monthly_uptime": "8 Months 18 Days 15 Hours 58 Minutes 54 Seconds ",
                    "total_uptime": "8 Months 18 Days 15 Hours 58 Minutes 54 Seconds ",
                    "status": "active",
                    "populated_threshold": 99,
                    "vm_running_cnt": 74,
                    "vm_halted_cnt": 19,
                    "vm_total_cnt": 93,
                    "num_sockets": 2,
                    "num_cpu_cores": 12,
                    "num_cpu_threads": 24,
                    "cpu_freq_MHz": "2397.0",
                    "processor_model": "Intel(R) Xeon(R) CPU E5-2620 v3 @ 2.40GHz",
                    "version": "7.0.3",
                    "vmm": "1",
                    "enc_policy": "yes",
                    "error": "n",
                    "msg": "",
                    "is_deleted": "n",
                    "vmm_data": {
                        "id": 1,
                        "ip": "10.10.21.70:30154",
                        "name": "Default_POD",
                        "is_default": "no",
                        "is_sdn_enabled": "no",
                        "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                        "status": "active",
                        "sdn_controller": null
                    }
                }
            ]
        }
    }
    

### Shown Compute DataÂ¶

Retrieves compute resource data

**Method: GET**

> 
>     cloud_service_url/compute_data?vmm_id=1&hv=vmware&policy=ram&vlan=425&fetch=networks,storages
>     
> 
> **Query Params**

Param | value  
---|---  
vmm | 1  
vmm_id | 1  
hv | vmware  
policy | ram  
vlan | 425  
url | http://10.10.21.32,http://10.10.21.19,http://10.10.21.34,http://10.10.21.112,http://10.10.21.35,http://10.10.21.113  
fetch | networks,storages  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Get Compute data successfully.",
        "data": {
            "computes": [
                {
                    "url": "10.14.21.10",
                    "huuid": "5cf03c19-f73a-4343-8993-9a6fb4600a9b",
                    "name": "vmware10",
                    "hypervisor": "vmware",
                    "is_master": "1",
                    "memory_used": "7786",
                    "memory_total": "393086.04",
                    "available_memory": 385300,
                    "cpu_used": "0.03",
                    "cpu_total": "28",
                    "available_cpu": 27
                }
            ],
            "networks": [
                {
                    "nw_uuid": "d7a184fa0174a7acd27907f7bb7c4b79",
                    "name_label": "VLAN551",
                    "mtu": "1500",
                    "bridge": "-",
                    "mac_addr": "-",
                    "device": "-",
                    "vlan_id": "551",
                    "url": "10.14.21.10",
                    "compute_name": "vmware10"
                }
            ],
            "storages": [
                {
                    "sr_uuid": "6909a7b9-b3833aa8-69ae-ecebb89efc10",
                    "name_label": "Netapp-AHCP",
                    "physical_utilisation": "1.49",
                    "physical_size": "5119.75",
                    "url": "10.14.21.10",
                    "compute_name": "vmware10",
                    "create_vm": "yes"
                },
                {
                    "sr_uuid": "68e388b5-aad9d010-af49-ecebb89efc10",
                    "name_label": "datastore1",
                    "physical_utilisation": "4.08",
                    "physical_size": "430.75",
                    "url": "10.14.21.10",
                    "compute_name": "vmware10",
                    "create_vm": "yes"
                }
            ],
            "sel_storage": "6909a7b9-b3833aa8-69ae-ecebb89efc10",
            "sel_compute": {
                "url": "10.14.21.10",
                "huuid": "5cf03c19-f73a-4343-8993-9a6fb4600a9b"
            }
        }
    }
    

### Shown Compute SummaryÂ¶

Retrieves the summary of compute resources

**Method: GET**

> 
>     cloud_service_url/computesummery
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
        "message": "Get compute summary data successfully",
        "data": {
            "get_cluster_sum": false,
            "computecount": 6,
            "cpu_capacity": 128,
            "cpu_used": 9.93,
            "memory_capacity": 3210701.81,
            "memory_used": 269952.84,
            "num_sockets": 12,
            "num_cpu_cores": 96,
            "num_cpu_threads": 192
        }
    }
    

### Shown Compute ListÂ¶

**Method: GET**

> 
>     cloud_service_url/compute_list?hv=vmware
>     
> 
> **Query Params**

Param | value  
---|---  
vmm_id | 4  
hv | vmware  
  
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
        "message": "compute gets successfully",
        "data": [
            {
                "id": 1,
                "huuid": "a36acd02-3b7b-4c9c-9069-f99956977873",
                "name": "Xen34",
                "url": "http://10.10.21.34",
                "user": "root",
                "password": "supp0rt$ESDS",
                "hypervisor": "xens",
                "is_master": "1",
                "memory_used": "13052.25",
                "memory_total": "360420.59",
                "cpu_used": "0.15",
                "cpu_total": "24",
                "uptime": "64265521",
                "monthly_uptime": "0723_64265521",
                "total_uptime": "64265521",
                "status": "active",
                "vm_running_cnt": 1,
                "vm_halted_cnt": 0,
                "vm_total_cnt": 1,
                "num_sockets": 2,
                "num_cpu_cores": 12,
                "num_cpu_threads": 24,
                "cpu_freq_MHz": "2000.018",
                "processor_model": "Intel(R) Xeon(R) CPU E5-2620 0 @ 2.00GHz",
                "version": "8.2.0",
                "vmm_id": "1",
                "error": "n",
                "msg": "",
                "is_deleted": "n"
            },
            {
                "id": 2,
                "huuid": "c34a24a9-0313-4498-ab6a-ac4e44245086",
                "name": "VMware62",
                "url": "10.10.21.62",
                "user": "administrator@vsphere.local",
                "password": "supp0rt$ESDS",
                "hypervisor": "vmware",
                "is_master": "1",
                "memory_used": "15593",
                "memory_total": "229314.24",
                "cpu_used": "0.27",
                "cpu_total": "24",
                "uptime": "68323905.5",
                "monthly_uptime": "0723_68323905",
                "total_uptime": "68323905",
                "status": "active",
                "vm_running_cnt": 15,
                "vm_halted_cnt": 4,
                "vm_total_cnt": 19,
                "num_sockets": 4,
                "num_cpu_cores": 24,
                "num_cpu_threads": 48,
                "cpu_freq_MHz": "1999.0",
                "processor_model": "Intel(R) Xeon(R) CPU E5-2620 0 @ 2.00GHz, Intel(R) Xeon(R) CPU E5-2620 0 @ 2.00GHz",
                "version": "6.7.0",
                "vmm_id": "1",
                "error": "n",
                "msg": "",
                "is_deleted": "n"
            }
        ],
        "count": 2
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "compute gets successfully",
        "data": [
            {
                "id": 2,
                "huuid": "c34a24a9-0313-4498-ab6a-ac4e44245086",
                "name": "VMware62",
                "url": "10.10.21.62",
                "user": "administrator@vsphere.local",
                "password": "supp0rt$ESDS",
                "hypervisor": "vmware",
                "is_master": "1",
                "memory_used": "15593",
                "memory_total": "229314.24",
                "cpu_used": "0.27",
                "cpu_total": "24",
                "uptime": "68323905.5",
                "monthly_uptime": "0723_68323905",
                "total_uptime": "68323905",
                "status": "active",
                "vm_running_cnt": 15,
                "vm_halted_cnt": 4,
                "vm_total_cnt": 19,
                "num_sockets": 4,
                "num_cpu_cores": 24,
                "num_cpu_threads": 48,
                "cpu_freq_MHz": "1999.0",
                "processor_model": "Intel(R) Xeon(R) CPU E5-2620 0 @ 2.00GHz, Intel(R) Xeon(R) CPU E5-2620 0 @ 2.00GHz",
                "version": "6.7.0",
                "vmm_id": "1",
                "error": "n",
                "msg": "",
                "is_deleted": "n"
            }
        ],
        "count": 1
    }
    

### Get Lag TimeÂ¶

**Method: GET**

> 
>     cloud_service_url/lag_time?sno=ZPev3+X0fN0e&sr_uuid=66c58a13-e6f99810-3d69-d06726b6a748
>     
> 
> **Body (** raw**)**
    
    
    

**Query Params**

Param | value  
---|---  
sno | ZPev3+X0fN0d  
sr_uuid | 66c58a13-e6f99810-3d69-d06726b6a748,66c58a13-e6f99810-3d69-d06726b6a748  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Lag time retrieved successfully.",
        "data": [
            {
                "volume_id": "d50494dd-614a-11ef-beb3-0050568e2feb",
                "serial_number": "ZPev3+X0fN0e",
                "lag_time": 1743
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Lag time retrieved successfully.",
        "data": [
            {
                "volume_id": "d50494dd-614a-11ef-beb3-0050568e2feb",
                "serial_number": "ZPev3+X0fN0e",
                "lag_time": 1743
            }
        ]
    }
    

### Get Template ListÂ¶

**Method: GET**

> 
>     cloud_service_url/templates
>     
> 
> **Query Params**

Param | value  
---|---  
type | ad  
template_category | 1  
sub_type | microsoft  
vmm_id | 1  
  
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
        "message": "Template list fetch successfully",
        "data": [
            {
                "vhd_uuid": "0d0f2e13-6ec5-4da1-ad75-88f634a034aa",
                "host_uuid": null,
                "name": "VMwareCentOS",
                "user": null,
                "download_url": "http://10.10.21.103/templates/cloud-init/final_templates/vmware/CentOS-Template/CentOS-Template.ovf",
                "hypervisor": "vmware",
                "metadata": "centos7Guest",
                "command": "None",
                "size": "10240",
                "restrict_resources": "no",
                "uid": "1",
                "gid": "1",
                "vmm_id": 1,
                "tag": "2",
                "is_default": 1,
                "template_description": "",
                "last_updated": "2023-07-04T11:27:54",
                "ip": "10.10.23.35:30154",
                "vmm_name": "Default_POD",
                "os_name": "CentOS 7",
                "os_category": "linux"
            },
            {
                "vhd_uuid": "4244a2b1-5a8c-4942-8072-8bcd0ebef8fc",
                "host_uuid": null,
                "name": "hyperv",
                "user": null,
                "download_url": "http://10.10.21.103/templates/hyperv/CentOS6.vhdx",
                "hypervisor": "hyperv",
                "metadata": "centos6Guest",
                "command": "None",
                "size": "10240",
                "restrict_resources": "no",
                "uid": "1",
                "gid": "1",
                "vmm_id": 1,
                "tag": "",
                "is_default": 1,
                "template_description": "yes",
                "last_updated": "2023-07-04T14:45:37",
                "ip": "10.10.23.35:30154",
                "vmm_name": "Default_POD",
                "os_name": "CentOS 6",
                "os_category": "linux"
            },
            {
                "vhd_uuid": "774ea8f6-d1c8-4b48-91be-14b8acf45cf6",
                "host_uuid": null,
                "name": "XenCentOs7",
                "user": null,
                "download_url": "http://10.10.21.103/templates/xen/centos7.9_latest.vhd",
                "hypervisor": "xens",
                "metadata": "centos7_64Guest",
                "command": "None",
                "size": "3072",
                "restrict_resources": "no",
                "uid": "1",
                "gid": "1",
                "vmm_id": 1,
                "tag": "1",
                "is_default": 1,
                "template_description": "",
                "last_updated": "2023-07-04T11:26:36",
                "ip": "10.10.23.35:30154",
                "vmm_name": "Default_POD",
                "os_name": "CentOS 7 (64-bit)",
                "os_category": "linux"
            },
            {
                "vhd_uuid": "bbbcce7f-29be-40f7-9a67-5ff3021b0181",
                "host_uuid": null,
                "name": "vmWareOS",
                "user": null,
                "download_url": "https://10.10.21.16/ui",
                "hypervisor": "vmware",
                "metadata": "centos7_64Guest",
                "command": "None",
                "size": "5120",
                "restrict_resources": "no",
                "uid": "1",
                "gid": "1",
                "vmm_id": 1,
                "tag": "2",
                "is_default": 1,
                "template_description": "",
                "last_updated": "2023-07-04T15:44:13",
                "ip": "10.10.23.35:30154",
                "vmm_name": "Default_POD",
                "os_name": "CentOS 7 (64-bit)",
                "os_category": "linux"
            }
        ],
        "total_count": 4,
        "count": 4
    }
    

### Get Template DetailsÂ¶

**Method: GET**

> 
>     cloud_service_url/templates/007fdfb2-2d36-44ed-8de9-a9ff9fd20a58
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
        "message": "Template list fetch successfully",
        "data": [
            {
                "vhd_uuid": "0d0f2e13-6ec5-4da1-ad75-88f634a034aa",
                "host_uuid": null,
                "name": "VMwareCentOS",
                "user": null,
                "download_url": "http://10.10.21.103/templates/cloud-init/final_templates/vmware/CentOS-Template/CentOS-Template.ovf",
                "hypervisor": "vmware",
                "metadata": "centos7Guest",
                "command": "None",
                "size": "10240",
                "restrict_resources": "no",
                "uid": "1",
                "gid": "1",
                "vmm_id": 1,
                "tag": "2",
                "is_default": 1,
                "template_description": "",
                "last_updated": "2023-07-04T11:27:54",
                "ip": "10.10.23.35:30154",
                "vmm_name": "Default_POD",
                "os_name": "CentOS 7",
                "os_category": "linux"
            },
            {
                "vhd_uuid": "4244a2b1-5a8c-4942-8072-8bcd0ebef8fc",
                "host_uuid": null,
                "name": "hyperv",
                "user": null,
                "download_url": "http://10.10.21.103/templates/hyperv/CentOS6.vhdx",
                "hypervisor": "hyperv",
                "metadata": "centos6Guest",
                "command": "None",
                "size": "10240",
                "restrict_resources": "no",
                "uid": "1",
                "gid": "1",
                "vmm_id": 1,
                "tag": "",
                "is_default": 1,
                "template_description": "yes",
                "last_updated": "2023-07-04T14:45:37",
                "ip": "10.10.23.35:30154",
                "vmm_name": "Default_POD",
                "os_name": "CentOS 6",
                "os_category": "linux"
            },
            {
                "vhd_uuid": "774ea8f6-d1c8-4b48-91be-14b8acf45cf6",
                "host_uuid": null,
                "name": "XenCentOs7",
                "user": null,
                "download_url": "http://10.10.21.103/templates/xen/centos7.9_latest.vhd",
                "hypervisor": "xens",
                "metadata": "centos7_64Guest",
                "command": "None",
                "size": "3072",
                "restrict_resources": "no",
                "uid": "1",
                "gid": "1",
                "vmm_id": 1,
                "tag": "1",
                "is_default": 1,
                "template_description": "",
                "last_updated": "2023-07-04T11:26:36",
                "ip": "10.10.23.35:30154",
                "vmm_name": "Default_POD",
                "os_name": "CentOS 7 (64-bit)",
                "os_category": "linux"
            },
            {
                "vhd_uuid": "bbbcce7f-29be-40f7-9a67-5ff3021b0181",
                "host_uuid": null,
                "name": "vmWareOS",
                "user": null,
                "download_url": "https://10.10.21.16/ui",
                "hypervisor": "vmware",
                "metadata": "centos7_64Guest",
                "command": "None",
                "size": "5120",
                "restrict_resources": "no",
                "uid": "1",
                "gid": "1",
                "vmm_id": 1,
                "tag": "2",
                "is_default": 1,
                "template_description": "",
                "last_updated": "2023-07-04T15:44:13",
                "ip": "10.10.23.35:30154",
                "vmm_name": "Default_POD",
                "os_name": "CentOS 7 (64-bit)",
                "os_category": "linux"
            }
        ],
        "total_count": 4,
        "count": 4
    }
    

### Create TemplateÂ¶

**Method: POST**

> 
>     cloud_service_url/templates
>     
> 
> **Body (** raw**)**
    
    
    {"hypervisor":"vmware","name":"sagar","url":"http:\/\/10.10.22.27:30151\/index.php\/v2","disk_format":null,"metadata":"genericLinuxGuest","category":["1"],"projects":["ea7eb315-9e0c-11ec-ae50-8e3c7cfcb691","eaf7dc67-9e0c-11ec-ae50-8e3c7cfcb691","05ceb90a-9e0d-11ec-ae50-8e3c7cfcb691","060cb9b6-9e0d-11ec-ae50-8e3c7cfcb691"],"size":"52","size_type":"gb","is_default":"0","description":"test","command":"None","container_format":"php\/v2","template_tag":["null"],"entity":"Template","vmm_id":"10", "restrict_resources":"no"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Template added successfully."
    }
    

### Update Template DetailsÂ¶

**Method: PUT**

> 
>     cloud_service_url/templates/007fdfb2-2d36-44ed-8de9-a9ff9fd20a58
>     
> 
> **Body (** raw**)**
    
    
    {"vmm_id":"6","name":"Sagar-test1","url":"https:\/\/stackoverfloww.com\/questions\/","template_uuid":"24b46ed6-767a-4d7e-8ac4-b45768216e47","category":[],"size":"2.00","size_type":"gb","is_default":"0","description":"test4","metadata":"other24xLinux64Guest","command":"None","hypervisor":"xens","projects":["42425dfd-9e08-11ec-ae50-8e3c7cfcb691","43c6405f-9e08-11ec-ae50-8e3c7cfcb691","4f408725-9e08-11ec-ae50-8e3c7cfcb691"],"restrict_resources":"yes","type":"ad", "cpu":"4","ram":512}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Template updated successfully."
    }
    

### Delete TemplatesÂ¶

**Method: DELETE**

> 
>     cloud_service_url/templates/8303c048-7c0d-4bed-a358-c4cdb2357268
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
        "message": "Template deleted successfully."
    }
    

### Shown VM SummaryÂ¶

Retrieves a summary of Virtual Machines (VMs)

**Method: GET**

> 
>     cloud_service_url/vmsummery?vmm_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
vmm_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Get VM summary data successfully",
        "data": {
            "rvmcnt": 0,
            "hvmcnt": 0,
            "tvmcnt": 0,
            "min_cpu": 0,
            "max_cpu": 0,
            "min_ram": 0,
            "max_ram": 0,
            "cpu_allocated": 0,
            "cpu_used": 0,
            "memory_allocated": 0,
            "memory_used": 0
        }
    }
    

### Get Template Category ListÂ¶

**Method: GET**

> 
>     cloud_service_url/template_categories?category_id=1
>     
> 
> **Query Params**

Param | value  
---|---  
category_id | 1  
  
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
        "message": "Template Categories fetch successfully",
        "data": [
            {
                "id": 1,
                "vmm_id": 0,
                "name": "VMWare",
                "date": "2025-05-14T15:10:43"
            },
            {
                "id": 2,
                "vmm_id": 0,
                "name": "SNS1",
                "date": "2025-05-26T16:42:48"
            },
            {
                "id": 3,
                "vmm_id": 0,
                "name": "1st Category",
                "date": "2025-05-26T17:38:17"
            }
        ],
        "total_count": 3
    }
    

### Get Template Category DetailsÂ¶

**Method: GET**

> 
>     cloud_service_url/template_categories/2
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
        "message": "Template category details fetch successfully",
        "data": {
            "id": 2,
            "vmm_id": 0,
            "name": "VMware"
        }
    }
    

### Create Template CategoriesÂ¶

**Method: POST**

> 
>     cloud_service_url/template_categories
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | VMWare | text  
vmm_id | 1 | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Template category added successfully."
    }
    

### Update Template CategoryÂ¶

**Method: PUT**

> 
>     cloud_service_url/template_categories/2
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | 3rd Category | text  
category_id |  | text  
  
**Query Params**

Param | value  
---|---  
category_id | 3  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Template Category updated successfully."
    }
    

### Delete Template CategoriesÂ¶

**Method: DELETE**

> 
>     cloud_service_url/template_categories/3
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
        "message": "Template category is deleted successfully."
    }
    

### Get Template Sub TypesÂ¶

**Method: GET**

> 
>     cloud_service_url/templates/sub_types/DB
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
        "message": "Template sub types fetch successfully.",
        "data": [
            {
                "id": "3f091242-3092-11f0-a85c-4af0f2a1282d",
                "type": "DB",
                "sub_type_key": "pgsql",
                "sub_type_name": "PostgreSQL",
                "date": "2025-05-14T12:38:32"
            },
            {
                "id": "3f092b28-3092-11f0-a85c-4af0f2a1282d",
                "type": "DB",
                "sub_type_key": "oracle",
                "sub_type_name": "Oracle",
                "date": "2025-05-14T12:38:32"
            },
            {
                "id": "3f0a0e63-3092-11f0-a85c-4af0f2a1282d",
                "type": "DB",
                "sub_type_key": "maria_db",
                "sub_type_name": "MariaDB",
                "date": "2025-05-14T12:38:32"
            },
            {
                "id": "3f0a258c-3092-11f0-a85c-4af0f2a1282d",
                "type": "DB",
                "sub_type_key": "microsoft_sql_server",
                "sub_type_name": "Microsoft SQL Server",
                "date": "2025-05-14T12:38:32"
            },
            {
                "id": "3f0a43fb-3092-11f0-a85c-4af0f2a1282d",
                "type": "DB",
                "sub_type_key": "mysql",
                "sub_type_name": "MySQL",
                "date": "2025-05-14T12:38:32"
            }
        ]
    }
    

### Get Templates MetadataÂ¶

**Method: GET**

> 
>     cloud_service_url/templates/metadata?type=db&template_id=3eff91c2-3092-11f0-a85c-4af0f2a1282d&sub_type=oracle
>     
> 
> **Query Params**

Param | value  
---|---  
type | db  
template_id | 3eff91c2-3092-11f0-a85c-4af0f2a1282d  
sub_type | oracle  
  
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
        "message": "Metadata fetch successfully.",
        "data": [
            {
                "meta_key": "default_access",
                "display_name": "Default Access",
                "meta_values": [
                    "No",
                    "Yes"
                ]
            },
            {
                "meta_key": "engine_edition2",
                "display_name": "Engine2 Edition2",
                "meta_values": [
                    "2003",
                    "2015"
                ]
            },
            {
                "meta_key": "root_access",
                "display_name": "Root Access",
                "meta_values": [
                    "No",
                    "Yes"
                ]
            },
            {
                "meta_key": "version2",
                "display_name": "Version2",
                "meta_values": [
                    "12.01",
                    "16.01"
                ]
            }
        ]
    }
    

### Get Templates Metadata MasterÂ¶

**Method: GET**

> 
>     cloud_service_url/templates/metadata_master?type=DB&sub_type=oracle
>     
> 
> **Query Params**

Param | value  
---|---  
type | DB  
sub_type | oracle  
  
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
        "message": "Template metadata fetch successfully.",
        "data": [
            {
                "id": "3efe9424-3092-11f0-a85c-4af0f2a1282d",
                "type": "DB",
                "sub_type": "pgsql",
                "meta_key": "version",
                "display_name": "Version",
                "default_value": "",
                "date": "2025-05-14T12:38:32"
            }
        ]
    }
    

### Get HSG logsÂ¶

**Get HSG Logs**

This endpoint retrieves logs for a specific HSG (Healthcare Service Gateway) identified by its UUID and log type.

**Method: GET**

> 
>     cloud_service_url/v3/hsg/logs?hsg_uuid=9e0df8ee-06af-4022-b9b0-07c3262fdaa5&log_type=summary
>     
> 
> **Query Params**

Param | value  
---|---  
hsg_uuid | 9e0df8ee-06af-4022-b9b0-07c3262fdaa5  
log_type | summary  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "data": [
            {
                "id": 9,
                "hsg_name": "HSG-Demo",
                "hsg_uuid": "7ae8ff57-1299-4303-8c8f-084405ec7474",
                "tid": "1742799595",
                "qid": 0,
                "method": "scale_none",
                "data": "{\"min_vms\":2,\"max_vms\":2,\"curr_vms\":2,\"cpu_alloc\":0,\"cpu_used\":0,\"mem_alloc\":0,\"mem_used\":0,\"avg_cpu_used\":0,\"avg_mem_used\":0,\"scale_up_cpu\":3.0,\"scale_up_ram\":3.0,\"scale_down_cpu\":1.0,\"scale_down_ram\":1.0}",
                "date": "2025-03-24 12:29:55"
            },
            {
                "id": 8,
                "hsg_name": "HSG-Demo",
                "hsg_uuid": "7ae8ff57-1299-4303-8c8f-084405ec7474",
                "tid": "1742799568",
                "qid": 82780,
                "method": "scale_up",
                "data": "{\"min_vms\":2,\"max_vms\":2,\"curr_vms\":1}",
                "date": "2025-03-24 12:29:28"
            },
            {
                "id": 6,
                "hsg_name": "HSG-Demo",
                "hsg_uuid": "7ae8ff57-1299-4303-8c8f-084405ec7474",
                "tid": "1742799543",
                "qid": 49804,
                "method": "scale_up",
                "data": "{\"min_vms\":2,\"max_vms\":2,\"curr_vms\":0}",
                "date": "2025-03-24 12:29:03"
            }
        ]
    }
    

**Response: 400**

Response example:
    
    
    {
        "status": "error",
        "error_code": 102,
        "message": "HSG UUID is required"
    }
    

**Response: 404**

Response example:
    
    
    {
        "status": "error",
        "error_code": 101,
        "message": "HSG not found"
    }
    

### Get JobÂ¶

Retrieves the list of jobs successfully

**Method: GET**

> 
>     cloud_service_url/v3/job?limit=&offset=&search_text=1212127
>     
> 
> **Query Params**

Param | value  
---|---  
limit |   
offset |   
search_text | 1212127  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "method": "GET",
        "message": "Job list fetch successfully",
        "data": [
            {
                "id": "247c1a3f-520b-429c-ba67-295e4547173d",
                "name": "yearly1",
                "action": "vm_start",
                "next_schedule_time": "2025-04-15T15:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "monthly",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"15\", \"execute_week\":\"monday\", \"execute_month\":\"05\", \"execute_day\":\"15\"}",
                "updated_date": "2025-03-24T16:12:06",
                "date": "2025-03-24T16:12:06",
                "status": "active"
            },
            {
                "id": "58ff940a-6beb-44af-bed1-ee6d4e86d09f",
                "name": "wq122",
                "action": "vm_start",
                "next_schedule_time": "2026-02-16T15:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "yearly",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"15\",\"execute_week\":\"\",\"execute_month\":\"02\",\"execute_day\":\"16\"}",
                "updated_date": "2025-03-24T16:10:38",
                "date": "2025-03-24T16:10:38",
                "status": "active"
            },
            {
                "id": "16639ee1-7dcf-42f9-a186-66398d76e414",
                "name": "wq12",
                "action": "vm_start",
                "next_schedule_time": "2025-04-11T11:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "monthly",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"11\", \"execute_week\":\"monday\", \"execute_month\":\"\", \"execute_day\":\"11\"}",
                "updated_date": "2025-03-24T16:06:45",
                "date": "2025-03-24T16:06:45",
                "status": "active"
            },
            {
                "id": "d85268ef-e321-4fff-9e28-a7c646300700",
                "name": "221",
                "action": "vm_start",
                "next_schedule_time": "2025-03-25T11:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "daily",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"11\", \"execute_week\":\"monday\", \"execute_month\":\"\", \"execute_day\":\"\"}",
                "updated_date": "2025-03-24T16:05:17",
                "date": "2025-03-24T16:05:17",
                "status": "active"
            },
            {
                "id": "f086330d-0107-4fa4-9ab1-3e2f91935511",
                "name": "as12",
                "action": "vm_start",
                "next_schedule_time": "2025-03-25T11:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "daily",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"11\",\"execute_week\":\"monday\",\"execute_month\":\"\",\"execute_day\":\"\"}",
                "updated_date": "2025-03-24T15:09:21",
                "date": "2025-03-24T15:09:21",
                "status": "active"
            }
        ]
    }
    

### Get JobÂ¶

Retrieves job details

**Method: GET**

> 
>     cloud_service_url/v3/job?limit=&offset=
>     
> 
> **Query Params**

Param | value  
---|---  
limit |   
offset |   
search_text | 1212127  
  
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
        "message": "Job list fetch successfully",
        "data": [
            {
                "id": "247c1a3f-520b-429c-ba67-295e4547173d",
                "name": "yearly1",
                "action": "vm_start",
                "next_schedule_time": "2025-04-15T15:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "monthly",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"15\", \"execute_week\":\"monday\", \"execute_month\":\"05\", \"execute_day\":\"15\"}",
                "updated_date": "2025-03-24T16:12:06",
                "date": "2025-03-24T16:12:06",
                "status": "active"
            },
            {
                "id": "58ff940a-6beb-44af-bed1-ee6d4e86d09f",
                "name": "wq122",
                "action": "vm_start",
                "next_schedule_time": "2026-02-16T15:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "yearly",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"15\",\"execute_week\":\"\",\"execute_month\":\"02\",\"execute_day\":\"16\"}",
                "updated_date": "2025-03-24T16:10:38",
                "date": "2025-03-24T16:10:38",
                "status": "active"
            },
            {
                "id": "16639ee1-7dcf-42f9-a186-66398d76e414",
                "name": "wq12",
                "action": "vm_start",
                "next_schedule_time": "2025-04-11T11:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "monthly",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"11\", \"execute_week\":\"monday\", \"execute_month\":\"\", \"execute_day\":\"11\"}",
                "updated_date": "2025-03-24T16:06:45",
                "date": "2025-03-24T16:06:45",
                "status": "active"
            },
            {
                "id": "d85268ef-e321-4fff-9e28-a7c646300700",
                "name": "221",
                "action": "vm_start",
                "next_schedule_time": "2025-03-25T11:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "daily",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"11\", \"execute_week\":\"monday\", \"execute_month\":\"\", \"execute_day\":\"\"}",
                "updated_date": "2025-03-24T16:05:17",
                "date": "2025-03-24T16:05:17",
                "status": "active"
            },
            {
                "id": "f086330d-0107-4fa4-9ab1-3e2f91935511",
                "name": "as12",
                "action": "vm_start",
                "next_schedule_time": "2025-03-25T11:00:00",
                "last_schedule_time": null,
                "job_status": "queue",
                "schedule_type": "daily",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"11\",\"execute_week\":\"monday\",\"execute_month\":\"\",\"execute_day\":\"\"}",
                "updated_date": "2025-03-24T15:09:21",
                "date": "2025-03-24T15:09:21",
                "status": "active"
            }
        ]
    }
    

### Get DiskÂ¶

Retrieves storage disk details

**Method: GET**

> 
>     cloud_service_url/v3/storage?compute_url=10.10.21.122&vmm_id=1&sr_uuid=621dc391-203fb33c-ccce-5cf3fc94cc14
>     
> 
> **Query Params**

Param | value  
---|---  
compute_url | 10.10.21.122  
vmm_ip | 10.10.24.54:30154  
vmm_id | 1  
sr_uuid | 621dc391-203fb33c-ccce-5cf3fc94cc14  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Storage fetched successfully",
        "data": [
            {
                "sr_uuid": "62e17019-54f9ee27-2eae-a0369f7e10f8",
                "name_label": "datastore1",
                "physical_utilisation": "373.61",
                "physical_size": "550.75",
                "url": "10.10.21.122",
                "compute_name": "VMware-122"
            },
            {
                "sr_uuid": "626b0fbe-2c3af2f7-1641-d0431e164403",
                "name_label": "LUN0",
                "physical_utilisation": "4323.25",
                "physical_size": "4656.5",
                "url": "10.10.21.122",
                "compute_name": "VMware-122"
            },
            {
                "sr_uuid": "683edaf4-00de1b2c-5822-d06726b6a748",
                "name_label": "Datastore",
                "physical_utilisation": "1.41",
                "physical_size": "99.75",
                "url": "10.10.21.122",
                "compute_name": "VMware-122"
            },
            {
                "sr_uuid": "62fb5460-dc16e284-248a-5cf3fcdb2868",
                "name_label": "Disk Test",
                "physical_utilisation": "1325.11",
                "physical_size": "9313.0",
                "url": "10.10.21.122",
                "compute_name": "VMware-122"
            },
            {
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "name_label": "HPE-vol002-QAONLY",
                "physical_utilisation": "371.95",
                "physical_size": "1907.25",
                "url": "10.10.21.122",
                "compute_name": "VMware-122"
            },
            {
                "sr_uuid": "66c58a13-e6f99810-3d69-d06726b6a748",
                "name_label": "SVM-replication-test",
                "physical_utilisation": "165.88",
                "physical_size": "499.75",
                "url": "10.10.21.122",
                "compute_name": "VMware-122"
            },
            {
                "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                "name_label": "HPE-VOL0006",
                "physical_utilisation": "567.17",
                "physical_size": "12107.0",
                "url": "10.10.21.122",
                "compute_name": "VMware-122"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Storage fetched successfully",
        "data": [
            {
                "url": "10.10.21.122",
                "name_label": "6_6_Devlopement_VM_vikashk_10.10.22.2_1-flat.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "6_6_Devlopement_VM_vikashk_10.10.22.2.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "6_6_Devlopement_VM_vikashk_10.10.22.2_1.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "6_6_Devlopement_VM_vikashk_10.10.22.2-flat.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "ubuntu_20.04_ext4_vicky4_DEV-flat.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "ubuntu_20.04_ext4_vicky4_DEV.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "Devops_Ajinkya_VM1_10.10.21.25-flat.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "Devops_Ajinkya_VM1_10.10.21.25.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "FSSAI-DEV_node2_10.10.25.43_1.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "FSSAI-DEV_node2_10.10.25.43_1-flat.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "FSSAI-DEV_node2_10.10.25.43.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            },
            {
                "url": "10.10.21.122",
                "name_label": "FSSAI-DEV_node2_10.10.25.43-flat.vmdk",
                "sr_uuid": "621dc391-203fb33c-ccce-5cf3fc94cc14",
                "device": "-",
                "disk_size": "-"
            }
        ]
    }
    

### Create DiskÂ¶

Adds a new Disk job successfully

**Method: POST**

> 
>     cloud_service_url/v3/disks
>     
> 
> **Body (** raw**)**
    
    
    {
        "vm_uuid" : "f70c2240-d330-11ef-8783-8ac37624cd06",
        "size" : "3",
        "schedule" : "12-02-2025 10:20 AM",
        "diskqos" : "07bbac7c-db0a-11ea-ba92-daaef248d57f"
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
        "message": "Disk add job added successfully",
        "data": 165
    }
    

### Delete DiskÂ¶

Deletes unused or unnecessary disk resources

**Method: DELETE**

> 
>     cloud_service_url/v3/disks?device=5&vm_guid=10a23eea-3ad0-11f0-a85c-4af0f2a1282d&name_label=Hard disk 6&schedule=12-02-2025 10:10 AM
>     
> 
> **Query Params**

Param | value  
---|---  
device | 5  
vm_guid | 10a23eea-3ad0-11f0-a85c-4af0f2a1282d  
name_label | Hard disk 6  
schedule | 12-02-2025 10:10 AM  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Disk delete job added successfully",
        "data": 60
    }
    

### Delete VMMÂ¶

**Method: DELETE**

> 
>     cloud_service_url/v3/vmm/1
>     
> 
> **Query Params**

Param | value  
---|---  
id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 101,
        "message": "This POD related data currently available, not permission to delete pod.",
        "data": ""
    }
    

### Create ComputeÂ¶

Creates a new compute resource

**Method: POST**

> 
>     cloud_service_url/compute
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
vmm_id | 1 | text  
name | Vmware-122 | text  
url | 10.10.21.122 | text  
hypervisor | vmware | text  
is_master | 1 | text  
username | administrator@vsphere.local | text  
password | c3VwcDBydCRFU0RTQDI0 | text  
confirmpassword | c3VwcDBydCRFU0RTQDI0 | text  
status | active | text  
compute_tag | null | text  
entity | Compute | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 101,
        "message": "This Host UUID or URl already exists."
    }
    

### Update ComputeÂ¶

Updates a compute resource

**Method: PUT**

> 
>     cloud_service_url/compute
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
vmm_id | 1 | text  
url | 10.10.21.122 | text  
huuid | 7091e0e5-b5e2-4662-b09e-97ce53f08633 | text  
is_master | 1 | text  
username | administrator@vsphere.local | text  
status | active | text  
password | c3VwcDBydCRFU0RTQDI0 | text  
confirmpassword | c3VwcDBydCRFU0RTQDI0 | text  
name | VMware-122 | text  
populated_threshold | 80 | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Compute updated successfully"
    }
    

### Delete ComputeÂ¶

Deletes the specified compute resource

**Method: DELETE**

> 
>     cloud_service_url/compute/0005deb4-ea5a-2cd8-04b7-005056b121c8
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
vmm_id | 1 | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "error",
        "error_code": 100,
        "message": "Compute deleted successfully."
    }
    

### Get Entity TagsÂ¶

**Method: GET**

> 
>     cloud_service_url/entitytags?entity=VM&entity_id=e876fb66-d6fc-11ef-99aa-8a0408c15342
>     
> 
> **Query Params**

Param | value  
---|---  
entity | VM  
entity_id | e876fb66-d6fc-11ef-99aa-8a0408c15342  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Entity Tags get successfully",
        "data": [
            {
                "id": 9,
                "entity": "VM",
                "entity_id": "e876fb66-d6fc-11ef-99aa-8a0408c15342",
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "namespace": "",
                "tag": "",
                "value": "vm2",
                "user_id": 0,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "tag_type": "f",
                "created_at": "2025-02-04T12:41:09"
            }
        ]
    }
    

### Create Entity TagsÂ¶

**Method: POST**

> 
>     cloud_service_url/entitytags
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
entity_tag | ["vm3"] | text  
entity_id | e876fb66-d6fc-11ef-99aa-8a0408c15342 | text  
entity | VM | text  
type | d | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Tags updated successfully"
    }
    

### Get Flavors DetailsÂ¶

**Method: GET**

> 
>     cloud_service_url/flavors/edit?flavor_id=5
>     
> 
> **Query Params**

Param | value  
---|---  
flavor_id | 5  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "flavor details get successfully",
        "data": {
            "id": 5,
            "name": "Flavor ESDS 2",
            "min_cpu": 10,
            "max_cpu": 20,
            "min_ram": 12,
            "max_ram": 24,
            "type": "dynamic",
            "status": "y",
            "enabled": "inactive"
        }
    }
    

### Create Flavors StoreÂ¶

**Method: POST**

> 
>     cloud_service_url/flavors/store
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | Flavor ESDS | text  
min_cpu | 4 | text  
max_cpu | 4 | text  
min_ram | 4 | text  
max_ram | 4 | text  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Flavor added successfully."
    }
    

### Create Flavors UpdateÂ¶

**Method: POST**

> 
>     cloud_service_url/flavors/update
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | Flavor ESDS 2 | text  
min_cpu | 10 | text  
max_cpu | 20 | text  
min_ram | 5 | text  
max_ram | 24 | text  
flavor_id | 5 | text  
enabled | inactive | default  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Flavor updated successfully."
    }
    

### Create Flavors ListÂ¶

**Method: POST**

> 
>     cloud_service_url/flavors
>     
> 
> **Query Params**

Param | value  
---|---  
status | abc  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "flavors get successfully",
        "data": [
            {
                "id": 1,
                "name": "Small",
                "min_cpu": 2,
                "max_cpu": 2,
                "min_ram": 2,
                "max_ram": 2,
                "type": "static",
                "status": "y",
                "enabled": "active"
            },
            {
                "id": 4,
                "name": "Extra Large",
                "min_cpu": 8,
                "max_cpu": 8,
                "min_ram": 16,
                "max_ram": 16,
                "type": "static",
                "status": "y",
                "enabled": "active"
            },
            {
                "id": 5,
                "name": "esds",
                "min_cpu": 2,
                "max_cpu": 4,
                "min_ram": 2,
                "max_ram": 4,
                "type": "dynamic",
                "status": "y",
                "enabled": "active"
            }
        ]
    }
    

### Delete FlavorsÂ¶

**Method: DELETE**

> 
>     cloud_service_url/flavors/delete?flavor_id=9
>     
> 
> **Query Params**

Param | value  
---|---  
flavor_id | 9  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
### Show Guest OS CategoryÂ¶

**Method: GET**

> 
>     cloud_service_url/guest_os_category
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
        "message": "Guest OS Category get successfully",
        "data": [
            "linux",
            "windows",
            "freebsd",
            "others",
            "mac"
        ]
    }
    

### Shown Guest OS ListÂ¶

**Method: GET**

> 
>     cloud_service_url/guest_os
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**Query Params**

Param | value  
---|---  
description | Mac OS 1  
  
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
        "message": "Guest OS get successfully",
        "data": [
            {
                "name": "asianux3Guest",
                "description": "Asianux Server 3",
                "category": "linux"
            },
            {
                "name": "asianux3_64Guest",
                "description": "Asianux Server 3 (64 bit)",
                "category": "linux"
            },
            {
                "name": "asianux4Guest",
                "description": "Asianux Server 4",
                "category": "linux"
            },
            {
                "name": "asianux4_64Guest",
                "description": "Asianux Server 4 (64 bit)",
                "category": "linux"
            },
            {
                "name": "darwin64Guest",
                "description": "Mac OS 10.5 (64 bit)",
                "category": "mac"
            },
            {
                "name": "darwinGuest",
                "description": "Mac OS 10.5",
                "category": "mac"
            },
            {
                "name": "debian4Guest",
                "description": "Debian GNU/Linux 4",
                "category": "linux"
            },
            {
                "name": "debian4_64Guest",
                "description": "Debian GNU/Linux 4 (64 bit)",
                "category": "linux"
            },
            {
                "name": "debian5Guest",
                "description": "Debian GNU/Linux 5",
                "category": "linux"
            },
            {
                "name": "debian5_64Guest",
                "description": "Debian GNU/Linux 5 (64 bit)",
                "category": "linux"
            },
            {
                "name": "dosGuest",
                "description": "MS-DOS.",
                "category": "others"
            },
            {
                "name": "freebsd64Guest",
                "description": "FreeBSD x64",
                "category": "freebsd"
            },
            {
                "name": "freebsdGuest",
                "description": "FreeBSD",
                "category": "freebsd"
            },
            {
                "name": "mandriva64Guest",
                "description": "Mandriva Linux (64 bit)",
                "category": "linux"
            },
            {
                "name": "mandrivaGuest",
                "description": "Mandriva Linux",
                "category": "linux"
            },
            {
                "name": "netware4Guest",
                "description": "Novell NetWare 4",
                "category": "others"
            },
            {
                "name": "netware5Guest",
                "description": "Novell NetWare 5.1",
                "category": "others"
            },
            {
                "name": "netware6Guest",
                "description": "Novell NetWare 6.x",
                "category": "others"
            },
            {
                "name": "nld9Guest",
                "description": "Novell Linux Desktop 9",
                "category": "linux"
            },
            {
                "name": "oesGuest",
                "description": "Open Enterprise Server",
                "category": "others"
            },
            {
                "name": "openServer5Guest",
                "description": "SCO OpenServer 5",
                "category": "others"
            },
            {
                "name": "openServer6Guest",
                "description": "SCO OpenServer 6",
                "category": "others"
            },
            {
                "name": "os2Guest",
                "description": "OS/2",
                "category": "others"
            },
            {
                "name": "other24xLinux64Guest",
                "description": "Linux 2.4x Kernel (64 bit) (experimental)",
                "category": "linux"
            },
            {
                "name": "other24xLinuxGuest",
                "description": "Linux 2.4x Kernel",
                "category": "linux"
            },
            {
                "name": "other26xLinux64Guest",
                "description": "Linux 2.6x Kernel (64 bit) (experimental)",
                "category": "linux"
            },
            {
                "name": "other26xLinuxGuest",
                "description": "Linux 2.6x Kernel",
                "category": "linux"
            },
            {
                "name": "otherGuest",
                "description": "Other Operating System",
                "category": "others"
            },
            {
                "name": "otherGuest64",
                "description": "Other Operating System (64 bit) (experimental)",
                "category": "others"
            },
            {
                "name": "otherLinux64Guest",
                "description": "Linux (64 bit) (experimental)",
                "category": "linux"
            },
            {
                "name": "otherLinuxGuest",
                "description": "Other Linux",
                "category": "linux"
            },
            {
                "name": "redhatGuest",
                "description": "Red Hat Linux 2.1",
                "category": "linux"
            },
            {
                "name": "rhel2Guest",
                "description": "Red Hat Enterprise Linux 2",
                "category": "linux"
            },
            {
                "name": "rhel3Guest",
                "description": "Red Hat Enterprise Linux 3",
                "category": "linux"
            },
            {
                "name": "rhel3_64Guest",
                "description": "Red Hat Enterprise Linux 3 (64 bit)",
                "category": "linux"
            },
            {
                "name": "rhel4Guest",
                "description": "Red Hat Enterprise Linux 4",
                "category": "linux"
            },
            {
                "name": "rhel4_64Guest",
                "description": "Red Hat Enterprise Linux 4 (64 bit)",
                "category": "linux"
            },
            {
                "name": "rhel5_64Guest",
                "description": "Red Hat Enterprise Linux 5 (64 bit) (experimental)",
                "category": "linux"
            },
            {
                "name": "rhel6Guest",
                "description": "Red Hat Enterprise Linux 6",
                "category": "linux"
            },
            {
                "name": "rhel6_64Guest",
                "description": "Red Hat Enterprise Linux 6 (64 bit)",
                "category": "linux"
            },
            {
                "name": "sjdsGuest",
                "description": "Sun Java Desktop System",
                "category": "others"
            },
            {
                "name": "sles10Guest",
                "description": "Suse linux Enterprise Server 10",
                "category": "linux"
            },
            {
                "name": "sles10_64Guest",
                "description": "Suse Linux Enterprise Server 10 (64 bit) (experimental)",
                "category": "linux"
            },
            {
                "name": "sles11Guest",
                "description": "Suse linux Enterprise Server 11",
                "category": "linux"
            },
            {
                "name": "sles11_64Guest",
                "description": "Suse Linux Enterprise Server 11 (64 bit)",
                "category": "linux"
            },
            {
                "name": "sles64Guest",
                "description": "Suse Linux Enterprise Server 9 (64 bit)",
                "category": "linux"
            },
            {
                "name": "slesGuest",
                "description": "Suse Linux Enterprise Server 9",
                "category": "linux"
            },
            {
                "name": "solaris10Guest",
                "description": "Solaris 10 (32 bit) (experimental)",
                "category": "others"
            },
            {
                "name": "solaris10_64Guest",
                "description": "Solaris 10 (64 bit) (experimental)",
                "category": "others"
            },
            {
                "name": "solaris6Guest",
                "description": "Solaris 6",
                "category": "others"
            },
            {
                "name": "solaris7Guest",
                "description": "Solaris 7",
                "category": "others"
            },
            {
                "name": "solaris8Guest",
                "description": "Solaris 8",
                "category": "others"
            },
            {
                "name": "solaris9Guest",
                "description": "Solaris 9",
                "category": "others"
            },
            {
                "name": "suse64Guest",
                "description": "Suse Linux (64 bit)",
                "category": "linux"
            },
            {
                "name": "suseGuest",
                "description": "Suse Linux",
                "category": "linux"
            },
            {
                "name": "turboLinux64Guest",
                "description": "Turbolinux (64 bit)",
                "category": "linux"
            },
            {
                "name": "turboLinuxGuest",
                "description": "Turbolinux",
                "category": "linux"
            },
            {
                "name": "ubuntu64Guest",
                "description": "Ubuntu Linux (64 bit)",
                "category": "linux"
            },
            {
                "name": "ubuntuGuest",
                "description": "Ubuntu Linux",
                "category": "linux"
            },
            {
                "name": "unixWare7Guest",
                "description": "SCO UnixWare 7",
                "category": "others"
            },
            {
                "name": "win2000AdvServGuest",
                "description": "Windows 2000 Advanced Server",
                "category": "windows"
            },
            {
                "name": "win2000ProGuest",
                "description": "Windows 2000 Professional",
                "category": "windows"
            },
            {
                "name": "win2000ServGuest",
                "description": "Windows 2000 Server",
                "category": "windows"
            },
            {
                "name": "win31Guest",
                "description": "Windows 3.1",
                "category": "windows"
            },
            {
                "name": "win95Guest",
                "description": "Windows 95",
                "category": "windows"
            },
            {
                "name": "win98Guest",
                "description": "Windows 98",
                "category": "windows"
            },
            {
                "name": "windows7Guest",
                "description": "Windows 7",
                "category": "windows"
            },
            {
                "name": "windows7Server64Guest",
                "description": "Windows Server 2008 R2 (64 bit)",
                "category": "windows"
            },
            {
                "name": "windows7_64Guest",
                "description": "Windows 7 (64 bit)",
                "category": "windows"
            },
            {
                "name": "windows8Server64Guest",
                "description": "Windows Server 2012 (64-bit)",
                "category": "windows"
            },
            {
                "name": "winLonghorn64Guest",
                "description": "Windows Longhorn (64 bit) (experimental)",
                "category": "windows"
            },
            {
                "name": "winLonghornGuest",
                "description": "Windows Longhorn (experimental)",
                "category": "windows"
            },
            {
                "name": "winMeGuest",
                "description": "Windows Millenium Edition",
                "category": "windows"
            },
            {
                "name": "winNetBusinessGuest",
                "description": "Windows Small Business Server 2003",
                "category": "windows"
            },
            {
                "name": "winNetDatacenter64Guest",
                "description": "Windows Server 2003, Datacenter Edition (64 bit) (experimental)",
                "category": ""
            },
            {
                "name": "winNetDatacenterGuest",
                "description": "Windows Server 2003, Datacenter Edition",
                "category": ""
            },
            {
                "name": "winNetEnterprise64Guest",
                "description": "Windows Server 2003, Enterprise Edition (64 bit)",
                "category": ""
            },
            {
                "name": "winNetEnterpriseGuest",
                "description": "Windows Server 2003, Enterprise Edition",
                "category": ""
            },
            {
                "name": "winNetStandard64Guest",
                "description": "Windows Server 2003, Standard Edition (64 bit)",
                "category": ""
            },
            {
                "name": "winNetStandardGuest",
                "description": "Windows Server 2003, Standard Edition",
                "category": ""
            },
            {
                "name": "winNetWebGuest",
                "description": "Windows Server 2003, Web Edition",
                "category": ""
            },
            {
                "name": "winNTGuest",
                "description": "Windows NT 4",
                "category": "windows"
            },
            {
                "name": "winVista64Guest",
                "description": "Windows Vista (64 bit)",
                "category": "windows"
            },
            {
                "name": "winVistaGuest",
                "description": "Windows Vista",
                "category": "windows"
            },
            {
                "name": "winXPHomeGuest",
                "description": "Windows XP Home Edition",
                "category": "windows"
            },
            {
                "name": "winXPPro64Guest",
                "description": "Windows XP Professional Edition (64 bit)",
                "category": "windows"
            },
            {
                "name": "winXPProGuest",
                "description": "Windows XP Professional",
                "category": "windows"
            },
            {
                "name": "asianux5_64Guest",
                "description": "Asianux Server 5 (64 bit)",
                "category": "linux"
            },
            {
                "name": "asianux7_64Guest",
                "description": "Asianux Server 7 (64 bit)",
                "category": "linux"
            },
            {
                "name": "asianux8_64Guest",
                "description": "Asianux Server 8 (64 bit)",
                "category": "linux"
            },
            {
                "name": "centos6_64Guest",
                "description": "CentOS 6 (64-bit)",
                "category": "linux"
            },
            {
                "name": "centos64Guest",
                "description": "CentOS 4/5 (64-bit)",
                "category": "linux"
            },
            {
                "name": "centos6Guest",
                "description": "CentOS 6",
                "category": "linux"
            },
            {
                "name": "centos7_64Guest",
                "description": "CentOS 7 (64-bit)",
                "category": "linux"
            },
            {
                "name": "centos7Guest",
                "description": "CentOS 7",
                "category": "linux"
            },
            {
                "name": "centos8_64Guest",
                "description": "CentOS 8 (64-bit)",
                "category": "linux"
            },
            {
                "name": "centosGuest",
                "description": "CentOS 4/5",
                "category": "linux"
            },
            {
                "name": "coreos64Guest",
                "description": "CoreOS Linux (64 bit)",
                "category": "linux"
            },
            {
                "name": "darwin10_64Guest",
                "description": "Mac OS 10.6 (64 bit)",
                "category": "mac"
            },
            {
                "name": "darwin10Guest",
                "description": "Mac OS 10.6",
                "category": "mac"
            },
            {
                "name": "darwin11_64Guest",
                "description": "Mac OS 10.7 (64 bit)",
                "category": "mac"
            },
            {
                "name": "darwin11Guest",
                "description": "Mac OS 10.7",
                "category": "mac"
            },
            {
                "name": "darwin12_64Guest",
                "description": "Mac OS 10.8 (64 bit)",
                "category": "mac"
            },
            {
                "name": "darwin13_64Guest",
                "description": "Mac OS 10.9 (64 bit)",
                "category": "mac"
            },
            {
                "name": "darwin14_64Guest",
                "description": "Mac OS 10.10 (64 bit)",
                "category": "mac"
            },
            {
                "name": "darwin15_64Guest",
                "description": "Mac OS 10.11 (64 bit)",
                "category": "mac"
            },
            {
                "name": "darwin16_64Guest",
                "description": "Mac OS 10.12 (64 bit)",
                "category": "mac"
            },
            {
                "name": "darwin17_64Guest",
                "description": "macOS 10.13 (64 bit)",
                "category": "mac"
            },
            {
                "name": "darwin18_64Guest",
                "description": "macOS 10.14 (64 bit)",
                "category": "mac"
            },
            {
                "name": "debian10_64Guest",
                "description": "Debian GNU/Linux 10 (64 bit)",
                "category": "linux"
            },
            {
                "name": "debian10Guest",
                "description": "Debian GNU/Linux 10",
                "category": "linux"
            },
            {
                "name": "debian6_64Guest",
                "description": "Debian GNU/Linux 6 (64 bit)",
                "category": "linux"
            },
            {
                "name": "debian6Guest",
                "description": "Debian GNU/Linux 6",
                "category": "linux"
            },
            {
                "name": "debian7_64Guest",
                "description": "Debian GNU/Linux 7 (64 bit)",
                "category": "linux"
            },
            {
                "name": "debian7Guest",
                "description": "Debian GNU/Linux 7",
                "category": "linux"
            },
            {
                "name": "debian8_64Guest",
                "description": "Debian GNU/Linux 8 (64 bit)",
                "category": "linux"
            },
            {
                "name": "debian8Guest",
                "description": "Debian GNU/Linux 8",
                "category": "linux"
            },
            {
                "name": "debian9_64Guest",
                "description": "Debian GNU/Linux 9 (64 bit)",
                "category": "linux"
            },
            {
                "name": "debian9Guest",
                "description": "Debian GNU/Linux 9",
                "category": "linux"
            },
            {
                "name": "eComStation2Guest",
                "description": "eComStation 2.0",
                "category": "others"
            },
            {
                "name": "eComStationGuest",
                "description": "eComStation 1.x",
                "category": "others"
            },
            {
                "name": "fedora64Guest",
                "description": "Fedora Linux (64 bit)",
                "category": "linux"
            },
            {
                "name": "fedoraGuest",
                "description": "Fedora Linux",
                "category": "linux"
            },
            {
                "name": "freebsd11_64Guest",
                "description": "FreeBSD 11 x64",
                "category": "others"
            },
            {
                "name": "freebsd11Guest",
                "description": "FreeBSD 11",
                "category": "others"
            },
            {
                "name": "freebsd12_64Guest",
                "description": "FreeBSD 12 x64",
                "category": "others"
            },
            {
                "name": "freebsd12Guest",
                "description": "FreeBSD 12",
                "category": "others"
            },
            {
                "name": "genericLinuxGuest",
                "description": "Other Linux",
                "category": "linux"
            },
            {
                "name": "mandrakeGuest",
                "description": "Mandrake Linux",
                "category": "linux"
            },
            {
                "name": "opensuseGuest",
                "description": "OpenSUSE Linux",
                "category": "linux"
            },
            {
                "name": "oracleLinux6_64Guest",
                "description": "Oracle 6 (64-bit)",
                "category": "others"
            },
            {
                "name": "oracleLinux64Guest",
                "description": "Oracle Linux 4/5 (64-bit)",
                "category": "others"
            },
            {
                "name": "oracleLinux6Guest",
                "description": "Oracle 6",
                "category": "others"
            },
            {
                "name": "oracleLinux7_64Guest",
                "description": "Oracle 7 (64-bit)",
                "category": "others"
            },
            {
                "name": "oracleLinux7Guest",
                "description": "Oracle 7",
                "category": "others"
            },
            {
                "name": "oracleLinux8_64Guest",
                "description": "Oracle 8 (64-bit)",
                "category": "others"
            },
            {
                "name": "oracleLinuxGuest",
                "description": "Oracle Linux 4/5",
                "category": "others"
            },
            {
                "name": "other3xLinux64Guest",
                "description": "Linux 3.x Kernel (64 bit)",
                "category": "linux"
            },
            {
                "name": "other3xLinuxGuest",
                "description": "Linux 3.x Kernel",
                "category": "linux"
            },
            {
                "name": "other4xLinux64Guest",
                "description": "Linux 4.x Kernel (64 bit)",
                "category": "linux"
            },
            {
                "name": "other4xLinuxGuest",
                "description": "Linux 4.x Kernel",
                "category": "linux"
            },
            {
                "name": "rhel5Guest",
                "description": "Red Hat Enterprise Linux 5",
                "category": "linux"
            },
            {
                "name": "rhel7_64Guest",
                "description": "Red Hat Enterprise Linux 7 (64 bit)",
                "category": "linux"
            },
            {
                "name": "rhel7Guest",
                "description": "Red Hat Enterprise Linux 7",
                "category": "linux"
            },
            {
                "name": "rhel8_64Guest",
                "description": "Red Hat Enterprise Linux 8 (64 bit)",
                "category": "linux"
            },
            {
                "name": "sles12_64Guest",
                "description": "Suse Linux Enterprise Server 12 (64 bit)",
                "category": "linux"
            },
            {
                "name": "sles12Guest",
                "description": "Suse linux Enterprise Server 12",
                "category": "linux"
            },
            {
                "name": "sles15_64Guest",
                "description": "Suse Linux Enterprise Server 15 (64 bit)",
                "category": "linux"
            },
            {
                "name": "solaris11_64Guest",
                "description": "Solaris 11 (64 bit)",
                "category": "others"
            },
            {
                "name": "vmkernel5Guest",
                "description": "VMware ESX 5",
                "category": "others"
            },
            {
                "name": "vmkernel65Guest",
                "description": "VMware ESX 6.5",
                "category": "others"
            },
            {
                "name": "vmkernel6Guest",
                "description": "VMware ESX 6",
                "category": "others"
            },
            {
                "name": "vmkernelGuest",
                "description": "VMware ESX 4",
                "category": "others"
            },
            {
                "name": "vmwarePhoton64Guest",
                "description": "VMware Photon (64 bit)",
                "category": "others"
            },
            {
                "name": "windows8_64Guest",
                "description": "Windows 8 (64 bit)",
                "category": "windows"
            },
            {
                "name": "windows8Guest",
                "description": "Windows 8",
                "category": "windows"
            },
            {
                "name": "windows9_64Guest",
                "description": "Windows 10 (64 bit)",
                "category": "windows"
            },
            {
                "name": "windows9Guest",
                "description": "Windows 10",
                "category": "windows"
            },
            {
                "name": "windows9Server64Guest",
                "description": "Windows 10 Server (64 bit)",
                "category": "windows"
            },
            {
                "name": "windowsHyperVGuest",
                "description": "Windows Hyper-V",
                "category": "windows"
            }
        ],
        "count": 160
    }
    

### Shown VM Inventory OSÂ¶

**Method: GET**

> 
>     cloud_service_url/vms/inventory/os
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
        "message": "VM OS summary data retrieved successfully.",
        "data": [
            {
                "vm_count": 27,
                "os_name": "CentOS 7 (64-bit)"
            },
            {
                "vm_count": 2,
                "os_name": "Other 3.x or later Linux (64-bit)"
            },
            {
                "vm_count": 16,
                "os_name": "Red Hat Enterprise Linux 7 (64-bit)"
            },
            {
                "vm_count": 16,
                "os_name": "Ubuntu Linux (64-bit)"
            }
        ]
    }
    

### Shown VM Inventory OS projectÂ¶

**Method: GET**

> 
>     cloud_service_url/vms/inventory/os/project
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
        "message": "VM OS summary data retrieved successfully.",
        "data": [
            {
                "vm_count": 9,
                "os_name": "CentOS 7 (64-bit)"
            },
            {
                "vm_count": 14,
                "os_name": "Ubuntu Linux (64-bit)"
            }
        ]
    }
    

### Shown Hypervisor ListÂ¶

**Method: GET**

> 
>     cloud_service_url/hypervisor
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
        "message": "Hypervisors get successfully",
        "data": [
            {
                "name": "Enlight Node",
                "value": "xens"
            },
            {
                "name": "HyperV Node",
                "value": "hyperv"
            },
            {
                "name": "KVM Node",
                "value": "kvm"
            },
            {
                "name": "VMWare Node",
                "value": "vmware"
            }
        ]
    }
    

### Delete Free up ResourcesÂ¶

**Method: DELETE**

> 
>     cloud_service_url/hsgs/90625ae3-5c4f-4699-a08f-b0c7792cc7f5?hsg_ips=['11.11.11.2']?&vmm_id=1
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
|  |   
  
**Query Params**

Param | value  
---|---  
hsg_ips | ['11.11.11.2']?  
vmm_id | 1  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
### Get JobsÂ¶

**Method: GET**

> 
>     cloud_service_url/job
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
        "message": "Job list fetch successfully",
        "data": [
            {
                "id": "b8b414a4-3c86-4458-bb1e-68f575e5da51",
                "name": "Testing",
                "action": "vm_stop",
                "next_schedule_time": "2023-06-01T16:00:00",
                "last_schedule_time": "2023-05-31T16:00:00",
                "job_status": "queue",
                "schedule_type": "daily",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"16\",\"execute_week\":\"\",\"execute_month\":\"\",\"execute_day\":\"\"}",
                "updated_date": "2023-05-31T15:02:49",
                "date": "2023-05-31T15:02:49",
                "status": "active"
            },
            {
                "id": "a8463282-7d5c-42ab-8b27-2323c17f89f5",
                "name": "Test",
                "action": "vm_start",
                "next_schedule_time": "2023-06-05T00:00:00",
                "last_schedule_time": "2023-06-05T00:00:00",
                "job_status": "queue",
                "schedule_type": "weekly",
                "vm_guid": null,
                "user_uuid": "7117a498-41c3-11ea-9e9a-0242ac110003",
                "username": "admin",
                "schedule_option": "{\"execute_at\":\"00\",\"execute_week\":\"monday\",\"execute_month\":\"\",\"execute_day\":\"\"}",
                "updated_date": "2023-05-22T14:36:05",
                "date": "2023-05-22T14:36:05",
                "status": "active"
            }
        ]
    }
    

### Create JobsÂ¶

**Method: POST**

> 
>     cloud_service_url/job
>     
> 
> **Body (** raw**)**
    
    
    {
        "name" : "Rani",
        "action" : "vm_start",
        "vm_guid" : "test-01",
        "schedule_type" : "daily",
        "schedule_option" : "{\"execute_at\":\"00\",\"execute_week\":\"monday\",\"execute_month\": \"\",\"execute_day\":\"\"}",
        "status" : "active"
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
        "message": "Job added successfully."
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Job added successfully."
    }
    

**Method: PUT**

> 
>     cloud_service_url/job/a8463282-7d5c-42ab-8b27-2323c17f89f5
>     
> 
> **Body (** raw**)**
    
    
    {
        "name" : "Test",
        "action" : "vm_stop",
        "vm_guid" : "test-01",
        "schedule_type" : "daily",
        "schedule_option" : "{\"execute_at\":\"00\",\"execute_week\":\"tuesday\",\"execute_month\": \"\",\"execute_day\":\"\"}",
        "status" : "inactive",
        "next_schedule_time" : "2023-06-07 00:00:00"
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
        "message": "Job updated successfully."
    }
    

### Delete JobÂ¶

**Method: DELETE**

> 
>     cloud_service_url/job/a8463282-7d5c-42ab-8b27-2323c17f89f5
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
        "message": "Job deleted successfully."
    }
    

### Create PodShovelÂ¶

**Method: POST**

> 
>     cloud_service_url/podshovel
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
vmm_id | 2 | text  
|  | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "POD Shovel has been set successfully."
    }
    

### Show Queue ListÂ¶

**Method: GET**

> 
>     cloud_service_url/queue
>     
> 
> **Query Params**

Param | value  
---|---  
vmm_id | 4  
from_date | 2021-12-31 01:01  
to_date | 2021-11-13 18:48  
start | 10  
range | 10  
entity | all  
action | vm_edit  
error | 1  
  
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
        "message": "Queue get successfully",
        "data": [
            {
                "id": 136,
                "vm_guid": "86f29594-3adb-11f0-a85c-4af0f2a1282d",
                "uno": 136,
                "vmmid": 1,
                "entity": "disk",
                "method": "disk_delete",
                "data": "eyJlbnRpdHkiOiAiZGlzayIsICJtZXRob2QiOiAiZGlza19kZWxldGUiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwidm1fdXVpZFwiOiBcIjQyMGUyMDA0LTA4MWItNWYxMS00YjVhLTYyZTliODkwY2NmOFwiLCBcImRldmljZVwiOiBcIjFcIiwgXCJuYW1lX2xhYmVsXCI6IFwiSGFyZCBkaXNrIDJcIiwgXCJzY2hlZHVsZVwiOiAxNzM4MTQ1NTgwLjAsIFwidm1fbmFtZVwiOiBcInRlc3QtZGItdm1cIiwgXCJkaXNrX25hbWVcIjogXCJ0ZXN0LWRiLXZtXCIsIFwidm1fZ3VpZFwiOiBcIjg2ZjI5NTk0LTNhZGItMTFmMC1hODVjLTRhZjBmMmExMjgyZFwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiMDAwIiwgIm1lc3NhZ2UiOiAiRGlzayBkZWxldGUgdW5zdWNjZXNzZnVsICJ9",
                "date": "2025-05-28T12:15:31",
                "error": 1,
                "schedule_time": 1738145580,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-28T12:15:31",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748414731,
                "is_resources_free": null
            },
            {
                "id": 135,
                "vm_guid": "86f29594-3adb-11f0-a85c-4af0f2a1282d",
                "uno": 135,
                "vmmid": 1,
                "entity": "disk",
                "method": "disk_delete",
                "data": "eyJlbnRpdHkiOiAiZGlzayIsICJtZXRob2QiOiAiZGlza19kZWxldGUiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwidm1fdXVpZFwiOiBcIjQyMGUyMDA0LTA4MWItNWYxMS00YjVhLTYyZTliODkwY2NmOFwiLCBcImRldmljZVwiOiBcIjVcIiwgXCJuYW1lX2xhYmVsXCI6IFwiSGFyZCBkaXNrIDZcIiwgXCJzY2hlZHVsZVwiOiAxNzM5MzM1MjAwLjAsIFwidm1fbmFtZVwiOiBcInRlc3QtZGItdm1cIiwgXCJkaXNrX25hbWVcIjogXCJ0ZXN0LWRiLXZtXCIsIFwidm1fZ3VpZFwiOiBcIjg2ZjI5NTk0LTNhZGItMTFmMC1hODVjLTRhZjBmMmExMjgyZFwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiMDAwIiwgIm1lc3NhZ2UiOiAiRGlzayBkZWxldGUgdW5zdWNjZXNzZnVsICJ9",
                "date": "2025-05-28T12:14:11",
                "error": 1,
                "schedule_time": 1739335200,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-28T12:14:11",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748414651,
                "is_resources_free": null
            },
            {
                "id": 134,
                "vm_guid": "86f29594-3adb-11f0-a85c-4af0f2a1282d",
                "uno": 134,
                "vmmid": 1,
                "entity": "disk",
                "method": "disk_delete",
                "data": "eyJlbnRpdHkiOiAiZGlzayIsICJtZXRob2QiOiAiZGlza19kZWxldGUiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwidm1fdXVpZFwiOiBcIjQyMGUyMDA0LTA4MWItNWYxMS00YjVhLTYyZTliODkwY2NmOFwiLCBcImRldmljZVwiOiBcIjFcIiwgXCJuYW1lX2xhYmVsXCI6IFwiSGFyZCBkaXNrIDJcIiwgXCJzY2hlZHVsZVwiOiAxNzM4MTQ1NTgwLjAsIFwidm1fbmFtZVwiOiBcInRlc3QtZGItdm1cIiwgXCJkaXNrX25hbWVcIjogXCJ0ZXN0LWRiLXZtXCIsIFwidm1fZ3VpZFwiOiBcIjg2ZjI5NTk0LTNhZGItMTFmMC1hODVjLTRhZjBmMmExMjgyZFwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiMDAwIiwgIm1lc3NhZ2UiOiAiRGlzayBkZWxldGUgdW5zdWNjZXNzZnVsICJ9",
                "date": "2025-05-28T12:13:41",
                "error": 1,
                "schedule_time": 1738145580,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-28T12:13:41",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748414621,
                "is_resources_free": null
            },
            {
                "id": 133,
                "vm_guid": "bec57163-36f0-11f0-a85c-4af0f2a1282d",
                "uno": 133,
                "vmmid": 1,
                "entity": "disk",
                "method": "disk_create",
                "data": "eyJlbnRpdHkiOiAiZGlzayIsICJtZXRob2QiOiAiZGlza19jcmVhdGUiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwidm1fdXVpZFwiOiBcIjQyMGUwYjQxLWIxYmYtODcyZi05YjkzLTM4N2Y3ODBlOThkM1wiLCBcInNyX3V1aWRcIjogXCI2MmUxNzAxOS01NGY5ZWUyNy0yZWFlLWEwMzY5ZjdlMTBmOFwiLCBcImRpc2tfc2l6ZVwiOiBcIjUwXCIsIFwic2NoZWR1bGVcIjogMTc0ODQxNDUyMC4wLCBcInZtX25hbWVcIjogXCJEZW1vLVZNXCIsIFwidm1fZ3VpZFwiOiBcImJlYzU3MTYzLTM2ZjAtMTFmMC1hODVjLTRhZjBmMmExMjgyZFwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiZDIxZGU5YTctMWFjZi00MDU4LWJhNTctNDYyOWIzZTNlNDUyXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImRpc2txb3NfdHlwZVwiOiBcIkZpeGVkXCIsIFwiZGlza2lvcHNcIjogNjAwLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJkaXNrX2RldmljZSI6ICIzIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgNCIsICJjb2RlIjogIjciLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIkRpc2sgaGFzIGJlZW4gc3VjY2Vzc2Z1bGx5IGNyZWF0ZWQifQ==",
                "date": "2025-05-28T12:12:53",
                "error": 0,
                "schedule_time": 1748414520,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-28T12:12:53",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748414573,
                "is_resources_free": null
            },
            {
                "id": 131,
                "vm_guid": "86f29594-3adb-11f0-a85c-4af0f2a1282d",
                "uno": 131,
                "vmmid": 1,
                "entity": "vif",
                "method": "vif_delete",
                "data": "eyJlbnRpdHkiOiAidmlmIiwgIm1ldGhvZCI6ICJ2aWZfZGVsZXRlIiwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC1kYi12bVwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjAwNC0wODFiLTVmMTEtNGI1YS02MmU5Yjg5MGNjZjhcIiwgXCJkZXZpY2VcIjogXCIgNDAwMlwiLCBcImlwXCI6IFwiXCIsIFwic2NoZWR1bGVcIjogMTczOTI4MDg0MC4wLCBcIm1hY19hZGRyXCI6IFwiMDA6MDM6NjA6ODg6OTY6NWFcIiwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiMzc5IiwgIm1lc3NhZ2UiOiAiVGhlIFZJRiB5b3UgaW50ZW5kIHRvIGRlc3Ryb3kgZG9lcyBub3QgZXhpc3QifQ==",
                "date": "2025-05-27T16:19:14",
                "error": 1,
                "schedule_time": 1739280840,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T16:19:14",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748342954,
                "is_resources_free": null
            },
            {
                "id": 130,
                "vm_guid": "86f29594-3adb-11f0-a85c-4af0f2a1282d",
                "uno": 130,
                "vmmid": 1,
                "entity": "vif",
                "method": "vif_create",
                "data": "eyJlbnRpdHkiOiAidmlmIiwgIm1ldGhvZCI6ICJ2aWZfY3JlYXRlIiwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC1kYi12bVwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjAwNC0wODFiLTVmMTEtNGI1YS02MmU5Yjg5MGNjZjhcIiwgXCJpcFwiOiBcIjIyLjIyLjIyLjlcIiwgXCJuZXR3b3JrXCI6IFwiVkxBTjU1MVwiLCBcInZsYW5faWRcIjogNTUxLCBcIm1hY19hZGRyXCI6IFwiMDA6MDM6NjA6YzU6OGU6YTFcIiwgXCJzY2hlZHVsZVwiOiAxNzQ4MzQxMDIwLjAsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCJmYTU3NTI3Ny0yMzI4LTRkZjctOGNiMS01Y2ZkMGU3MjM5ZGJcIiwgXCJpcHBvb2xfaWRcIjogNSwgXCJuZXR3b3JrX2lkXCI6IDMsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjAwOCIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVklGIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkICAifQ==",
                "date": "2025-05-27T16:09:26",
                "error": 0,
                "schedule_time": 1748341020,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T16:09:26",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748342366,
                "is_resources_free": null
            },
            {
                "id": 129,
                "vm_guid": "86f29594-3adb-11f0-a85c-4af0f2a1282d",
                "uno": 129,
                "vmmid": 1,
                "entity": "vif",
                "method": "vif_create",
                "data": "eyJlbnRpdHkiOiAidmlmIiwgIm1ldGhvZCI6ICJ2aWZfY3JlYXRlIiwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC1kYi12bVwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjAwNC0wODFiLTVmMTEtNGI1YS02MmU5Yjg5MGNjZjhcIiwgXCJpcFwiOiBcIjIyLjIyLjIyLjEwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTFcIiwgXCJ2bGFuX2lkXCI6IDU1MSwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjg4Ojk2OjVhXCIsIFwic2NoZWR1bGVcIjogMTc0ODM0MDk2MC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiZDE4YTQ0MmEtNzU5Yi00MDA4LTg5MWYtYzJmYjI0ZmI1ZDI0XCIsIFwiaXBwb29sX2lkXCI6IDUsIFwibmV0d29ya19pZFwiOiAzLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjAwOCIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVklGIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkICAifQ==",
                "date": "2025-05-27T15:55:15",
                "error": 0,
                "schedule_time": 1748340960,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T15:55:15",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748341515,
                "is_resources_free": null
            },
            {
                "id": 128,
                "vm_guid": "10a23eea-3ad0-11f0-a85c-4af0f2a1282d",
                "uno": 128,
                "vmmid": 1,
                "entity": "disk",
                "method": "disk_delete",
                "data": "eyJlbnRpdHkiOiAiZGlzayIsICJtZXRob2QiOiAiZGlza19kZWxldGUiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwidm1fdXVpZFwiOiBcIjQyMGVlMzAzLWM0NjUtZDk3ZC1mMmMxLTIxYjZmN2ViN2JhNlwiLCBcImRldmljZVwiOiBcIjVcIiwgXCJuYW1lX2xhYmVsXCI6IFwiSGFyZCBkaXNrIDZcIiwgXCJzY2hlZHVsZVwiOiAxNzM5MzM1MjAwLjAsIFwidm1fbmFtZVwiOiBcInRlc3Qtd2ViLXZtXCIsIFwiZGlza19uYW1lXCI6IFwidGVzdC13ZWItdm1cIiwgXCJ2bV9ndWlkXCI6IFwiMTBhMjNlZWEtM2FkMC0xMWYwLWE4NWMtNGFmMGYyYTEyODJkXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiMDAwIiwgIm1lc3NhZ2UiOiAiRGlzayBkZWxldGUgdW5zdWNjZXNzZnVsICJ9",
                "date": "2025-05-27T15:05:31",
                "error": 1,
                "schedule_time": 1739335200,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T15:05:31",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748338531,
                "is_resources_free": null
            },
            {
                "id": 126,
                "vm_guid": "10a23eea-3ad0-11f0-a85c-4af0f2a1282d",
                "uno": 126,
                "vmmid": 1,
                "entity": "disk",
                "method": "disk_delete",
                "data": "eyJlbnRpdHkiOiAiZGlzayIsICJtZXRob2QiOiAiZGlza19kZWxldGUiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwidm1fdXVpZFwiOiBcIjQyMGVlMzAzLWM0NjUtZDk3ZC1mMmMxLTIxYjZmN2ViN2JhNlwiLCBcImRldmljZVwiOiBcIjVcIiwgXCJuYW1lX2xhYmVsXCI6IFwiSGFyZCBkaXNrIDZcIiwgXCJzY2hlZHVsZVwiOiAxNzM5MzM1MjAwLjAsIFwidm1fbmFtZVwiOiBcInRlc3Qtd2ViLXZtXCIsIFwiZGlza19uYW1lXCI6IFwidGVzdC13ZWItdm1cIiwgXCJ2bV9ndWlkXCI6IFwiMTBhMjNlZWEtM2FkMC0xMWYwLWE4NWMtNGFmMGYyYTEyODJkXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiMDAwIiwgIm1lc3NhZ2UiOiAiRGlzayBkZWxldGUgdW5zdWNjZXNzZnVsICJ9",
                "date": "2025-05-27T14:47:40",
                "error": 1,
                "schedule_time": 1739335200,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T14:47:41",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748337460,
                "is_resources_free": null
            },
            {
                "id": 125,
                "vm_guid": "86f29594-3adb-11f0-a85c-4af0f2a1282d",
                "uno": 125,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJ0ZXN0LWRiLXZtXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwidGVzdC1kYi12bVwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvdWJ1bnR1MTgtcGxhaW4vdWJ1bnR1MTgtcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiA0LCBcIm1heF9jcHVcIjogNCwgXCJtaW5fcmFtXCI6IDgxOTIsIFwibWF4X3JhbVwiOiA4MTkyLCBcInBhc3N3b3JkXCI6IFwic3VwcDBydCRFU0RTMjVcIiwgXCJzc2hfa2V5XCI6IFwiXCIsIFwidmxhbl9pZFwiOiBcIjMwMFwiLCBcIm5ldHdvcmtcIjogXCJWTEFOMzAwXCIsIFwiaXBcIjogXCIxMDMuMTAzLjEwMy40XCIsIFwiZ2F0ZXdheVwiOiBcIjEwMy4xMDMuMTAzLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDpmNTpiOTplN1wiLCBcInNjaGVkdWxlXCI6IDE3NDgzMzcxMjAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCI4bmJpM2llZmh5Nm84XCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcInRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjExNTk1YzRjLTcwNzgtNDM0MS05MzU5LWM4NjMyNWVlMjQyMFwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiYmE0MDg2YjgtYWIyZC00ZDg2LTgxZWMtMWQ5YmQwMTYzOGY1XCIsIFwiZGlza2lvcHNcIjogNTEyMCwgXCJkaXNrcW9zX3R5cGVcIjogXCIwN2JiYWM3Yy1kYjBhLTExZWEtYmE5Mi1kYWFlZjI0OGQ1N2ZcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwidWJ1bnR1XCIsIFwidGVtcGxhdGVcIjogXCJ1YnVudHVcIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiNmY3NDRjNzItZTlhNi00NzNkLThiZjgtZThhOTU1ODk4MDIxXCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcInVidW50dTY0R3Vlc3RcIiwgXCJndWVzdF9vc19kZXNjXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwib3NfbmFtZVwiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiA1LCBcImlwcG9vbF9pZFwiOiBcIjExXCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGUyMDA0LTA4MWItNWYxMS00YjVhLTYyZTliODkwY2NmOCIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T14:48:19",
                "error": 0,
                "schedule_time": 1748337120,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T14:48:25",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748337499,
                "is_resources_free": null
            },
            {
                "id": 124,
                "vm_guid": "639f2e61-3adb-11f0-a85c-4af0f2a1282d",
                "uno": 124,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJ0ZXN0LWFwcC12bVwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcInRlc3QtYXBwLXZtXCIsIFwicHJvamVjdF9uYW1lXCI6IFwiQWRtaW5cIiwgXCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcImRvd25sb2FkX3VybFwiOiBcImh0dHA6Ly8xMC4xNC4yMS4xMDMvdGVtcGxhdGVzL3Ztd2FyZS91YnVudHUxOC1wbGFpbi91YnVudHUxOC1wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDQsIFwibWF4X2NwdVwiOiA0LCBcIm1pbl9yYW1cIjogODE5MiwgXCJtYXhfcmFtXCI6IDgxOTIsIFwicGFzc3dvcmRcIjogXCJzdXBwMHJ0JEVTRFMyNVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiMzAwXCIsIFwibmV0d29ya1wiOiBcIlZMQU4zMDBcIiwgXCJpcFwiOiBcIjEwMi4xMDIuMTAyLjRcIiwgXCJnYXRld2F5XCI6IFwiMTAyLjEwMi4xMDIuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjNkOjJmOjM5XCIsIFwic2NoZWR1bGVcIjogMTc0ODMzNzEyMC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcImM3YmhiZzFzZ29scWRcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwidHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiZDA2MDRjMzEtOTA3Yi00ZGMzLWE0MWUtNjhhMTAyNzNjMDEwXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCI3MDk0MGZhNC0wNTM3LTRkZTEtODA0OS1hNmMyYmYzYjQ4MDBcIiwgXCJkaXNraW9wc1wiOiA1MTIwLCBcImRpc2txb3NfdHlwZVwiOiBcIjA3YmJhYzdjLWRiMGEtMTFlYS1iYTkyLWRhYWVmMjQ4ZDU3ZlwiLCBcInRlbXBsYXRlX25hbWVcIjogXCJ1YnVudHVcIiwgXCJ0ZW1wbGF0ZVwiOiBcInVidW50dVwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCI2Zjc0NGM3Mi1lOWE2LTQ3M2QtOGJmOC1lOGE5NTU4OTgwMjFcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwidWJ1bnR1NjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJvc19uYW1lXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IDUsIFwiaXBwb29sX2lkXCI6IFwiMTBcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcInNlcnZpY2VfdHlwZVwiOiBudWxsLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGU4OGMyLWQ0ZjUtNzgwNi0yODU0LTJiZTVkY2IxOGVjOSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T14:47:20",
                "error": 0,
                "schedule_time": 1748337120,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T14:47:26",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748337440,
                "is_resources_free": null
            },
            {
                "id": 123,
                "vm_guid": "10a23eea-3ad0-11f0-a85c-4af0f2a1282d",
                "uno": 123,
                "vmmid": 1,
                "entity": "disk",
                "method": "disk_qos",
                "data": "eyJlbnRpdHkiOiAiZGlzayIsICJtZXRob2QiOiAiZGlza19xb3MiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwidm1fdXVpZFwiOiBcIjQyMGVlMzAzLWM0NjUtZDk3ZC1mMmMxLTIxYjZmN2ViN2JhNlwiLCBcImRldmljZVwiOiBcIjBcIiwgXCJzY2hlZHVsZVwiOiAxNzQ4MzM2NTgwLjAsIFwidm1fbmFtZVwiOiBcInRlc3Qtd2ViLXZtXCIsIFwiZGlza19uYW1lXCI6IFwiSGFyZCBkaXNrIDFcIiwgXCJ2bV9ndWlkXCI6IFwiMTBhMjNlZWEtM2FkMC0xMWYwLWE4NWMtNGFmMGYyYTEyODJkXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImRpc2txb3NfdHlwZVwiOiBcIkZpeGVkXCIsIFwiZGlza2lvcHNcIjogNTAwLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJlcnJvciI6ICIwIiwgImNvZGUiOiAiMDAwIiwgIm1lc3NhZ2UiOiAiRGlzayBJT1BTIEFwcGxpZWQgc3VjY2Vzc2Z1bGx5IGZvciBkaXNrOiAwIn0=",
                "date": "2025-05-27T14:33:31",
                "error": 0,
                "schedule_time": 1748336580,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T14:33:31",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748336611,
                "is_resources_free": null
            },
            {
                "id": 122,
                "vm_guid": "28cec16e-3ad1-11f0-a85c-4af0f2a1282d",
                "uno": 122,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_delete",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2RlbGV0ZSIsICJ2bV9ndWlkIjogIjI4Y2VjMTZlLTNhZDEtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlZmM1MC00NWRhLWRkNzgtYzFmYS1kNTM5NGJjMWViNjNcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC1hcHAtdm1cIiwgXCJwcm9qZWN0X25hbWVcIjogXCJBZG1pblwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMzM1MjAuMCwgXCJkZWxldGVfdHlwZVwiOiBcImhhcmRcIiwgXCJkZWxldGVfbW9kZVwiOiBcImRlbGV0ZV92bV93aXRoX2RhdGFcIiwgXCJSRVFVRVNUSURcIjogXCJUdGlWSTF5aHRsaVV6XCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidm1fZ3VpZFwiOiBcIjI4Y2VjMTZlLTNhZDEtMTFmMC1hODVjLTRhZjBmMmExMjgyZFwiLCBcInJlcXVlc3RfaXBcIjogXCJVTktOT1dOXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjkiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBkZXN0cm95ZWQifQ==",
                "date": "2025-05-27T13:46:19",
                "error": 0,
                "schedule_time": 1748333520,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:46:22",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748333779,
                "is_resources_free": null
            },
            {
                "id": 121,
                "vm_guid": "3b2e7af8-3ad1-11f0-a85c-4af0f2a1282d",
                "uno": 121,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_delete",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2RlbGV0ZSIsICJ2bV9ndWlkIjogIjNiMmU3YWY4LTNhZDEtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlMWExOS1mOTc3LWJmNDAtNTBmMy1lYzYxN2ZmZTc4NGVcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC1kYi12bVwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwic2NoZWR1bGVcIjogMTc0ODMzMzUyMC4wLCBcImRlbGV0ZV90eXBlXCI6IFwiaGFyZFwiLCBcImRlbGV0ZV9tb2RlXCI6IFwiZGVsZXRlX3ZtX3dpdGhfZGF0YVwiLCBcIlJFUVVFU1RJRFwiOiBcIkZSOHBOUGpuYVdJeDZcIiwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ2bV9ndWlkXCI6IFwiM2IyZTdhZjgtM2FkMS0xMWYwLWE4NWMtNGFmMGYyYTEyODJkXCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjb2RlIjogIjkiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBkZXN0cm95ZWQifQ==",
                "date": "2025-05-27T13:46:09",
                "error": 0,
                "schedule_time": 1748333520,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:46:12",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748333769,
                "is_resources_free": null
            },
            {
                "id": 120,
                "vm_guid": "3b2e7af8-3ad1-11f0-a85c-4af0f2a1282d",
                "uno": 120,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJ0ZXN0LWRiLXZtXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwidGVzdC1kYi12bVwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvdWJ1bnR1MTgtcGxhaW4vdWJ1bnR1MTgtcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiA0LCBcIm1heF9jcHVcIjogNCwgXCJtaW5fcmFtXCI6IDgxOTIsIFwibWF4X3JhbVwiOiA4MTkyLCBcInBhc3N3b3JkXCI6IFwic3VwcDBydCRFU0RTMjVcIiwgXCJzc2hfa2V5XCI6IFwiXCIsIFwidmxhbl9pZFwiOiBcIjUwMFwiLCBcIm5ldHdvcmtcIjogXCJWTEFONTAwXCIsIFwiaXBcIjogXCIxMDMuMTAzLjEwMy40XCIsIFwiZ2F0ZXdheVwiOiBcIjEwMy4xMDMuMTAzLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDo4NjozZTo1MVwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMzI3NDAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCJtZTZ1eG9yMWpzb3U3XCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcInRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcImJlZjJmNzkzLTdmZTItNGYzYS1iZTE1LTAwM2JhZmMwMDBlNlwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiYjI2OGVmYTMtNzdiMC00M2E4LWFiNDMtNzc0N2I2M2ZlZDBkXCIsIFwiZGlza2lvcHNcIjogNTEyMCwgXCJkaXNrcW9zX3R5cGVcIjogXCIwN2JiYWM3Yy1kYjBhLTExZWEtYmE5Mi1kYWFlZjI0OGQ1N2ZcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwidWJ1bnR1XCIsIFwidGVtcGxhdGVcIjogXCJ1YnVudHVcIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiNmY3NDRjNzItZTlhNi00NzNkLThiZjgtZThhOTU1ODk4MDIxXCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcInVidW50dTY0R3Vlc3RcIiwgXCJndWVzdF9vc19kZXNjXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwib3NfbmFtZVwiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiA3LCBcImlwcG9vbF9pZFwiOiBcIjlcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcInNlcnZpY2VfdHlwZVwiOiBudWxsLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGUxYTE5LWY5NzctYmY0MC01MGYzLWVjNjE3ZmZlNzg0ZSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T13:34:37",
                "error": 0,
                "schedule_time": 1748332740,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:34:42",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748333077,
                "is_resources_free": null
            },
            {
                "id": 119,
                "vm_guid": "28cec16e-3ad1-11f0-a85c-4af0f2a1282d",
                "uno": 119,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJ0ZXN0LWFwcC12bVwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcInRlc3QtYXBwLXZtXCIsIFwicHJvamVjdF9uYW1lXCI6IFwiQWRtaW5cIiwgXCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcImRvd25sb2FkX3VybFwiOiBcImh0dHA6Ly8xMC4xNC4yMS4xMDMvdGVtcGxhdGVzL3Ztd2FyZS91YnVudHUxOC1wbGFpbi91YnVudHUxOC1wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDQsIFwibWF4X2NwdVwiOiA0LCBcIm1pbl9yYW1cIjogODE5MiwgXCJtYXhfcmFtXCI6IDgxOTIsIFwicGFzc3dvcmRcIjogXCJzdXBwMHJ0JEVTRFMyNVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNDAwXCIsIFwibmV0d29ya1wiOiBcIlZMQU40MDBcIiwgXCJpcFwiOiBcIjEwMi4xMDIuMTAyLjRcIiwgXCJnYXRld2F5XCI6IFwiMTAyLjEwMi4xMDIuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOmFlOjQwOjM2XCIsIFwic2NoZWR1bGVcIjogMTc0ODMzMjY4MC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcIjQ1N3R5ZG4zbWx0bnBcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwidHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiNzY5ZGRlMDItZWY2Ny00NWZkLTkwNGEtYTQxYmRiYWZkNDkzXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCJkNTkyNDY2Mi1kYzllLTQ3OTctOTBmOS0zMjJlNzZiYmI2MzBcIiwgXCJkaXNraW9wc1wiOiA1MTIwLCBcImRpc2txb3NfdHlwZVwiOiBcIjA3YmJhYzdjLWRiMGEtMTFlYS1iYTkyLWRhYWVmMjQ4ZDU3ZlwiLCBcInRlbXBsYXRlX25hbWVcIjogXCJ1YnVudHVcIiwgXCJ0ZW1wbGF0ZVwiOiBcInVidW50dVwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCI2Zjc0NGM3Mi1lOWE2LTQ3M2QtOGJmOC1lOGE5NTU4OTgwMjFcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwidWJ1bnR1NjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJvc19uYW1lXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IDYsIFwiaXBwb29sX2lkXCI6IFwiOFwiLCBcInJlcXVlc3RfaXBcIjogXCJVTktOT1dOXCIsIFwic2VydmljZV90eXBlXCI6IG51bGwsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJ2bV91dWlkIjogIjQyMGVmYzUwLTQ1ZGEtZGQ3OC1jMWZhLWQ1Mzk0YmMxZWI2MyIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T13:34:06",
                "error": 0,
                "schedule_time": 1748332680,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:34:10",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748333046,
                "is_resources_free": null
            },
            {
                "id": 118,
                "vm_guid": "10a23eea-3ad0-11f0-a85c-4af0f2a1282d",
                "uno": 118,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJ0ZXN0LXdlYi12bVwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcInRlc3Qtd2ViLXZtXCIsIFwicHJvamVjdF9uYW1lXCI6IFwiQWRtaW5cIiwgXCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcImRvd25sb2FkX3VybFwiOiBcImh0dHA6Ly8xMC4xNC4yMS4xMDMvdGVtcGxhdGVzL3Ztd2FyZS91YnVudHUxOC1wbGFpbi91YnVudHUxOC1wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDQsIFwibWF4X2NwdVwiOiA0LCBcIm1pbl9yYW1cIjogODE5MiwgXCJtYXhfcmFtXCI6IDgxOTIsIFwicGFzc3dvcmRcIjogXCJzdXBwMHJ0JEVTRFMyNVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiMzAwXCIsIFwibmV0d29ya1wiOiBcIlZMQU4zMDBcIiwgXCJpcFwiOiBcIjEwMS4xMDEuMTAxLjVcIiwgXCJnYXRld2F5XCI6IFwiMTAxLjEwMS4xMDEuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjhhOjQ0OjhlXCIsIFwic2NoZWR1bGVcIjogMTc0ODMzMjIwMC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcImtzbzU3MHBmM3plb2RcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwidHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiNmQ4ZGMzNDMtN2I0YS00MjE2LWI2ZTAtMTBlNGU2Y2RmNDI0XCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCJiZTc1NjhjNi01NjI3LTQzMmEtYmU5Yy1lOTk3ZWVhODBmNjdcIiwgXCJkaXNraW9wc1wiOiA1MTIwLCBcImRpc2txb3NfdHlwZVwiOiBcIjA3YmJhYzdjLWRiMGEtMTFlYS1iYTkyLWRhYWVmMjQ4ZDU3ZlwiLCBcInRlbXBsYXRlX25hbWVcIjogXCJ1YnVudHVcIiwgXCJ0ZW1wbGF0ZVwiOiBcInVidW50dVwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCI2Zjc0NGM3Mi1lOWE2LTQ3M2QtOGJmOC1lOGE5NTU4OTgwMjFcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwidWJ1bnR1NjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJvc19uYW1lXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IDUsIFwiaXBwb29sX2lkXCI6IFwiN1wiLCBcInJlcXVlc3RfaXBcIjogXCJVTktOT1dOXCIsIFwic2VydmljZV90eXBlXCI6IG51bGwsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJ2bV91dWlkIjogIjQyMGVlMzAzLWM0NjUtZDk3ZC1mMmMxLTIxYjZmN2ViN2JhNiIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T13:26:16",
                "error": 0,
                "schedule_time": 1748332200,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:26:21",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748332576,
                "is_resources_free": null
            },
            {
                "id": 116,
                "vm_guid": "9575e203-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 116,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_delete",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2RlbGV0ZSIsICJ2bV9ndWlkIjogIjk1NzVlMjAzLTNhYmEtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlYWM1Ny0zYjc4LTZiZDEtNWE4MS0wODE5ZjBhNjFhNDVcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLXdlYi12bVwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwic2NoZWR1bGVcIjogMTc0ODMzMTcyMC4wLCBcImRlbGV0ZV90eXBlXCI6IFwiaGFyZFwiLCBcImRlbGV0ZV9tb2RlXCI6IFwiZGVsZXRlX3ZtX3dpdGhfZGF0YVwiLCBcIlJFUVVFU1RJRFwiOiBcImNtS3Z0TTNqTURybE9cIiwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ2bV9ndWlkXCI6IFwiOTU3NWUyMDMtM2FiYS0xMWYwLWE4NWMtNGFmMGYyYTEyODJkXCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjb2RlIjogIjkiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBkZXN0cm95ZWQifQ==",
                "date": "2025-05-27T13:15:58",
                "error": 0,
                "schedule_time": 1748331720,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:16:00",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748331958,
                "is_resources_free": null
            },
            {
                "id": 115,
                "vm_guid": "ad2d0dfa-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 115,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_delete",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2RlbGV0ZSIsICJ2bV9ndWlkIjogImFkMmQwZGZhLTNhYmEtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjk0My04YjEzLWNjOWQtMDBlYi01NDRhZGViZDYzNzdcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLWFwcC12bVwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwic2NoZWR1bGVcIjogMTc0ODMzMTcyMC4wLCBcImRlbGV0ZV90eXBlXCI6IFwiaGFyZFwiLCBcImRlbGV0ZV9tb2RlXCI6IFwiZGVsZXRlX3ZtX3dpdGhfZGF0YVwiLCBcIlJFUVVFU1RJRFwiOiBcImZBS29TcHBUYWxmSjVcIiwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ2bV9ndWlkXCI6IFwiYWQyZDBkZmEtM2FiYS0xMWYwLWE4NWMtNGFmMGYyYTEyODJkXCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjb2RlIjogIjkiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBkZXN0cm95ZWQifQ==",
                "date": "2025-05-27T13:15:58",
                "error": 0,
                "schedule_time": 1748331720,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:16:04",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748331958,
                "is_resources_free": null
            },
            {
                "id": 114,
                "vm_guid": "9575e203-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 114,
                "vmmid": 1,
                "entity": "vif",
                "method": "vif_delete",
                "data": "eyJlbnRpdHkiOiAidmlmIiwgIm1ldGhvZCI6ICJ2aWZfZGVsZXRlIiwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLXdlYi12bVwiLCBcInZtX3V1aWRcIjogXCI0MjBlYWM1Ny0zYjc4LTZiZDEtNWE4MS0wODE5ZjBhNjFhNDVcIiwgXCJkZXZpY2VcIjogXCI0MDAwXCIsIFwiaXBcIjogbnVsbCwgXCJzY2hlZHVsZVwiOiAxNzQ4MzMxNjYwLjAsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDplODoyMzo0M1wiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjExIiwgImVycm9yIjogIjAiLCAibWVzc2FnZSI6ICJWSUYgaGFzIGJlZW4gc3VjY2Vzc2Z1bGx5IGRlbGV0ZWQifQ==",
                "date": "2025-05-27T13:15:02",
                "error": 0,
                "schedule_time": 1748331660,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:15:03",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748331902,
                "is_resources_free": null
            },
            {
                "id": 113,
                "vm_guid": "9575e203-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 113,
                "vmmid": 1,
                "entity": "vif",
                "method": "vif_delete",
                "data": "eyJlbnRpdHkiOiAidmlmIiwgIm1ldGhvZCI6ICJ2aWZfZGVsZXRlIiwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLXdlYi12bVwiLCBcInZtX3V1aWRcIjogXCI0MjBlYWM1Ny0zYjc4LTZiZDEtNWE4MS0wODE5ZjBhNjFhNDVcIiwgXCJkZXZpY2VcIjogXCI0MDAwXCIsIFwiaXBcIjogbnVsbCwgXCJzY2hlZHVsZVwiOiAxNzQ4MzMxNTQwLjAsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDplODoyMzo0M1wiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJtZXNzYWdlIjogIlZJRiBkZWxldGUgdW5zdWNjZXNzZnVsICIsICJlcnJvciI6ICIxIiwgImNvZGUiOiAiMDExIn0=",
                "date": "2025-05-27T13:14:07",
                "error": 1,
                "schedule_time": 1748331540,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:14:07",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748331847,
                "is_resources_free": null
            },
            {
                "id": 112,
                "vm_guid": "9575e203-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 112,
                "vmmid": 1,
                "entity": "vif",
                "method": "vif_create",
                "data": "eyJlbnRpdHkiOiAidmlmIiwgIm1ldGhvZCI6ICJ2aWZfY3JlYXRlIiwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLXdlYi12bVwiLCBcInZtX3V1aWRcIjogXCI0MjBlYWM1Ny0zYjc4LTZiZDEtNWE4MS0wODE5ZjBhNjFhNDVcIiwgXCJpcFwiOiBcIjEwMS4xMDEuMTAxLjRcIiwgXCJuZXR3b3JrXCI6IFwiVkxBTjMwMFwiLCBcInZsYW5faWRcIjogMzAwLCBcIm1hY19hZGRyXCI6IFwiMDA6MDM6NjA6ZTg6MjM6NDNcIiwgXCJzY2hlZHVsZVwiOiAxNzQ4MzMxNDIwLjAsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCI4MDJiNjk0Mi0xYTVkLTQ4NTktODkwOC03OWQ0NjIyM2U1MmRcIiwgXCJpcHBvb2xfaWRcIjogNywgXCJuZXR3b3JrX2lkXCI6IDUsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjAwOCIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVklGIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkICAifQ==",
                "date": "2025-05-27T13:11:27",
                "error": 0,
                "schedule_time": 1748331420,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T13:11:27",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748331687,
                "is_resources_free": null
            },
            {
                "id": 111,
                "vm_guid": "9575e203-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 111,
                "vmmid": 1,
                "entity": "vif",
                "method": "vif_delete",
                "data": "eyJlbnRpdHkiOiAidmlmIiwgIm1ldGhvZCI6ICJ2aWZfZGVsZXRlIiwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLXdlYi12bVwiLCBcInZtX3V1aWRcIjogXCI0MjBlYWM1Ny0zYjc4LTZiZDEtNWE4MS0wODE5ZjBhNjFhNDVcIiwgXCJkZXZpY2VcIjogXCI0MDAwXCIsIFwiaXBcIjogbnVsbCwgXCJzY2hlZHVsZVwiOiAxNzQ4MzMwNDAwLjAsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDpkZDo2ZTowMlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjExIiwgImVycm9yIjogIjAiLCAibWVzc2FnZSI6ICJWSUYgaGFzIGJlZW4gc3VjY2Vzc2Z1bGx5IGRlbGV0ZWQifQ==",
                "date": "2025-05-27T12:53:46",
                "error": 0,
                "schedule_time": 1748330400,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T12:53:51",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748330626,
                "is_resources_free": null
            },
            {
                "id": 110,
                "vm_guid": "41f2009a-30b4-11f0-a85c-4af0f2a1282d",
                "uno": 110,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_delete",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2RlbGV0ZSIsICJ2bV9ndWlkIjogIjQxZjIwMDlhLTMwYjQtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlYzEwNS05NGQ5LTAzOTgtMmU2Zi05YWI3M2EzNmMwZjVcIiwgXCJ2bV9uYW1lXCI6IFwidmVydGljYWwtc2NhbGluZ1wiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwic2NoZWR1bGVcIjogMTY1MDM0NjgwMC4wLCBcImRlbGV0ZV90eXBlXCI6IFwiaGFyZFwiLCBcImRlbGV0ZV9tb2RlXCI6IFwiZGVsZXRlX3ZtX29ubHlcIiwgXCJSRVFVRVNUSURcIjogXCI2MjVlNGI1MjIwNWU3XCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidm1fZ3VpZFwiOiBcIjQxZjIwMDlhLTMwYjQtMTFmMC1hODVjLTRhZjBmMmExMjgyZFwiLCBcInJlcXVlc3RfaXBcIjogXCJVTktOT1dOXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjkiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBkZXN0cm95ZWQifQ==",
                "date": "2025-05-27T12:46:37",
                "error": 0,
                "schedule_time": 1650346800,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T12:46:37",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748330197,
                "is_resources_free": null
            },
            {
                "id": 109,
                "vm_guid": "c54494d9-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 109,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_edit",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2VkaXQiLCAibWV0aG9kX3R5cGUiOiAidm1fbW92ZSIsICJ2bV9ndWlkIjogImM1NDQ5NGQ5LTNhYmEtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJwYXJhbXMiOiAie1widWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJkOGNhODUtYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwidm1fbmFtZVwiOiBcIjMtdGllci1kYi12bVwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjNjNC1mNTY2LTFkMmUtYTA2OC02YTRiMGI4MzUwYjNcIiwgXCJtaW5fY3B1XCI6IDQsIFwibWF4X2NwdVwiOiA0LCBcIm1pbl9yYW1cIjogODE5MiwgXCJtYXhfcmFtXCI6IDgxOTIsIFwidm1fZWRpdFwiOiBcIjBcIiwgXCJwcmltYXJ5X2lwXCI6IFwiMjMuMjMuMjMuNFwiLCBcInN0YXR1c1wiOiBcIlJ1bm5pbmdcIiwgXCJzY2hlZHVsZVwiOiAxNjQ5OTI3NjQwLjAsIFwiUkVRVUVTVElEXCI6IFwiXCIsIFwiY2FsbGZyb21cIjogXCJcIiwgXCJhZHZpc29yX2FjdGlvblwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyZDhjYTg1LWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiNjQ0NmFiZjctZGVhZS00OGQyLWJkZGEtNmE5NmQxMTA5MWVjXCIsIFwidm1fZ3VpZFwiOiBcImM1NDQ5NGQ5LTNhYmEtMTFmMC1hODVjLTRhZjBmMmExMjgyZFwiLCBcIm9sZF9naWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwib2xkX3VpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiZXlKamIyUmxJam9nSWpFeUlpd2dJbVZ5Y205eUlqb2dJakFpTENBaWJXVnpjMkZuWlNJNklDSldUU0JvWVhNZ1ltVmxiaUJ6ZFdOalpYTnpablZzYkhrZ2JXOTJaV1FpZlE9PSIsICJkYXRlIjogIjIwMjUtMDUtMjcgMTI6NDM6MjEifQ==",
                "status": "eyJjb2RlIjogIjEyIiwgImVycm9yIjogIjAiLCAibWVzc2FnZSI6ICJWTSBoYXMgYmVlbiBzdWNjZXNzZnVsbHkgbW92ZWQifQ==",
                "date": "2025-05-27T12:43:21",
                "error": 0,
                "schedule_time": 1649927640,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T12:43:21",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748330001,
                "is_resources_free": null
            },
            {
                "id": 108,
                "vm_guid": "c54494d9-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 108,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjNjNC1mNTY2LTFkMmUtYTA2OC02YTRiMGI4MzUwYjNcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLWRiLXZtXCIsIFwic2NoZWR1bGVcIjogMTY0OTY4MjMwMC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiNzciLCAibWVzc2FnZSI6ICJWTSBpcyBzdGlsbCBydW5uaW5nIEtpbmRseSBzaHV0ZG93biB0byBwZXJmb3JtIG9wZXJhdGlvbiJ9",
                "date": "2025-05-27T12:40:56",
                "error": 1,
                "schedule_time": 1649682300,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T12:40:56",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748329856,
                "is_resources_free": null
            },
            {
                "id": 107,
                "vm_guid": "c54494d9-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 107,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjNjNC1mNTY2LTFkMmUtYTA2OC02YTRiMGI4MzUwYjNcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLWRiLXZtXCIsIFwic2NoZWR1bGVcIjogMTY0OTY4MjMwMC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiNzciLCAibWVzc2FnZSI6ICJWTSBpcyBzdGlsbCBydW5uaW5nIEtpbmRseSBzaHV0ZG93biB0byBwZXJmb3JtIG9wZXJhdGlvbiJ9",
                "date": "2025-05-27T12:40:55",
                "error": 1,
                "schedule_time": 1649682300,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T12:40:56",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748329855,
                "is_resources_free": null
            },
            {
                "id": 106,
                "vm_guid": "c54494d9-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 106,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjNjNC1mNTY2LTFkMmUtYTA2OC02YTRiMGI4MzUwYjNcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLWRiLXZtXCIsIFwic2NoZWR1bGVcIjogMTY0OTY4MjMwMC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiNzciLCAibWVzc2FnZSI6ICJWTSBpcyBzdGlsbCBydW5uaW5nIEtpbmRseSBzaHV0ZG93biB0byBwZXJmb3JtIG9wZXJhdGlvbiJ9",
                "date": "2025-05-27T12:40:35",
                "error": 1,
                "schedule_time": 1649682300,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T12:40:35",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748329835,
                "is_resources_free": null
            },
            {
                "id": 105,
                "vm_guid": "c54494d9-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 105,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjNjNC1mNTY2LTFkMmUtYTA2OC02YTRiMGI4MzUwYjNcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLWRiLXZtXCIsIFwic2NoZWR1bGVcIjogMTY0OTY4MjMwMC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiNzciLCAibWVzc2FnZSI6ICJWTSBpcyBzdGlsbCBydW5uaW5nIEtpbmRseSBzaHV0ZG93biB0byBwZXJmb3JtIG9wZXJhdGlvbiJ9",
                "date": "2025-05-27T12:40:25",
                "error": 1,
                "schedule_time": 1649682300,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T12:40:25",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748329825,
                "is_resources_free": null
            },
            {
                "id": 104,
                "vm_guid": "c54494d9-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 104,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjNjNC1mNTY2LTFkMmUtYTA2OC02YTRiMGI4MzUwYjNcIiwgXCJ2bV9uYW1lXCI6IFwiMy10aWVyLWRiLXZtXCIsIFwic2NoZWR1bGVcIjogMTY0OTY4MjMwMC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiNzciLCAibWVzc2FnZSI6ICJWTSBpcyBzdGlsbCBydW5uaW5nIEtpbmRseSBzaHV0ZG93biB0byBwZXJmb3JtIG9wZXJhdGlvbiJ9",
                "date": "2025-05-27T12:40:16",
                "error": 1,
                "schedule_time": 1649682300,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T12:40:16",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748329816,
                "is_resources_free": null
            },
            {
                "id": 103,
                "vm_guid": "3b6a2086-3169-11f0-a85c-4af0f2a1282d",
                "uno": 103,
                "vmmid": 1,
                "entity": "snapshot",
                "method": "snapshot_delete",
                "data": "eyJlbnRpdHkiOiAic25hcHNob3QiLCAibWV0aG9kIjogInNuYXBzaG90X2RlbGV0ZSIsICJwYXJhbXMiOiAie1widWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJncm91cF9pZHNcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlZmFmYy03MTEzLWY3ZDEtNzQxYy04OTg1YjY0MDVlMjdcIiwgXCJ2bV9uYW1lXCI6IFwiSFVMSyBWTVwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMjQ1MjAuMCwgXCJzbmFwc2hvdF9uYW1lXCI6IFwiU25hcHNob3QtVGh1IEFwciAyMSAxOToxMjoxNSAyMDIyXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiMzgzIiwgIm1lc3NhZ2UiOiAiVGhlcmUgYXJlIG5vIHNuYXBzaG90cyBmb3IgdGhpcyBWTSJ9",
                "date": "2025-05-27T11:12:02",
                "error": 1,
                "schedule_time": 1748324520,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T11:12:02",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748324522,
                "is_resources_free": null
            },
            {
                "id": 102,
                "vm_guid": "3b6a2086-3169-11f0-a85c-4af0f2a1282d",
                "uno": 102,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_edit",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2VkaXQiLCAidm1fZ3VpZCI6ICIzYjZhMjA4Ni0zMTY5LTExZjAtYTg1Yy00YWYwZjJhMTI4MmQiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCJlYzQ5NjQ3Mi1iY2EzLTExZWItYWRjOS03NmNjMzAyMTY0MDVcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX25hbWVcIjogXCJIVUxLIFZNXCIsIFwidm1fdXVpZFwiOiBcIjQyMGVmYWZjLTcxMTMtZjdkMS03NDFjLTg5ODViNjQwNWUyN1wiLCBcIm1pbl9jcHVcIjogMiwgXCJtYXhfY3B1XCI6IDIsIFwibWluX3JhbVwiOiAyMDQ4LCBcIm1heF9yYW1cIjogMjA0OCwgXCJ2bV9lZGl0XCI6IFwiMFwiLCBcInByaW1hcnlfaXBcIjogXCIxMC4xMC4xMC4yNVwiLCBcInN0YXR1c1wiOiBcImFjdGl2ZVwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMjM5MjAuMCwgXCJSRVFVRVNUSURcIjogXCJcIiwgXCJjYWxsZnJvbVwiOiBcIlwiLCBcImFkdmlzb3JfYWN0aW9uXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwicXVvdGFfcmVzZXJ2YXRpb25faWRcIjogXCIxN2FhMDQ1Yy1jZjNhLTQzMmItOTIxNi1kM2U3MjllZmYyNzJcIiwgXCJ2bV9ndWlkXCI6IFwiM2I2YTIwODYtMzE2OS0xMWYwLWE4NWMtNGFmMGYyYTEyODJkXCIsIFwib2xkX2dpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJvbGRfdWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjEyIiwgImVycm9yIjogIjAiLCAibWVzc2FnZSI6ICJWTSBoYXMgYmVlbiBzdWNjZXNzZnVsbHkgZWRpdGVkIn0=",
                "date": "2025-05-27T11:02:42",
                "error": 0,
                "schedule_time": 1748323920,
                "schedule_status": "y",
                "uid": "['ec496472-bca3-11eb-adc9-76cc30216405']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T11:02:42",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748323962,
                "is_resources_free": null
            },
            {
                "id": 101,
                "vm_guid": "c54494d9-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 101,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCIzLXRpZXItZGItdm1cIiwgXCJhZGRpdGlvbmFsX3ZtX25hbWVcIjogXCIzLXRpZXItZGItdm1cIiwgXCJwcm9qZWN0X25hbWVcIjogXCJBZG1pblwiLCBcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjE0LjIxLjEwMy90ZW1wbGF0ZXMvdm13YXJlL3VidW50dTE4LXBsYWluL3VidW50dTE4LXBsYWluLm92ZlwiLCBcInRlbXBsYXRlX3R5cGVcIjogXCJ2bVwiLCBcInRlbXBsYXRlX3N1Yl90eXBlXCI6IG51bGwsIFwidGVtcGxhdGVfb3NfY2F0ZWdvcnlcIjogXCJsaW51eFwiLCBcInNyX3V1aWRcIjogXCI2NmM0YTE1NS01OTFjYTQ4Ny00NWVkLWQwNjcyNmI2YTc0OFwiLCBcIm1pbl9jcHVcIjogNCwgXCJtYXhfY3B1XCI6IDQsIFwibWluX3JhbVwiOiA4MTkyLCBcIm1heF9yYW1cIjogODE5MiwgXCJwYXNzd29yZFwiOiBcInN1cHAwcnQkRVNEUzI1XCIsIFwic3NoX2tleVwiOiBcIlwiLCBcInZsYW5faWRcIjogXCI3MDBcIiwgXCJuZXR3b3JrXCI6IFwiVkxBTjcwMFwiLCBcImlwXCI6IFwiMjMuMjMuMjMuNFwiLCBcImdhdGV3YXlcIjogXCIyMy4yMy4yMy4xXCIsIFwic3VibmV0XCI6IFwiMjU1LjI1NS4yNTUuMFwiLCBcIm1hY19hZGRyXCI6IFwiMDA6MDM6NjA6YzQ6MGM6OWRcIiwgXCJzY2hlZHVsZVwiOiAxNzQ4MzIzMDgwLjAsIFwidm1fdGFnXCI6IFwiXCIsIFwiUkVRVUVTVElEXCI6IFwiNGx3OGdzejBsOXViblwiLCBcInJlY2lwZV9uYW1lXCI6IFwiXCIsIFwicmVjaXBlX2RhdGFcIjogXCJcIiwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwicHZcIjogXCJ0cnVlXCIsIFwicXVvdGFfcmVzZXJ2YXRpb25faWRcIjogXCJkNzZhODM3YS1iYmE5LTQyY2MtYjk1MC1kYmIyOWMxNGVlNzhcIiwgXCJpcF9yZXNlcnZhdGlvbl9pZFwiOiBcImU3ZjY0OTBhLTE5ZjgtNDA4MC1iZDk5LTU2OWQ4ZjUzY2Q1NlwiLCBcImRpc2tpb3BzXCI6IDUxMjAsIFwiZGlza3Fvc190eXBlXCI6IFwiMDdiYmFjN2MtZGIwYS0xMWVhLWJhOTItZGFhZWYyNDhkNTdmXCIsIFwidGVtcGxhdGVfbmFtZVwiOiBcIlVidW50dTE4IHBsYWluXCIsIFwidGVtcGxhdGVcIjogXCJVYnVudHUxOCBwbGFpblwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCI4MzAzYzA0OC03YzBkLTRiZWQtYTM1OC1jNGNkYjIzNTcyNjhcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwidWJ1bnR1NjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJvc19uYW1lXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IDQsIFwiaXBwb29sX2lkXCI6IFwiNlwiLCBcInJlcXVlc3RfaXBcIjogXCJVTktOT1dOXCIsIFwic2VydmljZV90eXBlXCI6IG51bGwsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJ2bV91dWlkIjogIjQyMGUyM2M0LWY1NjYtMWQyZS1hMDY4LTZhNGIwYjgzNTBiMyIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T10:53:50",
                "error": 0,
                "schedule_time": 1748323080,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:53:54",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748323430,
                "is_resources_free": null
            },
            {
                "id": 100,
                "vm_guid": "ad2d0dfa-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 100,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCIzLXRpZXItYXBwLXZtXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiMy10aWVyLWFwcC12bVwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvdWJ1bnR1MTgtcGxhaW4vdWJ1bnR1MTgtcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiA0LCBcIm1heF9jcHVcIjogNCwgXCJtaW5fcmFtXCI6IDgxOTIsIFwibWF4X3JhbVwiOiA4MTkyLCBcInBhc3N3b3JkXCI6IFwic3VwcDBydCRFU0RTMjVcIiwgXCJzc2hfa2V5XCI6IFwiXCIsIFwidmxhbl9pZFwiOiBcIjU1MVwiLCBcIm5ldHdvcmtcIjogXCJWTEFONTUxXCIsIFwiaXBcIjogXCIyMi4yMi4yMi40XCIsIFwiZ2F0ZXdheVwiOiBcIjIyLjIyLjIyLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDpiZTo0Yzo4OVwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMjMwODAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCJmMGs1bTQ3MzFyZDAwXCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcInRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjZlNGFkYjliLTgyOTYtNDMxNS04MGYzLTZkMTJjZjdhYjliZFwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiY2EzZmM1YzEtN2NiZi00ZWFiLTk0NmYtNTg1YzY4MzY2NjIzXCIsIFwiZGlza2lvcHNcIjogNTEyMCwgXCJkaXNrcW9zX3R5cGVcIjogXCIwN2JiYWM3Yy1kYjBhLTExZWEtYmE5Mi1kYWFlZjI0OGQ1N2ZcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwiVWJ1bnR1MTggcGxhaW5cIiwgXCJ0ZW1wbGF0ZVwiOiBcIlVidW50dTE4IHBsYWluXCIsIFwidGVtcGxhdGVfdXVpZFwiOiBcIjgzMDNjMDQ4LTdjMGQtNGJlZC1hMzU4LWM0Y2RiMjM1NzI2OFwiLCBcImNvbW1hbmRcIjogXCJOb25lXCIsIFwibWV0YWRhdGFcIjogXCJ1YnVudHU2NEd1ZXN0XCIsIFwiZ3Vlc3Rfb3NfZGVzY1wiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcIm9zX25hbWVcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJ0ZW1wbGF0ZV9zaXplXCI6IDMwNzIwLCBcIm5ldHdvcmtfaWRcIjogMywgXCJpcHBvb2xfaWRcIjogXCI1XCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGUyOTQzLThiMTMtY2M5ZC0wMGViLTU0NGFkZWJkNjM3NyIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T10:53:10",
                "error": 0,
                "schedule_time": 1748323080,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:53:16",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748323390,
                "is_resources_free": null
            },
            {
                "id": 99,
                "vm_guid": "9575e203-3aba-11f0-a85c-4af0f2a1282d",
                "uno": 99,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCIzLXRpZXItd2ViLXZtXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiMy10aWVyLXdlYi12bVwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvdWJ1bnR1MTgtcGxhaW4vdWJ1bnR1MTgtcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiA0LCBcIm1heF9jcHVcIjogNCwgXCJtaW5fcmFtXCI6IDgxOTIsIFwibWF4X3JhbVwiOiA4MTkyLCBcInBhc3N3b3JkXCI6IFwic3VwcDBydCRFU0RTMjVcIiwgXCJzc2hfa2V5XCI6IFwiXCIsIFwidmxhbl9pZFwiOiBcIjU1MFwiLCBcIm5ldHdvcmtcIjogXCJWTEFONTUwXCIsIFwiaXBcIjogXCIyMS4yMS4yMS40XCIsIFwiZ2F0ZXdheVwiOiBcIjIxLjIxLjIxLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDpkZDo2ZTowMlwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMjI5NjAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCIwaTkya3ZkdG0yb2hqXCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcInRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcImQ3NGQwM2ZjLTVmZjgtNGRkMi1iNmMxLWU5ZGY1NjRjOGJlM1wiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiZjYzMGVkYTAtYjU3Ni00YjEwLTljMDQtYjVjZTg1MGY4MDkxXCIsIFwiZGlza2lvcHNcIjogNTEyMCwgXCJkaXNrcW9zX3R5cGVcIjogXCIwN2JiYWM3Yy1kYjBhLTExZWEtYmE5Mi1kYWFlZjI0OGQ1N2ZcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwiVWJ1bnR1MTggcGxhaW5cIiwgXCJ0ZW1wbGF0ZVwiOiBcIlVidW50dTE4IHBsYWluXCIsIFwidGVtcGxhdGVfdXVpZFwiOiBcIjgzMDNjMDQ4LTdjMGQtNGJlZC1hMzU4LWM0Y2RiMjM1NzI2OFwiLCBcImNvbW1hbmRcIjogXCJOb25lXCIsIFwibWV0YWRhdGFcIjogXCJ1YnVudHU2NEd1ZXN0XCIsIFwiZ3Vlc3Rfb3NfZGVzY1wiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcIm9zX25hbWVcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJ0ZW1wbGF0ZV9zaXplXCI6IDMwNzIwLCBcIm5ldHdvcmtfaWRcIjogMiwgXCJpcHBvb2xfaWRcIjogXCI0XCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGVhYzU3LTNiNzgtNmJkMS01YTgxLTA4MTlmMGE2MWE0NSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T10:52:30",
                "error": 0,
                "schedule_time": 1748322960,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:52:34",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748323350,
                "is_resources_free": null
            },
            {
                "id": 98,
                "vm_guid": "e1b42526-3ab7-11f0-a85c-4af0f2a1282d",
                "uno": 98,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJkYi1zZXJ2ZXItdm0tc2RuXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiZGItc2VydmVyLXZtLXNkblwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvdWJ1bnR1MTgtcGxhaW4vdWJ1bnR1MTgtcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiA0LCBcIm1heF9jcHVcIjogNCwgXCJtaW5fcmFtXCI6IDgxOTIsIFwibWF4X3JhbVwiOiA4MTkyLCBcInBhc3N3b3JkXCI6IFwic3VwcDBydCRFU0RTMjVcIiwgXCJzc2hfa2V5XCI6IFwiXCIsIFwidmxhbl9pZFwiOiBcIjQxMVwiLCBcIm5ldHdvcmtcIjogXCJWTEFONDExXCIsIFwiaXBcIjogXCIxMy4xMy4xMy41XCIsIFwiZ2F0ZXdheVwiOiBcIjEzLjEzLjEzLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDozZDo1Yjo1ZVwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMjE4ODAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCJzZzRiN2F0NXB6NmZ5XCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcInRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjUwNThhYjMyLTc4MjktNDU4ZC1hY2ZlLTE5YmVkYWE5Y2ZjYlwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiY2I4MmFiNDYtNzNhYy00Njg5LTgwNGYtYmMzY2ZmYTZhMGVlXCIsIFwiZGlza2lvcHNcIjogNTEyMCwgXCJkaXNrcW9zX3R5cGVcIjogXCIwN2JiYWM3Yy1kYjBhLTExZWEtYmE5Mi1kYWFlZjI0OGQ1N2ZcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwiVWJ1bnR1MTggcGxhaW5cIiwgXCJ0ZW1wbGF0ZVwiOiBcIlVidW50dTE4IHBsYWluXCIsIFwidGVtcGxhdGVfdXVpZFwiOiBcIjgzMDNjMDQ4LTdjMGQtNGJlZC1hMzU4LWM0Y2RiMjM1NzI2OFwiLCBcImNvbW1hbmRcIjogXCJOb25lXCIsIFwibWV0YWRhdGFcIjogXCJ1YnVudHU2NEd1ZXN0XCIsIFwiZ3Vlc3Rfb3NfZGVzY1wiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcIm9zX25hbWVcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJ0ZW1wbGF0ZV9zaXplXCI6IDMwNzIwLCBcIm5ldHdvcmtfaWRcIjogMSwgXCJpcHBvb2xfaWRcIjogXCIzXCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGVmMTA3LWYwNTMtN2ZmMS1hYTQxLTEyM2RkNGNmYWJkYyIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T10:33:09",
                "error": 0,
                "schedule_time": 1748321880,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:33:20",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748322189,
                "is_resources_free": null
            },
            {
                "id": 97,
                "vm_guid": "ca18bf77-3ab7-11f0-a85c-4af0f2a1282d",
                "uno": 97,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJhcHAtc2VydmVyLXZtLXNkblwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcImFwcC1zZXJ2ZXItdm0tc2RuXCIsIFwicHJvamVjdF9uYW1lXCI6IFwiQWRtaW5cIiwgXCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcImRvd25sb2FkX3VybFwiOiBcImh0dHA6Ly8xMC4xNC4yMS4xMDMvdGVtcGxhdGVzL3Ztd2FyZS91YnVudHUxOC1wbGFpbi91YnVudHUxOC1wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDQsIFwibWF4X2NwdVwiOiA0LCBcIm1pbl9yYW1cIjogODE5MiwgXCJtYXhfcmFtXCI6IDgxOTIsIFwicGFzc3dvcmRcIjogXCJzdXBwMHJ0JEVTRFMyNVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNDExXCIsIFwibmV0d29ya1wiOiBcIlZMQU40MTFcIiwgXCJpcFwiOiBcIjEyLjEyLjEyLjVcIiwgXCJnYXRld2F5XCI6IFwiMTIuMTIuMTIuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjViOmZlOjQ1XCIsIFwic2NoZWR1bGVcIjogMTc0ODMyMTgyMC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcInNjd2d2eGNrbjRtbHJcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwidHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiMTYxZjk3ZDQtZWE3YS00ZWZmLTk4ZWMtMzg1MTU5ZDc0NmEyXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCI1YTU4MDUyZS03NTY2LTQxYTMtYTMzOC1jZTYyNDA3OTM1NTZcIiwgXCJkaXNraW9wc1wiOiA1MTIwLCBcImRpc2txb3NfdHlwZVwiOiBcIjA3YmJhYzdjLWRiMGEtMTFlYS1iYTkyLWRhYWVmMjQ4ZDU3ZlwiLCBcInRlbXBsYXRlX25hbWVcIjogXCJVYnVudHUxOCBwbGFpblwiLCBcInRlbXBsYXRlXCI6IFwiVWJ1bnR1MTggcGxhaW5cIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiODMwM2MwNDgtN2MwZC00YmVkLWEzNTgtYzRjZGIyMzU3MjY4XCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcInVidW50dTY0R3Vlc3RcIiwgXCJndWVzdF9vc19kZXNjXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwib3NfbmFtZVwiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiAxLCBcImlwcG9vbF9pZFwiOiBcIjJcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcInNlcnZpY2VfdHlwZVwiOiBudWxsLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGViMmI3LTc0YTgtZDY5NC01MjQwLWM3NmM5NmQ3NDQ0MiIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T10:32:30",
                "error": 0,
                "schedule_time": 1748321820,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:32:37",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748322150,
                "is_resources_free": null
            },
            {
                "id": 96,
                "vm_guid": "d1e9a9e0-3ab6-11f0-a85c-4af0f2a1282d",
                "uno": 96,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_delete",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2RlbGV0ZSIsICJ2bV9ndWlkIjogImQxZTlhOWUwLTNhYjYtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlOWE4Yy01ZTNkLWI4MWItMzYzMC00MWJkYWVhNDA1OThcIiwgXCJ2bV9uYW1lXCI6IFwic2RuLXdlYi1zZXJ2ZXItdm1cIiwgXCJwcm9qZWN0X25hbWVcIjogXCJBZG1pblwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMjE4MjAuMCwgXCJkZWxldGVfdHlwZVwiOiBcImhhcmRcIiwgXCJkZWxldGVfbW9kZVwiOiBcImRlbGV0ZV92bV93aXRoX2RhdGFcIiwgXCJSRVFVRVNUSURcIjogXCJpNkl6UTRQSVRvUnZ1XCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidm1fZ3VpZFwiOiBcImQxZTlhOWUwLTNhYjYtMTFmMC1hODVjLTRhZjBmMmExMjgyZFwiLCBcInJlcXVlc3RfaXBcIjogXCJVTktOT1dOXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjkiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBkZXN0cm95ZWQifQ==",
                "date": "2025-05-27T10:30:41",
                "error": 0,
                "schedule_time": 1748321820,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:30:43",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748322041,
                "is_resources_free": null
            },
            {
                "id": 95,
                "vm_guid": "ce678409-3ab6-11f0-a85c-4af0f2a1282d",
                "uno": 95,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_delete",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2RlbGV0ZSIsICJ2bV9ndWlkIjogImNlNjc4NDA5LTNhYjYtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlOTMwMS01OGVjLWFjMmQtODRlOS0wZjE2OGU0MTJiYWNcIiwgXCJ2bV9uYW1lXCI6IFwic2RuLWFwcC1zZXJ2ZXItdm1cIiwgXCJwcm9qZWN0X25hbWVcIjogXCJBZG1pblwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMjE3NjAuMCwgXCJkZWxldGVfdHlwZVwiOiBcImhhcmRcIiwgXCJkZWxldGVfbW9kZVwiOiBcImRlbGV0ZV92bV93aXRoX2RhdGFcIiwgXCJSRVFVRVNUSURcIjogXCJRSm9zaW5oV2pvV2h1XCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidm1fZ3VpZFwiOiBcImNlNjc4NDA5LTNhYjYtMTFmMC1hODVjLTRhZjBmMmExMjgyZFwiLCBcInJlcXVlc3RfaXBcIjogXCJVTktOT1dOXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjkiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBkZXN0cm95ZWQifQ==",
                "date": "2025-05-27T10:30:31",
                "error": 0,
                "schedule_time": 1748321760,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:30:31",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748322031,
                "is_resources_free": null
            },
            {
                "id": 94,
                "vm_guid": "73304e56-3ab7-11f0-a85c-4af0f2a1282d",
                "uno": 94,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJ3ZWItc2VydmVyLXZtLXNkblwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIndlYi1zZXJ2ZXItdm0tc2RuXCIsIFwicHJvamVjdF9uYW1lXCI6IFwiQWRtaW5cIiwgXCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcImRvd25sb2FkX3VybFwiOiBcImh0dHA6Ly8xMC4xNC4yMS4xMDMvdGVtcGxhdGVzL3Ztd2FyZS91YnVudHUxOC1wbGFpbi91YnVudHUxOC1wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDQsIFwibWF4X2NwdVwiOiA0LCBcIm1pbl9yYW1cIjogODE5MiwgXCJtYXhfcmFtXCI6IDgxOTIsIFwicGFzc3dvcmRcIjogXCJzdXBwMHJ0JEVTRFMyNVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNDExXCIsIFwibmV0d29ya1wiOiBcIlZMQU40MTFcIiwgXCJpcFwiOiBcIjExLjExLjExLjVcIiwgXCJnYXRld2F5XCI6IFwiMTEuMTEuMTEuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjVmOmI3OjE0XCIsIFwic2NoZWR1bGVcIjogMTc0ODMyMTcwMC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcImlhOTZ6eXkwZHd4bzNcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwidHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiMjFkNWQ4NmUtZTViZC00YzczLTkyYjItNmJhYzAyYTJhMDUyXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCI1MGE5ZWFjZC01YzhiLTQ0MDgtOWYzOS02ZWY2MmYxYjgxMzFcIiwgXCJkaXNraW9wc1wiOiA1MTIwLCBcImRpc2txb3NfdHlwZVwiOiBcIjA3YmJhYzdjLWRiMGEtMTFlYS1iYTkyLWRhYWVmMjQ4ZDU3ZlwiLCBcInRlbXBsYXRlX25hbWVcIjogXCJVYnVudHUxOCBwbGFpblwiLCBcInRlbXBsYXRlXCI6IFwiVWJ1bnR1MTggcGxhaW5cIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiODMwM2MwNDgtN2MwZC00YmVkLWEzNTgtYzRjZGIyMzU3MjY4XCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcInVidW50dTY0R3Vlc3RcIiwgXCJndWVzdF9vc19kZXNjXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwib3NfbmFtZVwiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiAxLCBcImlwcG9vbF9pZFwiOiBcIjFcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcInNlcnZpY2VfdHlwZVwiOiBudWxsLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGUwZDAzLTNmNGItYTA1ZC0wOGNlLWE0ZDg5ZTkyZGY4MyIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T10:30:38",
                "error": 0,
                "schedule_time": 1748321700,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:30:42",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748322038,
                "is_resources_free": null
            },
            {
                "id": 93,
                "vm_guid": "97153ec9-317a-11f0-a85c-4af0f2a1282d",
                "uno": 93,
                "vmmid": 1,
                "entity": "snapshot",
                "method": "snapshot_create",
                "data": "eyJlbnRpdHkiOiAic25hcHNob3QiLCAibWV0aG9kIjogInNuYXBzaG90X2NyZWF0ZSIsICJwYXJhbXMiOiAie1widWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJncm91cF9pZHNcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlYWFmZC01NTk1LTRhMmItNWU2NS0xYTg4OTZmMWEzMzlcIiwgXCJ2bV9uYW1lXCI6IFwiVGVzdFZNNzc3XCIsIFwic2NoZWR1bGVcIjogMTc0ODMyMTU4MC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjb2RlIjogIjIxIiwgImVycm9yIjogIjAiLCAibWVzc2FnZSI6ICJTbmFwc2hvdCBoYXMgYmVlbiBzdWNjZXNzZnVsbHkgY3JlYXRlZCJ9",
                "date": "2025-05-27T10:24:23",
                "error": 0,
                "schedule_time": 1748321580,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:25:06",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748321663,
                "is_resources_free": null
            },
            {
                "id": 91,
                "vm_guid": null,
                "uno": 91,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJzZG4tZGItc2VydmVyLXZtXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwic2RuLWRiLXNlcnZlci12bVwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvdWJ1bnR1MTgtcGxhaW4vdWJ1bnR1MTgtcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiA0LCBcIm1heF9jcHVcIjogNCwgXCJtaW5fcmFtXCI6IDgxOTIsIFwibWF4X3JhbVwiOiA4MTkyLCBcInBhc3N3b3JkXCI6IFwic3VwcDBydCRFU0RTMjVcIiwgXCJzc2hfa2V5XCI6IFwiXCIsIFwidmxhbl9pZFwiOiBcIjQxMVwiLCBcIm5ldHdvcmtcIjogXCJWTEFONDExXCIsIFwiaXBcIjogXCIxMy4xMy4xMy40XCIsIFwiZ2F0ZXdheVwiOiBcIjEzLjEzLjEzLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDphODowNzo2MVwiLCBcInNjaGVkdWxlXCI6IDE3NDgzMjA5ODAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCJiMzFqZGc2Z25xb2Q0XCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcInRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjE3MjJhODg4LWQ5NGMtNGM2OC1hODE0LTBiNWRiNWY1MWE1YVwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiOWZkZjRkNDQtMjdhZS00NDYzLWE4NGMtMjA0MTYzOWI0YzZhXCIsIFwiZGlza2lvcHNcIjogNTEyMCwgXCJkaXNrcW9zX3R5cGVcIjogXCIwN2JiYWM3Yy1kYjBhLTExZWEtYmE5Mi1kYWFlZjI0OGQ1N2ZcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwiVWJ1bnR1MTggcGxhaW5cIiwgXCJ0ZW1wbGF0ZVwiOiBcIlVidW50dTE4IHBsYWluXCIsIFwidGVtcGxhdGVfdXVpZFwiOiBcIjgzMDNjMDQ4LTdjMGQtNGJlZC1hMzU4LWM0Y2RiMjM1NzI2OFwiLCBcImNvbW1hbmRcIjogXCJOb25lXCIsIFwibWV0YWRhdGFcIjogXCJ1YnVudHU2NEd1ZXN0XCIsIFwiZ3Vlc3Rfb3NfZGVzY1wiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcIm9zX25hbWVcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJ0ZW1wbGF0ZV9zaXplXCI6IDMwNzIwLCBcIm5ldHdvcmtfaWRcIjogMSwgXCJpcHBvb2xfaWRcIjogXCIzXCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiVUVFIiwgIm1lc3NhZ2UiOiAiVk0gQ3JlYXRpb24gRmFpbGVkIFBsZWFzZSBSZXRyeSJ9",
                "date": "2025-05-27T10:25:29",
                "error": 1,
                "schedule_time": 1748320980,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:26:02",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748321729,
                "is_resources_free": "yes"
            },
            {
                "id": 90,
                "vm_guid": "ce678409-3ab6-11f0-a85c-4af0f2a1282d",
                "uno": 90,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJzZG4tYXBwLXNlcnZlci12bVwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcInNkbi1hcHAtc2VydmVyLXZtXCIsIFwicHJvamVjdF9uYW1lXCI6IFwiQWRtaW5cIiwgXCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcImRvd25sb2FkX3VybFwiOiBcImh0dHA6Ly8xMC4xNC4yMS4xMDMvdGVtcGxhdGVzL3Ztd2FyZS91YnVudHUxOC1wbGFpbi91YnVudHUxOC1wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiAyLCBcIm1pbl9yYW1cIjogNDA5NiwgXCJtYXhfcmFtXCI6IDQwOTYsIFwicGFzc3dvcmRcIjogXCJzdXBwMHJ0JEVTRFMyNVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNDExXCIsIFwibmV0d29ya1wiOiBcIlZMQU40MTFcIiwgXCJpcFwiOiBcIjEyLjEyLjEyLjRcIiwgXCJnYXRld2F5XCI6IFwiMTIuMTIuMTIuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjY5OmI5OjMyXCIsIFwic2NoZWR1bGVcIjogMTc0ODMyMDkyMC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcImhrYTUwbXRpODJ1NjJcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwidHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiZDBiZDEwNGEtNmUxYi00NzZjLTliYWUtODZmMDNhYTg5OTIzXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCIwM2Q2YTI0MC04MmNkLTRjZmMtODgyNS0yYTlmZGNlOGFhMDlcIiwgXCJkaXNraW9wc1wiOiAxMDI0LCBcImRpc2txb3NfdHlwZVwiOiBcImE5ZmUzOTZjLWRiMDUtMTFlYS1iYTkyLWRhYWVmMjQ4ZDU3ZlwiLCBcInRlbXBsYXRlX25hbWVcIjogXCJVYnVudHUxOCBwbGFpblwiLCBcInRlbXBsYXRlXCI6IFwiVWJ1bnR1MTggcGxhaW5cIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiODMwM2MwNDgtN2MwZC00YmVkLWEzNTgtYzRjZGIyMzU3MjY4XCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcInVidW50dTY0R3Vlc3RcIiwgXCJndWVzdF9vc19kZXNjXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwib3NfbmFtZVwiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiAxLCBcImlwcG9vbF9pZFwiOiBcIjJcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcInNlcnZpY2VfdHlwZVwiOiBudWxsLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGU5MzAxLTU4ZWMtYWMyZC04NGU5LTBmMTY4ZTQxMmJhYyIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T10:25:26",
                "error": 0,
                "schedule_time": 1748320920,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:26:06",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748321726,
                "is_resources_free": "yes"
            },
            {
                "id": 89,
                "vm_guid": "d1e9a9e0-3ab6-11f0-a85c-4af0f2a1282d",
                "uno": 89,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJzZG4td2ViLXNlcnZlci12bVwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcInNkbi13ZWItc2VydmVyLXZtXCIsIFwicHJvamVjdF9uYW1lXCI6IFwiQWRtaW5cIiwgXCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcImRvd25sb2FkX3VybFwiOiBcImh0dHA6Ly8xMC4xNC4yMS4xMDMvdGVtcGxhdGVzL3Ztd2FyZS91YnVudHUxOC1wbGFpbi91YnVudHUxOC1wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiAyLCBcIm1pbl9yYW1cIjogNDA5NiwgXCJtYXhfcmFtXCI6IDQwOTYsIFwicGFzc3dvcmRcIjogXCJzdXBwMHJ0JEVTRFMyNVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNDExXCIsIFwibmV0d29ya1wiOiBcIlZMQU40MTFcIiwgXCJpcFwiOiBcIjExLjExLjExLjRcIiwgXCJnYXRld2F5XCI6IFwiMTEuMTEuMTEuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjg3OmYzOjBjXCIsIFwic2NoZWR1bGVcIjogMTc0ODMyMDg2MC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcInZ3YjM4aXU4b3Z1MDFcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwidHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiMjg2MzQ4NzEtNGY4Yi00YmU5LTlhNzYtOWEzMDEwYmVmY2MwXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCJmMjM3NjM4MS0zNzk1LTQ0MmEtOGRhNy0zOTE0ODUwMWNmM2RcIiwgXCJkaXNraW9wc1wiOiAxMDI0LCBcImRpc2txb3NfdHlwZVwiOiBcImE5ZmUzOTZjLWRiMDUtMTFlYS1iYTkyLWRhYWVmMjQ4ZDU3ZlwiLCBcInRlbXBsYXRlX25hbWVcIjogXCJVYnVudHUxOCBwbGFpblwiLCBcInRlbXBsYXRlXCI6IFwiVWJ1bnR1MTggcGxhaW5cIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiODMwM2MwNDgtN2MwZC00YmVkLWEzNTgtYzRjZGIyMzU3MjY4XCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcInVidW50dTY0R3Vlc3RcIiwgXCJndWVzdF9vc19kZXNjXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwib3NfbmFtZVwiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiAxLCBcImlwcG9vbF9pZFwiOiBcIjFcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcInNlcnZpY2VfdHlwZVwiOiBudWxsLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGU5YThjLTVlM2QtYjgxYi0zNjMwLTQxYmRhZWE0MDU5OCIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-27T10:25:31",
                "error": 0,
                "schedule_time": 1748320860,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:26:09",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748321731,
                "is_resources_free": "yes"
            },
            {
                "id": 86,
                "vm_guid": "eed6ca37-30bc-11f0-a85c-4af0f2a1282d",
                "uno": 86,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_delete",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2RlbGV0ZSIsICJ2bV9ndWlkIjogImVlZDZjYTM3LTMwYmMtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjZiYi02YjQwLTA3YTEtMTFiZS0wYTM5ODU4NjVjMDZcIiwgXCJ2bV9uYW1lXCI6IFwidm1fdGVzdF9oc2dfY2xvbmVfNzU0MTRcIiwgXCJwcm9qZWN0X25hbWVcIjogXCJBZG1pblwiLCBcInNjaGVkdWxlXCI6IDE2NTAzNDY4MDAuMCwgXCJkZWxldGVfdHlwZVwiOiBcImhhcmRcIiwgXCJkZWxldGVfbW9kZVwiOiBcImRlbGV0ZV92bV9vbmx5XCIsIFwiUkVRVUVTVElEXCI6IFwiNjI1ZTRiNTIyMDVlN1wiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInZtX2d1aWRcIjogXCJlZWQ2Y2EzNy0zMGJjLTExZjAtYTg1Yy00YWYwZjJhMTI4MmRcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiMDAwIiwgIm1lc3NhZ2UiOiAiVk0gZGVsZXRlIHVuc3VjY2Vzc2Z1bCJ9",
                "date": "2025-05-27T10:24:25",
                "error": 1,
                "schedule_time": 1650346800,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:25:07",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748321665,
                "is_resources_free": null
            },
            {
                "id": 85,
                "vm_guid": "eed6ca37-30bc-11f0-a85c-4af0f2a1282d",
                "uno": 85,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_delete",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2RlbGV0ZSIsICJ2bV9ndWlkIjogImVlZDZjYTM3LTMwYmMtMTFmMC1hODVjLTRhZjBmMmExMjgyZCIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjZiYi02YjQwLTA3YTEtMTFiZS0wYTM5ODU4NjVjMDZcIiwgXCJ2bV9uYW1lXCI6IFwidm1fdGVzdF9oc2dfY2xvbmVfNzU0MTRcIiwgXCJwcm9qZWN0X25hbWVcIjogXCJBZG1pblwiLCBcInNjaGVkdWxlXCI6IDE2NTAzNDY4MDAuMCwgXCJkZWxldGVfdHlwZVwiOiBcImhhcmRcIiwgXCJkZWxldGVfbW9kZVwiOiBcImRlbGV0ZV92bV9vbmx5XCIsIFwiUkVRVUVTVElEXCI6IFwiNjI1ZTRiNTIyMDVlN1wiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInZtX2d1aWRcIjogXCJlZWQ2Y2EzNy0zMGJjLTExZjAtYTg1Yy00YWYwZjJhMTI4MmRcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjkiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBkZXN0cm95ZWQifQ==",
                "date": "2025-05-27T10:24:25",
                "error": 0,
                "schedule_time": 1650346800,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:25:07",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748321665,
                "is_resources_free": null
            },
            {
                "id": 83,
                "vm_guid": "eed6ca37-30bc-11f0-a85c-4af0f2a1282d",
                "uno": 83,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlMjZiYi02YjQwLTA3YTEtMTFiZS0wYTM5ODU4NjVjMDZcIiwgXCJ2bV9uYW1lXCI6IFwidm1fdGVzdF9oc2dfY2xvbmVfNzU0MTRcIiwgXCJzY2hlZHVsZVwiOiAxNjQ5NjgyMzAwLjAsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiNzciLCAibWVzc2FnZSI6ICJWTSBpcyBzdGlsbCBydW5uaW5nIEtpbmRseSBzaHV0ZG93biB0byBwZXJmb3JtIG9wZXJhdGlvbiJ9",
                "date": "2025-05-27T10:24:22",
                "error": 1,
                "schedule_time": 1649682300,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:24:22",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748321662,
                "is_resources_free": null
            },
            {
                "id": 82,
                "vm_guid": "eed6ca37-30bc-11f0-a85c-4af0f2a1282d",
                "uno": 82,
                "vmmid": 1,
                "entity": "disk",
                "method": "disk_qos",
                "data": "eyJlbnRpdHkiOiAiZGlzayIsICJtZXRob2QiOiAiZGlza19xb3MiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwidm1fdXVpZFwiOiBcIjQyMGUyNmJiLTZiNDAtMDdhMS0xMWJlLTBhMzk4NTg2NWMwNlwiLCBcImRldmljZVwiOiBcIjBcIiwgXCJzY2hlZHVsZVwiOiAxNzQ4MjU2NDgwLjAsIFwidm1fbmFtZVwiOiBcInZtX3Rlc3RfaHNnX2Nsb25lXzc1NDE0XCIsIFwiZGlza19uYW1lXCI6IFwiSGFyZCBkaXNrIDFcIiwgXCJ2bV9ndWlkXCI6IFwiZWVkNmNhMzctMzBiYy0xMWYwLWE4NWMtNGFmMGYyYTEyODJkXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImRpc2txb3NfdHlwZVwiOiBcIkZpeGVkXCIsIFwiZGlza2lvcHNcIjogMTAwMCwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJlcnJvciI6ICIwIiwgImNvZGUiOiAiMDAwIiwgIm1lc3NhZ2UiOiAiRGlzayBJT1BTIEFwcGxpZWQgc3VjY2Vzc2Z1bGx5IGZvciBkaXNrOiAwIn0=",
                "date": "2025-05-27T10:24:25",
                "error": 0,
                "schedule_time": 1748256480,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-27T10:25:06",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1748321665,
                "is_resources_free": null
            },
            {
                "id": 74,
                "vm_guid": "3b6a2086-3169-11f0-a85c-4af0f2a1282d",
                "uno": 74,
                "vmmid": 1,
                "entity": "snapshot",
                "method": "snapshot_create",
                "data": "eyJlbnRpdHkiOiAic25hcHNob3QiLCAibWV0aG9kIjogInNuYXBzaG90X2NyZWF0ZSIsICJwYXJhbXMiOiAie1widWlkXCI6IFtcImVjNDk2NDcyLWJjYTMtMTFlYi1hZGM5LTc2Y2MzMDIxNjQwNVwiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCJlYzQ5NjQ3Mi1iY2EzLTExZWItYWRjOS03NmNjMzAyMTY0MDVcIiwgXCJncm91cF9pZHNcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiZWM0OTY0NzItYmNhMy0xMWViLWFkYzktNzZjYzMwMjE2NDA1OldhZiBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlZmFmYy03MTEzLWY3ZDEtNzQxYy04OTg1YjY0MDVlMjdcIiwgXCJ2bV9uYW1lXCI6IFwiSFVMSyBWTVwiLCBcInNjaGVkdWxlXCI6IDE3NDc3Mzk4ODAuMCwgXCJsb2dpbl9pZFwiOiBcImVjNDk2NDcyLWJjYTMtMTFlYi1hZGM5LTc2Y2MzMDIxNjQwNVwiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiV2FmIEFkbWluXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcIndhZmFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjIxIiwgImVycm9yIjogIjAiLCAibWVzc2FnZSI6ICJTbmFwc2hvdCBoYXMgYmVlbiBzdWNjZXNzZnVsbHkgY3JlYXRlZCJ9",
                "date": "2025-05-20T16:52:01",
                "error": 0,
                "schedule_time": 1747739880,
                "schedule_status": "y",
                "uid": "['ec496472-bca3-11eb-adc9-76cc30216405']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-20T16:52:01",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747740121,
                "is_resources_free": null
            },
            {
                "id": 34,
                "vm_guid": "97153ec9-317a-11f0-a85c-4af0f2a1282d",
                "uno": 34,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJUZXN0Vk03NzdcIiwgXCJhZGRpdGlvbmFsX3ZtX25hbWVcIjogXCJcIiwgXCJwcm9qZWN0X25hbWVcIjogXCJBZG1pblwiLCBcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjE0LjIxLjEwMy90ZW1wbGF0ZXMvdm13YXJlL3VidW50dTE4LXBsYWluL3VidW50dTE4LXBsYWluLm92ZlwiLCBcInRlbXBsYXRlX3R5cGVcIjogXCJ2bVwiLCBcInRlbXBsYXRlX3N1Yl90eXBlXCI6IG51bGwsIFwidGVtcGxhdGVfb3NfY2F0ZWdvcnlcIjogXCJsaW51eFwiLCBcInNyX3V1aWRcIjogXCI2NmM0YTE1NS01OTFjYTQ4Ny00NWVkLWQwNjcyNmI2YTc0OFwiLCBcIm1pbl9jcHVcIjogMiwgXCJtYXhfY3B1XCI6IDIsIFwibWluX3JhbVwiOiAyMDQ4LCBcIm1heF9yYW1cIjogMjA0OCwgXCJwYXNzd29yZFwiOiBcIkNsVTU4NCU2UTdaOGZNXCIsIFwic3NoX2tleVwiOiBcIlwiLCBcInZsYW5faWRcIjogXCI1NTBcIiwgXCJuZXR3b3JrXCI6IFwiVkxBTjU1MFwiLCBcImlwXCI6IFwiMTAuMTAuMTAuMjFcIiwgXCJnYXRld2F5XCI6IFwiMTAuMTAuMTAuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjdjOmYwOjAwXCIsIFwic2NoZWR1bGVcIjogMTc0NzMwNTU0MC4wLCBcInZtX3RhZ1wiOiBbXCJ3ZWJcIl0sIFwiUkVRVUVTVElEXCI6IFwiaHo1a25ldTV0eTdxMlwiLCBcInJlY2lwZV9uYW1lXCI6IFwiXCIsIFwicmVjaXBlX2RhdGFcIjogXCJcIiwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwicHZcIjogXCJ0cnVlXCIsIFwicXVvdGFfcmVzZXJ2YXRpb25faWRcIjogXCIzY2EzNjk3NC00YTdhLTQ0ZjAtODUwMS02ZWM5YWIyNGY2ZDFcIiwgXCJpcF9yZXNlcnZhdGlvbl9pZFwiOiBcIjFjNmJlMjMxLWY4N2YtNGQyYy1iNzNiLWZkOGZjNTUzMDVhMlwiLCBcImRpc2tpb3BzXCI6IDUxMjAsIFwiZGlza3Fvc190eXBlXCI6IFwiMDdiYmFjN2MtZGIwYS0xMWVhLWJhOTItZGFhZWYyNDhkNTdmXCIsIFwidGVtcGxhdGVfbmFtZVwiOiBcIlVidW50dTE4IHBsYWluXCIsIFwidGVtcGxhdGVcIjogXCJVYnVudHUxOCBwbGFpblwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCI4MzAzYzA0OC03YzBkLTRiZWQtYTM1OC1jNGNkYjIzNTcyNjhcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwidWJ1bnR1NjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJvc19uYW1lXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IFwiOGYwOTUzNTktN2M5Yi00NDg4LWIxMTMtMTUxMzMyMmExZDcwXCIsIFwiaXBwb29sX2lkXCI6IFwiMjQyZTAyMjQtMzE4NS00OWJjLTg5MTEtZjk0M2I2YTU3ZTlkXCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGVhYWZkLTU1OTUtNGEyYi01ZTY1LTFhODg5NmYxYTMzOSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-15T16:21:44",
                "error": 0,
                "schedule_time": 1747305540,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T16:21:45",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747306304,
                "is_resources_free": null
            },
            {
                "id": 33,
                "vm_guid": "3b6a2086-3169-11f0-a85c-4af0f2a1282d",
                "uno": 33,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiZWM0OTY0NzItYmNhMy0xMWViLWFkYzktNzZjYzMwMjE2NDA1XCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcImVjNDk2NDcyLWJjYTMtMTFlYi1hZGM5LTc2Y2MzMDIxNjQwNTpXYWYgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlZmFmYy03MTEzLWY3ZDEtNzQxYy04OTg1YjY0MDVlMjdcIiwgXCJ2bV9uYW1lXCI6IFwiSFVMSyBWTVwiLCBcInNjaGVkdWxlXCI6IDE3NDcyOTkxMjAuMCwgXCJsb2dpbl9pZFwiOiBcImVjNDk2NDcyLWJjYTMtMTFlYi1hZGM5LTc2Y2MzMDIxNjQwNVwiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiV2FmIEFkbWluXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVpZF9zdHJcIjogXCJlYzQ5NjQ3Mi1iY2EzLTExZWItYWRjOS03NmNjMzAyMTY0MDVcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjb2RlIjogIjAwMSIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gc3RhcnRlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-15T14:26:43",
                "error": 0,
                "schedule_time": 1747299120,
                "schedule_status": "y",
                "uid": "['ec496472-bca3-11eb-adc9-76cc30216405']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T14:26:43",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747299403,
                "is_resources_free": null
            },
            {
                "id": 32,
                "vm_guid": "3b6a2086-3169-11f0-a85c-4af0f2a1282d",
                "uno": 32,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiZWM0OTY0NzItYmNhMy0xMWViLWFkYzktNzZjYzMwMjE2NDA1XCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcImVjNDk2NDcyLWJjYTMtMTFlYi1hZGM5LTc2Y2MzMDIxNjQwNTpXYWYgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJyZXN0YXJ0XCIsIFwidm1fdXVpZFwiOiBcIjQyMGVmYWZjLTcxMTMtZjdkMS03NDFjLTg5ODViNjQwNWUyN1wiLCBcInZtX25hbWVcIjogXCJIVUxLIFZNXCIsIFwic2NoZWR1bGVcIjogMTc0NzI5OTA2MC4wLCBcImxvZ2luX2lkXCI6IFwiZWM0OTY0NzItYmNhMy0xMWViLWFkYzktNzZjYzMwMjE2NDA1XCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJXYWYgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcImVjNDk2NDcyLWJjYTMtMTFlYi1hZGM5LTc2Y2MzMDIxNjQwNVwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiNzgiLCAibWVzc2FnZSI6ICJWTSBpcyBpbiBoYWx0ZWQgc3RhdGUgS2luZGx5IHN0YXJ0IHRvIHBlcmZvcm0gb3BlcmF0aW9uIn0=",
                "date": "2025-05-15T14:25:31",
                "error": 1,
                "schedule_time": 1747299060,
                "schedule_status": "y",
                "uid": "['ec496472-bca3-11eb-adc9-76cc30216405']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T14:25:31",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747299331,
                "is_resources_free": null
            },
            {
                "id": 31,
                "vm_guid": "3b6a2086-3169-11f0-a85c-4af0f2a1282d",
                "uno": 31,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiZWM0OTY0NzItYmNhMy0xMWViLWFkYzktNzZjYzMwMjE2NDA1XCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcImVjNDk2NDcyLWJjYTMtMTFlYi1hZGM5LTc2Y2MzMDIxNjQwNTpXYWYgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdG9wXCIsIFwidm1fdXVpZFwiOiBcIjQyMGVmYWZjLTcxMTMtZjdkMS03NDFjLTg5ODViNjQwNWUyN1wiLCBcInZtX25hbWVcIjogXCJIVUxLIFZNXCIsIFwic2NoZWR1bGVcIjogMTc0NzI5OTAwMC4wLCBcImxvZ2luX2lkXCI6IFwiZWM0OTY0NzItYmNhMy0xMWViLWFkYzktNzZjYzMwMjE2NDA1XCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJXYWYgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcImVjNDk2NDcyLWJjYTMtMTFlYi1hZGM5LTc2Y2MzMDIxNjQwNVwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjAwMiIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gc3RvcHBlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-15T14:24:01",
                "error": 0,
                "schedule_time": 1747299000,
                "schedule_status": "y",
                "uid": "['ec496472-bca3-11eb-adc9-76cc30216405']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T14:24:01",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747299241,
                "is_resources_free": null
            },
            {
                "id": 30,
                "vm_guid": "3b6a2086-3169-11f0-a85c-4af0f2a1282d",
                "uno": 30,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJIVUxLIFZNXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwiXCIsIFwicHJvamVjdF9uYW1lXCI6IFwiQWRtaW5cIiwgXCJ1aWRcIjogW1wiZWM0OTY0NzItYmNhMy0xMWViLWFkYzktNzZjYzMwMjE2NDA1XCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidWlkX3N0clwiOiBcImVjNDk2NDcyLWJjYTMtMTFlYi1hZGM5LTc2Y2MzMDIxNjQwNVwiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiZWM0OTY0NzItYmNhMy0xMWViLWFkYzktNzZjYzMwMjE2NDA1OldhZiBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcImRvd25sb2FkX3VybFwiOiBcImh0dHA6Ly8xMC4xNC4yMS4xMDMvdGVtcGxhdGVzL3Ztd2FyZS9jZW50b3M3LjZfcGxhaW4vY2VudG9zNy42X3BsYWluLm92ZlwiLCBcInRlbXBsYXRlX3R5cGVcIjogXCJ2bVwiLCBcInRlbXBsYXRlX3N1Yl90eXBlXCI6IG51bGwsIFwidGVtcGxhdGVfb3NfY2F0ZWdvcnlcIjogXCJsaW51eFwiLCBcInNyX3V1aWRcIjogXCI2NmM0YTE1NS01OTFjYTQ4Ny00NWVkLWQwNjcyNmI2YTc0OFwiLCBcIm1pbl9jcHVcIjogMiwgXCJtYXhfY3B1XCI6IDIsIFwibWluX3JhbVwiOiAyMDQ4LCBcIm1heF9yYW1cIjogMjA0OCwgXCJwYXNzd29yZFwiOiBcInN1cHAwcnQkRVNEU1wiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjI1XCIsIFwiZ2F0ZXdheVwiOiBcIjEwLjEwLjEwLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDo4NzoyZTowZVwiLCBcInNjaGVkdWxlXCI6IDE3NDcyOTg0MDAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCI1OTVkZTU5M3Uxd2N1XCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiZWM0OTY0NzItYmNhMy0xMWViLWFkYzktNzZjYzMwMjE2NDA1XCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJXYWYgQWRtaW5cIiwgXCJwdlwiOiBcInRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjdlNDdjNDExLTdkY2ItNDY3MS1hY2E3LTQwMjlmOTE5MzJjOVwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiNzUzNjU3ZTEtNzgzMi00NTNjLTg5YmItZjUzMDI2Y2U4OThiXCIsIFwiZGlza2lvcHNcIjogNTAwLCBcImRpc2txb3NfdHlwZVwiOiBcIkZpeGVkXCIsIFwidGVtcGxhdGVfbmFtZVwiOiBcIkNlbnRvczcgcGxhaW5cIiwgXCJ0ZW1wbGF0ZVwiOiBcIkNlbnRvczcgcGxhaW5cIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiMDA3ZmRmYjItMmQzNi00NGVkLThkZTktYTlmZjlmZDIwYTU4XCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcImNlbnRvczdfNjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJDZW50T1MgNyAoNjQtYml0KVwiLCBcIm9zX25hbWVcIjogXCJDZW50T1MgNyAoNjQtYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiBcIjhmMDk1MzU5LTdjOWItNDQ4OC1iMTEzLTE1MTMzMjJhMWQ3MFwiLCBcImlwcG9vbF9pZFwiOiBcIjI0MmUwMjI0LTMxODUtNDliYy04OTExLWY5NDNiNmE1N2U5ZFwiLCBcInJlcXVlc3RfaXBcIjogXCJVTktOT1dOXCIsIFwic2VydmljZV90eXBlXCI6IG51bGwsIFwidXNlcl9lbWFpbFwiOiBcIndhZmFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJ2bV91dWlkIjogIjQyMGVmYWZjLTcxMTMtZjdkMS03NDFjLTg5ODViNjQwNWUyNyIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-15T14:17:29",
                "error": 0,
                "schedule_time": 1747298400,
                "schedule_status": "y",
                "uid": "['ec496472-bca3-11eb-adc9-76cc30216405']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T14:17:29",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747298849,
                "is_resources_free": null
            },
            {
                "id": 28,
                "vm_guid": "c700a5da-3154-11f0-a85c-4af0f2a1282d",
                "uno": 28,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJyZXN0YXJ0XCIsIFwidm1fdXVpZFwiOiBcIjQyMGVhYzgwLWIyOWItZmNlMy1kOWY3LTcyZDZiODMyN2JhZlwiLCBcInZtX25hbWVcIjogXCJBa3NoYXkgdm0gdGVzdFwiLCBcInNjaGVkdWxlXCI6IDE3NDcyOTA2MDAuMCwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjb2RlIjogIjMiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHJlc3RhcnRlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-15T12:00:07",
                "error": 0,
                "schedule_time": 1747290600,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T12:00:07",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747290607,
                "is_resources_free": null
            },
            {
                "id": 27,
                "vm_guid": "c700a5da-3154-11f0-a85c-4af0f2a1282d",
                "uno": 27,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlYWM4MC1iMjliLWZjZTMtZDlmNy03MmQ2YjgzMjdiYWZcIiwgXCJ2bV9uYW1lXCI6IFwiQWtzaGF5IHZtIHRlc3RcIiwgXCJzY2hlZHVsZVwiOiAxNzQ3MjkwMzYwLjAsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJlcnJvciI6ICIxIiwgImNvZGUiOiAiNzciLCAibWVzc2FnZSI6ICJWTSBpcyBzdGlsbCBydW5uaW5nIEtpbmRseSBzaHV0ZG93biB0byBwZXJmb3JtIG9wZXJhdGlvbiJ9",
                "date": "2025-05-15T11:56:05",
                "error": 1,
                "schedule_time": 1747290360,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T11:56:05",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747290365,
                "is_resources_free": null
            },
            {
                "id": 26,
                "vm_guid": "c700a5da-3154-11f0-a85c-4af0f2a1282d",
                "uno": 26,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJBa3NoYXkgdm0gdGVzdFwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIlwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvdWJ1bnR1MTgtcGxhaW4vdWJ1bnR1MTgtcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDQwOTYsIFwibWF4X3JhbVwiOiA0MDk2LCBcInBhc3N3b3JkXCI6IFwiNm1SZzRMV0AhVXRzZSRcIiwgXCJzc2hfa2V5XCI6IFwiXCIsIFwidmxhbl9pZFwiOiBcIjU1MFwiLCBcIm5ldHdvcmtcIjogXCJWTEFONTUwXCIsIFwiaXBcIjogXCIxMC4xMC4xMC4xN1wiLCBcImdhdGV3YXlcIjogXCIxMC4xMC4xMC4xXCIsIFwic3VibmV0XCI6IFwiMjU1LjI1NS4yNTUuMFwiLCBcIm1hY19hZGRyXCI6IFwiMDA6MDM6NjA6ZDk6N2Y6NDRcIiwgXCJzY2hlZHVsZVwiOiAxNzQ3MjkwMDAwLjAsIFwidm1fdGFnXCI6IFtcInRlc3RcIl0sIFwiUkVRVUVTVElEXCI6IFwiczRud210NXhjdnd5eFwiLCBcInJlY2lwZV9uYW1lXCI6IFwiXCIsIFwicmVjaXBlX2RhdGFcIjogXCJcIiwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwicHZcIjogXCJ0cnVlXCIsIFwicXVvdGFfcmVzZXJ2YXRpb25faWRcIjogXCI2MDU2MjhlMC02M2IwLTQ0M2YtYmI0OC1hNWZmNWE3ZjU0YTdcIiwgXCJpcF9yZXNlcnZhdGlvbl9pZFwiOiBcIjhlZTU5MTI0LWEzMTktNGY4Ny04YzNkLTc4NjQxMjIwY2QzZFwiLCBcImRpc2tpb3BzXCI6IDUxMjAsIFwiZGlza3Fvc190eXBlXCI6IFwiMDdiYmFjN2MtZGIwYS0xMWVhLWJhOTItZGFhZWYyNDhkNTdmXCIsIFwidGVtcGxhdGVfbmFtZVwiOiBcIlVidW50dTE4IHBsYWluXCIsIFwidGVtcGxhdGVcIjogXCJVYnVudHUxOCBwbGFpblwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCI4MzAzYzA0OC03YzBkLTRiZWQtYTM1OC1jNGNkYjIzNTcyNjhcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwidWJ1bnR1NjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJvc19uYW1lXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IFwiOGYwOTUzNTktN2M5Yi00NDg4LWIxMTMtMTUxMzMyMmExZDcwXCIsIFwiaXBwb29sX2lkXCI6IFwiMjQyZTAyMjQtMzE4NS00OWJjLTg5MTEtZjk0M2I2YTU3ZTlkXCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGVhYzgwLWIyOWItZmNlMy1kOWY3LTcyZDZiODMyN2JhZiIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-15T11:51:05",
                "error": 0,
                "schedule_time": 1747290000,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T11:51:05",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747290065,
                "is_resources_free": null
            },
            {
                "id": 25,
                "vm_guid": "9b2ffe23-3150-11f0-a85c-4af0f2a1282d",
                "uno": 25,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlNzA5ZC1iYTRlLTY4OGUtY2U1NS0zNjc4MzVmZjQ5YTVcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC12bS0xNS1tYXlcIiwgXCJzY2hlZHVsZVwiOiAxNzQ3Mjg4NjgwLjAsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjAwMSIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gc3RhcnRlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-15T11:30:36",
                "error": 0,
                "schedule_time": 1747288680,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T11:30:36",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747288836,
                "is_resources_free": null
            },
            {
                "id": 24,
                "vm_guid": "9b2ffe23-3150-11f0-a85c-4af0f2a1282d",
                "uno": 24,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_edit",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2VkaXQiLCAicGFyYW1zIjogIntcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX25hbWVcIjogXCJ0ZXN0LXZtLTE1LW1heVwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIlwiLCBcInZtX3V1aWRcIjogXCI0MjBlNzA5ZC1iYTRlLTY4OGUtY2U1NS0zNjc4MzVmZjQ5YTVcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiA0LCBcIm1pbl9yYW1cIjogNDA5NiwgXCJtYXhfcmFtXCI6IDYxNDQsIFwidm1fZWRpdFwiOiBcIjFcIiwgXCJwcmltYXJ5X2lwXCI6IFwiMTAuMTAuMTAuMTZcIiwgXCJzdGF0dXNcIjogXCJhY3RpdmVcIiwgXCJzY2hlZHVsZVwiOiAxNzQ3Mjg4NTYwLjAsIFwiUkVRVUVTVElEXCI6IFwiZHZ5czd5c295cjE0eFwiLCBcImNhbGxmcm9tXCI6IFwiXCIsIFwiYWR2aXNvcl9hY3Rpb25cIjogXCJcIiwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjNjMDI5Y2NjLTVhMjEtNDdhNS1iOTFkLTdjYWY0NjNhMWNjZlwiLCBcInJlcXVlc3RfaXBcIjogXCJVTktOT1dOXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjEyIiwgImVycm9yIjogIjAiLCAibWVzc2FnZSI6ICJWTSBoYXMgYmVlbiBzdWNjZXNzZnVsbHkgZWRpdGVkIn0=",
                "date": "2025-05-15T11:28:44",
                "error": 0,
                "schedule_time": 1747288560,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T11:28:44",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747288724,
                "is_resources_free": null
            },
            {
                "id": 23,
                "vm_guid": "9b2ffe23-3150-11f0-a85c-4af0f2a1282d",
                "uno": 23,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdG9wXCIsIFwidm1fdXVpZFwiOiBcIjQyMGU3MDlkLWJhNGUtNjg4ZS1jZTU1LTM2NzgzNWZmNDlhNVwiLCBcInZtX25hbWVcIjogXCJ0ZXN0LXZtLTE1LW1heVwiLCBcInNjaGVkdWxlXCI6IDE3NDcyODgzMjAuMCwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjb2RlIjogIjAwMiIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gc3RvcHBlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-15T11:24:34",
                "error": 0,
                "schedule_time": 1747288320,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T11:24:34",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747288474,
                "is_resources_free": null
            },
            {
                "id": 22,
                "vm_guid": "9b2ffe23-3150-11f0-a85c-4af0f2a1282d",
                "uno": 22,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJ0ZXN0LXZtLTE1LW1heVwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIlwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvdWJ1bnR1MTgtcGxhaW4vdWJ1bnR1MTgtcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDQwOTYsIFwibWF4X3JhbVwiOiA0MDk2LCBcInBhc3N3b3JkXCI6IFwiJldNcSQzMz9rKiR0SGtcIiwgXCJzc2hfa2V5XCI6IFwiXCIsIFwidmxhbl9pZFwiOiBcIjU1MFwiLCBcIm5ldHdvcmtcIjogXCJWTEFONTUwXCIsIFwiaXBcIjogXCIxMC4xMC4xMC4xNlwiLCBcImdhdGV3YXlcIjogXCIxMC4xMC4xMC4xXCIsIFwic3VibmV0XCI6IFwiMjU1LjI1NS4yNTUuMFwiLCBcIm1hY19hZGRyXCI6IFwiMDA6MDM6NjA6Mzg6NWI6MDFcIiwgXCJzY2hlZHVsZVwiOiAxNzQ3Mjg3NjYwLjAsIFwidm1fdGFnXCI6IFwiXCIsIFwiUkVRVUVTVElEXCI6IFwieHIxcWptY3plZHc0dVwiLCBcInJlY2lwZV9uYW1lXCI6IFwiXCIsIFwicmVjaXBlX2RhdGFcIjogXCJcIiwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwicHZcIjogXCJ0cnVlXCIsIFwicXVvdGFfcmVzZXJ2YXRpb25faWRcIjogXCI2YjEzMzkxNS00YzIxLTQ0MWMtODA2YS02OGM3N2Q3ODExZGFcIiwgXCJpcF9yZXNlcnZhdGlvbl9pZFwiOiBcIjE1ZWMwNDgxLWFmZjItNDQ5ZC1hYjEyLTUwYjgyZmExZjcwYlwiLCBcImRpc2tpb3BzXCI6IDEwMjQsIFwiZGlza3Fvc190eXBlXCI6IFwiYTlmZTM5NmMtZGIwNS0xMWVhLWJhOTItZGFhZWYyNDhkNTdmXCIsIFwidGVtcGxhdGVfbmFtZVwiOiBcIlVidW50dTE4IHBsYWluXCIsIFwidGVtcGxhdGVcIjogXCJVYnVudHUxOCBwbGFpblwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCI4MzAzYzA0OC03YzBkLTRiZWQtYTM1OC1jNGNkYjIzNTcyNjhcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwidWJ1bnR1NjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJvc19uYW1lXCI6IFwiVWJ1bnR1IExpbnV4ICg2NCBiaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IFwiOGYwOTUzNTktN2M5Yi00NDg4LWIxMTMtMTUxMzMyMmExZDcwXCIsIFwiaXBwb29sX2lkXCI6IFwiMjQyZTAyMjQtMzE4NS00OWJjLTg5MTEtZjk0M2I2YTU3ZTlkXCIsIFwicmVxdWVzdF9pcFwiOiBcIlVOS05PV05cIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGU3MDlkLWJhNGUtNjg4ZS1jZTU1LTM2NzgzNWZmNDlhNSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-15T11:21:13",
                "error": 0,
                "schedule_time": 1747287660,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-15T11:21:13",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747288273,
                "is_resources_free": null
            },
            {
                "id": 21,
                "vm_guid": "01ac736e-30b6-11f0-a85c-4af0f2a1282d",
                "uno": 21,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlZDkyYi05ZTljLWI5OTQtYmNhOS04M2U5NTM3YmQzY2FcIiwgXCJ2bV9uYW1lXCI6IFwidm1fdGVzdFwiLCBcInNjaGVkdWxlXCI6IDE3NDcyMjgzODAuMCwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjb2RlIjogIjAwMSIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gc3RhcnRlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-14T18:47:24",
                "error": 0,
                "schedule_time": 1747228380,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T18:47:24",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747228644,
                "is_resources_free": null
            },
            {
                "id": 20,
                "vm_guid": "618e59f6-30c4-11f0-a85c-4af0f2a1282d",
                "uno": 20,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiBcIjFcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ2bV9uYW1lXCI6IFwiU2FnYXItQUJNLVZNLTFcIiwgXCJhZGRpdGlvbmFsX3ZtX25hbWVcIjogXCJcIiwgXCJwcm9qZWN0X25hbWVcIjogXCJBZG1pblwiLCBcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1aWRfc3RyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVzZXJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDM6TWFzdGVyIEFkbWluXCIsIFwidXJsXCI6IFwiMTAuMTQuMjEuMTIyXCIsIFwiZG93bmxvYWRfdXJsXCI6IFwiaHR0cDovLzEwLjE0LjIxLjEwMy90ZW1wbGF0ZXMvdm13YXJlL2NlbnRvczcuNl9wbGFpbi9jZW50b3M3LjZfcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiA4LCBcIm1heF9jcHVcIjogOCwgXCJtaW5fcmFtXCI6IDE2Mzg0LCBcIm1heF9yYW1cIjogMTYzODQsIFwicGFzc3dvcmRcIjogXCJBYioyUDlKZG11V1FtRlwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjE5XCIsIFwiZ2F0ZXdheVwiOiBcIjEwLjEwLjEwLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDo3Yjo1Nzo4YVwiLCBcInNjaGVkdWxlXCI6IDE3NDcyMjc5NjAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCI2ODI0OTU2YTkwYTYyXCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcIlRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjRmNTYxMWJjLTU5NzgtNGNhMi1hZjIwLTM3MjAzNDcwNmI3ZFwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiZTI5Y2E5MjMtNWMwNS00ZTFiLTk2MGUtZjY4MGFkMmU3NTRjXCIsIFwiZGlza2lvcHNcIjogNTEyMCwgXCJkaXNrcW9zX3R5cGVcIjogXCIwN2JiYWM3Yy1kYjBhLTExZWEtYmE5Mi1kYWFlZjI0OGQ1N2ZcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwiQ2VudG9zNyBwbGFpblwiLCBcInRlbXBsYXRlXCI6IFwiQ2VudG9zNyBwbGFpblwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCIwMDdmZGZiMi0yZDM2LTQ0ZWQtOGRlOS1hOWZmOWZkMjBhNThcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwiY2VudG9zN182NEd1ZXN0XCIsIFwiZ3Vlc3Rfb3NfZGVzY1wiOiBcIkNlbnRPUyA3ICg2NC1iaXQpXCIsIFwib3NfbmFtZVwiOiBcIkNlbnRPUyA3ICg2NC1iaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IFwiOGYwOTUzNTktN2M5Yi00NDg4LWIxMTMtMTUxMzMyMmExZDcwXCIsIFwiaXBwb29sX2lkXCI6IFwiMjQyZTAyMjQtMzE4NS00OWJjLTg5MTEtZjk0M2I2YTU3ZTlkXCIsIFwicmVxdWVzdF9pcFwiOiBcIjEwLjIxMi4xMzQuNDZcIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAiMSIsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGVmNGNlLTY0ZTMtZjkzZi0yYzZlLWZiOWZiNDlkM2E0ZCIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T18:37:26",
                "error": 0,
                "schedule_time": 1747227960,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T18:37:26",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747228046,
                "is_resources_free": null
            },
            {
                "id": 19,
                "vm_guid": "a85c6231-30c3-11f0-a85c-4af0f2a1282d",
                "uno": 19,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiBcIjFcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ2bV9uYW1lXCI6IFwiVGVzdFZNX1ZNNlwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIlwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvY2VudG9zNy42X3BsYWluL2NlbnRvczcuNl9wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiAyLCBcIm1pbl9yYW1cIjogMjA0OCwgXCJtYXhfcmFtXCI6IDIwNDgsIFwicGFzc3dvcmRcIjogXCJaMnAlSm5SWXY4NXVCUVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjU0XCIsIFwiZ2F0ZXdheVwiOiBcIjEwLjEwLjEwLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDo0YzplNjoyNlwiLCBcInNjaGVkdWxlXCI6IDE3NDcyMjczNjAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCI2ODI0OTQxMTg3MzEzXCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcIlRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjdkZGZjMTk4LTkzOTEtNGU3Zi04ZGYwLTAyMTIxMjZhNWFmNlwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiMThmMTJhMTctYWU0Zi00ODE2LTkxYzgtMDUzZmRiYWJmMmZlXCIsIFwiZGlza2lvcHNcIjogNTAwLCBcImRpc2txb3NfdHlwZVwiOiBcIkZpeGVkXCIsIFwidGVtcGxhdGVfbmFtZVwiOiBcIkNlbnRvczcgcGxhaW5cIiwgXCJ0ZW1wbGF0ZVwiOiBcIkNlbnRvczcgcGxhaW5cIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiMDA3ZmRmYjItMmQzNi00NGVkLThkZTktYTlmZjlmZDIwYTU4XCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcImNlbnRvczdfNjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJDZW50T1MgNyAoNjQtYml0KVwiLCBcIm9zX25hbWVcIjogXCJDZW50T1MgNyAoNjQtYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiBcIjhmMDk1MzU5LTdjOWItNDQ4OC1iMTEzLTE1MTMzMjJhMWQ3MFwiLCBcImlwcG9vbF9pZFwiOiBcIjI0MmUwMjI0LTMxODUtNDliYy04OTExLWY5NDNiNmE1N2U5ZFwiLCBcInJlcXVlc3RfaXBcIjogXCIxMC4yMTIuMTM0LjYxXCIsIFwic2VydmljZV90eXBlXCI6IG51bGwsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogIjEiLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGUwNjQyLWZkZDAtOTUwYy01ZThkLThkMDg0ZDRjMDFlZiIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T18:32:17",
                "error": 0,
                "schedule_time": 1747227360,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T18:32:18",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747227737,
                "is_resources_free": null
            },
            {
                "id": 18,
                "vm_guid": "a8a9ba54-30c3-11f0-a85c-4af0f2a1282d",
                "uno": 18,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiBcIjFcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ2bV9uYW1lXCI6IFwiVGVzdFZNX1ZNNVwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIlwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvY2VudG9zNy42X3BsYWluL2NlbnRvczcuNl9wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiAyLCBcIm1pbl9yYW1cIjogMjA0OCwgXCJtYXhfcmFtXCI6IDIwNDgsIFwicGFzc3dvcmRcIjogXCJaMnAlSm5SWXY4NXVCUVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjE1XCIsIFwiZ2F0ZXdheVwiOiBcIjEwLjEwLjEwLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDpiNDpmZDo1MlwiLCBcInNjaGVkdWxlXCI6IDE3NDcyMjczNjAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCI2ODI0OTQxMTg3MzEzXCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcIlRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjU3NTZhMDgzLWY4YjEtNDRlOS05YTVjLTllMDFlMjNlNmM4ZlwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiMjQ3Njk5OGQtYzYyMC00MTY3LWI3NGItMTFlNzEyMGFkNmRkXCIsIFwiZGlza2lvcHNcIjogNTAwLCBcImRpc2txb3NfdHlwZVwiOiBcIkZpeGVkXCIsIFwidGVtcGxhdGVfbmFtZVwiOiBcIkNlbnRvczcgcGxhaW5cIiwgXCJ0ZW1wbGF0ZVwiOiBcIkNlbnRvczcgcGxhaW5cIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiMDA3ZmRmYjItMmQzNi00NGVkLThkZTktYTlmZjlmZDIwYTU4XCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcImNlbnRvczdfNjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJDZW50T1MgNyAoNjQtYml0KVwiLCBcIm9zX25hbWVcIjogXCJDZW50T1MgNyAoNjQtYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiBcIjhmMDk1MzU5LTdjOWItNDQ4OC1iMTEzLTE1MTMzMjJhMWQ3MFwiLCBcImlwcG9vbF9pZFwiOiBcIjI0MmUwMjI0LTMxODUtNDliYy04OTExLWY5NDNiNmE1N2U5ZFwiLCBcInJlcXVlc3RfaXBcIjogXCIxMC4yMTIuMTM0LjYxXCIsIFwic2VydmljZV90eXBlXCI6IG51bGwsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogIjEiLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGVkODBhLTAxNmEtMGEzZS1jYzU1LTM1MjQ1MGY0Mjk0NiIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T18:32:17",
                "error": 0,
                "schedule_time": 1747227360,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T18:32:18",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747227737,
                "is_resources_free": null
            },
            {
                "id": 17,
                "vm_guid": "a5c0bb5d-30c3-11f0-a85c-4af0f2a1282d",
                "uno": 17,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiBcIjFcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ2bV9uYW1lXCI6IFwiVGVzdFZNX1ZNNFwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIlwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvY2VudG9zNy42X3BsYWluL2NlbnRvczcuNl9wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiAyLCBcIm1pbl9yYW1cIjogMjA0OCwgXCJtYXhfcmFtXCI6IDIwNDgsIFwicGFzc3dvcmRcIjogXCJaMnAlSm5SWXY4NXVCUVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjE0XCIsIFwiZ2F0ZXdheVwiOiBcIjEwLjEwLjEwLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDo2Zjo5YjpkZFwiLCBcInNjaGVkdWxlXCI6IDE3NDcyMjczNjAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCI2ODI0OTQxMTg3MzEzXCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcIlRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjE4MjQ2NDQ1LTNlZjEtNGEyOS05ZDhiLWUxNzJkYjM0MDRlY1wiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiYmM1ZDdjMzctNTRlZS00MjZhLTg0MzQtMDFmNjhmOGU3Mzk5XCIsIFwiZGlza2lvcHNcIjogNTAwLCBcImRpc2txb3NfdHlwZVwiOiBcIkZpeGVkXCIsIFwidGVtcGxhdGVfbmFtZVwiOiBcIkNlbnRvczcgcGxhaW5cIiwgXCJ0ZW1wbGF0ZVwiOiBcIkNlbnRvczcgcGxhaW5cIiwgXCJ0ZW1wbGF0ZV91dWlkXCI6IFwiMDA3ZmRmYjItMmQzNi00NGVkLThkZTktYTlmZjlmZDIwYTU4XCIsIFwiY29tbWFuZFwiOiBcIk5vbmVcIiwgXCJtZXRhZGF0YVwiOiBcImNlbnRvczdfNjRHdWVzdFwiLCBcImd1ZXN0X29zX2Rlc2NcIjogXCJDZW50T1MgNyAoNjQtYml0KVwiLCBcIm9zX25hbWVcIjogXCJDZW50T1MgNyAoNjQtYml0KVwiLCBcInRlbXBsYXRlX3NpemVcIjogMzA3MjAsIFwibmV0d29ya19pZFwiOiBcIjhmMDk1MzU5LTdjOWItNDQ4OC1iMTEzLTE1MTMzMjJhMWQ3MFwiLCBcImlwcG9vbF9pZFwiOiBcIjI0MmUwMjI0LTMxODUtNDliYy04OTExLWY5NDNiNmE1N2U5ZFwiLCBcInJlcXVlc3RfaXBcIjogXCIxMC4yMTIuMTM0LjYxXCIsIFwic2VydmljZV90eXBlXCI6IG51bGwsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogIjEiLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJ2bV91dWlkIjogIjQyMGU1Yjg5LTIxZDktMDRiZC1kYjgzLTBlZmQwYTU5NWYzMCIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T18:32:11",
                "error": 0,
                "schedule_time": 1747227360,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T18:32:11",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747227731,
                "is_resources_free": null
            },
            {
                "id": 16,
                "vm_guid": "9d3f615f-30c3-11f0-a85c-4af0f2a1282d",
                "uno": 16,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiBcIjFcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ2bV9uYW1lXCI6IFwiVGVzdFZNX1ZNM1wiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIlwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvY2VudG9zNy42X3BsYWluL2NlbnRvczcuNl9wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiAyLCBcIm1pbl9yYW1cIjogMjA0OCwgXCJtYXhfcmFtXCI6IDIwNDgsIFwicGFzc3dvcmRcIjogXCJaMnAlSm5SWXY4NXVCUVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjlcIiwgXCJnYXRld2F5XCI6IFwiMTAuMTAuMTAuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjg4OjgwOmE3XCIsIFwic2NoZWR1bGVcIjogMTc0NzIyNzM2MC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcIjY4MjQ5NDExODczMTNcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwiVHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiN2NlZDMyNmUtMzU1Yy00MWM4LWE0Y2QtNGViZTk1NzM3MDI4XCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCJlMjY4YWE5Ni04NWU3LTQ3N2UtYTk4My01M2FiYzA4MDRjNjdcIiwgXCJkaXNraW9wc1wiOiA1MDAsIFwiZGlza3Fvc190eXBlXCI6IFwiRml4ZWRcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwiQ2VudG9zNyBwbGFpblwiLCBcInRlbXBsYXRlXCI6IFwiQ2VudG9zNyBwbGFpblwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCIwMDdmZGZiMi0yZDM2LTQ0ZWQtOGRlOS1hOWZmOWZkMjBhNThcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwiY2VudG9zN182NEd1ZXN0XCIsIFwiZ3Vlc3Rfb3NfZGVzY1wiOiBcIkNlbnRPUyA3ICg2NC1iaXQpXCIsIFwib3NfbmFtZVwiOiBcIkNlbnRPUyA3ICg2NC1iaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IFwiOGYwOTUzNTktN2M5Yi00NDg4LWIxMTMtMTUxMzMyMmExZDcwXCIsIFwiaXBwb29sX2lkXCI6IFwiMjQyZTAyMjQtMzE4NS00OWJjLTg5MTEtZjk0M2I2YTU3ZTlkXCIsIFwicmVxdWVzdF9pcFwiOiBcIjEwLjIxMi4xMzQuNjFcIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAiMSIsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGUxZTExLTlhMjYtZDMwZS1hYWE2LWJmNzhmM2E1Y2Q4OSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T18:31:57",
                "error": 0,
                "schedule_time": 1747227360,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T18:31:58",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747227717,
                "is_resources_free": null
            },
            {
                "id": 15,
                "vm_guid": "9d45d173-30c3-11f0-a85c-4af0f2a1282d",
                "uno": 15,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiBcIjFcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ2bV9uYW1lXCI6IFwiVGVzdFZNX1ZNMlwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIlwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvY2VudG9zNy42X3BsYWluL2NlbnRvczcuNl9wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiAyLCBcIm1pbl9yYW1cIjogMjA0OCwgXCJtYXhfcmFtXCI6IDIwNDgsIFwicGFzc3dvcmRcIjogXCJaMnAlSm5SWXY4NXVCUVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjhcIiwgXCJnYXRld2F5XCI6IFwiMTAuMTAuMTAuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjg2OjhiOjc0XCIsIFwic2NoZWR1bGVcIjogMTc0NzIyNzM2MC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcIjY4MjQ5NDExODczMTNcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwiVHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiNzRiMjc5MmUtNTBiNC00ZTdhLTlhYTUtMzYxMTk4YzE0MGJhXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCJhNmRlMmYyNC03ZmEwLTQxNjQtOTcxOC0wMzU2MjZiZWIwY2RcIiwgXCJkaXNraW9wc1wiOiA1MDAsIFwiZGlza3Fvc190eXBlXCI6IFwiRml4ZWRcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwiQ2VudG9zNyBwbGFpblwiLCBcInRlbXBsYXRlXCI6IFwiQ2VudG9zNyBwbGFpblwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCIwMDdmZGZiMi0yZDM2LTQ0ZWQtOGRlOS1hOWZmOWZkMjBhNThcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwiY2VudG9zN182NEd1ZXN0XCIsIFwiZ3Vlc3Rfb3NfZGVzY1wiOiBcIkNlbnRPUyA3ICg2NC1iaXQpXCIsIFwib3NfbmFtZVwiOiBcIkNlbnRPUyA3ICg2NC1iaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IFwiOGYwOTUzNTktN2M5Yi00NDg4LWIxMTMtMTUxMzMyMmExZDcwXCIsIFwiaXBwb29sX2lkXCI6IFwiMjQyZTAyMjQtMzE4NS00OWJjLTg5MTEtZjk0M2I2YTU3ZTlkXCIsIFwicmVxdWVzdF9pcFwiOiBcIjEwLjIxMi4xMzQuNjFcIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAiMSIsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGU0NzY1LTk0MGEtZDA4Ny01OTdhLWMyMzEzZmI3NjMzNSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T18:31:57",
                "error": 0,
                "schedule_time": 1747227360,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T18:31:58",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747227717,
                "is_resources_free": null
            },
            {
                "id": 14,
                "vm_guid": "9f962b1d-30c3-11f0-a85c-4af0f2a1282d",
                "uno": 14,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiBcIjFcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ2bV9uYW1lXCI6IFwiVGVzdFZNX1ZNMVwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcIlwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvY2VudG9zNy42X3BsYWluL2NlbnRvczcuNl9wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiAyLCBcIm1pbl9yYW1cIjogMjA0OCwgXCJtYXhfcmFtXCI6IDIwNDgsIFwicGFzc3dvcmRcIjogXCJaMnAlSm5SWXY4NXVCUVwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjdcIiwgXCJnYXRld2F5XCI6IFwiMTAuMTAuMTAuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOmJlOjRjOmFmXCIsIFwic2NoZWR1bGVcIjogMTc0NzIyNzM2MC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcIjY4MjQ5NDExODczMTNcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwiVHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiYjVkZGFiNjYtZmM2Ni00MTAwLTg2Y2MtZDFhOTRhMzRlZDViXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCI0ZmM2OTQxNC1mZmYxLTQ5YzAtYjJjMi0zMDE2Yzc1YjkwYzVcIiwgXCJkaXNraW9wc1wiOiA1MDAsIFwiZGlza3Fvc190eXBlXCI6IFwiRml4ZWRcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwiQ2VudG9zNyBwbGFpblwiLCBcInRlbXBsYXRlXCI6IFwiQ2VudG9zNyBwbGFpblwiLCBcInRlbXBsYXRlX3V1aWRcIjogXCIwMDdmZGZiMi0yZDM2LTQ0ZWQtOGRlOS1hOWZmOWZkMjBhNThcIiwgXCJjb21tYW5kXCI6IFwiTm9uZVwiLCBcIm1ldGFkYXRhXCI6IFwiY2VudG9zN182NEd1ZXN0XCIsIFwiZ3Vlc3Rfb3NfZGVzY1wiOiBcIkNlbnRPUyA3ICg2NC1iaXQpXCIsIFwib3NfbmFtZVwiOiBcIkNlbnRPUyA3ICg2NC1iaXQpXCIsIFwidGVtcGxhdGVfc2l6ZVwiOiAzMDcyMCwgXCJuZXR3b3JrX2lkXCI6IFwiOGYwOTUzNTktN2M5Yi00NDg4LWIxMTMtMTUxMzMyMmExZDcwXCIsIFwiaXBwb29sX2lkXCI6IFwiMjQyZTAyMjQtMzE4NS00OWJjLTg5MTEtZjk0M2I2YTU3ZTlkXCIsIFwicmVxdWVzdF9pcFwiOiBcIjEwLjIxMi4xMzQuNjFcIiwgXCJzZXJ2aWNlX3R5cGVcIjogbnVsbCwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAiMSIsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGVlNmFkLWUzNmUtMDRlYi0xYmQ1LTI1Mzc1MTkxNjRlNSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T18:32:02",
                "error": 0,
                "schedule_time": 1747227360,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T18:32:02",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747227722,
                "is_resources_free": null
            },
            {
                "id": 13,
                "vm_guid": "eed6ca37-30bc-11f0-a85c-4af0f2a1282d",
                "uno": 13,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_clone",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2Nsb25lIiwgInBhcmFtcyI6ICJ7XCJoc2dfZmxhZ1wiOiAxLCBcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNDpzeXN0ZW1cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJjbG9uZVwiLCBcInZtX3V1aWRcIjogXCI0MjBlZDkyYi05ZTljLWI5OTQtYmNhOS04M2U5NTM3YmQzY2FcIiwgXCJ0YXJnZXRfbmFtZVwiOiBcInZtX3Rlc3RfaHNnX2Nsb25lXzc1NDE0XCIsIFwiaHNnX3V1aWRcIjogXCJlNzM1YTFiZC04YzdlLTQwZTUtYTI4Yy04OGYzNmFmMWI1NjJcIiwgXCJtaW5fY3B1XCI6IFwiMlwiLCBcIm1heF9jcHVcIjogXCIyXCIsIFwibWluX3JhbVwiOiBcIjQwOTZcIiwgXCJtYXhfcmFtXCI6IFwiNDA5NlwiLCBcImlwXCI6IFwiMTAuMTAuMTAuMTFcIiwgXCJzdWJuZXRfaWRcIjogXCIyNDJlMDIyNC0zMTg1LTQ5YmMtODkxMS1mOTQzYjZhNTdlOWRcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOmU4OjYyOjE1XCIsIFwidGVtcGxhdGVcIjogXCJVYnVudHUgTGludXggKDY0LWJpdClcIiwgXCJiYXNlX3ZtX25hbWVcIjogXCJ2bV90ZXN0XCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwic2NoZWR1bGVcIjogMTc0NzIyNDgzMywgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIn0ifQ==",
                "status": "eyJjbG9uZWRfdm1fdXVpZCI6ICI0MjBlMjZiYi02YjQwLTA3YTEtMTFiZS0wYTM5ODU4NjVjMDYiLCAiZGF0YWNlbnRlciI6ICJkYXRhY2VudGVyLTIiLCAidm1fcGF0aCI6ICJbSFBFLVZPTDAwMDZdIHZtX3Rlc3RfaHNnX2Nsb25lXzc1NDE0L3ZtX3Rlc3RfaHNnX2Nsb25lXzc1NDE0LnZteCIsICJ2bV9uYW1lIjogInZtX3Rlc3RfaHNnX2Nsb25lXzc1NDE0IiwgImhzZ19mbGFnIjogMSwgInZtbV9pZCI6ICIxIiwgInZtX3V1aWQiOiAiNDIwZTI2YmItNmI0MC0wN2ExLTExYmUtMGEzOTg1ODY1YzA2IiwgInZteF9maWxlbmFtZSI6ICJ2bV90ZXN0X2hzZ19jbG9uZV83NTQxNC52bXgiLCAiaHNnX3V1aWQiOiAiZTczNWExYmQtOGM3ZS00MGU1LWEyOGMtODhmMzZhZjFiNTYyIiwgImNvZGUiOiAiNCIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gY2xvbmVkIHN1Y2Nlc3NmdWxseSJ9",
                "date": "2025-05-14T17:44:06",
                "error": 0,
                "schedule_time": 1747224833,
                "schedule_status": "y",
                "uid": "1,",
                "gid": "1,",
                "hsg_uno": "hsg_33920",
                "last_updated": "2025-05-14T17:44:06",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747224846,
                "is_resources_free": null
            },
            {
                "id": 12,
                "vm_guid": "e0d642e3-30bc-11f0-a85c-4af0f2a1282d",
                "uno": 12,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_clone",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2Nsb25lIiwgInBhcmFtcyI6ICJ7XCJoc2dfZmxhZ1wiOiAxLCBcInVpZFwiOiBbXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIl0sIFwiZ2lkXCI6IFtcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiXSwgXCJ1c2VyXCI6IFwiNDpzeXN0ZW1cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJjbG9uZVwiLCBcInZtX3V1aWRcIjogXCI0MjBlZDkyYi05ZTljLWI5OTQtYmNhOS04M2U5NTM3YmQzY2FcIiwgXCJ0YXJnZXRfbmFtZVwiOiBcInZtX3Rlc3RfaHNnX2Nsb25lXzI1MTA3XCIsIFwiaHNnX3V1aWRcIjogXCJlNzM1YTFiZC04YzdlLTQwZTUtYTI4Yy04OGYzNmFmMWI1NjJcIiwgXCJtaW5fY3B1XCI6IFwiMlwiLCBcIm1heF9jcHVcIjogXCIyXCIsIFwibWluX3JhbVwiOiBcIjQwOTZcIiwgXCJtYXhfcmFtXCI6IFwiNDA5NlwiLCBcImlwXCI6IFwiMTAuMTAuMTAuMTBcIiwgXCJzdWJuZXRfaWRcIjogXCIyNDJlMDIyNC0zMTg1LTQ5YmMtODkxMS1mOTQzYjZhNTdlOWRcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjU2OmY1OjRjXCIsIFwidGVtcGxhdGVcIjogXCJVYnVudHUgTGludXggKDY0LWJpdClcIiwgXCJiYXNlX3ZtX25hbWVcIjogXCJ2bV90ZXN0XCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwic2NoZWR1bGVcIjogMTc0NzIyNDgxMSwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIn0ifQ==",
                "status": "eyJjbG9uZWRfdm1fdXVpZCI6ICI0MjBlMzM5ZC05YTE1LTczMWUtNDc4Ni1iOWZmMWQ2NGNiMTgiLCAiZGF0YWNlbnRlciI6ICJkYXRhY2VudGVyLTIiLCAidm1fcGF0aCI6ICJbSFBFLVZPTDAwMDZdIHZtX3Rlc3RfaHNnX2Nsb25lXzI1MTA3L3ZtX3Rlc3RfaHNnX2Nsb25lXzI1MTA3LnZteCIsICJ2bV9uYW1lIjogInZtX3Rlc3RfaHNnX2Nsb25lXzI1MTA3IiwgImhzZ19mbGFnIjogMSwgInZtbV9pZCI6ICIxIiwgInZtX3V1aWQiOiAiNDIwZTMzOWQtOWExNS03MzFlLTQ3ODYtYjlmZjFkNjRjYjE4IiwgInZteF9maWxlbmFtZSI6ICJ2bV90ZXN0X2hzZ19jbG9uZV8yNTEwNy52bXgiLCAiaHNnX3V1aWQiOiAiZTczNWExYmQtOGM3ZS00MGU1LWEyOGMtODhmMzZhZjFiNTYyIiwgImNvZGUiOiAiNCIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gY2xvbmVkIHN1Y2Nlc3NmdWxseSJ9",
                "date": "2025-05-14T17:43:43",
                "error": 0,
                "schedule_time": 1747224811,
                "schedule_status": "y",
                "uid": "1,",
                "gid": "1,",
                "hsg_uno": "hsg_74276",
                "last_updated": "2025-05-14T17:43:43",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747224823,
                "is_resources_free": null
            },
            {
                "id": 11,
                "vm_guid": "01ac736e-30b6-11f0-a85c-4af0f2a1282d",
                "uno": 11,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdG9wXCIsIFwidm1fdXVpZFwiOiBcIjQyMGVkOTJiLTllOWMtYjk5NC1iY2E5LTgzZTk1MzdiZDNjYVwiLCBcInZtX25hbWVcIjogXCJ2bV90ZXN0XCIsIFwic2NoZWR1bGVcIjogMTc0NzIyMzg4MC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjAwMiIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gc3RvcHBlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-14T17:32:40",
                "error": 0,
                "schedule_time": 1747223880,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T17:32:40",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747224160,
                "is_resources_free": null
            },
            {
                "id": 10,
                "vm_guid": "657a8168-30ae-11f0-a85c-4af0f2a1282d",
                "uno": 10,
                "vmmid": 1,
                "entity": "snapshot",
                "method": "snapshot_revert",
                "data": "eyJlbnRpdHkiOiAic25hcHNob3QiLCAibWV0aG9kIjogInNuYXBzaG90X3JldmVydCIsICJwYXJhbXMiOiAie1widWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJncm91cF9pZHNcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlY2EyNy02NTBjLTgwNGItMmYwMy1mNzgxYmVmZTk0NWRcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC12bS1uZXctdWktZ2xvYmFsLTMyMTMzMTMyMy1zZWFyY2gtYmFyLXY5LjQuMVwiLCBcInNjaGVkdWxlXCI6IDE3NDcyMjE2MDAuMCwgXCJzbmFwc2hvdF9uYW1lXCI6IFwiU25hcHNob3QtV2VkIE1heSAxNCAxNjo1MjoyOCAyMDI1XCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjIyIiwgImVycm9yIjogIjAiLCAibWVzc2FnZSI6ICJWTSBzbmFwc2hvdCBzdWNjZXNzZnVsbHkgcmV2ZXJ0ZWQifQ==",
                "date": "2025-05-14T17:07:19",
                "error": 0,
                "schedule_time": 1747221600,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T17:07:19",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747222639,
                "is_resources_free": null
            },
            {
                "id": 9,
                "vm_guid": "01ac736e-30b6-11f0-a85c-4af0f2a1282d",
                "uno": 9,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_clone",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2Nsb25lIiwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcImFjdGlvblwiOiBcImNsb25lXCIsIFwidm1fdXVpZFwiOiBcIjQyMGVjYTI3LTY1MGMtODA0Yi0yZjAzLWY3ODFiZWZlOTQ1ZFwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcImJhc2Vfdm1fbmFtZVwiOiBcInRlc3Qtdm0tbmV3LXVpLWdsb2JhbC0zMjEzMzEzMjMtc2VhcmNoLWJhci12OS40LjFcIiwgXCJ2bV9uYW1lXCI6IFwidm1fdGVzdFwiLCBcImFkZGl0aW9uYWxfdm1fbmFtZVwiOiBcInRlc3Qtc2FnYXItY2xvbmVcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJzY2hlZHVsZVwiOiAxNzQ3MjIxODQwLjAsIFwidGFyZ2V0X25hbWVcIjogXCJ2bV90ZXN0XCIsIFwiaXBcIjogXCIxMC4xMC4xMC42XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDQwOTYsIFwibWF4X3JhbVwiOiA0MDk2LCBcInRlbXBsYXRlXCI6IFwiVWJ1bnR1IExpbnV4ICg2NC1iaXQpXCIsIFwidGVtcGxhdGVfbmFtZVwiOiBcIlVidW50dSBMaW51eCAoNjQtYml0KVwiLCBcInZsYW5cIjogNTUwLCBcIm5ldHdvcmtcIjogXCJWTEFONTUwXCIsIFwic3VibmV0XCI6IFwiMjU1LjI1NS4yNTUuMFwiLCBcImdhdGV3YXlcIjogXCIxMC4xMC4xMC4xXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDo3Zjo5YTo5MlwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjdiYjBiZDg3LWRiZGQtNGIwZC05MmM0LWQ3ZmRmNzVkMWEzNFwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiMDY3MGVkNDAtYzk0ZS00MzU4LWFmZDctY2MyYWJiZWYxMjgwXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcIm5ldHdvcmtfaWRcIjogXCI4ZjA5NTM1OS03YzliLTQ0ODgtYjExMy0xNTEzMzIyYTFkNzBcIiwgXCJpcHBvb2xfaWRcIjogXCIyNDJlMDIyNC0zMTg1LTQ5YmMtODkxMS1mOTQzYjZhNTdlOWRcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIiwgXCJ1c2VyX2VtYWlsXCI6IFwiYWRtaW5AZW5saWdodGNsb3VkLmNvbVwiLCBcInByb2plY3RfaWRcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjbG9uZWRfdm1fdXVpZCI6ICI0MjBlZDkyYi05ZTljLWI5OTQtYmNhOS04M2U5NTM3YmQzY2EiLCAiZGF0YWNlbnRlciI6ICJkYXRhY2VudGVyLTIiLCAidm1fcGF0aCI6ICJbSFBFLVZPTDAwMDZdIHZtX3Rlc3Qvdm1fdGVzdC52bXgiLCAidm1fbmFtZSI6ICJ2bV90ZXN0IiwgImhzZ19mbGFnIjogMCwgInZtbV9pZCI6ICIxIiwgInZtX3V1aWQiOiAiNDIwZWQ5MmItOWU5Yy1iOTk0LWJjYTktODNlOTUzN2JkM2NhIiwgInZteF9maWxlbmFtZSI6ICJ2bV90ZXN0LnZteCIsICJjb2RlIjogIjQiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIGNsb25lZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-14T16:54:33",
                "error": 0,
                "schedule_time": 1747221840,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T16:54:33",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747221873,
                "is_resources_free": null
            },
            {
                "id": 8,
                "vm_guid": "657a8168-30ae-11f0-a85c-4af0f2a1282d",
                "uno": 8,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdG9wXCIsIFwidm1fdXVpZFwiOiBcIjQyMGVjYTI3LTY1MGMtODA0Yi0yZjAzLWY3ODFiZWZlOTQ1ZFwiLCBcInZtX25hbWVcIjogXCJ0ZXN0LXZtLW5ldy11aS1nbG9iYWwtMzIxMzMxMzIzLXNlYXJjaC1iYXItdjkuNC4xXCIsIFwic2NoZWR1bGVcIjogMTc0NzIyMTU0MC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjAwMiIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gc3RvcHBlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-14T16:53:28",
                "error": 0,
                "schedule_time": 1747221540,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T16:53:28",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747221808,
                "is_resources_free": null
            },
            {
                "id": 7,
                "vm_guid": "657a8168-30ae-11f0-a85c-4af0f2a1282d",
                "uno": 7,
                "vmmid": 1,
                "entity": "vif",
                "method": "vif_create",
                "data": "eyJlbnRpdHkiOiAidmlmIiwgIm1ldGhvZCI6ICJ2aWZfY3JlYXRlIiwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC12bS1uZXctdWktZ2xvYmFsLTMyMTMzMTMyMy1zZWFyY2gtYmFyLXY5LjQuMVwiLCBcInZtX3V1aWRcIjogXCI0MjBlY2EyNy02NTBjLTgwNGItMmYwMy1mNzgxYmVmZTk0NWRcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjVcIiwgXCJuZXR3b3JrXCI6IFwiVkxBTjU1MFwiLCBcInZsYW5faWRcIjogNTUwLCBcIm1hY19hZGRyXCI6IFwiMDA6MDM6NjA6MWQ6Nzc6NmJcIiwgXCJzY2hlZHVsZVwiOiAxNzQ3MjIxNTQwLjAsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCI0N2Q4NDQyOS02M2VjLTQ4MDMtYTAxNC04YzNmOTBmZGE4ZGNcIiwgXCJpcHBvb2xfaWRcIjogXCIyNDJlMDIyNC0zMTg1LTQ5YmMtODkxMS1mOTQzYjZhNTdlOWRcIiwgXCJuZXR3b3JrX2lkXCI6IFwiOGYwOTUzNTktN2M5Yi00NDg4LWIxMTMtMTUxMzMyMmExZDcwXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjAwOCIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVklGIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkICAifQ==",
                "date": "2025-05-14T16:52:59",
                "error": 0,
                "schedule_time": 1747221540,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T16:52:59",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747221779,
                "is_resources_free": null
            },
            {
                "id": 6,
                "vm_guid": "657a8168-30ae-11f0-a85c-4af0f2a1282d",
                "uno": 6,
                "vmmid": 1,
                "entity": "snapshot",
                "method": "snapshot_create",
                "data": "eyJlbnRpdHkiOiAic25hcHNob3QiLCAibWV0aG9kIjogInNuYXBzaG90X2NyZWF0ZSIsICJwYXJhbXMiOiAie1widWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJncm91cF9pZHNcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcImdpZF9zdHJcIjogXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIiwgXCJ1c2VyXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzOk1hc3RlciBBZG1pblwiLCBcInVybFwiOiBcIjEwLjE0LjIxLjEyMlwiLCBcInZtX3V1aWRcIjogXCI0MjBlY2EyNy02NTBjLTgwNGItMmYwMy1mNzgxYmVmZTk0NWRcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC12bS1uZXctdWktZ2xvYmFsLTMyMTMzMTMyMy1zZWFyY2gtYmFyLXY5LjQuMVwiLCBcInNjaGVkdWxlXCI6IDE3NDcyMjE0ODAuMCwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwiaG9zdF91dWlkXCI6IFwiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzXCIsIFwidXNlcl9lbWFpbFwiOiBcImFkbWluQGVubGlnaHRjbG91ZC5jb21cIiwgXCJwcm9qZWN0X2lkXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJ9IiwgImhvc3RfdXVpZCI6ICI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzMiLCAidm1tX2lkIjogMSwgImFjdGlvbiI6ICJxdWV1ZV91cGRhdGUiLCAic3RhdHVzIjogIkluaXRpYXRlZCJ9",
                "status": "eyJjb2RlIjogIjIxIiwgImVycm9yIjogIjAiLCAibWVzc2FnZSI6ICJTbmFwc2hvdCBoYXMgYmVlbiBzdWNjZXNzZnVsbHkgY3JlYXRlZCJ9",
                "date": "2025-05-14T16:52:28",
                "error": 0,
                "schedule_time": 1747221480,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T16:52:28",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747221748,
                "is_resources_free": null
            },
            {
                "id": 5,
                "vm_guid": "657a8168-30ae-11f0-a85c-4af0f2a1282d",
                "uno": 5,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdGFydFwiLCBcInZtX3V1aWRcIjogXCI0MjBlY2EyNy02NTBjLTgwNGItMmYwMy1mNzgxYmVmZTk0NWRcIiwgXCJ2bV9uYW1lXCI6IFwidGVzdC12bS1uZXctdWktZ2xvYmFsLTMyMTMzMTMyMy1zZWFyY2gtYmFyLXY5LjQuMVwiLCBcInNjaGVkdWxlXCI6IDE3NDcyMjE0ODAuMCwgXCJsb2dpbl9pZFwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImxvZ2luX2Z1bGxuYW1lXCI6IFwiTWFzdGVyIEFkbWluXCIsIFwiZ2lkX3N0clwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwiLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJob3N0X3V1aWRcIjogXCI3MDkxZTBlNS1iNWUyLTQ2NjItYjA5ZS05N2NlNTNmMDg2MzNcIn0iLCAiaG9zdF91dWlkIjogIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzMyIsICJ2bW1faWQiOiAxLCAiYWN0aW9uIjogInF1ZXVlX3VwZGF0ZSIsICJzdGF0dXMiOiAiSW5pdGlhdGVkIn0=",
                "status": "eyJjb2RlIjogIjAwMSIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gc3RhcnRlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-14T16:51:59",
                "error": 0,
                "schedule_time": 1747221480,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T16:51:59",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747221719,
                "is_resources_free": null
            },
            {
                "id": 4,
                "vm_guid": "657a8168-30ae-11f0-a85c-4af0f2a1282d",
                "uno": 4,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_actions",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2FjdGlvbnMiLCAiY2FsbF9mcm9tIjogbnVsbCwgInBhcmFtcyI6ICJ7XCJ1aWRcIjogW1wiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCJdLCBcImdpZFwiOiBbXCJhMmNjNjdjMi1iNGM0LTExZWMtOTZjMS01YTQzN2E1YjdhYWJcIl0sIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJhY3Rpb25cIjogXCJzdG9wXCIsIFwidm1fdXVpZFwiOiBcIjQyMGVjYTI3LTY1MGMtODA0Yi0yZjAzLWY3ODFiZWZlOTQ1ZFwiLCBcInZtX25hbWVcIjogXCJ0ZXN0LXZtLW5ldy11aS1nbG9iYWwtMzIxMzMxMzIzLXNlYXJjaC1iYXItdjkuNC4xXCIsIFwic2NoZWR1bGVcIjogMTc0NzIyMTI0MC4wLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidWlkX3N0clwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJjb2RlIjogIjAwMiIsICJlcnJvciI6ICIwIiwgIm1lc3NhZ2UiOiAiVk0gaGFzIGJlZW4gc3RvcHBlZCBzdWNjZXNzZnVsbHkifQ==",
                "date": "2025-05-14T16:48:38",
                "error": 0,
                "schedule_time": 1747221240,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T16:48:38",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747221518,
                "is_resources_free": null
            },
            {
                "id": 3,
                "vm_guid": "905de3ec-30b4-11f0-a85c-4af0f2a1282d",
                "uno": 3,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJzY2FsaW5nXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwic2NhbGluZ1wiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvY2VudG9zNy42X3BsYWluL2NlbnRvczcuNl9wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiA0LCBcIm1pbl9yYW1cIjogNDA5NiwgXCJtYXhfcmFtXCI6IDgxOTIsIFwicGFzc3dvcmRcIjogXCJzdXBwMHJ0JEVTRFMxMlwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjRcIiwgXCJnYXRld2F5XCI6IFwiMTAuMTAuMTAuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjJmOmUzOjhkXCIsIFwic2NoZWR1bGVcIjogMTc0NzIyMDg4MC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcIndsN3Q5NGEwdWRkdzNcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwidHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiOTg3ZTQxNzQtMTMxOS00ZGVjLTgxZDMtZDljODgyNTkyMTA3XCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCI2NDFjZjg3Yi1lNTAxLTRhN2EtYjYyNC1jZDkwNWY4Nzc2MjNcIiwgXCJkaXNraW9wc1wiOiAxMDI0LCBcImRpc2txb3NfdHlwZVwiOiBcImE5ZmUzOTZjLWRiMDUtMTFlYS1iYTkyLWRhYWVmMjQ4ZDU3ZlwiLCBcInRlbXBsYXRlX25hbWVcIjogXCJDZW50b3M3IHBsYWluXCIsIFwidGVtcGxhdGVcIjogXCJDZW50b3M3IHBsYWluXCIsIFwidGVtcGxhdGVfdXVpZFwiOiBcIjAwN2ZkZmIyLTJkMzYtNDRlZC04ZGU5LWE5ZmY5ZmQyMGE1OFwiLCBcImNvbW1hbmRcIjogXCJOb25lXCIsIFwibWV0YWRhdGFcIjogXCJjZW50b3M3XzY0R3Vlc3RcIiwgXCJndWVzdF9vc19kZXNjXCI6IFwiQ2VudE9TIDcgKDY0LWJpdClcIiwgXCJvc19uYW1lXCI6IFwiQ2VudE9TIDcgKDY0LWJpdClcIiwgXCJ0ZW1wbGF0ZV9zaXplXCI6IDMwNzIwLCBcIm5ldHdvcmtfaWRcIjogXCI4ZjA5NTM1OS03YzliLTQ0ODgtYjExMy0xNTEzMzIyYTFkNzBcIiwgXCJpcHBvb2xfaWRcIjogXCIyNDJlMDIyNC0zMTg1LTQ5YmMtODkxMS1mOTQzYjZhNTdlOWRcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcInNlcnZpY2VfdHlwZVwiOiBudWxsLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGUwMGE5LTdkNmEtNzRlZC1jNjljLTc0MjkwNTFlMmQzZSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T16:44:12",
                "error": 0,
                "schedule_time": 1747220880,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T16:44:12",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747221252,
                "is_resources_free": null
            },
            {
                "id": 2,
                "vm_guid": "41f2009a-30b4-11f0-a85c-4af0f2a1282d",
                "uno": 2,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJ2ZXJ0aWNhbC1zY2FsaW5nXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwidmVydGljYWwtc2NhbGluZ1wiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvY2VudG9zNy42X3BsYWluL2NlbnRvczcuNl9wbGFpbi5vdmZcIiwgXCJ0ZW1wbGF0ZV90eXBlXCI6IFwidm1cIiwgXCJ0ZW1wbGF0ZV9zdWJfdHlwZVwiOiBudWxsLCBcInRlbXBsYXRlX29zX2NhdGVnb3J5XCI6IFwibGludXhcIiwgXCJzcl91dWlkXCI6IFwiNjZjNGExNTUtNTkxY2E0ODctNDVlZC1kMDY3MjZiNmE3NDhcIiwgXCJtaW5fY3B1XCI6IDIsIFwibWF4X2NwdVwiOiAyLCBcIm1pbl9yYW1cIjogNDA5NiwgXCJtYXhfcmFtXCI6IDQwOTYsIFwicGFzc3dvcmRcIjogXCJzdXBwMHJ0JEVTRFMxMlwiLCBcInNzaF9rZXlcIjogXCJcIiwgXCJ2bGFuX2lkXCI6IFwiNTUwXCIsIFwibmV0d29ya1wiOiBcIlZMQU41NTBcIiwgXCJpcFwiOiBcIjEwLjEwLjEwLjNcIiwgXCJnYXRld2F5XCI6IFwiMTAuMTAuMTAuMVwiLCBcInN1Ym5ldFwiOiBcIjI1NS4yNTUuMjU1LjBcIiwgXCJtYWNfYWRkclwiOiBcIjAwOjAzOjYwOjYzOmRiOjVjXCIsIFwic2NoZWR1bGVcIjogMTc0NzIyMDc2MC4wLCBcInZtX3RhZ1wiOiBcIlwiLCBcIlJFUVVFU1RJRFwiOiBcImU4YWFqbTJhZm1jZmVcIiwgXCJyZWNpcGVfbmFtZVwiOiBcIlwiLCBcInJlY2lwZV9kYXRhXCI6IFwiXCIsIFwibG9naW5faWRcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJsb2dpbl9mdWxsbmFtZVwiOiBcIk1hc3RlciBBZG1pblwiLCBcInB2XCI6IFwidHJ1ZVwiLCBcInF1b3RhX3Jlc2VydmF0aW9uX2lkXCI6IFwiMDhjZDVmZWQtYWZjZC00MWM1LTg0NjEtZWZkMjM3MzhmNTBmXCIsIFwiaXBfcmVzZXJ2YXRpb25faWRcIjogXCI3NDUyNTdkMi01ZGIwLTQ5NDctOTEzMC01YWY1YjBiODg5OGFcIiwgXCJkaXNraW9wc1wiOiAxMDI0LCBcImRpc2txb3NfdHlwZVwiOiBcImE5ZmUzOTZjLWRiMDUtMTFlYS1iYTkyLWRhYWVmMjQ4ZDU3ZlwiLCBcInRlbXBsYXRlX25hbWVcIjogXCJDZW50b3M3IHBsYWluXCIsIFwidGVtcGxhdGVcIjogXCJDZW50b3M3IHBsYWluXCIsIFwidGVtcGxhdGVfdXVpZFwiOiBcIjAwN2ZkZmIyLTJkMzYtNDRlZC04ZGU5LWE5ZmY5ZmQyMGE1OFwiLCBcImNvbW1hbmRcIjogXCJOb25lXCIsIFwibWV0YWRhdGFcIjogXCJjZW50b3M3XzY0R3Vlc3RcIiwgXCJndWVzdF9vc19kZXNjXCI6IFwiQ2VudE9TIDcgKDY0LWJpdClcIiwgXCJvc19uYW1lXCI6IFwiQ2VudE9TIDcgKDY0LWJpdClcIiwgXCJ0ZW1wbGF0ZV9zaXplXCI6IDMwNzIwLCBcIm5ldHdvcmtfaWRcIjogXCI4ZjA5NTM1OS03YzliLTQ0ODgtYjExMy0xNTEzMzIyYTFkNzBcIiwgXCJpcHBvb2xfaWRcIjogXCIyNDJlMDIyNC0zMTg1LTQ5YmMtODkxMS1mOTQzYjZhNTdlOWRcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcInNlcnZpY2VfdHlwZVwiOiBudWxsLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGVjMTA1LTk0ZDktMDM5OC0yZTZmLTlhYjczYTM2YzBmNSIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T16:42:00",
                "error": 0,
                "schedule_time": 1747220760,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T16:42:00",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747221120,
                "is_resources_free": null
            },
            {
                "id": 1,
                "vm_guid": "657a8168-30ae-11f0-a85c-4af0f2a1282d",
                "uno": 1,
                "vmmid": 1,
                "entity": "vm",
                "method": "vm_create",
                "data": "eyJlbnRpdHkiOiAidm0iLCAibWV0aG9kIjogInZtX2NyZWF0ZSIsICJjYWxsX2Zyb20iOiBudWxsLCAicGFyYW1zIjogIntcInZtbV9pZFwiOiAxLCBcImhvc3RfdXVpZFwiOiBcIjcwOTFlMGU1LWI1ZTItNDY2Mi1iMDllLTk3Y2U1M2YwODYzM1wiLCBcInZtX25hbWVcIjogXCJ0ZXN0LXZtLW5ldy11aS1nbG9iYWwtMzIxMzMxMzIzLXNlYXJjaC1iYXItdjkuNC4xXCIsIFwiYWRkaXRpb25hbF92bV9uYW1lXCI6IFwidGVzdC12bS1uZXctdWktZ2xvYmFsLTMyMTMzMTMyMy1zZWFyY2gtYmFyLXY5LjQuMVwiLCBcInByb2plY3RfbmFtZVwiOiBcIkFkbWluXCIsIFwidWlkXCI6IFtcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwM1wiXSwgXCJnaWRcIjogW1wiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCJdLCBcInVpZF9zdHJcIjogXCI3MTE3YTQ5OC00MWMzLTExZWEtOWU5YS0wMjQyYWMxMTAwMDNcIiwgXCJnaWRfc3RyXCI6IFwiYTJjYzY3YzItYjRjNC0xMWVjLTk2YzEtNWE0MzdhNWI3YWFiXCIsIFwidXNlclwiOiBcIjcxMTdhNDk4LTQxYzMtMTFlYS05ZTlhLTAyNDJhYzExMDAwMzpNYXN0ZXIgQWRtaW5cIiwgXCJ1cmxcIjogXCIxMC4xNC4yMS4xMjJcIiwgXCJkb3dubG9hZF91cmxcIjogXCJodHRwOi8vMTAuMTQuMjEuMTAzL3RlbXBsYXRlcy92bXdhcmUvdWJ1bnR1MTgtcGxhaW4vdWJ1bnR1MTgtcGxhaW4ub3ZmXCIsIFwidGVtcGxhdGVfdHlwZVwiOiBcInZtXCIsIFwidGVtcGxhdGVfc3ViX3R5cGVcIjogbnVsbCwgXCJ0ZW1wbGF0ZV9vc19jYXRlZ29yeVwiOiBcImxpbnV4XCIsIFwic3JfdXVpZFwiOiBcIjY2YzRhMTU1LTU5MWNhNDg3LTQ1ZWQtZDA2NzI2YjZhNzQ4XCIsIFwibWluX2NwdVwiOiAyLCBcIm1heF9jcHVcIjogMiwgXCJtaW5fcmFtXCI6IDQwOTYsIFwibWF4X3JhbVwiOiA0MDk2LCBcInBhc3N3b3JkXCI6IFwic3VwcDBydCRFU0RTMTJcIiwgXCJzc2hfa2V5XCI6IFwiXCIsIFwidmxhbl9pZFwiOiBcIjU1MFwiLCBcIm5ldHdvcmtcIjogXCJWTEFONTUwXCIsIFwiaXBcIjogXCIxMC4xMC4xMC4yXCIsIFwiZ2F0ZXdheVwiOiBcIjEwLjEwLjEwLjFcIiwgXCJzdWJuZXRcIjogXCIyNTUuMjU1LjI1NS4wXCIsIFwibWFjX2FkZHJcIjogXCIwMDowMzo2MDpmYTo3ZjpkMlwiLCBcInNjaGVkdWxlXCI6IDE3NDcyMTc5NDAuMCwgXCJ2bV90YWdcIjogXCJcIiwgXCJSRVFVRVNUSURcIjogXCJ4dXR5NDdlOXNuOGF2XCIsIFwicmVjaXBlX25hbWVcIjogXCJcIiwgXCJyZWNpcGVfZGF0YVwiOiBcIlwiLCBcImxvZ2luX2lkXCI6IFwiNzExN2E0OTgtNDFjMy0xMWVhLTllOWEtMDI0MmFjMTEwMDAzXCIsIFwibG9naW5fZnVsbG5hbWVcIjogXCJNYXN0ZXIgQWRtaW5cIiwgXCJwdlwiOiBcInRydWVcIiwgXCJxdW90YV9yZXNlcnZhdGlvbl9pZFwiOiBcIjU3NWQxNTZhLWE3N2EtNDU1ZS04ZWMxLTk1N2ZhOTRmNGFjOFwiLCBcImlwX3Jlc2VydmF0aW9uX2lkXCI6IFwiYWU0NDBiNWEtMTJkZS00Y2MwLTliZjUtZWQxMmEyYWIxMmI1XCIsIFwiZGlza2lvcHNcIjogMTAyNCwgXCJkaXNrcW9zX3R5cGVcIjogXCJhOWZlMzk2Yy1kYjA1LTExZWEtYmE5Mi1kYWFlZjI0OGQ1N2ZcIiwgXCJ0ZW1wbGF0ZV9uYW1lXCI6IFwiVWJ1bnR1MTggcGxhaW5cIiwgXCJ0ZW1wbGF0ZVwiOiBcIlVidW50dTE4IHBsYWluXCIsIFwidGVtcGxhdGVfdXVpZFwiOiBcIjgzMDNjMDQ4LTdjMGQtNGJlZC1hMzU4LWM0Y2RiMjM1NzI2OFwiLCBcImNvbW1hbmRcIjogXCJOb25lXCIsIFwibWV0YWRhdGFcIjogXCJ1YnVudHU2NEd1ZXN0XCIsIFwiZ3Vlc3Rfb3NfZGVzY1wiOiBcIlVidW50dSBMaW51eCAoNjQgYml0KVwiLCBcIm9zX25hbWVcIjogXCJVYnVudHUgTGludXggKDY0IGJpdClcIiwgXCJ0ZW1wbGF0ZV9zaXplXCI6IDMwNzIwLCBcIm5ldHdvcmtfaWRcIjogXCI4ZjA5NTM1OS03YzliLTQ0ODgtYjExMy0xNTEzMzIyYTFkNzBcIiwgXCJpcHBvb2xfaWRcIjogXCIyNDJlMDIyNC0zMTg1LTQ5YmMtODkxMS1mOTQzYjZhNTdlOWRcIiwgXCJyZXF1ZXN0X2lwXCI6IFwiVU5LTk9XTlwiLCBcInNlcnZpY2VfdHlwZVwiOiBudWxsLCBcInVzZXJfZW1haWxcIjogXCJhZG1pbkBlbmxpZ2h0Y2xvdWQuY29tXCIsIFwicHJvamVjdF9pZFwiOiBcImEyY2M2N2MyLWI0YzQtMTFlYy05NmMxLTVhNDM3YTViN2FhYlwifSIsICJob3N0X3V1aWQiOiAiNzA5MWUwZTUtYjVlMi00NjYyLWIwOWUtOTdjZTUzZjA4NjMzIiwgInZtbV9pZCI6IDEsICJhY3Rpb24iOiAicXVldWVfdXBkYXRlIiwgInN0YXR1cyI6ICJJbml0aWF0ZWQifQ==",
                "status": "eyJ2bV91dWlkIjogIjQyMGVjYTI3LTY1MGMtODA0Yi0yZjAzLWY3ODFiZWZlOTQ1ZCIsICJkaXNrX2RldmljZSI6ICIwIiwgImRpc2tfbmFtZSI6ICJIYXJkIGRpc2sgMSIsICJjb2RlIjogIjYiLCAiZXJyb3IiOiAiMCIsICJtZXNzYWdlIjogIlZNIGhhcyBiZWVuIHN1Y2Nlc3NmdWxseSBjcmVhdGVkIn0=",
                "date": "2025-05-14T16:00:39",
                "error": 0,
                "schedule_time": 1747217940,
                "schedule_status": "y",
                "uid": "['7117a498-41c3-11ea-9e9a-0242ac110003']",
                "gid": "['a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab']",
                "hsg_uno": null,
                "last_updated": "2025-05-14T16:00:40",
                "ip": "10.10.21.70:30154",
                "name": "Default_POD",
                "sort_creation_time": 1747218639,
                "is_resources_free": null
            }
        ],
        "total_count": 82,
        "count": 82
    }
    

### Get Queue FiltersÂ¶

**Method: GET**

> 
>     cloud_service_url/queue_filters?filter_type=entity_actions&entity_id=4
>     
> 
> **Query Params**

Param | value  
---|---  
filter_type | entity_actions  
entity_id | 4  
  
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
        "message": "Filter values get successfully",
        "data": [
            {
                "id": 35,
                "entity_id": 4,
                "name": "add",
                "display_name": "Add",
                "cgi_name": "",
                "is_active": "yes",
                "date": "2016-10-13T11:45:30"
            },
            {
                "id": 36,
                "entity_id": 4,
                "name": "edit",
                "display_name": "Edit",
                "cgi_name": "",
                "is_active": "yes",
                "date": "2016-10-13T11:45:30"
            },
            {
                "id": 37,
                "entity_id": 4,
                "name": "delete",
                "display_name": "Delete",
                "cgi_name": "",
                "is_active": "yes",
                "date": "2016-10-13T11:45:30"
            }
        ]
    }
    

### Get Recipe listÂ¶

**Method: GET**

> 
>     cloud_service_url/recipes
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
user_id | 1 | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Recipes get successfully",
        "data": [
            {
                "id": 1,
                "name": "Test",
                "content": "asdasd",
                "user_id": null,
                "project_id": null,
                "status": "y",
                "is_default": "y",
                "access": "yes",
                "date": "2022-09-22T15:26:54",
                "last_updated": "2022-09-22T17:52:22"
            }
        ]
    }
    

### Update Recipe detailsÂ¶

**Method: PUT**

> 
>     cloud_service_url/recipes/edit?recipe_id=2
>     
> 
> **Query Params**

Param | value  
---|---  
recipe_id | 2  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Recipe details get successfully",
        "data": {
            "id": 2,
            "name": "Test",
            "content": "This is test recepie 5",
            "user_id": null,
            "project_id": null,
            "status": "y",
            "is_default": "y",
            "access": "yes",
            "date": "2023-07-04T11:45:16",
            "last_updated": "2023-07-04T11:45:16"
        }
    }
    

### Create RecipeÂ¶

**Method: POST**

> 
>     cloud_service_url/recipes/store
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | Test1 | text  
user_id | 1 | text  
content | This is test recepie 5 | text  
access | yes | default  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Recipe added successfully.",
        "data": {
            "new_recipe_id": 3
        }
    }
    

### Delete RecipeÂ¶

**Method: DELETE**

> 
>     cloud_service_url/recipes/delete
>     
> 
> **Query Params**

Param | value  
---|---  
recipe_id | 3  
user_id | 5  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Recipe deleted successfully."
    }
    

### Get VM DisksÂ¶

**Method: GET**

> 
>     cloud_service_url/report/vmdisk?limit=5&offset=0
>     
> 
> **Query Params**

Param | value  
---|---  
limit | 5  
offset | 0  
search_text | e7e8112a-d6fc-11ef-99aa-8a0408c15342  
  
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
        "message": "",
        "data": [
            {
                "vm_guid": "49d02a5e-a36b-11f0-bb70-feb90b612b6a",
                "vm_uuid": "420ea7e7-e9bf-1692-e31f-5f287397c759",
                "vmm_id": 1,
                "vm_name": "tet008",
                "additional_vm_name": "",
                "compute_type": "vmware"
            },
            {
                "vm_guid": "c0d3dbad-9de7-11f0-ba9a-26cad473f383",
                "vm_uuid": "420ea825-d39b-fe50-445e-8125bfe31e0a",
                "vmm_id": 1,
                "vm_name": "app-vm",
                "additional_vm_name": null,
                "compute_type": "vmware",
                "disk_data": [
                    {
                        "id": 1869,
                        "disk_device": 0,
                        "disk_name": "Hard disk 1",
                        "diskiops": 50000,
                        "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                        "disk_size": 30,
                        "disk_uuid": "6000C29c-e08a-ea2a-76bd-40d883356b90",
                        "iops_class": "Fixed",
                        "encrypted": "no"
                    }
                ]
            },
            {
                "vm_guid": "df9c0c96-9de2-11f0-ba9a-26cad473f383",
                "vm_uuid": "420eb392-aeb3-7ebe-cac2-377232754080",
                "vmm_id": 1,
                "vm_name": "LAG_TESTING",
                "additional_vm_name": null,
                "compute_type": "vmware",
                "disk_data": [
                    {
                        "id": 1868,
                        "disk_device": 0,
                        "disk_name": "Hard disk 1",
                        "diskiops": -1,
                        "sr_uuid": "68c90762-799c54c9-8d11-d06726b6a748",
                        "disk_size": 20,
                        "disk_uuid": "6000C291-8fe3-ae8a-0d2e-486992dc7b47",
                        "iops_class": "Unlimited",
                        "encrypted": "no"
                    }
                ]
            },
            {
                "vm_guid": "565fb654-99ed-11f0-ba9a-26cad473f383",
                "vm_uuid": "420ee2a4-86f7-7845-c8ed-fbdf3ec6dec7",
                "vmm_id": 1,
                "vm_name": "SSHKey-Check-Old-UI_hsg_clone_75067",
                "additional_vm_name": null,
                "compute_type": "vmware",
                "disk_data": [
                    {
                        "id": 1866,
                        "disk_device": 0,
                        "disk_name": "Hard disk 1",
                        "diskiops": 50000,
                        "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                        "disk_size": 30,
                        "disk_uuid": "6000C297-388d-1bb1-299a-755272abdcb4",
                        "iops_class": "Fixed",
                        "encrypted": "no"
                    }
                ]
            },
            {
                "vm_guid": "a738a744-99ec-11f0-ba9a-26cad473f383",
                "vm_uuid": "420ebaed-9b95-b401-9b10-938c1ba2dfcd",
                "vmm_id": 1,
                "vm_name": "PU_clone_Clone1",
                "additional_vm_name": null,
                "compute_type": "vmware",
                "disk_data": [
                    {
                        "id": 1867,
                        "disk_device": 1,
                        "disk_name": "Hard disk 2",
                        "diskiops": 25,
                        "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                        "disk_size": 5,
                        "disk_uuid": "6000C293-a2b4-3087-1656-df9ff09c28e7",
                        "iops_class": "Platinum",
                        "encrypted": "no"
                    },
                    {
                        "id": 1863,
                        "disk_device": 0,
                        "disk_name": "Hard disk 1",
                        "diskiops": 50000,
                        "sr_uuid": "66c4a155-591ca487-45ed-d06726b6a748",
                        "disk_size": 30,
                        "disk_uuid": "6000C29f-e575-146d-75ea-5e418d923ce0",
                        "iops_class": "Fixed",
                        "encrypted": "yes"
                    }
                ]
            }
        ],
        "total_count": 1610,
        "count": 5
    }
    

### Get List of SVMÂ¶

**Method: GET**

> 
>     cloud_service_url/svm
>     
> 
> **Body (** raw**)**
    
    
    

**Query Params**

Param | value  
---|---  
from_date | 2024-07-11 15:44:19  
to_date | 2024-07-11 15:44:19  
region_id | 0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c  
vmm_id |   
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SVM data retrieved successfully.",
        "data": [
            {
                "id": "7d91da48-a6ed-49c8-9ee3-b258e1687c6c",
                "pod": "Default_POD",
                "name": "SVM Example2",
                "url": "http://example2.com",
                "username": "example_user",
                "password": "secure_password",
                "error": "n",
                "msg": "No errors encountered.",
                "status": "active",
                "created_at": "2024-08-22T09:32:22",
                "updated_at": "2024-08-22T09:32:22"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SVM data retrieved successfully.",
        "data": [
            {
                "id": "5886716c-8625-4fc5-aca9-fe49859fbf13",
                "pod_id": "1",
                "pod": "Default_POD",
                "name": "SVM 112",
                "url": "https://10.10.21.125",
                "username": "admin",
                "password": "VjFod1QxWXlVWGxVYTFaU1ltMTRjbFZVUmt0U01WcFZVV3hPVjFGVU1Eaz0=",
                "error": "n",
                "msg": "NA",
                "status": "active",
                "created_at": "2024-08-23T11:47:43",
                "updated_at": "2024-08-23T17:50:42"
            }
        ]
    }
    

### Get SVMÂ¶

**Method: GET**

> 
>     cloud_service_url/svm?vmm_id=1
>     
> 
> **Body (** raw**)**
    
    
    

**Query Params**

Param | value  
---|---  
from_date | 2024-07-11 15:44:19  
to_date | 2024-07-11 15:44:19  
vmm_id | 1  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SVM data retrieved successfully.",
        "data": [
            {
                "id": "7d91da48-a6ed-49c8-9ee3-b258e1687c6c",
                "pod": "Default_POD",
                "name": "SVM Example2",
                "url": "http://example2.com",
                "username": "example_user",
                "password": "secure_password",
                "error": "n",
                "msg": "No errors encountered.",
                "status": "active",
                "created_at": "2024-08-22T09:32:22",
                "updated_at": "2024-08-22T09:32:22"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SVM data retrieved successfully",
        "data": [
            {
                "id": "549eb3bf-2fa6-4c61-88e8-9500e5f740dc",
                "pod_id": "1",
                "pod": "Default_POD",
                "name": "SVM1",
                "url": "https://10.10.21.139",
                "username": "admin",
                "password": "c3VwcDBydCRFU0RT",
                "error": "n",
                "msg": "No errors encountered.",
                "status": "active",
                "created_at": "2025-05-29T15:02:43",
                "updated_at": "2025-05-29T15:02:43"
            }
        ]
    }
    

### Create SVMÂ¶

**Method: POST**

> 
>     cloud_service_url/svm
>     
> 
> **Body (** raw**)**
    
    
    {
        "pod": "1",
        "name": "SVM1",
        "url": "https://10.10.21.139",
        "username": "admin",
        "password": "supp0rt$ESDS",
        "error": "n",       // Default value is 'n', but you can also test with 'y'
        "msg": "No errors encountered.",
        "status": "active"  // Default value is 'active', but you can also test with 'inactive'
    }
    

**Query Params**

Param | value  
---|---  
from_date | 2024-07-11 15:44:19  
to_date | 2024-07-11 15:44:19  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SVM entry created successfully.",
        "data": {
            "id": "df5da8b7-a2ea-4b00-b7dc-f3f75b5a42d0",
            "pod": "Default_POD",
            "name": "SVM Example2",
            "url": "http://example2.com",
            "username": "example_user",
            "password": "secure_password",
            "error": "n",
            "msg": "No errors encountered.",
            "status": "active",
            "created_at": "2024-08-22T09:13:08.067",
            "updated_at": "2024-08-22T09:13:08.067"
        }
    }
    

### Update SVMÂ¶

**Method: PUT**

> 
>     cloud_service_url/svm/5886716c-8625-4fc5-aca9-fe49859fbf13
>     
> 
> **Body (** raw**)**
    
    
    {
        "pod": "1",
        "name": "SVM 11",
        "url": "https://10.10.21.125",
        //"username": "example_user",
        "password": "supp0rt$ESDS",
        //"error": "n",       // Default value is 'n', but you can also test with 'y'
        //"msg": "No errors encountered.",
        "status": "active"  // Default value is 'active', but you can also test with 'inactive'
    }
    

**Query Params**

Param | value  
---|---  
from_date | 2024-07-11 15:44:19  
to_date | 2024-07-11 15:44:19  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SVM entry updated successfully.",
        "data": {
            "id": "6b77700e-9ba4-4e14-ab53-23d05bef2d91",
            "pod": "Default_POD",
            "name": "SVM Example1",
            "url": "http://example1.com",
            "password": "secure_password",
            "status": "active",
            "updated_at": "2024-08-22T09:12:36.487"
        }
    }
    

### Delete SVMÂ¶

**Method: DELETE**

> 
>     cloud_service_url/svm/063d9378b0314d2eb31c802256081a85
>     
> 
> **Body (** raw**)**
    
    
    

**Query Params**

Param | value  
---|---  
from_date | 2024-07-11 15:44:19  
to_date | 2024-07-11 15:44:19  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "SVM entry deleted successfully."
    }
    

### Get Templates SyncÂ¶

**Method: GET**

> 
>     cloud_service_url/templates/sync?url=https://10.10.21.122
>     
> 
> **Query Params**

Param | value  
---|---  
url | https://10.10.21.122  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
### Create Templates SyncÂ¶

Templates sync Store

**Method: POST**

> 
>     cloud_service_url/templates/sync
>     
> 
> **Body (** raw**)**
    
    
    {"template_uuids":["f1e366ce-74e6-4664-a69f-838bf383026c"], "url":"https://10.10.22.65:9440"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Delete Templates SyncÂ¶

**Method: DELETE**

> 
>     cloud_service_url/templates/sync
>     
> 
> **Body (** raw**)**
    
    
    {"template_uuids":["f1e366ce-74e6-4664-a69f-838bf383026c"]}
    

**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
### Get VIFÂ¶

**Method: GET**

> 
>     cloud_service_url/vif?vm_guid=10a23eea-3ad0-11f0-a85c-4af0f2a1282d
>     
> 
> **Query Params**

Param | value  
---|---  
vm_guid | 10a23eea-3ad0-11f0-a85c-4af0f2a1282d  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Get VIF data successfully.",
        "data": [
            {
                "device": 4000,
                "mac_addr": "00:03:60:8a:44:8e",
                "name_label": "VLAN300",
                "ip": [
                    "101.101.101.5"
                ],
                "ipv6": [],
                "limit": "unlimited",
                "url": "10.10.21.122"
            }
        ]
    }
    

### Get VM DetailsÂ¶

**Method: GET**

> 
>     cloud_service_url/vms/49d02a5e-a36b-11f0-bb70-feb90b612b6a?vm_project_user=True
>     
> 
> **Query Params**

Param | value  
---|---  
vm_project_user | True  
  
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
        "message": "VM details fetch successfully",
        "data": {
            "vm_guid": "32034511-23f8-11f0-b316-fe6d91d96969",
            "vm_uuid": "42168856-fd5a-b1b8-ffae-91f04b13d259",
            "host_id": "eaa6eab7-4de1-4297-b4a5-39616cec8790",
            "host_uuid": "eaa6eab7-4de1-4297-b4a5-39616cec8790",
            "vmm_id": 1,
            "vm_name": "demo-vm2_VM2",
            "additional_vm_name": "test-vm",
            "gid": "4,",
            "uid": "4,",
            "vm_group": "System",
            "vm_user": "System",
            "type": "VM",
            "is_suspend": "No",
            "is_deleted": "No",
            "creation_time": "Mon Apr 28 11:43:41 2025",
            "storage": "6598a810-8b039169-c208-ecf4bbe73828",
            "template": "Red Hat Enterprise Linux 7 (64-bit)",
            "min_cpu": 2,
            "max_cpu": 2,
            "min_ram": 4096,
            "max_ram": 4096,
            "cpu_used": "0",
            "cpu_allocated": "2",
            "cpu_usage_perc": null,
            "memory_used": "951.99",
            "memory_allocated": "4096",
            "guest_memory_used": null,
            "bandwidth": "-",
            "compute_status": "active",
            "compute_type": "vmware",
            "compute_name": "VMware133",
            "os_type": "",
            "power_state": "Running",
            "primary_ip": "10.10.10.6",
            "disk_size": 30720,
            "vmm_status": "active",
            "url": "10.10.21.133",
            "uptime": "102800",
            "total_uptime": "8.59458e+06",
            "monthly_uptime": "0425_8594580",
            "hsg_uuid": "",
            "is_hsg_vm": "No",
            "is_base_vm": "No",
            "vm_ip": "10.10.10.6",
            "vlan": null,
            "subnet": "255.255.252.0",
            "gateway": "10.10.10.1",
            "ipv4s": "10.10.10.6",
            "ipv6s": "fe80::203:60ff:feb2:10ef",
            "vm_vlanid": "VLAN425",
            "hostname": "demo-vm2_vm2",
            "status": "active",
            "datacenter": "",
            "vm_path": "[datastore1 (4)] demo-vm2_VM2/demo-vm2_VM2.vmx",
            "template_uuid": "761e467b-d6a7-4298-a8d8-f7c90cc488f1",
            "template_size": "",
            "sort_creation_time": 1745820821,
            "tools_installed": "Yes",
            "tools_version": "11269",
            "vmm_name": "Default_POD",
            "vmm_ip": "10.10.24.57:30154",
            "project_id": "6c62d34e-20d3-11f0-8dff-6e97eb01d3a5",
            "resource_update_time": null,
            "last_updated": "2025-04-29T16:20:41",
            "deletion_date": null,
            "snapshot_count": "0",
            "vmencrypted": "no",
            "enc_policy": "no"
        }
    }
    

### Get VM FiltersÂ¶

**Method: GET**

> 
>     cloud_service_url/vm_filters?table=vm_details&enum_field=power_state
>     
> 
> **Query Params**

Param | value  
---|---  
table | vm_details  
enum_field | power_state  
  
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
        "message": "Filter values get successfully",
        "data": [
            "Running",
            "Halted",
            "Paused"
        ]
    }
    

### Get VM ListÂ¶

URL: cloud_service_url/projects/{project_id}/vms?offset=0&limit=10 Type: GET

**Method: GET**

> 
>     cloud_service_url/projects/a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab/vms?offset=0&limit=10
>     
> 
> **Query Params**

Param | value  
---|---  
offset | 0  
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
        "method": "GET",
        "message": "VMs retrieved successfully",
        "data": [
            {
                "vm_guid": "e4e29ed6-3bb9-11f0-a85c-4af0f2a1282d",
                "vm_name": "test-123"
            },
            {
                "vm_guid": "110fbb0f-3b99-11f0-a85c-4af0f2a1282d",
                "vm_name": "clone_VM_65667777878787787887787878787887777777777777777777777777"
            },
            {
                "vm_guid": "7d34a3da-3ad5-11f0-a85c-4af0f2a1282d",
                "vm_name": "65667777878787787887787878787887777777777777777777777777"
            },
            {
                "vm_guid": "d3591e4c-3ac6-11f0-a85c-4af0f2a1282d",
                "vm_name": "sr_vm_vmware_hsg_clone_51827"
            },
            {
                "vm_guid": "d4686d5b-3ac6-11f0-a85c-4af0f2a1282d",
                "vm_name": "sr_vm_vmware_hsg_clone_47484"
            },
            {
                "vm_guid": "c54494d9-3aba-11f0-a85c-4af0f2a1282d",
                "vm_name": "3-tier-db-vm"
            },
            {
                "vm_guid": "15b43704-3ab7-11f0-a85c-4af0f2a1282d",
                "vm_name": "sdn-db-server-vm"
            },
            {
                "vm_guid": "35e87583-3ab6-11f0-a85c-4af0f2a1282d",
                "vm_name": "tets-vm-ms-pa_hsg_clone_74627"
            },
            {
                "vm_guid": "bec57163-36f0-11f0-a85c-4af0f2a1282d",
                "vm_name": "Demo-VM"
            },
            {
                "vm_guid": "b581bbb9-3614-11f0-a85c-4af0f2a1282d",
                "vm_name": "TestMultiFail2-1"
            }
        ],
        "total_count": 38,
        "count": 10
    }
    

### Get VM SnapshotsÂ¶

**Method: GET**

> 
>     cloud_service_url/vm_snapshot/3e6915f1-3b95-11f0-a85c-4af0f2a1282d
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
        "message": "VM snapshot list fetch successfully",
        "data": [
            {
                "snapshot_name": "Snapshot-Wed May 28 14:30:16 2025",
                "snapshot_time": "2025-05-28 14:28:48"
            }
        ]
    }
    

### Delete Free up Quota and IP resources from Queue listÂ¶

**Method: DELETE**

> 
>     cloud_service_url/freeupresources/2
>     
> 
> **ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Quota reservation data does not exist. Requested ip reservation does not exists."
    }
    

### Get Project VM Deletion ConfigurationÂ¶

**Method: GET**

> 
>     cloud_service_url/project_vm_deletion_configuration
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
        "message": "Projects VM deletion configuration fetched successfully.",
        "data": [
            {
                "project_id": "f45704f9-7033-11ef-b3da-6e7f988401d5",
                "deletion_interval": 10,
                "status": "y",
                "last_updated": "2025-05-28T18:53:57",
                "date": "2025-05-26T16:38:18"
            }
        ]
    }
    

### Create Update Project VM Deletion ConfigurationÂ¶

**Method: POST**

> 
>     cloud_service_url/project_vm_deletion_configuration
>     
> 
> **Body (** raw**)**
    
    
    {"project_id":["f45704f9-7033-11ef-b3da-6e7f988401d5"],"deletion_interval":"10"}
    

**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Project VM deletion interval configuration updated successfully."
    }
    

### Get VM BackupsÂ¶

**Method: GET**

> 
>     cloud_service_url/vmbackups
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
vmm_id | 2 | text  
vm_name | dfghjnk_Clone1 | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
### Get VMMÂ¶

**Method: GET**

> 
>     cloud_service_url/vmm?region_id=0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c
>     
> 
> **Query Params**

Param | value  
---|---  
region_id | 0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "vmms get successfully",
        "data": [
            {
                "id": 1,
                "ip": "10.10.23.35:30154",
                "name": "Default_POD",
                "is_default": "no",
                "is_sdn_enabled": "no",
                "region_id": "0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c",
                "status": "active",
                "date": "2023-07-04T04:21:12",
                "sdn_controller": null,
                "date_modified": "2023-07-04T04:21:12"
            }
        ]
    }
    

### Get Cloud SettingÂ¶

**Method: GET**

> 
>     cloud_service_url/systemsetting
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
        "message": "Cloud settings fetch successfully",
        "data": [
            {
                "setting_id": 2,
                "configuration": {
                    "default_vm_monitoring": "yes",
                    "default_advisors_days": "30"
                },
                "status": "y",
                "type": "cloud_setting"
            }
        ]
    }
    

### Configure Cloud SettingÂ¶

**Method: POST**

> 
>     cloud_service_url/systemsetting
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
configuration | {"vm_create_mail_send": "no", "default_vm_monitoring": "yes", "default_advisors_days": "60"} | text  
type | cloud_setting | text  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Cloud setting updated successfully."
    }
    

### Create VMMÂ¶

**Method: POST**

> 
>     cloud_service_url/vmm
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | test | text  
ip | 10.10.22.61:30154 | text  
status | active | text  
region_id | 0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c | text  
vmm_tag | [] | text  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "POD added successfully",
        "data": {
            "id": 3
        }
    }
    

### Update VMMÂ¶

**Method: PUT**

> 
>     cloud_service_url/vmm/1
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
name | test-update | text  
ip | 10.10.22.78:30154 | text  
status | active | text  
region_id | 0afbcbf1-d1e9-11ec-81fa-3aa2f4344e9c | text  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "POD updated successfully",
        "data": {
            "id": "1"
        }
    }
    

### Delete VMMÂ¶

**Method: DELETE**

> 
>     cloud_service_url/vmm?id=3
>     
> 
> **Query Params**

Param | value  
---|---  
id | 3  
  
**ð Authentication bearer**

Param | value | Type  
---|---|---  
token | {{PAT360}} | string  
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "VMM deleted successfully",
        "data": "3"
    }
    

### Get Configuration VM SettingÂ¶

**Method: GET**

> 
>     cloud_service_url/vmsetting/configrel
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
        "message": "VM setting get successfully",
        "data": [
            {
                "id": "1be35782-9b39-4abd-a927-7d4dc2727746",
                "config_id": "b70f10c4-8191-4c19-bdfe-cb7eee6dd359",
                "action": "Create Vm"
            },
            {
                "id": "b4457e0c-d838-48f6-a5c3-9d365ee390d1",
                "config_id": "1d22c19f-d565-4a2e-8200-e0bc3989b95a",
                "action": "vm_create"
            },
            {
                "id": "b551e1a0-b592-430c-b39c-76b0625aed3b",
                "config_id": "0fbe0c16-80b5-4a8e-bc26-2c36be205afe",
                "action": "Create Vm"
            },
            {
                "id": "d5573c5c-19cc-4b37-9200-a2f048311ea8",
                "config_id": "a330c880-f003-433c-a9b6-de89c7668c2d",
                "action": "vm_create"
            }
        ]
    }
    

### Get Configuration SettingÂ¶

**Method: GET**

> 
>     cloud_service_url/vmsetting/config
>     
> 
> **Query Params**

Param | value  
---|---  
id | ee66191d-dc53-4d5a-8f91-98eca19130b5  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Config get successfully",
        "data": [
            {
                "id": "4e516b95-6123-4d6c-a75e-849751fbf7ca",
                "project_id": "a2d8ca85-b4c4-11ec-96c1-5a437a5b7aab",
                "category": "VM",
                "options": {
                    "mail_sent": "n",
                    "mail_to_owner": "y",
                    "mail_to_user": "n",
                    "other_mail": "",
                    "endpoint_id": ""
                },
                "status": "y",
                "last_updated": "2023-05-11T04:02:07Z",
                "date": "2023-05-11T04:02:07Z",
                "action": "vm_create"
            },
            {
                "id": "6d081c76-429d-4d3c-af52-ec2f492cdbf2",
                "project_id": "79470684-e32e-11ed-8c90-ea4623ec4c44",
                "category": "VM",
                "options": {
                    "mail_sent": "y",
                    "mail_to_owner": "y",
                    "mail_to_user": "y",
                    "other_mail": "demo@gmail.com",
                    "endpoint_id": "6174d3a3-38be-48a1-a748-e28cbe29c9cd"
                },
                "status": "y",
                "last_updated": "2023-05-11T05:54:05Z",
                "date": "2023-05-11T05:54:05Z",
                "action": "vm_create"
            },
            {
                "id": "7935320a-f0c0-42ca-a525-5375892a53b3",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "category": "VM",
                "options": {
                    "mail_sent": "y",
                    "mail_to_owner": "y",
                    "mail_to_user": "y",
                    "other_mail": "admin@gmail.com",
                    "endpoint_id": ""
                },
                "status": "y",
                "last_updated": "2023-05-10T13:04:53Z",
                "date": "2023-05-10T13:04:53Z",
                "action": "vm_create"
            },
            {
                "id": "b0eec772-3eec-43fd-82a5-ace28fd9b27b",
                "project_id": "80b41daf-e32e-11ed-8c90-ea4623ec4c44",
                "category": "VM",
                "options": {
                    "mail_sent": "y",
                    "mail_to_owner": "y",
                    "mail_to_user": "y",
                    "other_mail": "demo@gmail.com",
                    "endpoint_id": "6174d3a3-38be-48a1-a748-e28cbe29c9cd"
                },
                "status": "y",
                "last_updated": "2023-05-11T05:54:05Z",
                "date": "2023-05-11T05:54:05Z",
                "action": "vm_create"
            },
            {
                "id": "c303921d-536c-480f-bf7c-a3f997af7d5d",
                "project_id": "a2d53879-b4c4-11ec-96c1-5a437a5b7aab",
                "category": "VM",
                "options": {
                    "mail_sent": "y",
                    "mail_to_owner": "n",
                    "mail_to_user": "y",
                    "other_mail": "testing@gmail.com",
                    "endpoint_id": "6174d3a3-38be-48a1-a748-e28cbe29c9cd"
                },
                "status": "y",
                "last_updated": "2023-05-10T13:04:53Z",
                "date": "2023-05-10T13:04:53Z",
                "action": "vm_create"
            },
            {
                "id": "caa443e5-87ba-42f4-b653-9e3d950ebefc",
                "project_id": "5c402be6-e3f2-11ed-8c90-ea4623ec4c44",
                "category": "VM",
                "options": {
                    "mail_sent": "y",
                    "mail_to_owner": "n",
                    "mail_to_user": "y",
                    "other_mail": "demo@gmail.com",
                    "endpoint_id": "6174d3a3-38be-48a1-a748-e28cbe29c9cd"
                },
                "status": "y",
                "last_updated": "2023-05-12T04:50:43Z",
                "date": "2023-05-12T04:50:43Z",
                "action": "vm_create"
            }
        ]
    }
    

**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Config get successfully",
        "data": [
            {
                "id": "d9f57520-2216-4aae-b23b-194655f00078",
                "project_id": "a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab",
                "category": "VM",
                "options": {
                    "mail_sent": "y",
                    "mail_to_owner": "y",
                    "mail_to_user": "y",
                    "other_mail": "test@gmail.com",
                    "endpoin_id": "6174d3a3-38be-48a1-a748-e28cbe29c9cd"
                },
                "status": "y",
                "last_updated": "2023-07-05T12:08:48",
                "date": "2023-07-05T12:08:48",
                "action": ""
            }
        ]
    }
    

### Create Update Configuration SettingÂ¶

**Method: POST**

> 
>     cloud_service_url/vmsetting/config
>     
> 
> **Body formdata**

Param | value | Type  
---|---|---  
project_id | a2cc67c2-b4c4-11ec-96c1-5a437a5b7aab | text  
options | {"mail_sent":"y","mail_to_owner":"y","mail_to_user":"y","other_mail":"test@gmail.com","endpoin_id":"6174d3a3-38be-48a1-a748-e28cbe29c9cd"} | text  
status | n | text  
  
**Query Params**

Param | value  
---|---  
id | ee66191d-dc53-4d5a-8f91-98eca19130b5  
project_id | test  
  
**ð Authentication apikey**

Param | value | Type  
---|---|---  
|  |   
  
**Response: 200**

Response example:
    
    
    {
        "status": "success",
        "error_code": 0,
        "message": "Config updated successfully."
    }
    

### Delete Configuration VM SettingÂ¶

**Method: DELETE**

> 
>     cloud_service_url/vmsetting/config/93f4b605-34c1-4212-b882-ab6023060891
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
        "message": "Config deleted successfully."
    }
    
