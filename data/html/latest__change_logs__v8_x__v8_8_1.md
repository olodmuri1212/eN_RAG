---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_8_1/"
title: "Release v8.8.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:23.670899+00:00"
---

# Release v8.8.1Â¶

## 1\. IntroductionÂ¶

The latest version of Enlight 360Â°, v8.8.1, is now available, featuring several key enhancements. This document provides an overview of the recent updates introduced in this release, further improving the capabilities of Enlight 360Â° based on the previous release, v8.8.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.8.1 | 1st May 2023  
  
## 3\. Whatâs New in Enlight 360Â° v8.8.1Â¶

### 3.1 Cloud ModuleÂ¶

  * **CPU and Memory Usage Parameters for VMs:**  
New VM metrics include CPU usage (MHz and percentage) and guest memory usage, providing enhanced visibility for better resource allocation and performance optimization.

  * **Basic VM Utilization Report:**  
Includes date duration to allow generating reports based on specific date ranges. Reports are exportable in PDF or CSV formats for easier tracking and trend analysis.

  * **Compute List Enhancements:**  
Now displays counts of running and halted VMs per compute instance, as well as total allocated and used RAM, CPU, and VMs for quick resource assessment.

  * **Export Compute List:**  
Users can export compute data in CSV or PDF formats for further analysis and reporting.




### 3.2 IAM ModuleÂ¶

  * **Assigned Projects for a User:**  
Displays all projects assigned to a user along with their module roles, simplifying workload tracking.

  * **Manage Group Projects:**  
Enables creation, tracking, and management of projects involving multiple team members with the ability to assign projects, modules, and roles to all group members simultaneously. |




## 4\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Reverse proxy introduced in this release. 
  * Enlight 360Â° now operates exclusively in HTTPS environment. 
  * A valid SSL certificate is required.



## 5\. Known LimitationsÂ¶

  * The Helpdesk feature is currently unavailable. 
  * Cluster monitoring interval should be set above 10 minutes; host monitoring cronjob interval can be adjusted accordingly. 
  * Report generation may be slow in some situations due to data volume or system resources. 
  * Cannot create a VM with the same name as a previously deleted VM. 
  * Multiple owners for a single project are currently supported.



## 6\. Prerequisites to UpgradeÂ¶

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
  
## 7\. End of LifeÂ¶

For versions 8.5 and below of Enlight 360Â°, ESDS announces End of Life (EOL) plans and recommends upgrading as soon as possible.

Version | EOL Announcements | EOE Dates | EOL Dates  
---|---|---|---  
8.5 and below | September 1st, 2023: EoL announced â customers should upgrade | September 1st, 2023: End-of-Engineering â no further support | September 1st, 2023: End-of-Life support ended
