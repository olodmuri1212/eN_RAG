---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_5_2/"
title: "Release v8.5.2Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:29.476895+00:00"
---

# Release v8.5.2Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.5.2 version is now available. This release updates the previous version v8.5.1 with new features and bug fixes. It emphasizes enhanced monitoring capabilities and improved security through TOTP. The release focuses on changes to the supported platform.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.5.2 | 1st March 2022  
  
## 3\. Whatâs New in Enlight 360Â° v8.5.2Â¶

  * **Dual Factor Authentication (TOTP):**  
Introduces two-factor authentication, validating user identity via a time-based OTP during login for increased security.

  * **Multi-Threshold Configuration for NIC Packets and Bandwidth Monitoring:**  
Enables configuring multiple alert thresholds to fine-tune monitoring of NIC packets and bandwidth.

  * **Monitoring Parameter Enabling:**  
Devices automatically enable monitoring parameters based on detected OS types during discovery.

  * **Go-lang Migration for Cron Services:**  
VM List, VM Resources, SR List, and Network List cron services migrated to Golang for enhanced performance.

  * **WAN Link CSV Report Enhancement:**  
Includes 95th percentile statistics for transmit and receive values in WAN link CSV reports.

  * **Hostname Display in VM List:**  
Adds hostname column visibility in VM List for better VM identification.

  * **Device Dashboard UI Update:**  
Provides a clear, real-time graphical dashboard of device health and performance with faster device operation access.




## 4\. Bugs FixedÂ¶

  * Fixed log generation issue when email ticketing was disabled.
  * Enabled export of IAM mail settings. 
  * Removed unwanted logs from device update history.



## 5\. Upgrade ImpactÂ¶

  * Only licensed modules update; others unaffected. 
  * Enlight 360Â° requires HTTPS environment. 
  * Valid SSL certificate necessary.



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

For versions 8.5 and below, ESDS has announced End of Life plans and recommends timely upgrades.

Version | EOL Announcements | EOE Dates | EOL Dates  
---|---|---|---  
8.5 and below | September 1st, 2023: EoL announced â upgrade recommended | September 1st, 2023: End-of-Engineering â no further support | September 1st, 2023: End-of-Life support ended
