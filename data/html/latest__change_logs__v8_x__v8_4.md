---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_4/"
title: "Release v8.4Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:33.001772+00:00"
---

# Release v8.4Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.4 version is now available. This release introduces new features, improvements, and bug fixes compared to the previous version. It enables unified monitoring under a single interface and license, reducing operational complexity.

## 2\. About This ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.4 | 1st July 2021  
  
## 3\. Whatâs New in Enlight 360Â° v8.4Â¶

  * **Auto-Discovery and Topology Graph:**  
Discovers network assets within a range and maps logical and physical relationships for network infrastructure monitoring.

  * **PostgreSQL Monitoring Updates:**  
Monitors query executions including row inserts, updates, deletes per minute, plus commit and rollback operations.

  * **Active Directory (AD) Integration - New Architecture:**  
Supports CRUD operations such as user creation and password changes with coordinated requests between IAM, Auth, and AD services with fallback to DB authentication.

  * **Function as a Service (FaaS):**  
Platform for deploying individual functions or parts of applications. Only super admin or group admin can add functions; users access or use them.

  * **SAP HANA - DB Maintenance Mode:**  
Halts monitoring of applications set under maintenance mode.

  * **Alert Grouping Mechanism:**  
Aggregates notifications into single alerts for user collaboration.

  * **Time Sync Monitoring Between Servers:**  
SNMP-based time difference monitoring with configurable thresholds and alerts.

  * **Storage Tags:**  
Allows tagging storage resources in the cloud POD storage dashboard.

  * **Audit:**  
Enables admins to view VMs with client tags and bill respective clients on single click.

  * **API for ERP and VM Management:**  
Integrates with ERP applications and provides API for VM CRUD operations with auth secret.

  * **Data Store List:**  
Displays disks mapped to data stores along with LUN types.

  * **Firewall Template Tag:**  
Matches template and compute tags to create firewall only on computes with "firewall" tag.

  * **Enhancements:**

  * Pod tagging during registration 
  * Conversion of message data files 
  * Improved mail server configs 
  * Hyper-V support for various VM operations 
  * Cloud Init service enhancements 
  * Custom client port addition 
  * SDN controller integration with Keystone v3 
  * VIF NIC speed visible on dashboard 
  * Queue implementation for VM and network operations 
  * SDN gateway IP visibility 
  * Python version upgrade and tracking 
  * VM CRUD via queue-based billing and synchronization 
  * Metrics storage to InfluxDB 
  * Disk & IOPS monitoring via hypervisor 
  * URL callback options for alerts 



## 4\. Bugs FixedÂ¶

  * VMware host discovery in compute section 
  * Host monitoring uptime averaging (VMware + Xen) 
  * Automatic slave node addition using vCenter-Xen Master 
  * VM to device mapping with deletion or cancellation options 
  * Accurate used IP count display 
  * Alert for IP usage on unassigned networks 
  * Ability to move VM in client account with dynamic param 
  * Admin delete option for VMs 
  * Average CPU and RAM calculations on reports 
  * Password reset functionality 
  * AD and OU connectivity 
  * Bulk ping checks for IPv4 and IPv6 
  * Ping utility fixes 
  * VM deletion option available in dedicated eMagic 
  * New CPU and RAM average calculation request in IGR



## 5\. Known LimitationsÂ¶

  * Supports only Linux CentOS currently 
  * Disk QoS only for VMware, not Xen 
  * Debug/logging can slow system 
  * Security groups only on Xen VMs 
  * Username/password config required for auto-discovered slaves



## 6\. Upgrade ImpactÂ¶

  * Only licensed modules update; others unaffected. 
  * Requires HTTPS with valid SSL certificate.



## 7\. Prerequisites to UpgradeÂ¶

### System RequirementsÂ¶

Hardware with OS | Specification  
---|---  
CentOS 7.6 or later | Physical or Virtual server  
vCPU | Minimum 16  
RAM | 24 GB  
Disk | 140 GB SSD  
  
### PartitionsÂ¶

Partition | Type | Size  
---|---|---  
/boot | Standard Partition | 1 GB  
/swap | LVM | 1 GB  
/ | ext4 with LVM | Minimum 140 GB
