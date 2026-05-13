---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_0_1/"
title: "Release v9.0.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:19.044722+00:00"
---

# Release v9.0.1Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.0.1 version is now available. This document highlights the recently introduced features and enhancements incorporated into this release. The update includes new advancements over the previous version, Enlight 360Â° v9.0.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.0.1 | 1st January 2024  
  
## 3\. Whatâs New in Enlight 360Â° v9.0.1Â¶

### 3.1 Cloud Module EnhancementsÂ¶

  * **NSX Firewall Integration**  
Integration of firewall functionality in NSX providing Distributed Firewall for granular control and Gateway Firewall for perimeter protection. Features include micro-segmentation, dynamic policy management, and application-aware security.

  * **Personal Access Token (PAT) â Enhanced API Access**  
Introduces PAT functionality for secure access to Enlight 360Â° APIs. Users can generate portable tokens for specific clients or systems, enabling seamless and secure API access.

  * **Matomo Integration**  
Matomo analytics integration across VM lifecycle, User management, Device CRUD & Monitoring, and Network Discovery. Provides insights into user interactions, feature usage, and issue tracking.




> Upgrade to v9.0.1 today to leverage these new features and improvements.

## 4\. Assumptions and DependenciesÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Reverse proxy introduced in this release. 
  * Enlight 360Â° works only in HTTPS environment. 
  * Valid SSL certificate is required. 



## 5\. Known LimitationsÂ¶

  * HSM Disk Encryption is compatible only with VMware Hypervisor. 
  * Cannot create a new VM with the same name as a previously deleted VM. 
  * A single project may have multiple owners. 



## 6\. Prerequisites to UpgradeÂ¶

### System RequirementsÂ¶

Requirement | Specification  
---|---  
Operating System | CentOS 7.8 or later installed on Physical/Virtual server  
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

For versions 8.6 and below, ESDS recommends upgrading to the latest version.

Version | EOL Announcements | EOE Effective Dates | EOL Effective Dates  
---|---|---|---  
v8.6 and below | Jan 1, 2024: End-of-Life (EoL) â Customers should begin transitioning to the latest version. | Jan 1, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs will no longer be actively supported. | Jan 1, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support.
