---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_6/"
title: "Release v8.6Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:28.315533+00:00"
---

# Release v8.6Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.6 version is now available. This document highlights the new features and bug fixes from the previous version, Enlight 360Â° v8.5.2. The release focuses on improvements in the monitoring system, microservices architecture of cloud modules, and integration of the Nutanix hypervisor.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.6 | 1st July 2022  
  
### Environment ChangesÂ¶

  * Cloud Service 
  * Cloud App 
  * Quota Service 
  * Quota App 
  * IPAM Service 
  * IPAM App 
  * Redis in Cloud Service 
  * VM Resources to InfluxDB (Go service) 
  * POD â Nutanix Cron Host monitoring, VM List update, SR list, NW list, and VM Resource Services 
  * POD - ZM python urllib3 addition 



## 3\. Whatâs New in Enlight 360Â° v8.6Â¶

### 3.1 Nutanix HypervisorÂ¶

Integrated Nutanix AHV hypervisor with user-friendly web interface, allowing users to create, modify, and delete VMs with compute, network, and storage components. Comes with an enhanced billing system managing projects and payments.

### 3.2 Microservices Architecture Based Cloud ModulesÂ¶

Cloud modules are now segregated into microservices for improved stability, including quota management, IPAM services, and workflows with their respective databases.

### 3.3 New Cloud ServiceÂ¶

Manages multiple cloud services with enhanced role, project, and group management. Includes data migration for VMs, templates, networks, quota, IPAM, Cloud Advisor, queue management, and SSH keys for improved user experience.

### 3.4 IPAM ServiceÂ¶

Provides IP address info for service instance interfaces. Supports network CRUD, IP pool, reservation, SDN controller, subnet, floating IP, and SDN port operations.

### 3.5 Change Requests and EnhancementsÂ¶

  * **Monitoring Enhancement:** Real-time monitoring using data collected by agents, with alerting services sending notifications to users. Monitoring and billing use InfluxDB.

  * **Cloud App and Monitoring App Segregation:** Cloud App now integrated with IAM for session sharing; segregated from monitoring to improve stability and enable future enhancements.

  * **IAM Enhancement:** Allows users to view projects and devices assigned to them based on roles. Includes roles, permissions, project and group management.

  * **Project and Group Management:** CRUD operations on projects and groups, including member management with roles, bulk enable/disable and delete actions.

  * **Role and Permissions Management:** Predefined roles such as Superadmin, Platform Admin/User/Reader, Tenant Owner/Admin/User/Reader with assigned permissions.

  * **Quota Service:** Segregated management with role-based access to configure project quotas and request quota.




## 4\. Bugs FixedÂ¶

  * Added bulk options for changing IPSLA probes. 
  * Fixed setting URL repeated alert times as required.
  * Correctly displays green flag and self-signed certificate for URL monitoring up status. |
  * Time window option added for monitoring reports.
  * Fixed URL monitoring for redirected URLs to dedicated Enlight portal.
  * Scheduled reports now generate properly even when crons are running.
  * IIS server monitoring enabled with device credential verification.
  * Terminate option works after device suspension. 
  * SSH credential list no longer resets automatically unless changed by user.
  * Verification of username and password in IIS application monitoring.
  * Fixed âForget Passwordâ with username acceptance. 
  * Used IP displayed on Add VM page in SDN fixed.
  * Used IPs from HSG now reflected on subnet correctly, depending on VM creation.
  * Used IP count displays correctly.
  * Fixed IP marked as used after scheduling Add VIF in Add VIF functionality. |



## 5\. Upgrade ImpactÂ¶

  * Only licensed modules update; others remain unaffected. 
  * Enlight 360Â° requires HTTPS environment and valid SSL certificate. 
  * Reverse proxy introduced in this release.



## 6\. Known LimitationsÂ¶

  * Cannot create two VMs using the same SDN network IP address. 
  * Minor time differences in uptime graph. 
  * Xen hostname visibility requires cron setup on system. 



## 7\. Prerequisites to UpgradeÂ¶

### System RequirementsÂ¶

Hardware with OS | Specification  
---|---  
CentOS 7.8 or later | Physical or Virtual server  
vCPU | Minimum 16  
RAM | 24 GB  
Disk | 140 GB SSD  
  
### PartitionsÂ¶

Partition | Type | Size  
---|---|---  
/boot | Standard Partition | 1 GB  
/swap | LVM | 1 GB  
/ | ext4 with LVM | Minimum 140 GB  
  
## 8\. End of LifeÂ¶

For versions 8.5 and below of Enlight 360Â°, ESDS announces End of Life (EOL) plans and encourages upgrading.

Version | EOL Announcements | EOE Dates | EOL Dates  
---|---|---|---  
8.5 and below | September 1st, 2023: EoL announced â customers should upgrade | September 1st, 2023: End-of-Engineering â no further support | September 1st, 2023: End-of-Life support ended
