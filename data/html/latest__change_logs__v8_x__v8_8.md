---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_8/"
title: "Release v8.8Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:24.833061+00:00"
---

# Release v8.8Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.8 version is now available. This document highlights the recently introduced features and enhancements included in this release. The update contains several new functionalities compared to the previous version, Enlight 360Â° v8.7.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.8 | 1st March 2023  
  
## 3\. Whatâs New in Enlight 360Â° v8.8Â¶

### 3.1 URL Monitoring ModuleÂ¶

  * **Introduction of URL Monitoring:**  
Provides continuous monitoring of website health, enabling users to take immediate action in case of issues to ensure uptime and performance.

  * **URL Dashboard:**  
A dedicated dashboard with a heatmap, statistics, uptime visualizations, and toggleable dark/light themes. Offers navigation between Reports, URL List, and IAM Tabs.

  * **Monitoring Parameters:**  
Monitors SSL/Domain expiry with configurable notifications, URL health diagnostics (DNS resolution time, page size, response time, etc.) with configurable alert thresholds (Attention, Trouble, Critical).

  * **Web Content Monitoring:**  
Detects website content changes and tracks specific keywords with alert notifications.

  * **Alert Logs:**  
Displays logs for alerts set on monitoring parameters, downloadable in PDF/CSV formats.

  * **Update History:**  
Tracks changes or actions performed on URLs with date and time stamps.

  * **Individual URL Dashboard:**  
Provides detailed graphical statistics per URL, with export options in PDF/CSV.

  * **Notification Configuration:**  
Allows setting email, SMS, or URL callback notifications per URL.

  * **Maintenance Mode:**  
Schedule maintenance for URLs on custom intervals (once, daily, weekly, monthly).

  * **URL Snapshot/Page Source:**  
Capture and update page snapshots to monitor content changes and track differences over time.

  * **Reports:**  
Comprehensive, configurable reports with drag & drop scheduling, downloadable in Excel, PDF, or CSV formats. Included reports are URL List, Uptime, and Alert Logs.




## 4\. Bugs FixedÂ¶

  * Fixed MySQL Database Monitoring for individual database metrics.
  * Removed auto SNMP credentials update feature to prevent overwriting user-assigned credentials. |
  * Fixed issue where high bandwidth traffic data was missing on the Network dashboard.
  * Removed alphanumeric validation for SNMP username credentials field.



## 5\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Enlight 360Â° works exclusively in HTTPS environment. 
  * A valid SSL certificate is required. 
  * Reverse proxy introduced in this release.



## 6\. Known LimitationsÂ¶

  * The Helpdesk feature is currently unavailable. 
  * Generating reports may take longer due to data volume or system resources. 
  * New virtual machines cannot be created with the same name as a deleted VM. 
  * Multiple owners per project are currently allowed.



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
