---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_2_1/"
title: "Release v9.2.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:14.405324+00:00"
---

# Release v9.2.1Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.2.1 version is now available. This document highlights the recently introduced features and enhancements incorporated into this release. The update includes new advancements not present in the previous version.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.2.1 | 1st September 2024  
  
## 3\. Whatâs New in Enlight 360Â° v9.2.1Â¶

  * **Resource Provisioning on Tags**  
Allocates resources to projects based on tags: exclusive, shared exclusive, and untagged. Ensures optimal usage according to tag priority.

  * **Correlate Monitoring**  
Generate graphs and tables based on selected metrics, VMs, and time durations. Custom visualizations can be exported in PDF or CSV formats.

  * **Tenant-Specific SDN Configuration**  
Admins can manage SDN settings per tenant. Add, enable, or disable SDN features with toggle switches for easy adjustments.

  * **SVM Monitoring**  
Tracks lag time for VM disks, LUNs, and volumes with graphical representations and detailed reports.

  * **Enhanced Search for Project Selection**  
Real-time filtering to quickly find and select projects from large lists.

  * **Static IOPS Assignment for VMs and Disks**  
Assign a static number of IOPS to virtual machines and disks. Values are displayed on dashboards and accessible via API.

  * **VM Availability with Outage Reporting**  
Uptime reports provide graphical representation and export options (PDF/CSV), covering normal operations, script failures, hypervisor unresponsiveness, and combined downtimes.




### 3.1 Enhancements and FixesÂ¶

  * **Export Deleted VM List** : Export soft-deleted VMs in CSV and PDF, showing creation date. 
  * **Gateway Free Functionality** : First IP in SDN subnets remains free by default. 
  * **Storage Utilization in Percentage** : Displays percentage of storage used. 
  * **IP Field in Active Directory Listing** : IP field now visible on AD listing page. 



## 4\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Enlight 360Â° works only in HTTPS environment. 
  * Valid SSL certificate is required. 



## 5\. Bugs FixedÂ¶

Description  
---  
Assigned users no longer appear in the assign list if already assigned.  
Removed GB field from VM creation form.  
SQL query deadlock issue in v2-cloud resolved.  
Improvements for checking compute status based on VM, network, and disk operations.  
  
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

For versions below **v9.2 of Enlight 360Â°** , future end-of-life plans apply. ESDS recommends upgrading to the latest version at your earliest convenience. 

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.2 | July 1st, 2024: End-of-Life (EoL) announcement â Customers should begin transitioning to the latest version of Enlight 360Â°. | July 1st, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs will no longer be supported. | July 1st, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support.
