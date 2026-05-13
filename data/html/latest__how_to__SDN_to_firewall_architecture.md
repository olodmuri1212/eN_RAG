---
source_url: "https://docs.enlightcloud.com/latest/how_to/SDN_to_firewall_architecture/"
title: "SDN to Firewall NAT ArchitectureÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:53.445643+00:00"
---

# SDN to Firewall NAT ArchitectureÂ¶

## **Overview**Â¶

In a 3-tier application architecture, workloads are distributed across distinct zones to ensure separation of concerns, scalability, and improved security posture:

  * **Web Zone:** Entry point for user interactions.
  * **App Zone:** Hosts business logic and application services.
  * **DB Zone:** Stores and secures critical organizational data.



To manage external connectivity (north-south traffic) and maintain strong perimeter defense, a combination of SDN-based control and Advanced Firewalls ensures centralized, scalable, and secure network operation.

## **Traffic Entry Path**Â¶

**Flow:**

Internet / External Users â Virtual Router (NAT Gateway) â SDN Firewall Groups â Advanced Firewall (Palo Alto / FortiGate / etc.) â Web Zone â App Zone â DB Zone

[![alt text](https://docs.enlightcloud.com/latest/how_to/advancedfirewall1.png)](https://docs.enlightcloud.com/latest/how_to/advancedfirewall1.png)

## **Component Roles**Â¶

### **Virtual Router (NAT Gateway)**Â¶

  * **Position:** Entry point for all north-south traffic.
  * **Functions:**
  * Performs NAT translation for external and internal connectivity.
  * Static NAT (1:1): Public IP â Private IP for published services.
  * Acts as the north-south routing gateway, directing external requests toward the SDN domain.
  * Enforces routing and policy-based forwarding under SDN controller supervision.
  * **Outcome:** Provides controlled internet ingress/egress and hides internal addressing schemes using NAT.



### **Firewall Group**Â¶

No need to configure any firewall group as the Advanced Firewall is operating under this layer.

### **Advanced Firewall (Palo Alto / FortiGate / etc.)**Â¶

  * **Position:** Deployed below SDN firewall groups â before traffic enters the Web/Application tiers.
  * **Functions:**
  * Performs Deep Packet Inspection (DPI), threat prevention, and application-aware control.
  * Detects and mitigates malware, intrusions, and zero-day threats.
  * Enforces URL filtering, SSL inspection, and IPS/IDS policies.
  * Supports multi-tenant segmentation and granular visibility per client/project.
  * Optionally integrates with SIEM for log correlation and threat analytics.
  * **Outcome:** Provides the final security enforcement layer before requests reach internal workloads.



### **Internal Zones (Application Layers)**Â¶

Zone | Purpose | Access Control  
---|---|---  
Web Zone | Serves frontend content and receives user traffic. | Accessible only from the Advanced Firewall via HTTPS/HTTP.  
App Zone | Executes business logic, API processing, and background services. | Accessible only from Web Zone through defined service ports (e.g., 8080).  
DB Zone | Stores and manages databases and transactions. | Accessible only from App Zone via database ports (e.g., 3306).  
  
## **Traffic Flow Explanation**Â¶

### **Allowed Traffic Flow**Â¶

  * External traffic from users reaches the Virtual Router, where NAT translation occurs (public-to-private).
  * Translated packets enter the SDN Firewall Groups, applying preliminary filtering if required.
  * Cleaned traffic passes to the Advanced Firewall for deep inspection, IPS, and malware scanning.
  * Valid traffic reaches the Web Zone and flows downstream to the App Zone and DB Zone as required.
  * Response traffic travels back through the same path, ensuring reverse NAT and inspection on return.



### **Denied Traffic Flow**Â¶

  * Malicious or suspicious packets are dropped by the Advanced Firewall after DPI analysis.
  * The layered approach ensures filtering at the network control plane (SDN) and threat mitigation at the perimeter (firewall).



## **Benefits of This SDN + Advanced Firewall + NAT Architecture**Â¶

### **Business Benefits**Â¶

  * Regulatory Compliance: Aligns with information security standards.
  * Customer Trust: Multiple defense layers enhance network visibility and assurance.
  * Cost Optimization: Centralized SDN control reduces policy management overhead and duplication.



### **Operational Benefits**Â¶

  * Unified Control Plane: SDN manages global policy enforcement while the firewall handles advanced security.
  * Simplified Rule Management: Clear separation between routing, NAT, and inspection.
  * Improved Troubleshooting: Logs and flow analytics trace traffic through each logical stage.



### **Engineering Benefits**Â¶

  * Scalable Design: Supports multi-tenant isolation and dynamic provisioning.
  * Resiliency: Enables firewall HA pairs and redundant virtual routers for failover.
  * Dynamic Policy Updates: SDN dynamically adjusts firewall and routing rules as workloads scale or migrate.


