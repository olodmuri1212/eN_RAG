---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_7_2/"
title: "Release  v9.7.2Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:00.477503+00:00"
---

# Release v9.7.2Â¶

## 1\. IntroductionÂ¶

The upcoming release of Enlight 360Â° v9.7.2 introduces three powerful new capabilities designed to accelerate infrastructure automation, empower developers with native platform tooling, and deliver enterprise-grade data protection â enabling a more programmable, resilient, and governance-ready cloud experience for every customer.

  * Terraform & IaC Integration: Enables fully declarative infrastructure provisioning through Terraform, with built-in drift detection and policy enforcement to ensure every change is governed, auditable, and compliant.

  * SDK & CLI Tooling: Delivers language-native SDKs for Python, Go, Java, and Node.js alongside an enhanced full-platform CLI and native CI/CD pipeline integration, giving developers complete programmatic control over the platform.

  * Backup & Restore Platform: Provides unified, enterprise-grade backup and recovery for VMs, disks, databases, and configurations â with automated scheduling, multi-target storage, point-in-time restore, and AES-256 encryption at rest.




## 2\. About this ReleaseÂ¶

**Product** : Enlight 360Â°  
**Version** : v9.7.2  
**Date of Release** : 1st May 2026

## What's New in Enlight 360Â° v9.7.2Â¶

**1\. Terraform & IaC Integration :**

  * Infrastructure as Code: Provision all Enlight 360Â° resources â VMs, storage, networking, VPCs, and security groups â through declarative Terraform configuration files. Full plan, apply, destroy, and state management with rollback-safe execution.

  * Continuous Drift Detection: A continuous reconciliation loop monitors live infrastructure against the declared Terraform state. Any unauthorized or out-of-band changes are immediately flagged as drift events in the management console, with configurable alerts and optional auto-remediation.

  * Policy-as-Code Enforcement via OPA: Open Policy Agent (OPA) validates every `terraform plan` against governance rules defined in Rego. Non-compliant configurations are blocked at the CI/CD gate before apply is permitted, with pre-built policy bundles for common compliance requirements including security group rules, mandatory tagging, and region restrictions.

  * Rollback-Safe Execution: Every apply operation records a pre-change snapshot. Failed applies automatically revert to the last known-good state, with change history retained for 12 months for full audit traceability.




**2\. SDK & CLI Tooling :**

  * Multi-Language SDKs: Officially supported SDKs for Python, Go, Java, and Node.js give developers language-native access to all platform capabilities â VM lifecycle, storage, networking, GPU, and billing operations. All SDKs are auto-generated from the platform OpenAPI specification to guarantee parity, and support PAT and OAuth 2.0 client credentials authentication.

  * Enhanced CLI: The Enlight 360Â° CLI now delivers full-platform command coverage across VMs, storage, networking, VPCs, GPU node pools, and billing operations. Structured JSON and YAML output modes support scripting and automation. Named configuration profiles enable seamless switching between multiple environments (dev, staging, production) without re-authentication.

  * CI/CD Integration: Native CI/CD integration templates for Jenkins, GitHub Actions, GitLab CI/CD, and Azure DevOps embed Enlight 360Â° operations directly into automated delivery pipelines. OIDC-based keyless authentication is supported for GitHub Actions and GitLab CI/CD. All pipeline-triggered operations are logged to the Enlight 360Â° Audit Log with full pipeline source metadata for end-to-end traceability.




**3\. Backup & Restore Platform**

  * Comprehensive Protection: Unified backup for VMs, persistent disks. Automated scheduling with configurable retention policies ensures every workload is protected without manual intervention.

  * Point-in-Time Restore: Restore any VM, to any point in time within the retention window. Supports both restore-in-place and restore-to-new modes for maximum recovery flexibility with zero impact on running workloads.

  * Data Protection at Rest: All backup data is securely protected at rest.




## 4\. Prerequisites to Install/UpgradeÂ¶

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
  
## 5\. End of Life (EoL)Â¶

For versions below **v9.5 of Enlight 360Â°** , the following end-of-life schedule applies. ESDS recommends upgrading to the latest version at your earliest convenience.

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.5 | **July 1st, 2024** â End-of-Life announcement. Customers below v9.2 should begin transitioning to the latest version. | **July 1st, 2024** â End-of-Engineering. No further bug fixes, workarounds, or service packs will be provided. | **July 1st, 2024** â End-of-Life. ESDS will no longer provide technical support.  
  
## 6\. Supporting DocumentsÂ¶

  * [Whitepaper v9.7.2](https://docs.enlightcloud.com/latest/change_logs/v9.x/Whitepaper_v9_7_2.pdf)
  * [Datasheet v9.7.2](https://docs.enlightcloud.com/latest/change_logs/v9.x/DataSheet_v9_7_2.pdf)


