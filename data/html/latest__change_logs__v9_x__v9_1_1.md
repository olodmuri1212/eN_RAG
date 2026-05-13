---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_1_1/"
title: "Release v9.1.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:16.726073+00:00"
---

# Release v9.1.1Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.1.1 version is now available. This document highlights the recently introduced features and enhancements incorporated into this release. The update includes new advancements not present in the previous version.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.1.1 | 1st April 2024  
  
## 3\. Whatâs New in Enlight 360Â° v9.1.1Â¶

  * **Comprehensive Module-wise Activity Log Report**  
Provides detailed insights into various user actions, including tenant & platform user management, user edits & deletions, account settings management, project, group, & region controls, module management, and personal access token tracking.



### 3.1 Patch Management (Phase 1 Monitoring)Â¶

  * **Patch Management and Monitoring Tool**  
Tracks installed and pending patches across your infrastructure with a Master-Slave architecture for efficient data collection and monitoring. This serves as a foundation for future comprehensive patch management functionalities.



### 3.2 Cloud Module EnhancementsÂ¶

  * **Database & AD as a Service Fixes**  
Optimized DB-as-a-Service network setup for SDN environments with smoother database creation and improved UI.

  * **HSM Encryption Visibility Enhancement**  
Clear visibility into encryption status of disks and VMs for enhanced security and compliance monitoring.

  * **Enlight 360Â° Veeam Level Backup**  
Seamless integration of Veeam Backup for effortless data backup in the cloud platform.




### 3.3 Monitoring Module EnhancementsÂ¶

  * **95th Percentile Report for RAM & CPU**  
Provides deeper insights into system performance for better resource utilization and optimization.

  * **Monitoring Query Optimization**  
Deletes older monitoring alerts for efficient data management and optimizes queries for faster reporting.




## 4\. Bugs FixedÂ¶

Bug ID | Description  
---|---  
CIP-4781 | IP Assign HSG Issue for Cloned VMs: Cloned VMs in the HSG environment couldn't be assigned an IP address.  
CIP-4730 | DB-as-a-Service UI Audit Bugs.  
  
## 5\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Enlight 360Â° works only in HTTPS environment. 
  * Valid SSL certificate is required. 



## 6\. Known LimitationsÂ¶

  * HSM Disk Encryption is compatible only with VMware Hypervisor. 
  * HSM encryption shows if disks or VMs are encrypted; encryption is currently unavailable. 
  * Cannot create a new VM with the same name as a previously deleted VM. 
  * A single project may have multiple owners. 



## 7\. Prerequisites to Install/UpgradeÂ¶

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
  
## 8\. End of Life (EOL)Â¶

For versions 8.7 and below, ESDS recommends upgrading to the latest version.

Version | EOL Announcements | EOE Effective Dates | EOL Effective Dates  
---|---|---|---  
8.7 and below | March 1st, 2024: End-of-Life (EoL) â Customers should begin transitioning to the latest version. | March 1st, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, and workarounds will no longer be actively supported. | March 1st, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support.
