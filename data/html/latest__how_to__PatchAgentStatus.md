---
source_url: "https://docs.enlightcloud.com/latest/how_to/PatchAgentStatus/"
title: "Restore Connectivity When an Agent Becomes InactiveÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:59.324089+00:00"
---

# Restore Connectivity When an Agent Becomes InactiveÂ¶

## **Check Machine Connectivity**Â¶

First, verify that the machine is reachable from the network.
    
    
    ping <IP-address>
    

If the machine responds to the ping, it confirms basic network connectivity.

## **Verify Connectivity & Firewall Rules**Â¶

The agent communicates with the master using the following ports:

Port | Purpose  
---|---  
**4505** | Publisher â agent listens for commands from the master  
**4506** | Request Server â agent sends responses back to the master  
  
### **Steps to Verify**Â¶

Test connectivity to these ports using `telnet` or `netcat (nc)`:
    
    
    nc -v <master-ip> 4505
    nc -v <master-ip> 4506
    

Also verify the firewall configuration:

> Ensure `iptables`, `ufw`, or any cloud security groups allow **outbound traffic** from the Agent to the Master on ports **4505** and **4506**.

## **If Ping and Firewall Connectivity Are Successfull**Â¶

If the machine is reachable and firewall connectivity is correct, perform the following steps on the agent machine.

## **Linux Systems**Â¶

### **Step:1 Test Agent Connectivity**Â¶
    
    
    salt-call test.ping
    

### **Step:2 If the Command Returns False or an Error**Â¶

Remove the existing master key:
    
    
    rm -f /etc/salt/pki/minion/minion_master.pub
    

### **Step:3 Restart the Salt Minion Service**Â¶
    
    
    systemctl restart salt-minion
    

### **Step:4 Verify Connectivity Again**Â¶
    
    
    salt-call test.ping
    

> If the command returns **`True`** , the communication between the master and agent is working properly.

## **Windows Systems**Â¶

### **Step:1 Navigate to the Minion Key Directory**Â¶
    
    
    C:\ProgramData\Salt Project\Salt\conf\pki\minion\
    

### **Step:2 Delete the File**Â¶
    
    
    minion_master.pub
    

### **Step:3 Restart the Salt Minion Service**Â¶

  1. Open **Services**
  2. Locate **salt-minion**
  3. **Restart** the service



### **Step:4 Test Connectivity**Â¶

Navigate to:
    
    
    C:\Program Files\Salt Project\Salt\
    

Open **Command Prompt** and run:
    
    
    salt-call test.ping
    

> If the command returns **`True`** , communication between the Master and Agent is successfully restored.

## **Agent Status Reference**Â¶

Status | Meaning  
---|---  
ð¢ **UP** | The agent is online, reachable, and actively communicating with the master. Commands can be sent and responses are being received successfully.  
ð´ **Down** | The agent is offline or unreachable. It is not responding to the master, which may indicate a network issue, service failure, firewall block, or key mismatch.
