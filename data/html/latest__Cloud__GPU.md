---
source_url: "https://docs.enlightcloud.com/latest/Cloud/GPU/"
title: "GPU"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:00.884569+00:00"
---

# GPU

Enlight 360Â° introduces Self-Service GPU as a Service (GPUaaS), enabling customers to independently create and manage GPU-enabled virtual machines.

## Create GPUÂ¶

  * In order to create a GPU
  * From the left sidebar, select GPU under Create Resources.
  * The Create GPU page is displayed.
  * Select the required project, region and POD.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/1-6.png)](https://docs.enlightcloud.com/latest/Cloud/1-6.png)

  * In the Basics tab, provide the details listed in the table below:



[![alt text](https://docs.enlightcloud.com/latest/Cloud/2-6.png)](https://docs.enlightcloud.com/latest/Cloud/2-6.png)

  * In **GPU Selection,** choose the required **GPU model** and specify the **GPU count.**
  * In **GPU Details,** enter all the required details.
  * In **Credential Settings,** set a password and select an **SSH public key.**



The following table describes the fields available in the GPU configuration screen:

**Option** | **Description**  
---|---  
**GPU Model** | Choose the specific GPU model to use.  
**GPU Count** | Select the number of GPUs to use (from 1 to 8).  
**Name** | Provide a custom name for the GPU or resource.  
**Schedule** | Choose the scheduled time to use the GPU.  
**Template** | Select a template for resource configuration.  
**Password** | Set a password for accessing the GPU resource.  
**SSH Key** | Select an SSH key for secure remote access.  
  
  * Click **Configure Resources.** The **Configure Flavor** page opens, allowing you to select the required configuration.
  * Enter and select all the required fields and save all changes by clicking on the **Save** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/3-4.png)](https://docs.enlightcloud.com/latest/Cloud/3-4.png)

  * The user can add the SSH key by clicking on the **Add SSH Key** button.
  * The Add SSH Key page is displayed.
  * Enter the SSH Key name and SSH Public Key and click **Add.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/4-4.png)](https://docs.enlightcloud.com/latest/Cloud/4-4.png)

  * After clicking, the user will get the message asâ SSH Key added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/5-3.png)](https://docs.enlightcloud.com/latest/Cloud/5-3.png)

  * Click **Next.**
  * User will navigate to the Networking tab.
  * In the Networking tab, under Network Interface, select the required Network, IP Pool and IP, Leave the remaining defaults.
  * Click **Next.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/6-4.png)](https://docs.enlightcloud.com/latest/Cloud/6-4.png)

Select the details as given in the table below:

**Option** | **Description**  
---|---  
**Network** | The selected virtual network that the VM will connect to.  
**IP Pool** | A predefined range of IP addresses from which the VM can obtain an IP.  
**IP** | The specific IP address assigned to the VM, either manually or selected from the IP pool.  
  
  * User will navigate to the **Advanced** tab.
  * Under **Advanced** Tab
  * Customize your GPU by adding additional configurations, tags, script settings and cloud recipes.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/7-3.png)](https://docs.enlightcloud.com/latest/Cloud/7-3.png)

  * Click **Next.**
  * User will navigate to the **Review + Create** tab.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/8-2.png)](https://docs.enlightcloud.com/latest/Cloud/8-2.png)

  * Under **Review + Create** tab, you can see the details about the GPU you are about to create. When you're ready, select **Create** button at the bottom of the page.
  * After clicking, The user will get the message asâVM create job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/9-2.png)](https://docs.enlightcloud.com/latest/Cloud/9-2.png)

  * To view the created GPUs
  * From the left sidebar, select **Services - > Compute -> GPU**
  * The **GPU** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/10-2.png)](https://docs.enlightcloud.com/latest/Cloud/10-2.png)

  * **Refresh Button:** Reloads the page to fetch the latest GPU status and details.
  * **Add Filter:** Allows you to filter GPU records based on specific criteria.
  * User can remove the filter by clicking on the remove Filter button.
  * **Manage Columns:** Allows users to customize the table view by selecting which columns to display or hide.

  * In order to manage columns 

  * Check the checkbox for the columns, you want to display.
  * The user has the option to export the GPU list from the GPU dashboard. Users can export and download the list of GPUs based on the filtered or non-filtered data in form of **PDF** or **CSV.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/11-2.png)](https://docs.enlightcloud.com/latest/Cloud/11-2.png)

## GPU ActionsÂ¶

Users can perform operations like Start, Stop, Restart, Suspend, Manage Tags, Edit, Assign, and Delete. 

  * In order to perform GPU actions
  * On the **GPU** page, Click the **more option** icon next to the GPU you want to manage.
  * A dropdown menu appears.
  * From the dropdown menu, select the required action.
  * The selected operation is applied to the GPU.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/1-8.png)](https://docs.enlightcloud.com/latest/Cloud/1-8.png)

### Start GPUÂ¶

  * In order to start GPU
  * Select More Options in the Actions column corresponding to the GPU you want to start.
  * The dropdown appears.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/2-8.png)](https://docs.enlightcloud.com/latest/Cloud/2-8.png)

  * Select the **Start** button.
  * After clicking, the VM Start page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/3-6.png)](https://docs.enlightcloud.com/latest/Cloud/3-6.png)

  * Select the scheduled date and time at which the GPU should start.
  * Click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/4-6.png)](https://docs.enlightcloud.com/latest/Cloud/4-6.png)

  * The user will get the message asâ VM start job added successfullyâ.
  * The VM will start automatically at the scheduled time.



### Stop GPUÂ¶

  * In order to stop GPU 
  * Select **More Options** in the **Actions** column corresponding to the GPU you want to stop.
  * The dropdown appears.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/5-5.png)](https://docs.enlightcloud.com/latest/Cloud/5-5.png)

  * Select the **Stop** button.
  * After clicking, the **VM Stop** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/6-6.png)](https://docs.enlightcloud.com/latest/Cloud/6-6.png)

  * Select the scheduled date and time at which the VM should stop.
  * Click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/7-4.png)](https://docs.enlightcloud.com/latest/Cloud/7-4.png)

  * The user will get the message asâVM stop job added successfullyâ.



### Restart GPUÂ¶

This reboots the GPU while keeping all existing resources attached. This is useful for applying configuration changes or resolving performance or connectivity issues.

  * In order to restart a VM 
  * Select **More Options** in the **Actions** column corresponding to the GPU you want to restart.
  * Select the **Restart** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/8-3.png)](https://docs.enlightcloud.com/latest/Cloud/8-3.png)

  * After clicking, the **VM Restart** page is displayed.
  * Select the scheduled date and time at which the GPU should restart.
  * Click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/9-3.png)](https://docs.enlightcloud.com/latest/Cloud/9-3.png)

  * The GPU will restart automatically at the scheduled time.
  * After clicking, the user will get the message asâVM restart job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/10-3.png)](https://docs.enlightcloud.com/latest/Cloud/10-3.png)

### Suspend GPUÂ¶

Temporarily pauses the GPU without fully stopping it. The GPU state is preserved and can be resumed quickly when needed.

  * In order to suspend a GPU 



[![alt text](https://docs.enlightcloud.com/latest/Cloud/11-3.png)](https://docs.enlightcloud.com/latest/Cloud/11-3.png)

  * Select **More Options** in the **Actions** column corresponding to the GPU you want to suspend
  * The dropdown appears.
  * Select the **Suspend** button.
  * After clicking, the VM Suspend page is displayed.
  * Select the scheduled date and time at which the VM should suspend.
  * Click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/12-1.png)](https://docs.enlightcloud.com/latest/Cloud/12-1.png)

  * The user will get the message asâVM suspend job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/13-1.png)](https://docs.enlightcloud.com/latest/Cloud/13-1.png)

### Manage TagsÂ¶

The **Manage Tags** option allows you to assign custom tags to a GPU (virtual machine) to help organize, categorize, and quickly filter resources within the platform.

  * In order to manage tag
  * Select **More Options** in the **Actions** column corresponding to the GPU whose tags you want to manage.
  * Select the **Manage Tags** option
  * After clicking, the **Manage Tags** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/14-1.png)](https://docs.enlightcloud.com/latest/Cloud/14-1.png)

  * Enter the tag name and click the **Submit** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/15-1.png)](https://docs.enlightcloud.com/latest/Cloud/15-1.png)

  * After clicking, the user will get the message as âTags updated successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/16-1.png)](https://docs.enlightcloud.com/latest/Cloud/16-1.png)

### Edit GPUÂ¶

  * In order to edit a GPU 
  * Select **More Options** in the **Actions** column corresponding to the GPU you want to edit.
  * The dropdown appears.
  * Select the **Edit** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/17.png)](https://docs.enlightcloud.com/latest/Cloud/17.png)

  * After clicking, the **Edit VM** page is displayed.
  * Edit all the required details and click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/18.png)](https://docs.enlightcloud.com/latest/Cloud/18.png)

  * After clicking, the user will get the message asâVM update job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/19.png)](https://docs.enlightcloud.com/latest/Cloud/19.png)

### Assign GPUÂ¶

  * In order to assign a GPU
  * Select **More Options** in the **Actions** column corresponding to the GPU you want to assign to a user
  * Select the **Assign** option.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/20.png)](https://docs.enlightcloud.com/latest/Cloud/20.png)

  * After clicking, the **VM Assign** page is displayed.
  * Select the users you want to assign the GPU to.
  * Click **Submit.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/21.png)](https://docs.enlightcloud.com/latest/Cloud/21.png)

  * After clicking, the user will get the message asâVM update job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/22.png)](https://docs.enlightcloud.com/latest/Cloud/22.png)

### Delete GPUÂ¶

  * In order to delete a GPU
  * Select **More Options** in the **Actions** column corresponding to the GPU you want to delete
  * Select the **Delete** icon.



!!! note: Delete operation is allowed only when the GPU is in a halted state.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/23.png)](https://docs.enlightcloud.com/latest/Cloud/23.png)

  * After clicking, the VM Delete page is displayed.
  * Click **Delete.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/24.png)](https://docs.enlightcloud.com/latest/Cloud/24.png)

  * A prompt to confirm the action is displayed.
  * Click **OK.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/25.png)](https://docs.enlightcloud.com/latest/Cloud/25.png)

  * After clicking, the user will get the message asâVM delete job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/26.png)](https://docs.enlightcloud.com/latest/Cloud/26.png)

### DisksÂ¶

  * In order to view or add a disk
  * Click the Disk option from the left side menu
  * The **Disks** page is displayed.
  * Click the **Add Disk** button located at the top left corner of the page.
  * After clicking, the **Add Disk** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/1-9.png)](https://docs.enlightcloud.com/latest/Cloud/1-9.png)

Enter the details as given in the table below:

**Option** | **Description**  
---|---  
**Size** | Specifies the disk size in GB.  
**Disk (IOPS/TB)** | Selects the disk performance tier.  
**Schedule** | Sets the date and time for disk creation.  
  
  * Click the **Create** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/2-9.png)](https://docs.enlightcloud.com/latest/Cloud/2-9.png)

  * After clicking, the user will get the message asâ Disk add job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/3-7.png)](https://docs.enlightcloud.com/latest/Cloud/3-7.png)

  * The **Refresh** button updates the disk list to reflect the latest storage changes.



### Edit DiskÂ¶

  * In order to edit the disk
  * Click the option menu next to the disk you want to modify.
  * Select **Edit** from the dropdown menu.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/4-7.png)](https://docs.enlightcloud.com/latest/Cloud/4-7.png)

  * After clicking, the **Edit Disk** page is displayed.
  * Edit all the required details and confirm by clicking **Update.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/5-6.png)](https://docs.enlightcloud.com/latest/Cloud/5-6.png)

  * After clicking, the user will get the message as âDisk edit job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/6-7.png)](https://docs.enlightcloud.com/latest/Cloud/6-7.png)

### Delete DiskÂ¶

  * In order to delete the disk
  * Click the option menu next to the disk you want to delete.
  * Select **Delete** from the dropdown menu.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/7-5.png)](https://docs.enlightcloud.com/latest/Cloud/7-5.png)

  * After clicking, the **Disk Delete** page is displayed.
  * Click **Delete.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/8-4.png)](https://docs.enlightcloud.com/latest/Cloud/8-4.png)

  * A prompt to confirm the action is displayed.
  * Click **OK.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/9-4.png)](https://docs.enlightcloud.com/latest/Cloud/9-4.png)

  * After clicking, the user will get the message asâ Disk Delete job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/10-4.png)](https://docs.enlightcloud.com/latest/Cloud/10-4.png)

### VIF'sÂ¶

User can add a virtual interface (VIF) to users VM. User can add IPs using the Add VIF option.

  * In order to Add Interface
  * Click the VIFâs option from the left side menu
  * The **VIFâs** page is displayed.
  * Click the Add Interface button located at the upper left corner of the page.
  * After clicking, the **Add Interface** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/1-10.png)](https://docs.enlightcloud.com/latest/Cloud/1-10.png)

Enter the details as given in the table below:

**Option** | **Description**  
---|---  
**Networks** | Select the required network from the list. The networks assigned to the group are displayed.  
**IP Pools** | Select the required IP pool from which the IP is selected. This displays the total number of networks available on the host where the VM is present. You must select one network from the available networks on that host for the VM.  
**IP** | Select the required IP from the IP list.  
**Subnet** | Displays the subnet for the IP address in the selected network.  
**Gateway** | Specifies the gateway for the IP address.  
**VLAN** | Enter the VLAN for the selected network. Select the VLAN from which you want to add the network interface to the VM.  
**MAC Address** | Enlight assigns a new MAC address.  
**Schedule** | Select the date and time to schedule the task of adding the VIF. You can define when the network interface is attached to the VM.  
  
  * Click **Create.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/2-10.png)](https://docs.enlightcloud.com/latest/Cloud/2-10.png)

  * After clicking, the user will get the message asâ VIF job added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/3-8.png)](https://docs.enlightcloud.com/latest/Cloud/3-8.png)

### Delete VIF'sÂ¶

  * In order to delete a VIF
  * Click option menu next to a VIF which you want to delete.
  * Select **Delete** from the dropdown menu.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/4-8.png)](https://docs.enlightcloud.com/latest/Cloud/4-8.png)

  * After selecting, the **VIF Delete** page is displayed.
  * Click the **Delete** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/5-7.png)](https://docs.enlightcloud.com/latest/Cloud/5-7.png)

  * After clicking, a prompt to confirm the action is displayed.
  * Click **OK.**
  * Selecting Delete will remove the VIF from the GPU.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/6-8.png)](https://docs.enlightcloud.com/latest/Cloud/6-8.png)

  * The user will get the message asâ VIF job Deleted successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/7-6.png)](https://docs.enlightcloud.com/latest/Cloud/7-6.png)

### Activity LogsÂ¶

  * In order to view the activity logs
  * Click the Activity Log option from the left side menu
  * The **Activity Log** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/1-11.png)](https://docs.enlightcloud.com/latest/Cloud/1-11.png)

The activity logs page displays the details as given in the table below:

**Option** | **Description**  
---|---  
**POD** | The cloud region or data center where the VM is located.  
**Operation ID** | A unique identifier assigned to each action.  
**User** | The account that executed the operation.  
**Request** | Specifies the URL and action performed, such as VM creation, snapshot creation, or start operation.  
**Status** | Displays the status of the action.  
**Date** | Shows the timestamp of each activity.  
  
  * **Refresh** reloads the current data to show the most up-to-date information.
  * **Export** allows you to download the activity logs in either CSV or PDF format.


