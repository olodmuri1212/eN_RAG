---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_3/"
title: "Release v9.3Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:13.221152+00:00"
---

# Release v9.3Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.3 version is now available. This document highlights the recently introduced features and enhancements incorporated into this release. The update includes new advancements not present in the previous version.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.3 | 1st November 2024  
  
## 3\. Whatâs New in Enlight 360Â° v9.3Â¶

### VM Management EnhancementsÂ¶

  * **VM Deletion Interval Management**
  * Global Default Interval: Admins can set a global VM deletion interval (1-45 days). 
  * Project-Specific Intervals: Tenants can customize deletion intervals for projects (1-45 days) through APIs and UI. 
  * Configurable Deletion Notifications: Tenants can enable/disable email notifications for VM deletions.

  * **VM Menu in Patch Management with Install Agent Navigation**  
Added a detailed VM menu displaying Cloud POD, Compute Name, Guest OS, VM Name, VM ID, Power State, Create Date, and Actions. Users can navigate to the Install Agents page via "Install VM", with VM UID and Project ID securely passed in the backend.

  * **VM GUIDs Replaced with Names**  
Monitoring system now displays VM names instead of GUIDs for clarity.

  * **Separate Graph Panels for Metrics**  
CPU, Memory, Disk, and Network metrics now have distinct panels with defined units, real-time updates, and threshold lines for percentage metrics.




### 3.1 Cloud Module EnhancementsÂ¶

  * **Removal of VM Availability Graph**  
Replaced with a text-based display showing availability percentage for each VM. Added an "Export to PDF" button for easy export. 

  * **Validated Operations for Different Compute Statuses**  
Ensured system operations function correctly across various compute statuses. 

  * **Consistency of Size and IOPS Fields**  
Displayed consistently across all VMs, regardless of infrastructure. 

  * **Tag Management Improvements**  
Implemented indexing for faster tag searching and filtering, project-wise tags for better organization, and verification mechanisms.




### 3.2 Patch Management EnhancementsÂ¶

  * **OS Filter for Pending and Installed Patches**  
Added filter to sort patches by OS (Windows, Ubuntu, etc.) and severity. 

  * **Log Report Generation with Export and Security Options**  
Detailed log reports (Queue Logs, Activity Logs, Schedules, Agents) can now be exported in PDF/CSV formats. PDF exports support optional password protection.




## 4\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Enlight 360Â° requires **HTTPS**. 
  * Valid SSL certificate is required. 



## 5\. Bugs FixedÂ¶

Description  
---  
Tuning required for InfluxDB queries of monitoring correlation  
VM resources service not working at POD  
Vertical Scaling issue â Max RAM updated  
  
## 6\. Known LimitationsÂ¶

  * HSM Disk Encryption feature currently works only with VMware Hypervisor. 
  * HSM encryption shows if disks or VMs are encrypted; encryption of disks or VMs is currently unavailable. 
  * Cannot create a new VM with the same name as a previously deleted VM. 
  * A single project can currently have multiple owners. 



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

For versions below **v9.2 of Enlight 360Â°** , future end-of-life plans apply. ESDS recommends upgrading to the latest version at your earliest convenience. 

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.2 | July 1st, 2024: End-of-Life (EoL) announcement â Customers should begin transitioning to the latest version of Enlight 360Â°. | July 1st, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs will no longer be supported. | July 1st, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support.
