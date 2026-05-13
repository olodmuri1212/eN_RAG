---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_3_1/"
title: "Release v9.3.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:12.059005+00:00"
---

# Release v9.3.1Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v9.3.1 version is now available. This document highlights the recently introduced features and enhancements incorporated into this release. The update includes new advancements not present in the previous version.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v9.3.1 | 1st January 2025  
  
## 3\. Whatâs New in Enlight 360Â° v9.3.1Â¶

  * **Cost Analysis Based on Allocation:** Admins can conduct cost analysis based on resource allocation, providing tenants with accurate, itemized charges. The system aggregates allocation data, applies region-specific pricing, and displays dashboards with allocation details. Errors in data are logged, and admins are notified. 
  * **Default Metric Rates Management:** Admins can define and adjust default rates for metrics with CRUD operations. Consolidated views provide detailed information, including service, category, metric, and rate. 
  * **Project-Specific Metric Rates:** Admins can manage project-specific rates for metrics, including defining, updating, and viewing rates by project. Rates are displayed in categorized and segmented views for better clarity. 
  * **Audit Logs for Rate Changes:** All rate changes and price adjustments are logged with old price, new price, date, user, and reason. Logs are paginated and filterable for auditing. 
  * **Export Billing and Usage Data:** Users can export VM usage and billing details in CSV and PDF formats, including project ID, service, category, metric, rate, and usage amount. 
  * **Service Categories Management:** Admins can create, view, update, and delete service categories with attributes like name, title, and description. Pagination, unique name validation, and confirmation prompts are included. 
  * **Service Management:** CRUD functionality for services, ensuring unique names, paginated lists, and proper handling of associated entries during deletions. 
  * **Metric Management:** Admins can manage metrics by creating, viewing, updating, and deleting them, with automatic cleanup of associated records during deletion. 
  * **Unit Management for Metrics:** Predefined units can be assigned to metrics during creation or updates, with updates propagating automatically. 
  * **Metrics Management in Service Pages:** Admins can associate multiple metrics using autocomplete and view metrics with units directly on the service list. 



## 4\. Upgrade ImpactÂ¶

  * Only licensed modules will update; others remain unaffected. 
  * Enlight 360Â° requires an **HTTPS** environment. 
  * A valid SSL certificate is required. 



## 5\. Bugs FixedÂ¶

Description  
---  
**Lag Monitoring Issue:** Fetch the LUN Name from Hypervisor, save to DB, and verify in the Storage List.  
**RabbitMQ Issue:** Fixed Lag Monitoring service unresponsiveness when the RabbitMQ connection is lost.  
  
## 6\. Known LimitationsÂ¶

  * HSM Disk Encryption is currently compatible only with VMware Hypervisor environments. 
  * HSM encryption indicates if disks or VMs are encrypted; encrypting disks or VMs is unavailable. 
  * Creating a new VM with the same name as a previously deleted VM is not possible. 
  * A single project can currently have multiple owners. 



## 7\. Prerequisites to Install/UpgradeÂ¶

### System RequirementsÂ¶

Requirement | Specification  
---|---  
Operating System | Rocky Linux v9.2 installed on a Physical or Virtual server  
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

For versions below **v9.2 of Enlight 360Â°** , future end-of-life plans apply. ESDS recommends upgrading to the latest version at your earliest convenience. 

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.2 | July 1st, 2024: End-of-Life (EoL) announcement â Customers should begin transitioning to the latest version of Enlight 360Â°. | July 1st, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs will no longer be supported. | July 1st, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support.
