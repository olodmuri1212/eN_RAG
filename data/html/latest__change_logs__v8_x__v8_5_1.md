---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_5_1/"
title: "Release v8.5.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:30.648822+00:00"
---

# Release v8.5.1Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.5.1 version is now available. This release includes new features and bug fixes building on version v8.5. Users can access enhanced monitoring and consolidated reporting. The update focuses on platform improvements.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.5.1 | 1st Jan 2022  
  
## 3\. Whatâs New in Enlight 360Â° v8.5.1Â¶

  * **Verify SDN â V2 and V3:**  
Users can validate SDN credentials and details with a single click during add/edit operations.

  * **System Failure Notification on Dashboard:**  
Displays alert delivery status and mail server issues in the user's dashboard notification section, helping diagnose mail configuration problems.




## 3.1 Change Requests and EnhancementsÂ¶

  * **VM Wizard - Static or Dynamic Flavor:**  
Users can choose between static or dynamic VM flavors during VM creation.

  * **OS Filter in Bulk Monitoring:**  
OS-based filtering added for bulk monitoring operations.

  * **Multi-threshold and Alerts for Bandwidth:**  
Configure multiple alert thresholds for bandwidth utilization with notifications on breaches.

  * **Increased Latency in Bulk Ping:**  
Ping duration increased to 2000ms for IPv4 and IPv6 to prevent timeout during bulk ping.

  * **Maintenance Mode in Bulk Device Monitoring:**  
Enable or disable maintenance mode for multiple devices in bulk.

  * **'Created On' Column for IP-SLA:**  
Displays creation date/time of IPs added to IP-SLA, configurable for monitoring.

  * **Probe Change Option for IP-SLA:**  
Introduced in bulk operations for IP-SLA.

  * **Combined Resource Utilization Report:**  
Consolidates CPU, RAM, and disk utilization into a single report.

  * **Ticket Generation Issue Fixed:**  
Email CC IDs visible when replying to alert emails.




## 4\. Bugs FixedÂ¶

  * Fixed issue where URL monitoring reported reachable URLs as down erroneously. |



## 5\. Upgrade ImpactÂ¶

  * Only licensed modules update; others remain unaffected. 
  * Requires HTTPS environment and valid SSL certificate.



## 6\. Known LimitationsÂ¶

  * SNMPv3 Compatibility in Enlight 360Â°
  * Enlight 360Â° is now compatible with **SNMPv3** for network discovery.  
-However, there is a limitation â users must **manually add SNMPv3 credentials** into Enlight 360Â°.



In addition, the `SNMP_auth_tag_read` in **Netdisco** should be **identical to the SNMPv3 credential title** used in Enlight 360Â°.

## 7\. Prerequisites to UpgradeÂ¶

### System RequirementsÂ¶

Hardware with OS | Specification  
---|---  
CentOS 7.8 or later | Physical or Virtual server  
vCPU | Minimum 16  
RAM | 24 GB  
Disk | 140 GB SSD  
  
### PartitionsÂ¶

Partition | Type | Size  
---|---|---  
/boot | Standard Partition | 1 GB  
/swap | LVM | 1 GB  
/ | ext4 with LVM | Minimum 140 GB  
  
## 8\. End of LifeÂ¶

For versions 8.5 and below, ESDS announces End of Life plans and advises timely upgrades.

Version | EOL Announcements | EOE Dates | EOL Dates  
---|---|---|---  
8.5 and below | September 1st, 2023: EOL announced â upgrade recommended | September 1st, 2023: End-of-Engineering â no further support | September 1st, 2023: End-of-Life support ended
