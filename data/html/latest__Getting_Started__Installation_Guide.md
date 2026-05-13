---
source_url: "https://docs.enlightcloud.com/latest/Getting_Started/Installation_Guide/"
title: "INSTALLATION GUIDE FOR Enlight 360Â° v9.6.1Â¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:56:10.469185+00:00"
---

# INSTALLATION GUIDE FOR Enlight 360Â° v9.6.1Â¶

## 1\. IntroductionÂ¶

This document guides the user through the complete installation process of Enlight 360Â° v9.6.1.

## 2\. Purpose and ScopeÂ¶

This document describes the process of installing the Enlight 360Â° product on your system. This guide focuses on installing and configuring one or more. Enlight 360Â° modules and deploying them on a Linux server. Upon completing this guide and assuming proper configuration, you will be able to:

  * Access the Enlight 360Â° IAM dashboard.
  * Proceed with monitoring Physical/Virtual servers as well as Hardware devices.
  * Access the rest of the modules.



### 2.1. AcronymÂ¶

**Acronym** | **Definition**  
---|---  
IAM | Identity Access Module  
  
## 3\. General DescriptionÂ¶

This document defines the steps, which need to be performed for the initial installation of the Enlight 360Â°.

## 4\. Installation OverviewÂ¶

This section provides a brief overview of the recommended methods for installing the Enlight 360Â° application on a Linux Server.

### 4.1. Installation RequirementsÂ¶

It is important to have all the necessary resources and also planned as much as possible before beginning the installation process.  
Refer to the subsections for specific requirements for Enlight 360Â° and its modules.

### 4.2. Enlight 360Â° ChecklistÂ¶

**Check** | **Item Description**  
---|---  
1 | Rocky Linux version 9.6.1 or later installed on a physical or virtual server  
2 | 16 vCPU minimum  
3 | 32 GB RAM  
4 | Partitions:  
| \- /boot Standard Partition 1 GB  
| \- /swap LVM 1 GB (will be disabled later)  
| \- / LVM 150 GB minimum disk space (SSD)  
5 | Active internet connection for installing packages  
6 | STATIC IP assigned to Enlight 360 server  
7 | Firewall and SE-LINUX permanently disabled on Enlight 360 server  
8 | Proper System Time (NTP) should be set  
  
## 5\. Installation ProcedureÂ¶

Login to the Enlight 360Â° server using the root user and execute the commands as mentioned below:

### 5.1. Initial Server ConfigurationÂ¶

Install wget package: 
    
    
    yum install wget -y
    

Add `cgroup.memory = nokmem` in `/etc/default/grub`: 
    
    
    sed -i 's/quiet/quiet cgroup.memory = nokmem/g' /etc/default/grub  
    grub2-mkconfig -o /boot/grub2/grub.cfg
    

If you want to enable IPv6 in your VM, then please configure it and check by the below command: 
    
    
    ping6 <Your VM IP>
    

For enabling IPv4 VM, use the below command: To reboot the machine, use the below command: 
    
    
    reboot
    

### 5.2. Setup Enlight 360Â°Â¶

**Step 1** : Download and deploy the Enlight 360Â° deployment YAML file from the release server 
    
    
    bash <(wget -qO - http://release.enlightcloud.com/deployment/eNlight360_main.sh)
    

Please select the Version you need to install

[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/selectversionv961.png)](https://docs.enlightcloud.com/latest/Getting_Started/selectversionv961.png)

**Step 2** : VM Configurations and setup. Choose an option for IPv6 and IPv4 Setup. Choose 1 for IPv6 if your VM is properly working with IPv6 or Choose 2 for IPv4.

[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/image%20%2822%29.png)](https://docs.enlightcloud.com/latest/Getting_Started/image%20%2822%29.png)

(This will take some time, wait until all the pods are in running state or completed state).

[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/image8.png)](https://docs.enlightcloud.com/latest/Getting_Started/image8.png)

Enlight 360Â° has been installed successfully, and you can access the portal using the URL provided by the script at the end.  
Now in your browser (Firefox or Chrome), open the following URL: 
    
    
    https://<ENLIGHT 360-SERVER-IP>/iam
    

\- You will be greeted with the license page as follows: \- Click on start then enter the license key.

[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/image-3.png)](https://docs.enlightcloud.com/latest/Getting_Started/image-3.png)

  * Enter the IP or Domain Name for the server in the respective fields.



[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/image-4.png)](https://docs.enlightcloud.com/latest/Getting_Started/image-4.png)

  * Then paste the valid license key in the License Key form and click on next.



[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/image-5.png)](https://docs.enlightcloud.com/latest/Getting_Started/image-5.png)

  * You will see a form showing installation progress; when it gets completed click on Install.



[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/image-6.png)](https://docs.enlightcloud.com/latest/Getting_Started/image-6.png)

  * You will see a dialogue box stating Installation successfully done.



## 6\. Document HistoryÂ¶

**Sr. No.** | **Version** | **Date** | **Summary of changes** | **Author**  
---|---|---|---|---  
1 | 1.0 | 01-Nov-2025 | Final Version | ESDS
