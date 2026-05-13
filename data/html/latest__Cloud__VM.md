---
source_url: "https://docs.enlightcloud.com/latest/Cloud/VM/"
title: "VM"
breadcrumbs: ""
scraped_at: "2026-05-06T08:56:22.379851+00:00"
---

# VM

Enlight Cloud enables customers to create a virtual machine of their required configuration. Users can add a VM using the Create option. Enlight Cloud enables customers to create a virtual machine of required configuration. This feature enables customers to create VM as required instead of a template defined by CSP. This helps Enlight customers to define precise resources and save cost. Enlight enables customers to create VM of possible minimum resources as well as maximum possible resources based on the type of hypervisor. Before proceeding with VM creation, it should be ensured that the required quota of resources is available for the respective group.

### **VM Create**Â¶

  * In order to create a VM
  * Select the required project, region and POD
  * Click the **Create** button located at the top left corner of the page.
  * The **Virtual Machine** page opens.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Create%20VM%20button.png)](https://docs.enlightcloud.com/latest/Cloud/Create%20VM%20button.png)

  * In the Basics tab, under **Instance details,** enter the Virtual machine name, select the required template, Leave the other defaults.
  * Under **Credential Settings,** provide a password and select SSH public key.
  * Click **Next.**

Option | Description  
---|---  
**Name** | The unique name for the new VM.  
**Additional Name** | An optional secondary name.  
**VM Count** | The number of virtual machines to create.  
**Schedule** | Specifies the date and time when the VM should be created or started.  
**Template** | Selects a predefined configuration for the VM.  
**Password** | Sets the password for accessing the VM.  
**SSH Key** | A secure authentication method for remote VM access.  
  
[![alt text](https://docs.enlightcloud.com/latest/Cloud/Basics_Tab.png)](https://docs.enlightcloud.com/latest/Cloud/Basics_Tab.png)

  * The user can add the SSH key by clicking on the **Add SSH Key** button.
  * The Add SSH Key page is displayed.
  * Enter the SSH Key name and SSH Public Key and click **Add.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/ssh%20key.png)](https://docs.enlightcloud.com/latest/Cloud/ssh%20key.png)

  * After clicking, the user will get the message asâ SSH Key added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/SSH%20Key%20Success.png)](https://docs.enlightcloud.com/latest/Cloud/SSH%20Key%20Success.png)

  * User can configure flavor by clicking on the Configure Flavor button.
  * The **Configure Flavor** page is displayed.
  * Enter and select all the required fields as shown below:

**Field** | **Description**  
---|---  
**VM Type** | Defines how the virtual machineâs resources can be managed.   
â¢ **Fix Size** â Keeps CPU, RAM, and Disk size fixed and unchangeable after creation.  
â¢ **Scale with Reboot** â Allows resource scaling, but a reboot is required to apply changes.  
â¢ **Scale without Reboot** â Enables dynamic scaling of resources without downtime.  
**Workload Policy** | Specifies the type of workload the VM will handle. Examples include _Memory Intensive_ , _CPU Intensive_ , or _General Purpose_. The selected policy optimizes performance according to the workload.  
**Disk Size (GB)** | Indicates the total disk capacity allocated to the VM.  
**Disk [IOPS/TB]** | Allows users to select a disk type based on performance.  
**Confidential Computing** | Ensures enhanced data protection for sensitive workloads.  
**Flavor** | Determines the configuration template for the VM.  
**CPU (Min/Max)** | Specifies the minimum and maximum number of virtual CPUs (vCPUs) allocated to the VM.  
**RAM (Min/Max)** | Defines the minimum and maximum memory allocation (in GB).  
  
  * Save all the changes by clicking on the **Save** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/vm.png)](https://docs.enlightcloud.com/latest/Cloud/vm.png)

  * Click **Next.**
  * User will navigate to the **Networking** tab.
  * In the Networking tab, under **Network Interface,** select the required Network, IP Pool and IP, Leave the remaining defaults.
  * Click **Next.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Networking.png)](https://docs.enlightcloud.com/latest/Cloud/Networking.png)

The user will get the details as given in the table below:

Option | Description  
---|---  
**Network** | The selected virtual network that the VM will connect to.  
**IP Pool** | A predefined range of IP addresses from which the VM can obtain an IP.  
**IP** | The specific IP address assigned to the VM, either manually or from the IP pool.  
  
  * User will navigate to the **Networking** tab.
  * Under **Advanced** Tab
  * Customize your virtual machine by adding additional configurations, tags, script settings and cloud recipes.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Advance.png)](https://docs.enlightcloud.com/latest/Cloud/Advance.png)

  * Click **Next.**
  * User will navigate to the **Review + Create** tab.



![![alt text](https://docs.enlightcloud.com/latest/Cloud/Review.png)](https://docs.enlightcloud.com/latest/Cloud/Review.png)

  * Under **Review + Create** tab, you can see the details about the VM you are about to create. When you're ready, select **Review + Create** button at the bottom of the page.
  * After clicking, The user will get the message asâVM create job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Create%20VM%20Success.png)](https://docs.enlightcloud.com/latest/Cloud/Create%20VM%20Success.png)

  * **Refresh Button:** Updates the displayed network settings to reflect the latest available configurations.
  * User can remove filter by clicking on the remove Filter button.
  * **Manage Columns:** Allows users to customize the table view by selecting which columns to display or hide.
  * In order to manage columns 
  * Check the checkbox for the columns, you want to display.
  * The user has the option to export the VM list from the VM list dashboard. Users can export and download the list of VMs based on the filtered or non-filtered data in form of PDF or CSV.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Export.png)](https://docs.enlightcloud.com/latest/Cloud/Export.png)

### **VM Actions**Â¶

Users can perform operations like Start, Stop, Restart, Suspend, Manage Tags, Edit, Assign, Delete and Clone using the VM Operations page.

  * In order to perform VM actions
  * Click on the three dots next to the VM you want to manage. A popup menu will appear.
  * In this menu, you will find a list of available actions for the VM.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/33.jpg)](https://docs.enlightcloud.com/latest/Cloud/33.jpg)

Option | Description  
---|---  
**Actions** | [![alt text ](https://docs.enlightcloud.com/latest/Cloud/image-8.png)](https://docs.enlightcloud.com/latest/Cloud/image-8.png) \- Start VM   
[![alt text](https://docs.enlightcloud.com/latest/Cloud/image-9.png)](https://docs.enlightcloud.com/latest/Cloud/image-9.png)\- Stop VM   
[![alt text ](https://docs.enlightcloud.com/latest/Cloud/image-10.png)](https://docs.enlightcloud.com/latest/Cloud/image-10.png)\- Restart VM   
[![alt text](https://docs.enlightcloud.com/latest/Cloud/image-11.png)](https://docs.enlightcloud.com/latest/Cloud/image-11.png)\- Suspend VM   
[![alt text](https://docs.enlightcloud.com/latest/Cloud/image-12.png)](https://docs.enlightcloud.com/latest/Cloud/image-12.png)\- Manage tags   
[![alt text](https://docs.enlightcloud.com/latest/Cloud/image-13.png)](https://docs.enlightcloud.com/latest/Cloud/image-13.png)\- Edit   
[![alt text](https://docs.enlightcloud.com/latest/Cloud/image-14.png)](https://docs.enlightcloud.com/latest/Cloud/image-14.png) \- Assign   
[![alt text](https://docs.enlightcloud.com/latest/Cloud/image-15.png)](https://docs.enlightcloud.com/latest/Cloud/image-15.png)\- Delete   
[![alt text](https://docs.enlightcloud.com/latest/Cloud/image-16.png)](https://docs.enlightcloud.com/latest/Cloud/image-16.png)\- Clone  
  
#### **Start VM**Â¶

A VM in the âStopped (Deallocated)â state can be started. Once running, it consumes compute resources and incurs billing charges.

  * In order to start a VM 
  * Click on three dots under the action tab next to the VM you want to start.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/34.jpg)](https://docs.enlightcloud.com/latest/Cloud/34.jpg)

  * Select the **Start** button.
  * After clicking, the **VM Start** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/35.jpg)](https://docs.enlightcloud.com/latest/Cloud/35.jpg)

  * Select the scheduled date and time at which the VM should start.
  * Click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/36.jpg)](https://docs.enlightcloud.com/latest/Cloud/36.jpg)

  * The user will get the message asâ VM start job added successfullyâ.
  * The VM will start automatically at the scheduled time.



#### **Stop VM**Â¶

This shuts down the operating system but retains compute resources.

  * In order to stop a VM 
  * Click on three dots under the action tab next to the VM you want to stop.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/37.jpg)](https://docs.enlightcloud.com/latest/Cloud/37.jpg)

  * Select the **Stop** button.
  * After clicking, the **VM Stop** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/38.jpg)](https://docs.enlightcloud.com/latest/Cloud/38.jpg)

  * Select the scheduled date and time at which the VM should stop.
  * Click the **Submit** to confirm.
  * The VM will stop automatically at the scheduled time.



#### **Restart VM**Â¶

This reboots the VM while keeping all existing resources attached.

  * In order to restart a VM 
  * Click on three dots under the action tab next to the VM you want to restart.
  * Select the **Restart** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/39.jpg)](https://docs.enlightcloud.com/latest/Cloud/39.jpg)

  * After clicking, the **VM Restart** page is displayed.
  * Select the scheduled date and time at which the VM should restart.
  * Click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/40.jpg)](https://docs.enlightcloud.com/latest/Cloud/40.jpg)

  * The VM will restart automatically at the scheduled time.
  * After clicking, user will get the message asâVM restart job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/41.jpg)](https://docs.enlightcloud.com/latest/Cloud/41.jpg)

#### **Suspend VM**Â¶

  * In order to suspend a VM 



[![alt text](https://docs.enlightcloud.com/latest/Cloud/42.jpg)](https://docs.enlightcloud.com/latest/Cloud/42.jpg)

  * Click on three dots under the action tab next to the VM you want to suspend.
  * Select the **Suspend** button.
  * After clicking, the **VM Suspend** page is displayed.
  * Select the scheduled date and time at which the VM should suspend.
  * Click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/43.jpg)](https://docs.enlightcloud.com/latest/Cloud/43.jpg)

  * The user will get the message asâVM suspend job added successfullyâ.
  * The VM will suspend automatically at the scheduled time.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/44.jpg)](https://docs.enlightcloud.com/latest/Cloud/44.jpg)

#### **Manage Tags**Â¶

  * In order to manage tag
  * Click on three dots under the action tab next to the VM whose tags you want to manage.
  * Select the **Manage Tags** option
  * After clicking, the **Manage Tags** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/45.jpg)](https://docs.enlightcloud.com/latest/Cloud/45.jpg)

  * Enter the tag name and click the **Submit** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/46.jpg)](https://docs.enlightcloud.com/latest/Cloud/46.jpg)

  * After clicking, the user will get the message as âTags updated successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/47.jpg)](https://docs.enlightcloud.com/latest/Cloud/47.jpg)

#### **Edit VM**Â¶

  * In order to edit a VM 
  * Click on three dots under the action tab next to the VM you want to edit.
  * Select the **Edit** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/48.jpg)](https://docs.enlightcloud.com/latest/Cloud/48.jpg)

  * After clicking, the **Edit VM** page is displayed.
  * Edit all the required details and click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/49.jpg)](https://docs.enlightcloud.com/latest/Cloud/49.jpg)

  * After clicking, the user will get the message asâVM update job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/50.jpg)](https://docs.enlightcloud.com/latest/Cloud/50.jpg)

#### **Assign VM**Â¶

  * In order to assign a VM 
  * Click on three dots under the action tab next to the VM you want to assign to a user
  * Select the **Assign** option.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/51.jpg)](https://docs.enlightcloud.com/latest/Cloud/51.jpg)

  * After clicking, the **VM Assign** page is displayed.
  * Select the users you want to assign the VM to.
  * Click **Submit.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/52.jpg)](https://docs.enlightcloud.com/latest/Cloud/52.jpg)

  * After clicking, the user will get the message asâVM update job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/53.jpg)](https://docs.enlightcloud.com/latest/Cloud/53.jpg)

#### **Delete VM**Â¶

  * In order to delete a VM
  * Click on three dots under the action tab next to the VM which you want to delete.
  * Select the **Delete** icon.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/54.jpg)](https://docs.enlightcloud.com/latest/Cloud/54.jpg)

  * After clicking, the VM Delete page is displayed.
  * Click **Delete.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/55.jpg)](https://docs.enlightcloud.com/latest/Cloud/55.jpg)

  * A prompt to confirm the action is displayed.
  * Click **OK.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/56.jpg)](https://docs.enlightcloud.com/latest/Cloud/56.jpg)

  * After clicking, the user will get the message asâVM delete job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/57.jpg)](https://docs.enlightcloud.com/latest/Cloud/57.jpg)

#### **Clone VM**Â¶

  * In order to clone VM
  * Click on three dots under the action tab next to the VM you want clone.
  * Select the **Clone** option.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/58.jpg)](https://docs.enlightcloud.com/latest/Cloud/58.jpg)

  * After clicking, the **VM Clone** page is displayed.



Enter the details as given in the table below:

Option | Description  
---|---  
**Base VM** | The original VM from which the clone will be created.  
**SSH Key** | Specifies the authentication key for secure access.  
**VM Name** | The name assigned to the new cloned VM.  
**Additional Name** | Optional field for additional identification.  
**No of VM Clone** | Specifies how many clones will be created.  
**Network** | Selects the network to which the VM will be connected.  
**IP Pool** | Defines the range of IPs assigned to the VM.  
**IP** | Assigns a specific IP address from the selected pool.  
  
  * Click **Create.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/59.jpg)](https://docs.enlightcloud.com/latest/Cloud/59.jpg)

  * After clicking, the user will get the message asâVM clone job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/60.jpg)](https://docs.enlightcloud.com/latest/Cloud/60.jpg)

  * User can add a filter by clicking on the **Add Filter** button. A popup appears
  * Select the required filter and value and click the **Apply** button.
  * The **Manage Columns** button allows users to customize the columns displayed in the Virtual Machine (VM) list.
  * The **Refresh** button updates the displayed data to reflect the latest changes in the system.



### **View Details**Â¶

  * In order to view the details of a VM
  * Click on the VM you want to view
  * The selected VM page appears.
  * In the slider list, click **Overview.**
  * The **Overview** page is then displayed.

  * **Overview** page displays the VM's summary, properties, and usage details.

  * **Start, Stop, Restart, Delete:** Options to manage the VM's state.
  * **Disks, Snapshots, VIFs, Activity Log:** Additional options for managing VM storage, snapshots, virtual interfaces, and logs.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/61.jpg)](https://docs.enlightcloud.com/latest/Cloud/61.jpg)

The details of the properties section are provided in the table below:

Option | Description  
---|---  
**Compute Name** | The identifier of the compute resource hosting the VM.  
**Power State** | Displays whether the VM is running, stopped, or suspended.  
**POD** | Indicates reserved resources that are pre-allocated but not yet used.  
**Compute** | The virtualization technology used.  
**Encryption** | Shows if encryption is enabled for the VM.  
**Creation Date** | The timestamp when the VM was created.  
  
The details of the Network section are provided in the table below:

Option | Description  
---|---  
**Private IP Address** | The internal IP address of the VM.  
**Network** | The network to which the VM is connected.  
**VLAN** | The virtual LAN the VM belongs to.  
**Subnet** | The subnet for IP allocation.  
**Gateway** | The default gateway for network communication.  
**IPV4** | The IPv4 address assigned to the VM.  
**IPV6** | The IPv6 address assigned to the VM.  
  
The details of the Capacity and Usage section are provided in the table below:

Option | Description  
---|---  
**RAM (GB)** | The amount of memory allocated to the VM.  
**Disk Size (GB)** | The total disk storage assigned to the VM.  
**CPU Used** | The amount of CPU currently utilized.  
**CPU Allocated** | The number of CPU cores assigned to the VM.  
**Memory Used (GB)** | The RAM currently being used by the VM.  
**Memory Allocated (GB)** | The total RAM allocated to the VM.  
  
The details of the Details section are provided in the table below:

Option | Description  
---|---  
**Guest OS** | The operating system installed on the VM.  
**Total UpTime** | The total time the VM has been running.  
**Host Name** | The hostname assigned to the VM.  
**Tools Installed** | Indicates tools are installed.  
**Suspended** | Whether the VM is in a suspended state.  
**HSG VM** | Indicates if the VM is part of a High-Security Group.  
  
#### VM Insight MonitoringÂ¶

VM Insight Monitoring provides comprehensive visibility into key resources of your VMs, including CPU, memory, disk usage, and other parameters.

  * In order to configure Insight Monitoring Alerts
  * Click on the VM whose alerts you want to configure.
  * Under Overview tab, click Insight Monitoring
  * After clicking, the user can see the all graphs of Memory Usage, ping, CPU Usage, System Load, Disk IO, Network, Disk Usage, Processes and Swap.
  * You can select the desired time range using the Duration dropdown and view the corresponding data in the updated graph based on the selected duration.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/62.jpg)](https://docs.enlightcloud.com/latest/Cloud/62.jpg)

  * To enable alerting, click the **Enable Alerting** button located at the middle-left corner of the page.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/63.jpg)](https://docs.enlightcloud.com/latest/Cloud/63.jpg)

  * After clicking, the **Insight Monitoring Alerts Configuration** page is displayed.
  * Configure the required details and click **Enable.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/64.jpg)](https://docs.enlightcloud.com/latest/Cloud/64.jpg)

  * After clicking, the user will get the message asâ Monitoring Configuration updated successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/65.jpg)](https://docs.enlightcloud.com/latest/Cloud/65.jpg)

#### MonitoringÂ¶

Basic monitoring on a virtual machine (VM) involves observing and tracking key performance metrics to ensure the VM is functioning optimally. Here are some common monitoring aspects for VMs as shown below:

  * To view the basic monitoring details of a VM
  * Click the **Monitoring** tab.
  * The monitoring page for the selected VM will be displayed.
  * Various monitoring graphs, such as VM Availability, CPU Usage, Guest Memory Used, Disk IOPS will be available.
  * Users can filter the graphs using the **Resources** and **Duration** dropdowns.



Resources Dropdown: Allows selection of different resource metrics, including:

  * CPU
  * Memory
  * Network
  * Disk Reboot



**Duration Dropdown:** Enables selection of the time range for monitoring data.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/67.jpg)](https://docs.enlightcloud.com/latest/Cloud/67.jpg)

#### Add Basic MonitorÂ¶

  * In order to add basic monitoring
  * Click the Add Basic Monitor button located at the left corner of the page.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/68.jpg)](https://docs.enlightcloud.com/latest/Cloud/68.jpg)

  * After clicking, The **Add Basic Monitor** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/69.jpg)](https://docs.enlightcloud.com/latest/Cloud/69.jpg)

  * Select the checkboxes for the parameters you want to monitor.
  * Enter all the required details.
  * Click **Add** to apply them.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/70.jpg)](https://docs.enlightcloud.com/latest/Cloud/70.jpg)

  * After clicking, the user will get the message asâ Monitoring configurations updated successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/71.jpg)](https://docs.enlightcloud.com/latest/Cloud/71.jpg)

#### AlertsÂ¶

Alerts section displays a summary of alerts for the VM, categorized into:

  * **Total Alerts**
  * **Critical Alerts** (Red)
  * **Warnings** (Yellow)
  * **Informational Alerts** (Blue)
  * **OK Status** (Green)
  * **Duration Dropdown:** Allows filtering alerts based on time.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/72.jpg)](https://docs.enlightcloud.com/latest/Cloud/72.jpg)

### DisksÂ¶

  * In order to view or add a disk
  * Click the Disk option from the left side menu
  * The **Disks** page is displayed.
  * Click the Add Disk button located at the top left corner of the page.
  * After clicking, the **Add Disk** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/73.jpg)](https://docs.enlightcloud.com/latest/Cloud/73.jpg)

Enter the details as given in the table below:

Option | Description  
---|---  
**Size** | Specifies the disk size in GB.  
**Disk [IOPS/TB]** | Selects the disk performance tier.  
**Schedule** | Sets the date and time for disk creation.  
  
  * Click the **Create** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/74.jpg)](https://docs.enlightcloud.com/latest/Cloud/74.jpg)

  * After clicking, the user will get the message asâ Disk add job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/75.jpg)](https://docs.enlightcloud.com/latest/Cloud/75.jpg)

  * The **Refresh** button updates the disk list to reflect the latest storage changes.



#### Edit DisksÂ¶

  * In order to edit the disk
  * Click the three dots menu next to the disk you want to modify.
  * Select **Edit** from the dropdown menu.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/76.jpg)](https://docs.enlightcloud.com/latest/Cloud/76.jpg)

  * After clicking, the **Edit Disk** page is displayed.
  * Edit all the required details and confirm by clicking **Update.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/77.jpg)](https://docs.enlightcloud.com/latest/Cloud/77.jpg)

  * After clicking, the user will get the message as âDisk edit job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/78.jpg)](https://docs.enlightcloud.com/latest/Cloud/78.jpg)

#### Delete DisksÂ¶

  * In order to delete the disk
  * Click the three dots menu next to the disk you want to delete.
  * Select **Delete** from the dropdown menu.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/79.jpg)](https://docs.enlightcloud.com/latest/Cloud/79.jpg)

  * After clicking, the **Disk Delete** page is displayed.
  * Click **Delete.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/80.jpg)](https://docs.enlightcloud.com/latest/Cloud/80.jpg)

  * A prompt to confirm the action is displayed.
  * Click **OK.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/81.jpg)](https://docs.enlightcloud.com/latest/Cloud/81.jpg)

  * After clicking, the user will get the message asâ Disk Delete job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/82.jpg)](https://docs.enlightcloud.com/latest/Cloud/82.jpg)

### SnapshotsÂ¶

  * In order to create a snapshot
  * Click the Snapshots option from the left side menu
  * The **Snapshots** page is displayed.
  * Click the **Create Snapshot** button located at the upper left corner of the page.
  * After clicking, the **Create Snapshot** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/83.jpg)](https://docs.enlightcloud.com/latest/Cloud/83.jpg)

  * Users can select a date and time to schedule the snapshot creation.
  * Click **Create.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/84.jpg)](https://docs.enlightcloud.com/latest/Cloud/84.jpg)

  * The user will get the message asâVM snapshot job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/85.jpg)](https://docs.enlightcloud.com/latest/Cloud/85.jpg)

#### Revert SnapshotsÂ¶

**Revert Snapshot** restores the VM to the state captured in this snapshot.

  * In order to revert a snapshot
  * Click the three-dot next to the snapshot.
  * Select **Revert** from the dropdown menu.
  * The **Revert Snapshot** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/86.jpg)](https://docs.enlightcloud.com/latest/Cloud/86.jpg)

  * Users can select a date and time to schedule the snapshot revert.
  * Click **Update.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/87.jpg)](https://docs.enlightcloud.com/latest/Cloud/87.jpg)

  * After clicking, the user will get the message asâVM snapshot revert job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/88.jpg)](https://docs.enlightcloud.com/latest/Cloud/88.jpg)

#### Delete SnapshotsÂ¶

  * In order to delete the snapshot
  * Click the three dots menu next to the snapshot you want to delete.
  * Select **Delete** from the dropdown menu.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/89.jpg)](https://docs.enlightcloud.com/latest/Cloud/89.jpg)

  * After clicking, the **Delete Snapshot** page is displayed.
  * Users can select a date and time to schedule the snapshot delete.
  * Click **Delete.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/90.jpg)](https://docs.enlightcloud.com/latest/Cloud/90.jpg)

  * A prompt to confirm the action is displayed.
  * Click **OK.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/91.jpg)](https://docs.enlightcloud.com/latest/Cloud/91.jpg)

  * The user will get the message asâVM snapshot delete job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/92.jpg)](https://docs.enlightcloud.com/latest/Cloud/92.jpg)

### VIF'sÂ¶

User can add a virtual interface (VIF) to users VM. User can add IPs using the Add VIF option.

  * In order to Add VIF Network
  * Click the VIFâs option from the left side menu
  * The **VIFâs** page is displayed.
  * Click the **Add VIF Network** button located at the upper left corner of the page.
  * After clicking, the **Add VIF Network** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/93.jpg)](https://docs.enlightcloud.com/latest/Cloud/93.jpg)

Enter the details as given in the table below:

Option | Description  
---|---  
**Networks** | Select the required network from the list. The networks assigned to the group will be displayed.  
**IP Pools** | Select the required IP pool from which the IP is to be selected. This will showcase the total number of networks available on the host where the VM is present. You must select one network out of the available networks on that host for the VM.  
**IP List** | Select the required IP from the IP List.  
**Subnet** | Displays the subnet for the IP address in the required network.  
**Gateway** | Specifies the gateway for the IP address.  
**VLAN** | Enter the VLAN of the selected network. You have to select the VLAN from which you would like to add a network interface to the VM.  
**MAC Address** | Enlight will assign the new MAC address for the same.  
**Schedule** | Select the date/time to schedule the task of adding the VIF. You can define the time when to attach the network interface to the VM.  
  
  * Click **Create.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/94.jpg)](https://docs.enlightcloud.com/latest/Cloud/94.jpg)

  * After clicking, the user will get the message asâ VIF job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/95.jpg)](https://docs.enlightcloud.com/latest/Cloud/95.jpg)

#### Delete VIF'sÂ¶

  * In order to delete a VIF
  * Click three dots next to a VIF which you want to delete.
  * Select **Delete** from the dropdown menu.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/96.jpg)](https://docs.enlightcloud.com/latest/Cloud/96.jpg)

  * After selecting, the **VIF Delete** page is displayed.
  * Click the **Delete** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/97.jpg)](https://docs.enlightcloud.com/latest/Cloud/97.jpg)

  * After clicking, a prompt to confirm the action is displayed.
  * Click **OK.**
  * Selecting **Delete** will remove the VIF from the virtual machine.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/98.jpg)](https://docs.enlightcloud.com/latest/Cloud/98.jpg)

  * The user will get the message asâ VIF job Deleted successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/99.jpg)](https://docs.enlightcloud.com/latest/Cloud/99.jpg)

### Activity LogsÂ¶

  * In order to view the activity logs
  * Click the **Activity Log** option from the left side menu
  * The **Activity Log** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/100.jpg)](https://docs.enlightcloud.com/latest/Cloud/100.jpg)

The activity logs page displays the details as given in the table below:

Option | Description  
---|---  
**POD** | The cloud region or data center where the VM is located.  
**Operation ID** | A unique identifier assigned to each action.  
**User** | The account that executed the operation.  
**Request** | Specifies the URL and action taken, such as VM creation, snapshot creation, or start operation.  
**Status** | Displays the status of the action.  
**Date** | Shows the timestamp of each activity.  
  
### Real Time NotificationÂ¶

#### OverviewÂ¶

The Real-Time Notification feature provides instant updates for all infrastructure lifecycle activities.  
It ensures enhanced operational visibility, faster issue resolution, improved system awareness, and strong audit traceability.

Notifications include detailed status information such as:

  * Status (Success, Warning, Error, Failed)
  * Resource ID
  * Event Timestamp
  * Operation Details



#### Supported ActionsÂ¶

The system generates real-time notifications for the following infrastructure operations:

  * VM Creation 
  * VM Start 
  * VM Stop 
  * VM Restart 
  * VM Suspend 
  * VM Edit / Configuration Changes 
  * Disk-related Operations 
  * Other Infrastructure-related Actions 



#### Notification ChannelsÂ¶

Notifications are delivered instantly through:

  * **Pop-up Real-Time Alerts**
  * **Jobs Section Updates**
  * **Notification Bell Panel**



#### How to Trigger NotificationsÂ¶

#### Navigate to Virtual Machine PageÂ¶

  * Go to the **Virtual Machine** section.
  * Select the required VM from the list.



#### Perform an ActionÂ¶

  * Click on the action menu (**â®**).
  * Select the desired operation:
  * Start 
  * Stop 
  * Restart 
  * Suspend 
  * Edit 
  * Any other available action 
  * Confirm the operation. Once the action is executed, a real-time notification will be generated and displayed across all notification channels.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/RTN1.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/RTN1.jpg)

