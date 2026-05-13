---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_9/"
title: "Release v8.9Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:22.512666+00:00"
---

# Release v8.9Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.9 version is now available. This document highlights the recently introduced features and enhancements incorporated into this release. The update contains new features compared to the previous version, Enlight 360Â° v8.8.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.9 | 30th June 2023  
  
## 3\. Whatâs New in Enlight 360Â° v8.9Â¶

### 3.1 Cloud ModuleÂ¶

  * **Customizable VM List Report Fields:**  
Tailor the VM list report fields to your needs. Navigate to the VM section in the cloud module, select "Manage VM List column," and choose fields to display. Reports can be downloaded in CSV or PDF format.

  * **Guest OS Type for VMs:**  
View the guest operating system type for all VMs on the VM Dashboard.

  * **Compute URL in VM List Report:**  
Displays the compute URL alongside the compute name.

  * **Deletion Date for VMs:**  
The Recycle Bin now shows deletion date and time for each deleted VM.

  * **Email Alerts for New VMs:**  
Automatic mail notifications for new VM creations, sent to VM creators, project admins, and additional specified email addresses.

  * **Tagging Compute and Storage Resources for VMs:**  
Admins can tag compute and storage resources for VM creation, ensuring resource optimization.

  * **Bulk VM Management:**  
Start and stop multiple VMs simultaneously for efficient management.

  * **VM Insight Monitoring:**  
Monitor VM performance in real-time with thresholds for CPU, memory, disk usage, and receive alerts.

  * **Customizable Cloud Advisor Recommendations Interval:**  
Adjust the Cloud Advisor recommendation interval, from as short as 10 days to longer durations.




### 3.2 Cluster Level MonitoringÂ¶

  * **Comprehensive Cluster Monitoring:**  
Real-time CPU, memory, and network metrics with customizable durations and alert configurations.

  * **Monitoring Tabs:**  
Includes Monitoring, Networks, Storages, and Alerts for detailed cluster insights.




### 3.3 IAM ModuleÂ¶

  * **License Expiry Alert:**  
Receive alerts for upcoming license expirations to manage compliance proactively.

  * **OAuth2 and HTTPS Session Sharing:**  
Secure OAuth2 authentication and session sharing for streamlined user access.




### 3.4 Monitoring EnhancementsÂ¶

  * **Project-wise Severity Level Heatmap:**  
Visual representation of project status based on severity levels for efficient prioritization.

  * **Per Core CPU Utilization Graph:**  
Insight into individual CPU core utilization for optimization.

  * **Asset and Notification Transfer:**  
Easily transfer assets and notifications between users with email confirmations.

  * **Customer Requirements Enhancements:**  
Real-time VM list updates, automatic OS detection for disk monitoring, and project-wise VLAN management.




## 4\. Bugs FixedÂ¶

  * Fixed issue with SSO-V2 password reset. 
  * Added interface name for specific errors. 
  * Enabled device assignment to projects. 
  * Added option to assign devices to projects. 
  * Added validation for compute name length. 
  * Corrected max CPU value display in VM list for dynamic VMs.
  * Fixed missing HyperV host in compute list. 
  * Resolved VM uniqueness test scenario. 



## 5\. Known LimitationsÂ¶

  * Helpdesk feature is currently unavailable. 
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
