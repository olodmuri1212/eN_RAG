---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_2/"
title: "Release v9.2Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:15.574260+00:00"
---

# Release v9.2Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.2 version is now available. This document highlights the recently introduced features and enhancements incorporated into this release. The update includes new advancements not present in the previous version.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.2 | 1st July 2024  
  
## 3\. Whatâs New in Enlight 360Â° v9.2Â¶

  * **Bulk VM Data Fetch (Hypervisor Monitoring)**  
Optimizes VM monitoring by comparing the last recorded data with current metrics, ensuring accurate and up-to-date information.

  * **Function as a Service OAuth2 Integration with IAM**  
Integrated OAuth2 authentication with Identity and Access Management (IAM) for enhanced security and access control.

  * **Software Inventory of VM**  
Backend service retrieves OS and infrastructure usage information for each VM and stores it in a designated format.




### 3.1 Patch Management (Phase 1 Monitoring)Â¶

  * **Assign Agents to Projects/Users**  
Allows assignment of agents to specific projects or users.

  * **Multitenant Support for Pending Agents**  
Enables efficient management of agents across multiple tenants with better oversight and resource allocation.

  * **Show Dynamic OS on Dashboard**  
Patch Management dashboard dynamically displays OS versions and statuses in real-time for better visibility and management.




### 3.2 Cloud Module EnhancementsÂ¶

  * **Database Template Changes (Server Side & UI)**  
Backend fixes in database template improve compatibility and performance for MySQL, MariaDB, and PostgreSQL.

  * **HSM Encryption of Virtual Machine and Disk**  
Hardware Security Module (HSM) encryption enhances data security for VMs and disks, ensuring compliance and protection against data breaches.




## 4\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Enlight 360Â° works only in HTTPS environment. 
  * Valid SSL certificate is required. 



## 5\. Known LimitationsÂ¶

  * HSM Disk Encryption is compatible only with VMware Hypervisor. 
  * HSM encryption shows if disks or VMs are encrypted; encryption is currently unavailable. 
  * Cannot create a new VM with the same name as a previously deleted VM. 
  * A single project may have multiple owners. 



## 6\. Prerequisites to Install/UpgradeÂ¶

### System RequirementsÂ¶

Requirement | Specification  
---|---  
Operating System | Rocky Linux v9.2 installed on Physical/Virtual server  
vCPU | Minimum 16 vCPU  
RAM | 24 GB  
Disk | 140 GB (SSD)  
  
### PartitionsÂ¶

Partition | Type | Size  
---|---|---  
/boot | Standard | 1 GB  
/swap | LVM | 1 GB  
/ | ext4 with LVM | Minimum 140 GB  
  
## 7\. End of Life (EOL)Â¶

For versions below **v9.2 of Enlight 360Â°** , future end-of-life plans apply. ESDS recommends upgrading to the latest version at your earliest convenience. 

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.2 | July 1st, 2024: End-of-Life (EoL) announcement â Customers should begin transitioning to the latest version of Enlight 360Â°. | July 1st, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs will no longer be supported. | July 1st, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support.