Immediately after an infrastructure action is executed:

  * A pop-up notification appears on the screen.
  * Example message: **"VM has been stopped successfully."**
  * The notification clearly indicates the operation result (Success / Failed / Error).



This ensures users receive immediate confirmation of performed actions.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/RTN2.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/RTN2.jpg)

  * A pop-up notification appears on the screen.
  * Example âVM has been stopped successfully.â



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/RTN3.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/RTN3.jpg)

#### Navigate to Jobs / Queue SectionÂ¶

After performing any VM or infrastructure operation:

  * Go to the **Jobs (Queue) Section**.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/RTN4.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/RTN4.jpg)

#### Job Details DisplayedÂ¶

The following execution details are available:

  * User Name 
  * Job ID 
  * Entity (VM / Resource Type) 
  * Request Details 
  * Operation Performed 
  * Status (Success / Failed / Error) 
  * Date & Time 



**Purpose:**  
Provides detailed tracking and execution-level transparency for operational auditing.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/RTN5.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/RTN5.jpg)

#### Notification Bell Panel (Top Right Corner)Â¶

  * Click on the **Bell Icon** located in the top-right corner.
  * The bell icon displays the count of new (unread) notifications.
  * Clicking the bell shows recent notifications.



#### Notification Entry DetailsÂ¶

