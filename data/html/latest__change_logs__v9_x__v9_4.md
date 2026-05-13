---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_4/"
title: "Release v9.4Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:10.914645+00:00"
---

# Release v9.4Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.4 version is now available. This document highlights the recently introduced features and enhancements incorporated into this release. The update includes new advancements not present in the previous version.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.4 | 1st March 2025  
  
## 3\. Whatâs New in Enlight 360Â° v9.4Â¶

### Introducing the All-New Enlight360 UIÂ¶

Designed with a client-first approach:

  * **Modern & Intuitive Design:** A sleek, visually appealing interface for a seamless experience. 
  * **Optimized Navigation:** Quick and effortless access to essential cloud operations. 
  * **Advanced Performance Monitoring:** Real-time insights into your cloud resources. 
  * **Effortless VM Management:** Simplified workflows for creating, managing, and optimizing virtual machines. 
  * **OpenStack Neutron Upgrade:** Verified support for the latest LTS version of OpenStack Neutron, ensuring better compatibility and network management. 
  * **Enhanced Monitoring Correlation:** Optimized queries for faster graph and report generation, now including bandwidth graphs. 
  * **Patch Management Enhancements:**
  * Quick Search in Queue Logs: Easily locate specific logs. 
  * Improved Patch Severity Visualization: 'Critical' severity appears at the bottom for better readability. 
  * Enhanced Upgrade History Filtering: Apply OS filters and navigate from the dashboard to the upgrade summary. 
  * System Health API Integration: Real-time data via API-supported listings. 
  * Consistent Reporting: Standardized column names in Patches Log. 
  * Better Severity Insights: Color-coded severity levels for easier identification of critical issues. 



## 4\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Enlight 360Â° requires an **HTTPS** environment. 
  * A valid SSL certificate is required. 



## 5\. Bugs FixedÂ¶

Description  
---  
**Lag Monitoring Stability:** Fixed an issue causing the service to become unresponsive due to lost RabbitMQ connection.  
**VM UUID Correction:** Resolved instances where some VMs had blank UUIDs.  
**Storage UUID Update:** Ensured VM disk storage UUID updates correctly when the datastore changes.  
  
## 6\. Known LimitationsÂ¶

  * HSM Disk Encryption is currently compatible only with VMware Hypervisor environments. 
  * HSM encryption indicates if disks or VMs are encrypted; encrypting disks or VMs is unavailable. 
  * Creating a new VM with the same name as a previously deleted VM is not possible. 
  * A single project can currently have multiple owners. 



## 7\. Prerequisites to Install/UpgradeÂ¶

### System RequirementsÂ¶

Requirement | Specification  
---|---  
Operating System | Rocky Linux v9.2 installed on a Physical or Virtual server  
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
