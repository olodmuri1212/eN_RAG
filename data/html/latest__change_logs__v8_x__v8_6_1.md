---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_6_1/"
title: "Release v8.6.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:27.168736+00:00"
---

# Release v8.6.1Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.6.1 version is now available. This document highlights the newly introduced features and bug fixes included in this release. This update builds upon the previous version, Enlight 360Â° v8.6, improving platform capabilities and introducing new functionality.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.6.1 | 1st September 2022  
  
## 3\. Whatâs New in Enlight 360Â° v8.6.1Â¶

### 3.1 Cloud ModuleÂ¶

  * **Recycle Bin and Scheduler:**  
The Recycle Bin tab lists user-deleted VMs which are soft deleted and can be restored. If deleted by superadmin, the VM is permanently removed.  
The Scheduler tab allows users to schedule recurring start/stop operations for VMs multiple times, improving automation from previous single-use scheduling.

  * **Device Importance Rating:**  
Assign priority ratings to devices to prioritize alerts and monitoring. Ratings are visible on device and server dashboards, logs, and through email.

  * **VM Create - Restrict Resources:**  
Enables restriction of resource changes during VM creation. If enabled, the âDisk sizeâ field cannot be altered.

  * **Flavor Edit:**  
Introduces âFlavor Statusâ on the Edit Flavor page to mark flavors as âActiveâ or âInactive.â Inactive flavors do not display on the VM creation Flavor tab.




### 3.2 Nutanix IntegrationÂ¶

  * **Create Nutanix VM:**  
Allows VM creation on Nutanix hypervisors using respective templates.

  * **Fetch Templates and Networks:**  
Supports fetching templates and network details from Nutanix Hypervisor to enable VM creation in associated networks.




### 3.3 Change Requests and EnhancementsÂ¶

  * Users can now delete or free scrap servers in SSO-V2, resolving previous deletion issues.

  * Improved performance for IP range discovery in network discovery.

  * Fixed slow loading of Application Monitoring details page when adding applications.




## 4\. Bugs FixedÂ¶

  * Fixed incorrect total disk size display in VM list. 
  * Fixed issue where devices were invisible in device list when a new VM was created with a reused IP. 
  * Added option for assigning devices to projects. 
  * Displayed Disk IOPS class in cloned VM disk details correctly.
  * Fixed permission issue where superadmin users lacked project permissions. 



## 5\. Upgrade ImpactÂ¶

  * Only licensed modules update; others unaffected. 
  * Enlight 360Â° requires HTTPS environment with valid SSL certificate.



## 6\. Known LimitationsÂ¶

  * Helpdesk feature remains unavailable. 
  * Generating reports may experience delays due to data volume or system resources. 
  * Unable to create new VMs with previously deleted VM names. 
  * Multiple project owners per project currently supported.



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