Each notification includes:

  * Message 
  * Status (Success / Warning / Error / Failed) 
  * Timestamp 



Select **"View All Notifications"** to access complete details.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/RTN6.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/RTN6.jpg)

#### View All Notifications PageÂ¶

Open the **Notification Dashboard** to view centralized notification history.

#### Available InformationÂ¶

  * Total Notifications Count 
  * Total Unread Notifications 
  * Warning Count 
  * Error Count 
  * Notification Message 
  * Type (Success / Warning / Error / Failed) 
  * Resource ID 
  * Event Date & Time 



This page provides a centralized record of all system notifications.

**Purpose:**  
Enables monitoring, tracking, governance control, and audit visibility.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/RTN7.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/RTN7.jpg)

#### Mark Notification as ReadÂ¶

To manage notifications efficiently:

  * Select the desired notification.
  * Click **"Mark as Read"**.
  * The notification status updates successfully.
  * The unread notification count decreases automatically.



**Purpose:**  
Helps users organize and manage notifications effectively.

### VM Usage ForecastingÂ¶

**VM Usage Forecasting** is an advanced monitoring and predictive analytics feature available within the **Enlight 360 platform**. It enables users to analyze historical virtual machine performance data and generate **forward-looking usage forecasts** across key resource metrics such as:

  * CPU
  * Memory
  * Storage
  * Network



