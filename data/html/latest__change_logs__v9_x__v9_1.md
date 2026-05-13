---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_1/"
title: "v9.1 ReleaseÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:17.888248+00:00"
---

# v9.1 ReleaseÂ¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.1 version is now available. This document highlights the newly introduced features and enhancements incorporated in this release. The update includes new advancements over the previous version, Enlight 360Â° v9.0.1.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.1 | 1st March 2024  
  
## 3\. Whatâs New in Enlight 360Â° v9.1Â¶

  * **Transition to Rocky Linux OS v9.2**  
Rocky Linux provides stability, security, and compatibility, ensuring enhanced performance and reliability.

  * **Kubernetes Upgrade**  
Upgraded to v1.28.6 for improved performance and features.

  * **Docker Upgrade**  
Upgraded to v25.0.3 for enhanced container management capabilities.




### 3.1 Cloud Module EnhancementsÂ¶

  * **New Directory Type: Microsoft AD**  
Users can now choose between Microsoft AD and simple AD for increased flexibility.

  * **Database as a Service (DBaaS)**  
Users can create databases from options including MS SQL, MySQL, PgSQL, Oracle, and MariaDB.

  * **Custom Ports in NSX**  
Allows creation of custom network ports for smoother traffic management and tailored configurations.




## 4\. Bugs FixedÂ¶

Bug ID | Description  
---|---  
CIP-4304 | Exposure of sensitive information in source code vulnerability in IAM setting templates.  
CIP-4664 | In email debug message, made email ID and password hidden.  
  
## 5\. Upgrade ImpactÂ¶

  * Module-wise upgrade: only licensed modules update; others remain unaffected. 
  * Support for Rocky Linux introduced; step-by-step upgrade instructions provided separately. 
  * Enlight 360Â° operates only in HTTPS environment. 
  * Valid SSL certificate required. 



## 6\. Known LimitationsÂ¶

  * HSM Disk Encryption is compatible only with VMware Hypervisor. 
  * Cannot create a new VM with the same name as a previously deleted VM. 
  * Single project may have multiple owners. 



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

For versions 8.7 and below, ESDS recommends upgrading to the latest version.

Version | EOL Announcements | EOE Effective Dates | EOL Effective Dates  
---|---|---|---  
8.7 and below | Mar 1, 2024: End-of-Life (EoL) â Customers should begin transitioning to the latest version. | Mar 1, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs will no longer be actively supported. | Mar 1, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support.
