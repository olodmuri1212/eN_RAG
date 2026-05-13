---
source_url: "https://docs.enlightcloud.com/latest/change_logs/v8.x/v8_5/"
title: "Release v8.5Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:58:31.834194+00:00"
---

# Release v8.5Â¶

## 1\. IntroductionÂ¶

The Enlight 360Â° v8.5 version is now available. This release adds new features and bug fixes to the previous version v8.4. It unifies application monitoring under a single interface with a single license, simplifying operation.

## 2\. About this ReleaseÂ¶

Product | Version | Release Date  
---|---|---  
Enlight 360Â° | v8.5 | 1st Nov 2021  
  
### Environment ChangesÂ¶

  * Cloud Service Container introduced v2-app namespace 
  * InfluxDB reachable from Cloud Service 
  * V2 DB reachable from Cloud Service 



## 3\. Whatâs New in Enlight 360Â° v8.5Â¶

  * **Enlight 360 Trial for 30 Days:**  
Free trial access for 30 days, post which license is requested.

  * **SSL Certificate Alert:**  
Configurable alerts for SSL certificate expiry, sent to assigned email addresses.

  * **Multiple Selection BU-BV:**  
Filter data based on multiple Business Units or Business Verticals in various views like resource usage graphs, device resources, bandwidth utilization, device list, and IP-SLA.

  * **Allocation of More Disk Size:**  
Users can allocate extra disks via templates during VM creation.

  * **New Password Policy:**  
Passwords must be at least 14 characters including uppercase, numeric, special, and lowercase characters.

  * **Cloud Advisor Actions:**  
Advisor helps determine ideal VM resources based on historical analysis and supports VM ownership changes.

  * **VIF MAC Address in 360 Format:**  
Only 360 MAC address format allowed for VIFs on both SDN and non-SDN VMs.

  * **Wizardify - VM Create:**  
VM creation process streamlined with an executable wizard including Cloud-Init recipe addition and Cloud Recipe CRUD operations.




## 4\. Change Requests and EnhancementsÂ¶

  * Addressed various issues including bandwidth utilization graph date, IOPS monitoring in SSO-v2, top 100 bandwidth reports, SonarQube pod fixes, and consistent VM clone passwords.



## 5.Known LimitationsÂ¶

  * Currently supports only Linux CentOS. 
  * Disk QoS is supported only on VMware, not Xen. 
  * Debugging with logging enabled may slow the system. 
  * Security groups only available for Xen VMs, not VMware. 
  * Manual username/password configuration required for slave hosts after discovery. 
  * IPv6 ping limited to 2000 IPs at a time.



## 6\. Prerequisites to UpgradeÂ¶

### System RequirementsÂ¶

Hardware with OS | Specification  
---|---  
CentOS 7.6 or later | Physical or Virtual server  
vCPU | Minimum 16  
RAM | 24 GB  
Disk | 140 GB SSD  
  
### PartitionsÂ¶

Partition | Type | Size  
---|---|---  
/boot | Standard Partition | 1 GB  
/swap | LVM | 1 GB  
/ | ext4 with LVM | 140 GB min