By leveraging forecasting capabilities within the **Monitoring Correlation Engine** , users can visualize predicted resource consumption trends for their virtual machines over a defined future period.

This helps **infrastructure teams and cloud administrators** make proactive, data-driven decisions regarding:

  * Capacity planning
  * Resource optimization
  * Performance management



#### Navigate to the Virtual Machine PageÂ¶

  * Access the **Virtual Machine Management** section.
  * From the **Main Dashboard** or **Left Navigation Panel** , navigate to the **Virtual Machine** page.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF1.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF1.jpg)

Search and Select Your Virtual Machine

Identify and select the virtual machine you want to analyze.

  * On the **Virtual Machine page** , locate the **Search Bar** at the top.
  * Enter the **VM name or identifier**.
  * The system will automatically filter and display matching virtual machines.
  * Click on the desired **Virtual Machine** from the search results.

  * Ensure you select the correct virtual machine. All forecasting charts and analysis generated in the following steps will be specific to the selected VM.




[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF2.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF2.jpg)

### View Virtual Machine Overview and DetailsÂ¶

After selecting the virtual machine:

  * The system opens the **Virtual Machine Detail Page**.
  * This page displays a comprehensive overview including:

  * VM Name and Identifier

  * Current Status (Running / Stopped)
  * Resource Configuration
    * CPU
    * Memory
    * Storage
    * Network
  * General VM Information
  * Metadata



