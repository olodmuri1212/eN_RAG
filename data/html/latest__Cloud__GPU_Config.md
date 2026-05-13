---
source_url: "https://docs.enlightcloud.com/latest/Cloud/GPU_Config/"
title: "GPU Config"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:03.243192+00:00"
---

# GPU Config

**GPU Config** allows administrators to manage GPU-related settings, including GPU requests, available GPU models, and GPU inventory

## GPU RequestsÂ¶

  * In order to view a GPU Requests
  * Go to Admin Configuration, select GPU Config, and then click GPU Requests.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/1-1.png)](https://docs.enlightcloud.com/latest/Cloud/1-1.png)

  * After clicking, the GPU Requests page is displayed



The user will get the details as given in the table below: 

**Option** | **Description**  
---|---  
**Request ID** | This ID is used for tracking and reference purposes.  
**GPU Model** | Displays the GPU model requested by the user.  
**GPU Count** | Indicates the number of GPU units requested.  
**Project** | Shows the project or group under which the GPU request is submitted.  
**Status** | Shows the current state of the GPU request.  
Possible values include:  
â¢ Pending  
â¢ Approved  
â¢ Cancelled  
**Urgency** | Indicates the priority level of the request, such as Low, Medium, or High.  
**Submitted** | Displays the date and time when the GPU request was submitted.  
**More Options (â®)** | Provides additional actions for the request, such as:  
â¢ View History  
â¢ Edit  
â¢ Cancel  
â¢ Delete  
  
[![alt text](https://docs.enlightcloud.com/latest/Cloud/2-1.png)](https://docs.enlightcloud.com/latest/Cloud/2-1.png)

### View HistoryÂ¶

  * To view the history of a GPU request
  * Under the **Actions** column, click the **More options icon** corresponding to the required GPU request.
  * The dropdown appears.
  * Select **View History** from the dropdown menu.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/3-1.png)](https://docs.enlightcloud.com/latest/Cloud/3-1.png)

  * The **Request History** page is displayed, showing the request status, purpose, specifications, and submission details.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/4-1.png)](https://docs.enlightcloud.com/latest/Cloud/4-1.png)

## GPU ModelsÂ¶

GPU Models defines and manages the supported GPU model types in the system, including their specifications and availability for provisioning and assignment.

### Add GPU ModelÂ¶

  * In order to add a GPU model
  * Go to Admin Configuration, select GPU Config, and then click GPU Models.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/1-2.png)](https://docs.enlightcloud.com/latest/Cloud/1-2.png)

  * The **GPU Models** page is displayed.
  * Click the **Add GPU Model** button located at the left corner of the page.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/2-2.png)](https://docs.enlightcloud.com/latest/Cloud/2-2.png)

  * After clicking, the **Add GPU Model** page is displayed.
  * Enter all the required details.
  * Save all the changes by clicking on the **Save** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/3-2.png)](https://docs.enlightcloud.com/latest/Cloud/3-2.png)

  * The user will get the message asâGPU model created successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/4-2.png)](https://docs.enlightcloud.com/latest/Cloud/4-2.png)

### Edit GPU ModelÂ¶

  * In order to edit a GPU model
  * Click on More Options under the action tab next to the GPU model you want to edit.
  * The dropdown appears.
  * Select the **Edit** option.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/5-1.png)](https://docs.enlightcloud.com/latest/Cloud/5-1.png)

  * After clicking, the **Edit GPU Request** page is displayed.
  * Edit all the required details and click the **Submit** button to confirm.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/6-2.png)](https://docs.enlightcloud.com/latest/Cloud/6-2.png)

  * After clicking, the user will get the message asâGPU model updated successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/7-1.png)](https://docs.enlightcloud.com/latest/Cloud/7-1.png)

## GPU InventoryÂ¶

The GPU Inventory page helps administrators to monitor GPU availability, assignment status, and provisioning state, and perform provisioning or deprovisioning actions.

  * In order to view a GPU Inventory
  * Go to Admin Configuration, select GPU Config, and then click GPU Inventory.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/1-3.png)](https://docs.enlightcloud.com/latest/Cloud/1-3.png)

  * After clicking, the **GPU Inventory** page is displayed.



These cards provide a quick overview of GPU status:

  * **Total GPUs** Displays the total number of GPUs available in the inventory.

  * **Free** Shows the number of GPUs that are available and not currently assigned.

  * **Assigned** Indicates the number of GPUs that are currently attached to virtual machines.

  * **Provisioned** Displays the number of GPUs that are provisioned and ready for use.




The following table describes the fields available in the GPU Inventory screen.

**Option** | **Description**  
---|---  
**GPU Model** | Displays the GPU model name.  
**Vendor** | Shows the GPU vendor.  
**Host** | Displays the host machine on which the GPU is installed.  
**PCI Slot** | Indicates the PCI slot identifier for the GPU on the host system.  
**Memory** | Displays the GPU memory capacity.  
**GPU Status** | Indicates whether the GPU is **Assigned** or **Available**.  
**Assignment Mode** | Shows how the GPU is assigned, such as **Passthrough** or **None**.  
**Assignment Count** | Displays the number of virtual machines currently using the GPU.  
**Provision** | Indicates whether GPU provisioning is **Enabled** or **Disabled**.  
**Action** | Provides actions such as:  
â¢ **Provision** â Makes the GPU available for assignment.  
â¢ **Deprovision** â Removes the GPU from active use.  
  
[![alt text](https://docs.enlightcloud.com/latest/Cloud/2-3.png)](https://docs.enlightcloud.com/latest/Cloud/2-3.png)
