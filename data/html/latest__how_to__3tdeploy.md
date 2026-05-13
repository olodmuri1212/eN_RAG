---
source_url: "https://docs.enlightcloud.com/latest/how_to/3tdeploy/"
title: "3-Tier Architecture DeploymentÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:52.274898+00:00"
---

# 3-Tier Architecture DeploymentÂ¶

Your browser does not support the video tag. 

## **North-South Traffic Control in 3-Tier Architecture with SDN**Â¶

In a 3-tier architecture, applications are typically divided into three logical zones:

  1. **DB Zone** â Hosts the database layer where critical data is stored.
  2. **App Zone** â Contains the application logic and services.
  3. **Web Zone** â Hosts the web servers that directly interact with users.



[![alt text](https://docs.enlightcloud.com/latest/how_to/northsouthtraffic.png)](https://docs.enlightcloud.com/latest/how_to/northsouthtraffic.png)

### **Role of SDN and Firewall Groups**Â¶

  * **Virtual Router:** Manages north-south traffic between the **internet** and the **virtual network**.
  * **Firewall Groups:** Act as a policy enforcement point, allowing or denying inbound/outbound traffic based on defined rules.
  * **Centralized Control:** SDN enables centralized configuration and enforcement of firewall policies across all tiers.



### **Traffic Flow Explanation**Â¶

  * **Allowed Traffic:** Legitimate requests (e.g., HTTP/HTTPS) are permitted through firewall groups, routed to the Web Zone, and then passed downstream to the App Zone and DB Zone as required.
  * **Denied Traffic:** Unauthorized or malicious traffic is blocked at the firewall groups before entering the internal network, ensuring application and database security.



### **Benefits in 3-Tier with SDN**Â¶

  * **Business Improvements:** Ensures secure customer access, compliance with security regulations, and visibility into firewall-related costs.
  * **Operational Improvements:** Centralized firewall management simplifies rule administration, reduces complexity, and improves monitoring.
  * **Engineering Improvements:** SDN integration allows dynamic traffic policies, scalability across tenants, and improved fault isolation within the architecture.