Review these details to confirm that you have selected the correct virtual machine.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/Moni.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/Moni.jpg)

#### Navigate to the Monitoring SectionÂ¶

  * On the **Virtual Machine Detail Page** , locate the **Monitoring Section**.
  * Click on **Monitoring**.



The Monitoring section provides access to:

  * Performance metrics
  * Monitoring tools
  * Forecasting capabilities



You will see:

  * **View Metrics Tab**
  * **Forecasting Section**
  * **Enable Forecasting Option**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF3.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF3.jpg)

### Enable ForecastingÂ¶

Before generating forecasting charts, forecasting must be enabled.

  * In the **Monitoring Section** , locate the **Forecasting Area**.
  * Click the **Enable Forecasting** toggle/button.
  * Once enabled, the **View Metrics Tab** becomes accessible.

    * Forecasting must be enabled before generating forecasting charts. 
    * If forecasting is not enabled, forecasting data will not be generated.



### Click on View Metrics TabÂ¶

  * Click the **View Metrics** tab.
  * The system opens the **Monitoring Correlation Page**.



This page is the **central hub** for configuring and generating VM usage forecasting charts.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF4.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF4.jpg)

### Monitoring Correlation Page OverviewÂ¶

The Monitoring Correlation page provides two monitoring modes.

## Basic MonitoringÂ¶

