---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v9.x/v9_6/"
title: "Release v9.6Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:06.285216+00:00"
---

# Release v9.6Â¶

Your browser does not support the video tag. 

## 1\. IntroductionÂ¶

The **Enlight 360Â° v9.6** version is now available. This release delivers key enhancements that improve usability, automation, and system visibility. Major updates include the new **Dark Theme** , **End-User Feedback Module** , **flexible VM Scaling with Reboot** , and smarter **Datastore Capacity Management**.

Additional improvements such as **Third-Party Patch Scanning** , **Dynamic Consumer Scaling** , **Lag Monitoring** , and the enhanced **Device Utilization Dashboard** further strengthen operational efficiency and provide a smoother, more intuitive user experience.

## 2\. About this ReleaseÂ¶

  * **Product** : Enlight 360Â°
  * **Version** : v9.6
  * **Date of Release** : 1st November 2025



## 3\. Whatâs New in Enlight 360Â° v9.6Â¶

  1. **Dark Theme Introduction** : The portal now supports a modern, visually ergonomic dark theme designed to reduce eye strain and provide a customizable, contemporary experience. It ensures visual consistency across all modules, offers seamless switching between light and dark modes, and aligns with accessibility and Cloud UI standards.

  2. **Customer Feedback for Enlight 360Â°** : Introduced a new feedback feature enabling customers to share CSAT, NPS, and Support ratings directly from the portal. Users can now provide structured feedback and comments, driving continuous service improvement through real insights.

  3. **Scale with Reboot Option** : Added a âScale with Rebootâ mode alongside âFixed Sizeâ and âScale Without Rebootâ. This provides flexibility to balance VM performance and downtime preferences during scaling operations.

  4. **Intelligent Storage Selection** : The platform now intelligently tracks datastore utilization and provisioning to enhance capacity management. It prevents resource overuse and optimizes storage allocation based on usage and provisioning patterns.

  5. **Third-Party Patch Scanning and Upgrade** : Support added for scanning and upgrading third-party patches. Linux systems support both scanning and upgrades, while Windows supports scanning only. This feature enhances compliance visibility and automates patch security operations.

  6. **Dynamic Scaling of Consumers** : Monitoring components now automatically scale based on workload demand. This adaptive scaling optimizes performance, reduces operational overhead, and ensures consistent system reliability.

  7. **Lag Monitoring in New UI** : Introduced lag monitoring within the redesigned interface for real-time performance tracking and faster issue resolution.

  8. **Device Utilization Dashboard (Pie Chart Visualization)** : Users can now view device utilization in pie charts that show proportional usage, device names, values, and percentages. An optional detailed list complements the visual view with exact utilization details.




## 4\. Enhancements and FixesÂ¶

  1. **Restrict VM Deletion & Clone Running VMs**:

  2. Active virtual machines can no longer be deleted.

  3. Cloning is now supported for running VMs, improving flexibility for testing and replication while safeguarding critical workloads.

  4. **API Security Graph Enhancement** :

  5. Introduced an API Security Graph that visualizes patch severity levels (Critical, High, Medium, Low) along with vulnerability details.

  6. Enhances transparency and strengthens system risk management.



### 4.1 Tech Stack UpgradesÂ¶

Module | Component | New Version  
---|---|---  
Patch Management | MariaDB | 11.4.8  
| Flask | 3.0007.8  
  
## 5\. Known LimitationsÂ¶

  * The **HSM Disk Encryption** feature is currently compatible only with VMware Hypervisor environments. Compatibility expansion is planned in upcoming updates.
  * HSM encryption now indicates if disks or VMs are encrypted. _(Note: encrypting new disks or VMs is currently unavailable.)_
  * You cannot create a new virtual machine with the same name as a previously deleted VM.
  * A single project may currently have multiple owners.
  * For Windows systems, only third-party patch scanning is supported â patch installation is unavailable.



## 6\. Prerequisites to Install/UpgradeÂ¶

### System RequirementsÂ¶

Specification | Requirement  
---|---  
**Hardware/OS** | Rocky Linux v9.2 installed on Physical/Virtual server  
**vCPU** | Minimum 16 vCPU  
**RAM** | 24 GB  
**Disk** | 140 GB (SSD)  
  
### PartitionsÂ¶

Mount Point | Type | Size  
---|---|---  
`/boot` | Standard Partition | 1 GB  
`/swap` | LVM | 1 GB  
`/` | ext4 with LVM | Minimum 140 GB  
  
## 7\. End of Life (EoL)Â¶

For versions below **v9.2 of Enlight 360Â°** , the following end-of-life schedule applies. ESDS recommends upgrading to the latest version at your earliest convenience.

Version | EoL Announcements | EoE Effective Dates | EoL Effective Dates  
---|---|---|---  
Below v9.2 | **July 1st, 2024** â End-of-Life announcement. Customers below v9.2 should begin transitioning to the latest version. | **July 1st, 2024** â End-of-Engineering. No further bug fixes, workarounds, or service packs will be provided. | **July 1st, 2024** â End-of-Life. ESDS will no longer provide technical support.  
  
## 8\. Supporting DocumentsÂ¶

  * [Whiltepaper v9.6](https://docs.enlightcloud.com/latest/change_logs/v9.x/Whitepaper_v9_6.pdf)
  * [Datasheet v9.6](https://docs.enlightcloud.com/latest/change_logs/v9.x/DataSheet_v9_6.pdf)


