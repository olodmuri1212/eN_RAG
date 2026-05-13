---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_9_1/"
title: "Release v8.9.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:21.351088+00:00"
---

# Release v8.9.1Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.9.1 version is now available. This document highlights the newly introduced features and enhancements included in this release. The update contains several key advancements compared to the previous version, Enlight 360Â° v8.9.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.9.1 | 1st September 2023  
  
## 3\. Whatâs New in Enlight 360Â° v8.9.1Â¶

### 3.1 Cloud ModuleÂ¶

  * **Introducing AD as a Service:**  
Simplifies user management and authentication with seamless Active Directory integration. Offers centralized control, secure access management, and streamlined user provisioning, reducing traditional AD complexities.

  * **HSM Disk Encryption Status Display:**  
Enhances visibility into encryption status of disks and VMs directly within the Enlight 360Â° interface. A VM is considered encrypted only if its disk is also encrypted.

  * **Introducing NSX-T Integration:**  
Enhances network management with advanced capabilities for streamlined control and improved performance.

  * **VM Disk Report:**  
Users can now download reports on disk utilization, gaining data-driven insights to efficiently manage disk space.




### 3.2 DCIM ModuleÂ¶

  * **Report Generation Improvement:**  
Separate Reporting Cron functionality now runs independently for smoother operation and optimized performance.

  * **DCIM Report Changes:**  
Bandwidth reports now include Circuit-ID and bandwidth interface names for more comprehensive network insights.

  * **Auto Reload of Interfaces:**  
Bandwidth monitoring panel automatically reloads interface ID lists at configurable intervals (default every 24 hours), removing manual refresh needs.




### 3.3 URL MonitoringÂ¶

  * **URL Service Enhancement:**  
URL-related cron jobs now run as independent processes, improving performance and reliability.

  * **URL Monitoring License & Quota Changes:**  
Separation of license quotas from actual usage quotas enables more flexible quota management.




## 4\. Bugs FixedÂ¶

  * Complex password handling issue resolved in compute module.
  * Segregation of uptime and downtime data in Excel reports.
  * Corrected 95th percentile value in bandwidth reports. 
  * Fixed max connection update issue in HA Proxy monitoring.
  * High load data not displaying on monitoring server dashboard.



## 5\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Reverse proxy introduced in this release. 
  * Enlight 360Â° now operates exclusively in HTTPS environment. 
  * A valid SSL certificate is required.



## 6\. Known LimitationsÂ¶

  * The Helpdesk feature is currently unavailable. 
  * HSM Disk Encryption is compatible only with VMware Hypervisor environments, with plans for extended support. 
  * New virtual machines cannot be created using names of previously deleted VMs. 
  * Multiple owners per project is currently supported.



## 7\. Prerequisites to UpgradeÂ¶

### System RequirementsÂ¶

Hardware with OS | Specification  
---|---  
CentOS 7.8 or later (Physical/Virtual server) |   
vCPU | 16 minimum  
RAM | 24 GB  
Disk | 140 GB SSD  
  
### PartitionsÂ¶

Partition | Type | Size  
---|---|---  
/boot | Standard Partition | 1 GB  
/swap | LVM | 1 GB  
/ | ext4 with LVM | Minimum 140 GB  
  
## 8\. End of Life (EOL)Â¶

ESDS recommends upgrading from versions 8.5 and below to the latest release.  
Details:

Version | EOL Announcements | EOE Dates | EOL Dates  
---|---|---|---  
8.5 and below | September 1st, 2023: EoL announcement â transition recommended | September 1st, 2023: End-of-Engineering â no further fixes | September 1st, 2023: End-of-Life â support discontinued
