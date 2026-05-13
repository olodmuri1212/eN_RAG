---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_6_1/"
title: "Release v9.6.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:05.110577+00:00"
---

# Release v9.6.1Â¶

Your browser does not support the video tag. 

## 1\. IntroductionÂ¶

The **Enlight 360Â° v9.6.1** version is now available. This release introduces advanced infrastructure capabilities, enhanced monitoring intelligence, and stronger automation-driven operations. 

Version **v9.6.1** builds on the stability of previous releases and focuses on enabling **GPU workloads** , improving **identity and access management** , delivering **smarter insight monitoring** , and expanding **automation support** through a new command-line interface. These capabilities significantly enhance platform scalability, visibility, and operational control.

## 2\. About this ReleaseÂ¶

**Product** : Enlight 360Â°  
**Version** : v9.6.1  
**Date of Release** : 1st January 2026

## 3\. Whatâs New in Enlight 360Â° v9.6.1Â¶

**1\. Self-Service GPU as a Service (GPUaaS):** Enlight 360Â° introduces Self-Service GPU as a Service (GPUaaS), enabling customers to independently create and manage GPU-enabled virtual machines.

**Key capabilities include:**

  * Real-time GPU availability visibility
  * Quota-based GPU allocation
  * Transparent request handling when GPU resources are unavailable
  * Integrated monitoring for GPU utilization, performance, and health 



This ensures reliable, scalable, and performance-driven GPU workload management directly from the platform.

**2\. Enlight Command Line Interface (CLI):** The newly introduced **Enlight CLI** allows users to interact with the platform using the command line.

**Key benefits include:**

  * Automation-friendly infrastructure operations
  * Script-based provisioning and lifecycle management
  * Seamless integration with CI/CD pipelines
  * Reduced dependency on the UI for operational tasks 



This feature empowers DevOps teams with faster, more flexible infrastructure control.

**3\. Insight Monitoring Correlation â Dynamic Graphs, Dashboards & Reporting:** The **Insight Monitoring Correlation** framework has been enhanced to deliver deeper operational visibility.

**Key benefit include:**

  * Live dashboards
  * Real-time dynamic charts
  * Advanced reporting capabilities 



The system correlates data across compute, storage, network, and application layers, enabling faster root cause analysis and more informed operational decisions through customizable visualizations.

## 4\. Enhancements and FixesÂ¶

**1\. Tenant Owner Network Interface Deletion:** Tenant Owners can now delete VM network interfaces directly from the portal, improving operational autonomy while enabling faster cleanup of unused interfaces and better network organization.

**2\. Detach Networks from Virtual Machines:** Users can detach network interfaces from virtual machines without recreating them, simplifying network reconfiguration, accelerating troubleshooting, and reducing operational downtime.

**3\. Keycloak Integration with Enlight 360Â°:** Enlight 360Â° now integrates with Keycloak to deliver enterprise-grade identity and access management, enabling Single Sign-On and centralized authentication through OAuth2, OpenID Connect, and SAML for improved security and compliance.

**4\. Dynamic CIDR Support for Windows VM Cloud-Init:** Dynamic CIDR allocation is now supported during Windows VM provisioning, automating network configuration, eliminating manual IP assignment, and improving scalability while reducing configuration errors.

**5\. Disk IOPS Monitoring in Insight Correlation:** Disk IOPS metrics are now available in Insight Monitoring Correlation, allowing users to analyze real-time and historical disk performance alongside CPU, memory, and network data for proactive troubleshooting and capacity planning.

**6\. Segregation of System and Third-Party Patches:** Patch Management now clearly separates operating system patches from third-party application patches, improving visibility, enabling selective patching, and simplifying compliance and audit reporting.

**7\. System Reboot Management Enhancements:** Enhanced reboot management provides clear visibility into systems requiring restarts after patching and allows reboots to be scheduled within defined maintenance windows to minimize business disruption.

**8\. Third-Party Software Deployment for Windows:** Enlight 360Â° now supports centralized deployment of third-party software on Windows systems, reducing manual effort, ensuring software consistency, and improving overall endpoint standardization and efficiency.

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

  * [Whitepaper v9.6.1](https://docs.enlightcloud.com/latest/change_logs/v9.x/Whitepaper_v9_6_1.pdf)
  * [Datasheet v9.6.1](https://docs.enlightcloud.com/latest/change_logs/v9.x/DataSheet_v9_6_1.pdf)


