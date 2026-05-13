---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_2/"
title: "Release v8.2Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:35.328244+00:00"
---

# Release v8.2Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.2 version is now available. This release introduces new features and bug fixes to improve the previous version. The product unifies monitoring of all applications under one interface and license, simplifying operations.

## 2\. About This ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.2 | 1st November 2020  
  
### Environment ChangesÂ¶

  * Added two deployments for Auth service and Redis. 
  * Added 4 containers: PHP (1), Nginx (1), MySQL (1), Redis (1). 
  * PHP, MySQL, Nginx installed on VM. 
  * Auto Upgrade wizard included with Enlight 360Â° installation (K8 deployment). 
  * Added 3 RCA containers: remote-console, remote-console-guacd, remote-console-mysql.



## 3\. Compatible EnvironmentÂ¶

  * Supported on CentOS 7.6 and later versions.



## 4\. Whatâs New in Enlight 360Â° v8.2Â¶

  * **Auto Upgrade Availability:**  
Allows users to upgrade the application with a single click and receive future updates automatically.

  * **NIC Bandwidth Monitoring:**  
Part of basic monitoring to measure physical port bandwidth along with CPU and RAM on VMs.

  * **IPv6 Device Support:**  
New IPv6 devices added start monitoring like IPv4 devices, with assigned IPv6 saved and monitored.

  * **Multiple Count During VM Creation:**  
Allows creation of multiple VMs simultaneously depending on group hierarchy.

  * **Clone VM with Multiple Count:**  
Supports creating multiple clones with system-assigned names based on base VM's resources and configuration.

  * **Disk QoS:**  
Manages disk I/O performance, setting fixed Disk IOPS for VMs to avoid bottlenecks while maximizing resource usage.

  * **VM Actions Reflected in Billing:**  
VM creations and actions are automatically notified to billing and eMagic systems.

  * **Backup List for Each VM:**  
Stores vital backup information and integrates through APIs with Commvault and Veeam.

  * **Basic IP Firewall Rules (Security Groups):**  
Allows assigning IPv4 and IPv6 allow/deny rules to VMs via security groups during VM or VIF creation.

  * **Auto VLAN Allocation:**  
VLANs automatically allocated for new users upon registration.

  * **Automatic POD Selection:**  
System intelligently selects available PODs based on status (Active or Populated).

  * **Bulk Alerts Acknowledgement:**  
Allows acknowledging multiple alerts at once for server and network monitoring.

  * **Show All Unread Notifications on Dashboard:**  
Validates that alerts remain visible until read by the user.

  * **Disable/Enable Alerts During Maintenance Mode:**  
UI option to mute alerts system-wide during maintenance.

  * **Schedule Reports:**  
Allows users to schedule reports daily, weekly, or monthly on selected types.

  * **Remote Console Access:**  
Provides management and configuration of local and remote network computers.

  * **Auto-upgrade and Rollback:**  
Users can upgrade with a single click and rollback if OS compatibility issues arise.

  * **Alerts and Notification Visibility:**  
All alerts display device names and remain visible until read; multiple alerts can be read concurrently.

  * **SDN Features:**  
Enables users to create and manage networks, controllers, subnets, and assignments.

  * **VM Delete Cleans Resources:**  
Deletes VM resources (CPU, RAM, IP) and frees them for reuse upon VM deletion.




## 5\. LimitationsÂ¶

  * Supported OS: Linux (CentOS, Ubuntu), HP-UX, IBM AIX, ESXi, and multiple Windows versions. 
  * Auto-Upgrade requires system compatibility. 
  * IPv6 VM addition currently supported only via backend. 
  * Report scheduling based on hours; incomplete data risk if selecting partial current day times. 
  * Hyper-V data monitoring unavailable. 
  * Backup feature available only for new VMs. 
  * Clone VM currently unsupported on SDN. 
  * Different subnet addition provision for with/without SDN. 
  * Add VM form restructured to automate and simplify. 
  * VM CRUD operation improvements via queue based real-time communication. 
  * Auto POD Selection impacts Quota, Network, POD pages. 
  * HSG maximum limit required. 
  * VM list filter and export needed. 
  * Search queue enhancements required for VM clones and actions. 
  * SDN impacts IP pool fetch, quota, and related functionalities. 
  * HSG VM resources not updated in quota. 
  * SDN network details missing on Add VM page with SDN POD selection. 
  * Topology graph synchronization with auto discovery pending. 
  * Disk QoS available only for VMware currently, not Xen. 
  * Logging and debug slows system performance. 
  * Disk size set statically on VM unless recreated. 
  * Security group âallowâ only for IPv4 and IPv6 on Xen; âdenyâ needs development.



## 6\. Upgrade ImpactÂ¶

  * Only licensed modules update; others remain unaffected. 
  * Requires HTTPS environment and valid SSL certificate.



## 7\. Prerequisites to UpgradeÂ¶

Hardware with OS | Specification  
---|---  
CentOS 7.6+ | Physical or Virtual server  
vCPU | Minimum 16  
RAM | 24 GB  
Disk | 140 GB SSD  
  
### PartitionsÂ¶

Partition | Type | Size  
---|---|---  
/boot | Standard Partition | 1 GB  
/swap | LVM | 1 GB  
/ | ext4 with LVM | Minimum 140 GB
