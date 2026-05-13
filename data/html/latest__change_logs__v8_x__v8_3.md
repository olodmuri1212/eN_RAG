---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_3/"
title: "Release v8.3Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:34.177398+00:00"
---

# Release v8.3Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.3 version is now available. This release communicates new features, bug fixes, and improvements. It enables monitoring of all applications under one unified interface with a single license, simplifying operation.

## 2\. About This ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.3 | 1st March 2021  
  
### Environment ChangesÂ¶

  * Added two deployments for Auth service and Redis. 
  * Added 4 containers: PHP (1), Nginx (1), MySQL (1), Redis (1). 
  * Installed PHP, MySQL, and Nginx on VM. 
  * Auto Upgrade wizard included with Enlight 360Â° installation (K8 deployment). 
  * Added 3 RCA containers: remoteconsole, remoteconsole-guacd, remoteconsole-mysql.



## 3\. Compatible EnvironmentÂ¶

  * Suitable for CentOS 7.6 and later versions.



## 4\. Whatâs New in Enlight 360Â° v8.3Â¶

  * **Nmap Monitoring:**  
Scans single hosts and large networks to monitor open ports, send alerts on changes by comparing daily snapshots.

  * **Security Group:**  
Defines firewall rules (IPv4 & IPv6) applied to VMs or VIFs during creation or editing.

  * **Disk QoS:**  
Manages Disk I/O performance with fixed IOPS per VM to prevent bottlenecks and ensure fair usage.

  * **Export VM List with Filter:**  
Enhanced filtering and export options in PDF and CSV.

  * **Outdated Tools and Listings:**  
Displays VM tools and software versions under basic info.

  * **Clone VM:**  
Allows cloning of VMs respecting resource quotas. Supports cloning on SDN networks.

  * **Tagging:**  
Enables adding metadata tags to VMs, templates, and computes, facilitating organization and multi-tag search.

  * **Device Group Feature:**  
Enables grouping devices for bulk operations.

  * **PostgreSQL Monitoring:**  
Monitors session metrics, DB size, connection stats, buffer & block hits/misses, cache ratio, and general health.

  * **HANA DB Monitoring:**  
Monitors SAP HANA system components and HA proxy application host status.

  * **WAN Links - Scheduled Reports:**  
Schedule reports to monitor WAN link availability.

  * **Product Enhancements:**  
Pagination, mouse-over popups, home button for navigation, user summary dashboard, API secret key for secure API integration, hypervisor support, cloud-init service, custom client port addition, SDN controller with Keystone v3, VIF NIC speed visibility, queue implementations, SDN gateway IP visibility, Python version upgrade, VM CRUD billing sync, InfluxDB metrics storage, disk IOPS monitoring, URL callback notification enhancements.




## 5\. Bugs FixedÂ¶

  * Improved VMware host discovery. 
  * Fixed VMware and Xen uptime averaging on host monitoring. 
  * Added auto addition of slave node through vCenter-Xen Master. 
  * Enhanced VM-device mapping options. 
  * Accurate IP usage counts and alerts. 
  * Enabled VM moving in client accounts with dynamic params. 
  * Provided admin VM delete option. 
  * Fixed CPU and RAM average reports. 
  * Enabled password reset functionality. 
  * Supported AD and OU connections in Enlight 360Â°. 
  * Added bulk ping for IPv4 and IPv6. 
  * Fixed ping utility issues. 
  * Enabled VM deletion for users and support in dedicated eMagic. 
  * Addressed CPU and RAM average calculation request in IGR.



## 6\. Known LimitationsÂ¶

  * Supports only Linux CentOS currently. 
  * Disk QoS only on VMware, not Xen. 
  * Debug/logging can slow system. 
  * Security groups only for Xen VMs. 
  * User must configure username and password for auto-discovered slaves.



## 7\. Upgrade ImpactÂ¶

  * Only licensed modules update; others unaffected. 
  * Requires HTTPS environment with valid SSL certificate.



## 8\. Prerequisites to UpgradeÂ¶

Hardware with OS | Specification  
---|---  
CentOS 7.6+ | Physical or Virtual server  
vCPU | Minimum 16  
RAM | 24 GB  
Disk | 140 GB SSD