Provides **standard resource-level forecasting** for the selected virtual machine.

  * General capacity planning
  * Operational monitoring
  * Resource tracking



Users configure:

  * Resource
  * Metrics
  * Field
  * Aggregation
  * Duration



## Insight MonitoringÂ¶

Provides **advanced monitoring and deeper forecasting analysis**.

Best suited for:

  * Detailed performance investigation
  * Advanced troubleshooting
  * Granular resource analytics

    * Both **Basic Monitoring** and **Insight Monitoring** follow the same configuration process.



### Configure Monitoring ParametersÂ¶

Complete the following configuration steps.

### Select the ResourceÂ¶

Select the infrastructure component to forecast.

Examples:

  * CPU
  * Memory
  * Storage
  * Network



Choose the resource most relevant to your analysis objective.

### Select the MetricsÂ¶

Choose the specific metric to analyze.

Examples for CPU:

  * CPU Utilization Percentage
  * CPU Usage
  * CPU Idle Time



### Select the FieldÂ¶

Choose the specific **field** within the selected metric for more granular analysis.

This helps narrow forecasting to a specific data dimension.

### Select the AggregationÂ¶

Choose how metric data points should be calculated.

Available options include:

  * **Average** â Mean value across the duration
  * **Maximum** â Peak value
  * **Minimum** â Lowest value
  * **Sum** â Total cumulative value



