---
source_url: "https://docs.enlightcloud.com/latest/how_to/Scalling/"
title: "Set up automatic scaling on your virtual machineÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:54.586367+00:00"
---

# Set up automatic scaling on your virtual machineÂ¶

Your browser does not support the video tag. 

## **Overview**Â¶

Autoscaling ensures that application workloads scale automatically based on utilization thresholds (CPU, RAM). Two operational modes are commonly implemented:

### **Autoscaling With Reboot**Â¶

  * The VM undergoes a restart to apply a new hardware configuration (CPU/RAM increase or decrease).



### **Autoscaling Without Reboot**Â¶

  * Resources are hot-added/hot-removed (where supported) without interrupting VM availability.



Both approaches help maintain optimal performance, reduce manual intervention, and enforce cost efficiency while ensuring seamless user experience in dynamic workload conditions.

### **Autoscaling Architecture**Â¶

The autoscaling engine monitors VM resource usage and triggers scaling actions based on defined thresholds:

**Flow:**  
**Monitoring Agent â Autoscaling Engine â Policy Evaluator â Scaling Action Processor â Hypervisor â VM**

[![alt text](https://docs.enlightcloud.com/latest/how_to/autoscale.png)](https://docs.enlightcloud.com/latest/how_to/autoscale.png)

## **Benefits**Â¶

### **Ensured Performance & Availability**Â¶

  * Automatic scaling keeps your applications responsive during peak demand while minimizing downtime.



### **Optimized Cost Efficiency**Â¶

  * You pay only for the resources actually used. Auto-scaling reduces over-provisioning and lowers overall infrastructure expenses.



### **Flexible Scaling Options**Â¶

  * Choose between scaling without reboot for continuous uptime or scaling with reboot for larger resource changesâsupporting all workload types.



## **VM Auto-Scaling Options During VM Creation**Â¶

When creating a new VM, you can enable auto-scaling using one of the following options:

### **Scale Without Reboot**Â¶

  * VM resources (vCPU/RAM) adjust dynamically **without interrupting** the running VM. 
  * Best for applications that require **continuous uptime**. 
  * Ideal for **production workloads**.



### **Scale With Reboot**Â¶

  * VM automatically reboots when scaling occurs. 
  * Allows the system to apply **major resource updates** that require a restart. 
  * Ensures applications operate optimally after significant capacity changes. 
  * Suitable for **non-critical** , staging, or **development workloads**.



### **Comparison Table**Â¶

Parameter | Autoscaling With Reboot | Autoscaling Without Reboot  
---|---|---  
Downtime | Yes (1â2 minutes) | No  
Use Case | Legacy OS, unsupported hot-add | Modern OS with hot-add support  
Scaling Type | vCPU/vRAM | vCPU/vRAM  
Ideal For | Batch jobs, non-critical apps | Customer-facing, real-time workloads  
Impact | Temporary interruption | Seamless user experience  
Hypervisor Dependency | Low | High (requires hot-add support)  
OS Dependency | High | High (OS must support hot-add)
