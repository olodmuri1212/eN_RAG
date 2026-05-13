---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_0/"
title: "Release v9.0Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:20.192482+00:00"
---

# Release v9.0Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.0 version is now available. This document highlights the newly introduced features and enhancements incorporated in this release. The update includes new advancements over the previous version, Enlight 360Â° v8.9.1.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.0 | 1st November 2023  
  
## 3\. Whatâs New in Enlight 360Â° v9.0Â¶

### 3.1 Cloud ModuleÂ¶

  * **Self-Service Portal Enhancement**  
Improved user experience and increased functionality in the Self-Service Portal.

  * **Efficient VM Filtering for Unsynced and Active VMs**  
New filters for "Unsync VMs" and "Active VMs" allow rapid access to unsynchronized active VMs.

  * **Storage Management during VM Creation and Compute Initiation**  
Administrators can activate/deactivate storage options during VM creation or compute initiation.

  * **Informative Tooltips in NSX-T**  
Tooltips provide brief descriptions and useful information for NSX-T functionalities.

  * **Enhanced AD Creation with NSX Support**  
AD creation now supports NSX, enabling VMs to leverage NSX functionality.

  * **Automatic Status Updates for Un-Synced VMs**  
Unsynchronized AD service VMs automatically update their corresponding AD status.

  * **New Reboot Alert Parameter**  
Users receive alerts for system reboot events at specified time intervals.

  * **Tab Management Made Easy**  
Close button added to every tab for improved user experience.

  * **Lock Icon in HSM**  
Visual indicator for HSM disk encryption to identify encrypted VMs.




### 3.2 DCIM ModuleÂ¶

  * **Automated Disk Partition Parameter Refresh**  
Cron job automates disk partition parameter updates, ensuring efficient and up-to-date refreshes.

  * **Enhanced Device Suspension Descriptions**  
Comments added during device suspension are automatically included in the description field.




### 3.3 Reporting ModuleÂ¶

  * **Device Parameters Multi-threshold**  
Detailed threshold information for CPU, RAM, and other properties, across different parameters.

  * **IP-SLA Threshold**  
Provides overview reports of thresholds configured across different IP addresses and properties.




## 4\. Bugs FixedÂ¶

Bug ID | Description  
---|---  
CIP-3416 | WAN-Link heat map should be displayed on dashboard for all users and admins.  
CIP-3344 | Cloud Operations â Action column change Testing.  
CIP-3275 | NSX-T Source IP text field default value set to âAnyâ unless user provides IP/CIDR.  
  
## 5\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Reverse proxy introduced in this release. 
  * Enlight 360Â° works only in HTTPS environment. 
  * Valid SSL certificate required. 



## 6\. Known LimitationsÂ¶

  * HSM Disk Encryption is compatible only with VMware Hypervisor. 
  * Cannot create a new VM with the same name as a previously deleted VM. 
  * A single project may have multiple owners. 



## 7\. Prerequisites to UpgradeÂ¶

### System RequirementsÂ¶

Requirement | Specification  
---|---  
Operating System | CentOS 7.8 or later installed on Physical/Virtual server  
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

For versions 8.6 and below, ESDS recommends upgrading to the latest version.

Version | EOL Announcements | EOE Effective Dates | EOL Effective Dates  
---|---|---|---  
8.6 and below | Nov 1, 2023: End-of-Life (EoL) â Customers should begin transitioning to the latest version. | Nov 1, 2023: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs will no longer be actively supported. | Nov 1, 2023: End-of-Life (EoL) â ESDS will no longer provide technical support.
