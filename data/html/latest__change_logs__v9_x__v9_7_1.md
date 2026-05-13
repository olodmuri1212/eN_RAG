---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_7_1/"
title: "Release v9.7.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:01.638783+00:00"
---

# Release v9.7.1Â¶

## 1\. IntroductionÂ¶

The **April 01, 2026 release of Enlight 360Â° v9.7.1** introduces three powerful new capabilities designed to strengthen platform security, modernize API management, and enhance infrastructure efficiency delivering a more secure, scalable, and high-performance cloud experience for every customer.

  * API Gateway as a Service: Enables secure and efficient API management through a centralized gateway, offering request routing, traffic control, and enhanced visibility to ensure scalable and reliable service communication.

  * Virtualization Solution (Proxmox/KVM): Delivers a robust and scalable virtualization environment for efficient VM management, optimized resource utilization, and improved infrastructure performance and flexibility.

  * Enlight SSO: Provides centralized identity and access management with secure authentication, Single Sign-On (SSO), and role-based access control, ensuring enhanced security and seamless user access across the platform.




## 2\. About this ReleaseÂ¶

**Product** : Enlight 360Â°  
**Version** : v9.7.1  
**Date of Release** : 1st April 2026

## 3\. Whatâs New in Enlight 360Â° v9.7.1Â¶

**1\. API Gateway as a Service:**

  * Centralized API Traffic Management: Acts as a single, secure entry point for all incoming API requests, enabling better control, governance, and management of API interactions across applications and services.

  * Intelligent Request Routing & Load Distribution: Efficiently routes incoming requests to appropriate backend services and distributes traffic to ensure optimal performance, high availability, and minimal latency.

  * Comprehensive API Security: Implements robust security measures including authentication, authorization, and protection against unauthorized access, ensuring secure communication between systems and users.

  * Rate Limiting & Traffic Control: Enforces usage limits and throttling policies to prevent system overload, manage traffic spikes, and ensure fair resource utilization across all users and services. 

  * Monitoring, Analytics & Visibility: Provides real-time insights into API usage, performance metrics, and error tracking, enabling proactive monitoring, troubleshooting, and optimization of API performance.




**2\. Virtualization Solution (Proxmox/KVM) :**

  * Enterprise-Grade Virtual Machine Management: Enables efficient creation, deployment, and lifecycle management of virtual machines using Proxmox and KVM, providing a robust and scalable virtualization environment.

  * Optimized Resource Utilization: Maximizes the use of physical infrastructure by efficiently allocating CPU, memory, and storage resources across virtual machines, reducing wastage and improving performance.

  * Scalable & Flexible Infrastructure: Supports dynamic scaling of virtual environments to accommodate changing workloads and business requirements, ensuring flexibility and future readiness.

  * High Availability & Business Continuity: Provides built-in failover mechanisms and system reliability features to ensure minimal downtime and uninterrupted service availability.

  * Centralized Monitoring & Control: Offers a unified interface for monitoring performance, managing virtual resources, and controlling infrastructure operations, simplifying administration and improving operational efficiency.




**3\. Enlight SSO :**

  * Centralized Identity & Access Management: Provides a unified platform to manage user authentication and authorization across all applications and services. It eliminates fragmented access control systems by centralizing user identity management, ensuring consistent security policies and simplified administration.

  * Single Sign-On (SSO) Enablement: Allows users to securely access multiple applications with a single set of credentials. This reduces login friction, enhances user experience, and improves productivity while maintaining secure session handling across systems.

  * Role-Based Access Control (RBAC): Enables administrators to define and manage user roles and permissions effectively. This ensures that users have appropriate access levels based on their responsibilities, strengthening security and governance.

  * Standards-Based Integration: Supports widely adopted authentication protocols such as OAuth 2.0, OpenID Connect, and SAML, allowing seamless integration with enterprise applications, third-party services, and identity providers.

  * Advanced Security Capabilities: Includes features such as multi-factor authentication (MFA), token-based authentication, session management, and secure credential handling to protect against unauthorized access and security threats.




## 4\. Known LimitationsÂ¶

  * The **HSM Disk Encryption** feature is currently supported only for VMware Hypervisor environments. Compatibility for additional hypervisors is planned.
  * HSM encryption currently indicates encryption status only; encrypting new disks or VMs is not available.
  * Creating a new virtual machine with the same name as a previously deleted VM is not supported.
  * A single project can currently have multiple owners.



## 5\. Prerequisites to Install/UpgradeÂ¶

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

## 6\. End of Life (EoL)Â¶

For versions below **v9.5 of Enlight 360Â°** , the following end-of-life schedule applies. ESDS recommends upgrading to the latest version at your earliest convenience.

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.5 | **July 1st, 2024** â End-of-Life announcement. Customers below v9.2 should begin transitioning to the latest version. | **July 1st, 2024** â End-of-Engineering. No further bug fixes, workarounds, or service packs will be provided. | **July 1st, 2024** â End-of-Life. ESDS will no longer provide technical support.  
  
## 7\. Supporting DocumentsÂ¶

  * [Whitepaper v9.7.1](https://docs.enlightcloud.com/latest/change_logs/v9.x/Whitepaper_v9.7.1.pdf)
  * [Datasheet v9.7.1](https://docs.enlightcloud.com/latest/change_logs/v9.x/DataSheet_v9.7.1.pdf)


