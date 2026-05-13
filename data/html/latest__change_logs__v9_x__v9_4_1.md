---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_4_1/"
title: "Release v9.4.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:09.762293+00:00"
---

# Release v9.4.1Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.4.1 version is now available. This document highlights the newly introduced features and enhancements incorporated into the current Enlight 360Â° release. The update includes advancements and features not present in the previous version, Enlight 360Â° v9.4.1.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.4.1 | 1st May 2025  
  
## 3\. Whatâs New in Release Enlight 360Â° v9.4.1Â¶

### Introducing the All-New Enlight360 UIÂ¶

Designed with a client-first approach:

  * **New Cloud UI:** A streamlined, intuitive interface for effortless VM lifecycle management, with faster navigation and modern design. 
  * **Global Search:** Quickly find resources and services across the platform in a single click. 
  * **Cloud Advisor with Disk IOPS Recommendations:** Get intelligent suggestions to optimize disk performance. 
  * **Visitor Reports:** Track and analyze visitor activity for better insights. 
  * **Customizable Thresholds for Cluster Status:** Set and manage thresholds to prevent resource exhaustion. 
  * **Lag Monitoring (Correlation-Based):** Advanced monitoring for proactive issue detection. 
  * **Platform & Performance Enhancements:**
  * Grafana Upgraded: Enhanced dashboards and visualization. 
  * Compressed Docker Images: Faster deployments, lower bandwidth usage, improved performance. 



## 4\. Bugs FixedÂ¶

Description  
---  
**SQL Query Deadlock Issue v2-cloud:** Resolved deadlocks in VM-related queries run through queueupdate and vmlistupdate services to enhance VM visibility and responsiveness.  
**Fixed VM Visibility Problem:** Resolved instances where VMs were not visible in the list and ended up in the system project.  
**Enhanced VM Load Time:** Fixed slow loading of VMs in the list, providing a smoother user experience.  
  
## 5\. Known LimitationsÂ¶

  * HSM Disk Encryption is currently compatible only with VMware Hypervisor environments. Compatibility for other environments is planned in future updates. 
  * HSM encryption indicates whether disks or VMs are encrypted; encrypting a disk or VM is currently unavailable. 
  * Creating a new VM with the same name as a previously deleted VM is not possible. 
  * A single project can currently have multiple owners. 



## 6\. Prerequisites to Install/UpgradeÂ¶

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
  
## 7\. End of Life (EOL)Â¶

For versions below **v9.2 of Enlight 360Â°** , future end-of-life plans apply. ESDS recommends upgrading to the latest version at your earliest convenience. 

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.2 | July 1st, 2024: End-of-Life (EoL) announcement â Customers should begin transitioning to the latest version of Enlight 360Â°. | July 1st, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs will no longer be supported. | July 1st, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support.
