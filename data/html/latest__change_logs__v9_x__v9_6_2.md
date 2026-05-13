---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_6_2/"
title: "Release v9.6.2Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:03.967521+00:00"
---

# Release v9.6.2Â¶

## 1\. IntroductionÂ¶

The **Enlight 360Â° platform version 9.6.2** is now available for use. This release builds upon the stability and performance of previous versions and introduces targeted enhancements aimed at improving operational planning, system reliability, and overall platform quality.

Key updates in v9.6.2 include VM usage forecasting to support proactive capacity planning in line with NCGTC requirements, the ability to perform multiple downtime deletions to streamline operational workflows as per ESDS requirements, and a set of bug fixes addressing identified issues from earlier releases. Collectively, these improvements enhance platform efficiency, usability, and reliability while maintaining backward compatibility with existing deployments.

## 2\. About this ReleaseÂ¶

**Product** : Enlight 360Â°  
**Version** : v9.6.2  
**Date of Release** : 1st February 2026

## 3\. Whatâs New in Enlight 360Â° v9.6.2Â¶

**1\. VM Usage Forecasting:**

  * Enables proactive capacity planning by predicting virtual machine utilization trends based on historical usage data.
  * Helps optimize infrastructure costs and resource allocation, reducing the risk of over-provisioning or performance bottlenecks.
  * Improves decision-making for future workload scaling and infrastructure expansion.



**2\. Multiple Downtime Delete:**

  * Allows administrators to delete multiple downtime records in a single operation, reducing manual effort and operational overhead.
  * Enhances accuracy and efficiency in downtime management, especially for large-scale environments.
  * Improves overall system usability and speeds up maintenance and cleanup activities.



## 4\. Enhancements and FixesÂ¶

**1.Bug Fixes:**

  * Resolves known issues identified in previous releases to improve platform stability and reliability.
  * Enhances system performance and ensures consistent behavior across core modules.
  * Reduces operational disruptions and improves end-user experience.



## 5\. Known LimitationsÂ¶

  * The **HSM Disk Encryption** feature is currently supported only for VMware Hypervisor environments. Compatibility for additional hypervisors is planned.
  * HSM encryption currently indicates encryption status only; encrypting new disks or VMs is not available.
  * Creating a new virtual machine with the same name as a previously deleted VM is not supported.
  * A single project can currently have multiple owners.



## 6\. Prerequisites to Install/UpgradeÂ¶

### System RequirementsÂ¶

Specification | Requirement  
---|---  
**Hardware/OS** | Rocky Linux v9.2 on Physical or Virtual Server  
**vCPU** | Minimum 16 vCPU  
**RAM** | 24 GB  
**Disk** | 140 GB (SSD)  
  
### PartitionsÂ¶

Mount Point | Type | Size  
---|---|---  
`/boot` | Standard Partition | 1 GB  
`/swap` | LVM | 1 GB  
`/` | ext4 with LVM | Minimum 140 GB  
  
* * *

## 7\. End of Life (EoL)Â¶

For versions below **v9.2 of Enlight 360Â°** , the following end-of-life schedule applies. ESDS recommends upgrading to the latest version at your earliest convenience.

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.2 | **July 1st, 2024** â End-of-Life announcement. Customers below v9.2 should begin transitioning to the latest version. | **July 1st, 2024** â End-of-Engineering. No further bug fixes, workarounds, or service packs will be provided. | **July 1st, 2024** â End-of-Life. ESDS will no longer provide technical support.  
  
## 8\. Supporting DocumentsÂ¶

  * [Whitepaper v9.6.2](https://docs.enlightcloud.com/latest/change_logs/v9.x/Whitepaper_v9_6_2.pdf)
  * [Datasheet v9.6.2](https://docs.enlightcloud.com/latest/change_logs/v9.x/DataSheet_v9_6_2.pdf)


