---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_7/"
title: "Release v9.7Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:02.808726+00:00"
---

# Release v9.7Â¶

## 1\. IntroductionÂ¶

The **March 01, 2026 release v9.7** Enlight 360Â° introduces three key enhancements designed to strengthen operational visibility, governance control, and process efficiency across the platform

  * Real-Time Notification: Provides instant, detailed alerts for all VM lifecycle activities, improving transparency, monitoring, and operational responsiveness.
  * Policy & Compliance : Enables centralized management and secure access to compliance documents, certifications, and policy records to enhance governance transparency and regulatory readiness.
  * Workflow Automation: Introduces structured, policy-driven automation for VM lifecycle processes, reducing manual intervention and improving execution consistency and efficiency.



## 2\. About this ReleaseÂ¶

**Product** : Enlight 360Â°  
**Version** : v9.7  
**Date of Release** : 1st March 2026

## 3\. Whatâs New in Enlight 360Â° v9.7Â¶

**1\. Real-Time Notification:**

  * Instant Lifecycle Visibility: Delivers real-time alerts for all VM lifecycle activities, including provisioning, scaling, deletion, HSG updates, and GPU services.
  * Comprehensive Activity Insights: Provides detailed status, timestamps, and user-level information for every action performed.
  * Role-Based Transparency: Ensures secure, controlled notification access aligned with user roles and responsibilities.
  * Enhanced Monitoring & Auditability: Maintains complete event logs to strengthen operational oversight and compliance tracking.



**2\. Policy & Compliance :**

  * Centralized Compliance Management: Enables secure storage and management of certifications, audit reports, and policy documents in a single repository.
  * Governance & Trust Enablement: Provides customers transparent access to regulatory and security documentation.
  * Secure Access Control: Implements role-based permissions to safeguard sensitive compliance records.
  * Audit-Ready Documentation: Maintains version history and activity logs to support regulatory and audit requirements.



**3\. Workflow Automation :**

  * Automated Lifecycle Execution: Streamlines VM provisioning and management through predefined, automated workflows.
  * Policy-Driven Approvals: Enforces governance through configurable approval mechanisms.
  * Seamless Task Orchestration: Ensures structured, event-based process execution from request to completion.
  * Improved Efficiency & Reliability: Reduces manual effort, minimizes errors, and enhances operational consistency.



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

For versions below **v9.5 of Enlight 360Â°** , the following end-of-life schedule applies. ESDS recommends upgrading to the latest version at your earliest convenience.

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.5 | **July 1st, 2024** â End-of-Life announcement. Customers below v9.2 should begin transitioning to the latest version. | **July 1st, 2024** â End-of-Engineering. No further bug fixes, workarounds, or service packs will be provided. | **July 1st, 2024** â End-of-Life. ESDS will no longer provide technical support.  
  
## 8\. Supporting DocumentsÂ¶

  * [Whitepaper v9.7](https://docs.enlightcloud.com/latest/change_logs/v9.x/Whitepaper_v9.7.pdf)
  * [Datasheet v9.7](https://docs.enlightcloud.com/latest/change_logs/v9.x/DataSheet_v9.7.pdf)


