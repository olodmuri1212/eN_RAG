---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_5_1/"
title: "Release v9.5.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:07.431423+00:00"
---

# Release v9.5.1Â¶

## 1\. IntroductionÂ¶

The **Enlight 360Â° v9.5.1** version is now available.  
This document highlights the recently introduced features and enhancements incorporated into the current Enlight 360Â° with the release of **v9.5.1**.  
The update includes new advancements and features not present in the previous version.

## 2\. About this ReleaseÂ¶

  * **Product** : Enlight 360Â° 
  * **Version** : v9.5.1 
  * **Date of Release** : 1st September 2025 



## 3\. Whatâs New in Enlight 360Â° v9.5.1Â¶

  1. **Reboot Requirement Reporting** : Easily see how many of your devices require a reboot after patching, so you can plan maintenance windows and minimize downtime. 
  2. **System Compliance Report** : Access a complete compliance report of your infrastructure directly from the portal, helping you stay audit-ready and aligned with security standards. 
  3. **Automated Scanning & Patching**: Save time with automated detection and application of patches, ensuring your systems are always up to date with minimal manual effort. 
  4. **Patch-wise CVE Data** : Get clear visibility of vulnerabilities (CVE data) addressed by each patch, helping you prioritize critical updates and strengthen security. 
  5. **Service Control from Portal** : Discover services running on your devices and perform actions like start, stop, and restart directly from the portal â no need to log in to each machine. 
  6. **SDN Plug-and-Play Capability** : Simplified SDN integration lets you quickly extend and connect your networks without complex setup, making it easier to scale and adapt to business needs. 
  7. **Multi-Region & Multi-POD Verified**: Run workloads seamlessly across multiple regions and PODs with confidence, ensuring high availability and global reach for your applications. 
  8. **Bulk VM Downtime Deletion** : Remove downtime entries for multiple virtual machines in one go, saving time and reducing manual effort during cleanup. 
  9. **IOPS Recommendations via Cloud Advisor** : Receive intelligent IOPS (performance) recommendations and apply them directly through the portal, optimizing storage performance for your workloads. 



## 4\. Architecture ChangesÂ¶

  1. **Redesigned Modules** : IPAM, Quota, and Cost Analysis modules have been redesigned and unified within the cloud platform. Clients now get faster access to critical apps like quotas, billing, and IP management with a consistent experience. 
  2. **Upgraded Tech Stack** : Key modules like ADAAS, DBAAS, Cloud Billing, Node Server, InfluxDB, and Patch Management have been upgraded â delivering better performance, scalability, and reliability for your workloads. 
  3. **Online User Manual** : Product documentation is now available as HTML pages (via MkDocs), giving you an easy-to-navigate online user manual for quick guidance. 
  4. **Enhanced POD Registration** : Ensures each POD connects exclusively to a single cloud service. 



### 4.1 Tech Stack UpgradesÂ¶

Module | Component | New Version  
---|---|---  
ADaaS, DBaaS, Billing Service | Python | 3.12  
| MariaDB | 11.4  
| Django | 5.2  
| Node | 22  
Patch Management | Flask | 3.0.3  
| Flask-Cors | 4.0.0  
| Flask-Pydantic | 0.11.0  
| Flask-restx | 1.3.0  
| Flask-SQLAlchemy | 3.1.1  
  
## 5\. Bugs FixedÂ¶

  * URL monitoring domain blacklist issue 
  * Suspended VM displayed as base VM for HSG 
  * VM false downtime issue 
  * Credential verification while updating compute 
  * PDF report of the Resource Usage Graph not being generated (Monitoring Module) 
  * Reporting Module â Filters inside the templates not working properly 
  * Fix Log Rotation Script & Update pt-archiver Tool 
  * "SW Details" option not working under Device Dashboard in Enlight 360Â° v9.0 onwards 



## 6\. Known LimitationsÂ¶

  * The **HSM Disk Encryption** feature is currently compatible only with VMware Hypervisor environments. Extension to other environments is planned for future releases. 
  * HSM encryption now indicates if disks or VMs are encrypted. _Note: Encrypting any disk or VM is currently unavailable._
  * You cannot create a new virtual machine with the same name as a previously deleted VM. 
  * A single project can currently have multiple owners. 



## 7\. Prerequisites to Install/UpgradeÂ¶

#### System Requirements:Â¶

  * **Hardware/OS** : Rocky Linux v9.2 installed on Physical/Virtual server 
  * **vCPU** : Minimum 16 vCPU 
  * **RAM** : 24 GB 
  * **Disk** : 140 GB (SSD) 



#### Partitions:Â¶

  * `/boot` â Standard Partition â 1 GB 
  * `/swap` â LVM â 1 GB 
  * `/` â ext4 with LVM â Minimum 140 GB disk space 



## 8\. End of Life (EoL)Â¶

For versions below **v9.2 of Enlight 360Â°** , future end-of-life plans apply. ESDS recommends upgrading to the latest version at your earliest convenience. 

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.2 | July 1st, 2024: End-of-Life (EoL) announcement â Customers should begin transitioning to the latest version of Enlight 360Â°. | July 1st, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs will no longer be supported. | July 1st, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support.  
  
## 9\. Supporting DocumentsÂ¶

  * [Whiltepaper v9.5.1](https://docs.enlightcloud.com/latest/change_logs/v9.x/Whitepaper_v9_5_1.pdf)
  * [Datasheet v9.5.1](https://docs.enlightcloud.com/latest/change_logs/v9.x/DataSheet_v9_5_1.pdf)