The aggregation method impacts the forecasting chart behavior.

### Select the DurationÂ¶

Choose the **historical data time range** used for forecasting.

When the duration is selected:

  * The **Window Size** is automatically calculated.
  * The system optimizes the data granularity for forecasting.

    * Users do not need to configure the window size manually.



### Enable ForecastingÂ¶

Within the configuration panel:

  * Enable the **Forecasting Option**



This activates the **predictive analytics engine**.

### Select Forecasting PeriodÂ¶

Choose the future prediction window.

Available options:

  * **7 Days** â Forecast for the next 7 days
  * **15 Days** â Forecast for the next 15 days



Select based on your **capacity planning requirements**.

### Select the Virtual MachineÂ¶

Select the target **Virtual Machine** for which forecasting charts will be generated.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF5.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF5.jpg)

### Generate Forecasting ChartsÂ¶

After completing configuration:

  * Review all selected parameters:

  * Resource

  * Metrics
  * Field
  * Aggregation
  * Duration
  * Forecasting Enabled
  * Forecasting Period
  * Virtual Machine

  * Click **Generate Charts**.




The system processes historical data and generates forecasting analysis.

  * All mandatory fields must be completed before generating charts.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF6.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF6.jpg)

### View Forecasting Charts and AnalysisÂ¶

