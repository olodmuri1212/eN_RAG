---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_5/"
title: "Release v9.5Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:08.597715+00:00"
---

# Release v9.5Â¶

## 1\. IntroductionÂ¶

The **Enlight 360Â° v9.5** version is now available.  
This document aims to highlight the recently introduced features and enhancements incorporated into the current Enlight 360Â° with the release of v9.5 The update includes new advancements and features not present in the previous version, Enlight 360Â° v9.5.

## 2\. About this ReleaseÂ¶

  * **Product** : Enlight 360Â° 
  * **Version** : v9.5 
  * **Date of Release** : 1st July 2025 



## 3\. Whatâs New in Enlight 360Â° v9.5Â¶

### 3.1 North-South Firewall Groups with Billing IntegrationÂ¶

**Purpose: Secure external traffic and improve visibility into firewall-related costs.**

**Key Capabilities:**

  * Define and apply inbound/outbound firewall rules at the router/edge level.
  * Centralized policy and rule management for external-facing services.
  * Integrated cost visibility for firewall rules, policies, and groups.
  * Supports project-wise cost tracking in multi-tenant environments.
  * Integrated with the Cost Analysis Module for daily/monthly trends.



**Use Cases:**

Scenario | Benefit  
---|---  
Web Server Protection | Allow only HTTP/HTTPS on internet-facing VMs.  
Limit SSH Access | Restrict SSH access to internal traffic only.  
Secure API Gateways | Permit traffic only from trusted IPs.  
Optimize Firewall Spend | Identify and remove unused policies to reduce billing.  
  
### 3.2 Unified Service DashboardÂ¶

**Purpose: Centralized view and quick access to all services with one-click actions.** Highlights:

  * Single-pane view of services like VMs, DB, Directory Services, Monitoring, IPAM, SIEM, Billing, Quota, Reports, Helpdesk.
  * Hover-based quick action launcher (e.g., Create VM/DB/AD/Security Group).
  * Designed for faster navigation and improved productivity.



### 3.3 Cost Analysis & Billing ModuleÂ¶

**Purpose: Enable client-specific, transparent, and optimized usage tracking.** Enhancements:

  * Unified cost view across all VM types (static, dynamic, cloned, HSG-based).
  * Custom rate configuration per client.
  * Detailed compute cost breakdown: vCPU, RAM, Disk, IOPS.
  * Transparent network billing: Public IPs, Routers, Subnets, Security Groups, Firewall Policies.
  * Project-specific cost insights for multi-tenant environments.



### 3.4 Patch Manager UpgradesÂ¶

**Purpose: Simplify patch visibility, scheduling, and deployment actions.** Key Features:

  * Full agent details with patch compliance reports.
  * NVD-based risk visibility.
  * Remote reboot & patch deployment for Linux and Windows.
  * Smart patch scheduling and deployment history tracking.
  * Easy UI navigation across features.



## 4\. EnhancementsÂ¶

### 4.1 Redesigned Login Page:Â¶

  * Health Dashboard: Live view of service uptime and status.
  * OpenStack Neutron Plug-and-Play: Simplified networking orchestration.
  * Multi-Tenant Security: Isolated visibility and scoped access across tenants.
  * Optimized Container Images: Smaller sizes, faster boot, better performance.



### 4.2 Technology UpgradesÂ¶

Component | New Version  
---|---  
Python | 3.12  
MariaDB | 11.4  
Golang | 1.24  
Django | 5.2  
  
## 5\. Architecture & Tech Stack UpdatesÂ¶

### 5.1 Core Platform EnhancementÂ¶

  * Health Dashboard: Live view of service uptime and status.
  * OpenStack Neutron Plug-and-Play: Simplified networking orchestration.
  * Multi-Tenant Security: Isolated visibility and scoped access across tenants.
  * Optimized Container Images: Smaller sizes, faster boot, better performance.



## 6\. Bugs FixedÂ¶

Description  
---  
Resolved the POD service start/stop issue on Rocky OS.  
  
## 6\. Known Limitations of Enlight 360Â°Â¶

  * Kindly note that the HSM Disk Encryption feature is currently compatible only with VMware Hypervisor environments. We're working on extending compatibility in upcoming updates. Thank you for your understanding.
  * HSM encryption now indicates if disks or VMs are encrypted. Please note that encrypting any disk or VM is currently unavailable.
  * You wonât be able to create a new virtual machine with the same name as a previously deleted VM.
  * Currently, it is possible for a single project to have multiple owners. 



## 7\. Prerequisites to Install/UpgradeÂ¶

**System Requirements:** |   
---|---  
Hardware with OS | Rocky Linux v9.2 installed on a Physical or Virtual server  
vCPU | 16 vCPU minimum  
RAM | 24 GB  
Disk | 140 GB (SSD)  
Partitions: | Partitions:  
| /boot Standard Partition 1 GB  
| /swap LVM 1 GB  
| / ext4 with LVM 140 GB minimum disk space  
  
## 8\. End of Life (EoL)Â¶

For versions below **v9.2 of Enlight 360Â°** , future end-of-life plans apply. ESDS recommends upgrading to the latest version at your earliest convenience. 

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.2 | July 1st, 2024: End-of-Life (EoL) announcement â Customers below v9.2 of Enlight 360Â° should begin |  |   
transitioning to the latest version of Enlight 360Â°. | July 1st, 2024: End-of-Engineering (EoE) â Service releases, bug fixes, workarounds, and service packs for below v9.2 of Enlight 360Â° will no longer be actively supported by |  |   
ESDS. | July 1st, 2024: End-of-Life (EoL) â ESDS will no longer provide technical support for below v9.2 of Enlight 360Â°. |  | 
