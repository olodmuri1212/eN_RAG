---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_7/"
title: "Release v8.7Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:25.998239+00:00"
---

# Release v8.7Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.7 version is now available. This document provides an overview of new features and bug fixes added since version 8.6.1. This release primarily focuses on changes and improvements to the currently supported platform.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.7 | 1st November 2022  
  
## 3\. Whatâs New in Enlight 360Â° v8.7Â¶

### 3.1 Change Management SystemÂ¶

  * **Introduction of Change Advisory Board (CAB):**  
CAB involves a dedicated team reviewing change requests from initiation through post-implementation. Users can select CAB members for review and approval of change requests.



### 3.2 Monitoring and ReportingÂ¶

  * **RRD to InfluxDB Migration:**  
Reports in Monitoring and Reporting modules now generate using InfluxDB data, replacing RRD.



### 3.3 IAM ModuleÂ¶

  * **Sign-in and Sign-out Logs:**  
Enables viewing user activity logs for sign-in/sign-out with timestamps, types, and IP addresses.

  * **Source IP Detection:**  
Tracks source IPs for user actions like login/logout and VM management.




### 3.4 Agent Base Monitoring (ABM)Â¶

  * **Performance Parameter Monitoring:**  
Tracks memory, CPU, disk usage, and other metrics.

  * **Remote Agent Configuration:**  
Automatically creates Telegraph configuration files based on selected plugins.

  * **Security Token-based Communication:**  
Ensures secure interactions using API tokens linked to user project permissions.

  * **Tenant-wise Resource Privacy:**  
Maintains data privacy on a per-tenant basis.

  * **Auto Deployment:**  
Deploys Telegraph agent to VMs via cloud recipe.

  * **Agent List:**  
Displays last reported time and status for each agent.




### 3.5 Quota ManagementÂ¶

  * Adds management features for router, floating IP, and disk quota.



### 3.6 Change Requests and EnhancementsÂ¶

  * **CR #1414 â Query Monitoring:**  
Allows addition of single returning value queries with alerts and notifications when thresholds are exceeded.



## 4\. Bugs FixedÂ¶

  * Removed "Free up Resource" link from failed VMs with freed reserved quota.
  * Fixed menu icon overlap issues in IAM settings and user menu.



## 5\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Enlight 360Â° now requires operation within an HTTPS environment. 
  * Valid SSL certificate required. 
  * Reverse proxy introduced in this release.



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

For versions 8.5 and below of Enlight 360Â°, ESDS announces End of Life (EOL) plans and recommends upgrading as soon as possible.

Version | EOL Announcements | EOE Dates | EOL Dates  
---|---|---|---  
8.5 and below | September 1st, 2023: EoL announced â customers should upgrade | September 1st, 2023: End-of-Engineering â no further support | September 1st, 2023: End-of-Life support ended
