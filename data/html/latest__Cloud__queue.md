---
source_url: "https://docs.enlightcloud.com/latest/Cloud/queue/"
title: "Queue"
breadcrumbs: ""
scraped_at: "2026-05-06T08:56:27.284983+00:00"
---

# Queue

Every task that Enlight 360Â° platform performs is submitted as a Job. All the jobs that are scheduled are added to the list on the **Queue** page. Each job is executed one at a time. Based on the load of queue tasks, execution may take its own time. 

  * In order to view the queue details 



[![alt text](https://docs.enlightcloud.com/latest/Cloud/117.jpg)](https://docs.enlightcloud.com/latest/Cloud/117.jpg)

  * From the left sidebar, click the Queue [![alt text](https://docs.enlightcloud.com/latest/Cloud/image-22.png)](https://docs.enlightcloud.com/latest/Cloud/image-22.png) icon.
  * The Queue page is displayed.



The user will get the details as given in the table below:

Option | Description  
---|---  
**Cloud POD** | The cloud region or data center where the VM is located.  
**User** | Shows the user who initiated the request.  
**ID** | Represents the unique identifier for the request.  
**Entity** | Specifies the type of resource involved (e.g., Disk, VM).  
**Request** | Provides details about the operation, including VM name, GUID, and URL.  
**Status** | Indicates whether the operation was successful or failed, with errors highlighted in red.  
**Date** | Displays the timestamp when the request was processed.  
**Actions** | [![alt text](https://docs.enlightcloud.com/latest/Cloud/image-23.png)](https://docs.enlightcloud.com/latest/Cloud/image-23.png)\- View Detail  
  
  * On the **Queue** page, users can use the Refresh, Export, Add Filter buttons, and the Search Bar to manage and search queue items.
  * When you click on a **Add Filter** button. A filter panel opens up.
  * You can **select a filter type** from the dropdown (in this case, **Date** is selected).



Note

In the status column, unsuccessful operations are highlighted in red, indicating an error or failure, while successful operations are typically displayed in green.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/118.jpg)](https://docs.enlightcloud.com/latest/Cloud/118.jpg)

  * When you click on **Export,** a dropdown appears. This menu gives below two options:



ï§ - **CSV Report -** You can click this to download your data as a CSV file. ï§ - **PDF Report â** You can click this to download your data as a PDF file. 

  * At the bottom of the page, a **Rows per page** dropdown lets users control how many items are shown, along with **Previous** and **Next** buttons support easy pagination.



### View DetailsÂ¶

  * In order to view VM details
  * the three horizontal dots (â¦) to open additional options next to the user whose VM details you want to see.
  * Click [![alt text](https://docs.enlightcloud.com/latest/Cloud/image-24.png)](https://docs.enlightcloud.com/latest/Cloud/image-24.png). 
  * After clicking, the VM Details page is displayed.



On the VM Details page user can see the following details:

Option | Description  
---|---  
**VM GUID** | The globally unique identifier for this VM instance.  
**UID** | Shows User ID.  
**GID** | Shows Group ID.  
**User** | The Full name and ID of the user.  
**URL** | Shows the URL.  
**Action** | The action performed on the VM.  
**VM UUID** | Shows the unique identifier for the virtual machine.  
**Min CPU** | Shows the minimum number of CPUs allocated to the VMs.  
**Max CPU** | Shows the maximum number of CPUs allocated to the VMs.  
**Min RAM (MB)** | Shows the minimum RAM allocated to the VMs.  
**Max RAM (MB)** | Shows the maximum RAM allocated to the VMs.  
**IP** | Shows IP assigned to the VM.  
**Subnet ID** | Shows whether the VM is active or not.  
**Mac Addr** | Displays the Mac Address assigned to the VM.  
**Template** | Displays the OS image used to provision the VM.  
**Base VM Name** | Shows the name assigned to the virtual machine.  
**Schedule** | The scheduled time for an action to be performed on the VM.  
**Host UUID** | UUID of the host server on which the VM resides.  
  
### Show LogsÂ¶

  * In order to view logs
  * Click the three horizontal dots (â¦) to open additional options next to the user whose logs you want to see.
  * Click [![alt text](https://docs.enlightcloud.com/latest/Cloud/image-25.png)](https://docs.enlightcloud.com/latest/Cloud/image-25.png). 



[![alt text](https://docs.enlightcloud.com/latest/Cloud/119.jpg)](https://docs.enlightcloud.com/latest/Cloud/119.jpg)

  * After clicking, the **Logs** page is displayed, where user can see the transaction logs for a selected VM.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/120.jpg)](https://docs.enlightcloud.com/latest/Cloud/120.jpg)