The system displays forecasting results in multiple visualization formats.

#### Line ChartÂ¶

Displays forecasted usage as a continuous line.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF7.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF7.jpg)

Useful for:

  * Identifying trends
  * Observing growth or decline
  * Comparing historical vs predicted usage



#### Area ChartÂ¶

Displays forecasted usage as a filled area.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF8.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF8.jpg)

Useful for:

  * Visualizing consumption volume
  * Understanding magnitude of resource usage



#### Heat Map ChartÂ¶

Displays usage intensity using **color-coded heat maps**.

  * Warmer colors â Higher usage
  * Cooler colors â Lower usage



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF9.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF9.jpg)

Useful for:

  * Identifying peak usage periods
  * Detecting usage hotspots



#### Table ViewÂ¶

Displays forecasting data in **tabular format**.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF10.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF10.jpg)

Useful for:

  * Detailed analysis
  * Numerical verification
  * Reporting



#### Summary ReportÂ¶

Provides a **high-level summary** of forecasting results.

Includes:

  * Key insights
  * Major trends
  * Important findings



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF11.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF11.jpg)

Useful for:

  * Management reporting
  * Capacity planning discussions
  * Governance documentation



### Individual VM and CPU Analysis Using Metrics TabÂ¶

After reviewing forecasting charts:

  * Click the **Metrics Tab** on the results page.



The Metrics tab allows deeper analysis.

Users can:

  * View **individual VM forecasting charts**
  * Perform **CPU-level analysis**
  * Analyze each metric field independently
  * Compare performance trends across the forecasting period



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/VMF12.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/VMF12.jpg)

  * Use the **Metrics Tab** when investigating the behavior of a specific resource field rather than the aggregated overview.



## Multiple Downtime DeleteÂ¶

The **Multiple Downtime Delete** feature in the **Enlight 360** platform allows authorized users to select and delete outage records for multiple virtual machines simultaneously from the **VM Availability** section.

By removing downtime records, the **availability percentage of the selected virtual machines is reset to 100%** , ensuring accurate and up-to-date availability reporting across the platform.

This feature is particularly useful for administrators who need to:

  * Remove incorrect outage records
  * Clear test outage entries
  * Delete resolved downtime events
  * Perform bulk cleanup of VM outage records



This eliminates the need to delete each downtime record individually.

#### Navigate to the VM Availability PageÂ¶

  * From the **Main Dashboard** , locate and click the **Menu Bar**.
  * Navigate to the **Reports** section in the dropdown menu.
  * Under **Reports** , click **VM Availability**.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/MD1.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/MD1.jpg)

The **VM Availability Page** will open.

  * Review Virtual Machine Availability Details



The **VM Availability Page** displays a list of all virtual machines along with their availability details.

The following information is displayed for each VM:

  * **VM Name** â Name of the virtual machine 
  * **VM GUID** â Unique identifier assigned to the VM 
  * **VM Creation Date** â Date when the VM was created 
  * **VM Availability** â Current availability percentage of the VM 
  * **Total Outages** â Total number of recorded outage events 



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/MD2.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/MD2.jpg)

Review the list carefully to identify the virtual machines whose downtime records need to be deleted.

#### Select Multiple Virtual MachinesÂ¶

  * On the **VM Availability Page** , locate the virtual machines whose downtime records need to be deleted.
  * Use the **checkbox** provided next to each VM to select them.
  * You can select **multiple virtual machines simultaneously**.
  * After selecting the required virtual machines:
  * Click the **Delete Selected** button available on the page.



This action initiates the **bulk downtime deletion process** for all selected virtual machines.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/MD3.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/MD3.jpg)

Carefully review the **VM Name** , **VM Availability** , and **Total Outages** columns before selecting the virtual machines to ensure the correct records are being deleted.

#### Confirm DeletionÂ¶

Once **Delete Selected** is clicked:

  * The system displays a **confirmation prompt**.
  * Confirm whether you want to delete the selected VM downtime records.



Available options:

  * **OK** â Confirms and proceeds with deletion
  * **Cancel** â Cancels the operation and keeps the records intact



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/MD4.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/MD4.jpg)

Deletion of downtime records is **permanent**. Once confirmed, the outage records cannot be recovered. Ensure the correct virtual machines are selected before proceeding.

#### Deletion Confirmation and ResultÂ¶

After successful deletion:

  * The system displays a confirmation message:  
**"VM outage records deleted successfully."**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/MD5.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/MD5.jpg)

  * The **VM Availability** for all selected virtual machines is automatically **reset to 100%**.
  * The deleted outage records will no longer appear under the **Total Outages** count.
  * The **VM Availability Page refreshes automatically** to reflect the updated availability status.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/MD6.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/MD6.jpg)

After completing the deletion process:

  * VM outage records are removed
  * VM availability metrics are recalculated
  * Availability reporting remains accurate and up-to-date across the platform


