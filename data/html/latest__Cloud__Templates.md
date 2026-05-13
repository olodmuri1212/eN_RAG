---
source_url: "https://docs.enlightcloud.com/latest/Cloud/Templates/"
title: "Templates"
breadcrumbs: ""
scraped_at: "2026-05-06T08:56:20.892548+00:00"
---

# Templates

Templates are copies of operating systems that are used for creating new VMs. User specific templates are visible to that specific user or his admin only. Each user can upload a template as per their requirement and use that to create VMs.

  * In order to add template
  * Hovering over the [![alt text](https://docs.enlightcloud.com/latest/Cloud/image-3.png)](https://docs.enlightcloud.com/latest/Cloud/image-3.png) icon expands the full menu. 
  * Click the Templates
  * The Templates page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/3Templates-1.jpg)](https://docs.enlightcloud.com/latest/Cloud/3Templates-1.jpg)

  * Click on Add Template
  * The **Add Template** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/4templates-1.jpg)](https://docs.enlightcloud.com/latest/Cloud/4templates-1.jpg)

Enter all the required details as given below: 

Option | Description  
---|---  
**Cloud POD** | Specifies the name of the POD where the template is available to create a new VM. Templates are POD specific.  
**Hypervisor** | Specifies the type of the Hypervisor used in creating the template. Enlight Cloud supports multiple hypervisors. You can create VM on any of the Hypervisors. A template of each type of hypervisor is available. Since templates are Hypervisor specific, it helps you to create VM on any required supported Hypervisor.  
**Type** | Enter the type of a template.  
**Name** | Specifies the name of the template.  
**URL** | Specifies the URL of the template location, and is used while creating the VM. All templates are stored in ECOS object storage of ESDS. During the VM creation process, all templates are downloaded from ECOS storage systems, and VMs are created. The URL specifies the URL from which the template should be downloaded. In future, Enlight customers can create their own repository for templates and Enlight Cloud will support bringing your own template. This will be subject to security audits of a template.  
**Disk Size (GB)** | Enter the disk size required by the template.  
**CPU** | Specify the number of CPUs assigned to the template.  
**RAM** | Specify the number of RAM allocated to the template.  
**OS Type** | Select the operating system type the template is based on.  
**Projects** | Specifies the list of projects.  
**Description** | Specifies the template description.  
  
  * Save all changes by clicking on the **Submit** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/5Add%20template.jpg)](https://docs.enlightcloud.com/latest/Cloud/5Add%20template.jpg)

  * User will get the message as âTemplate added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/6Success%20Message.jpg)](https://docs.enlightcloud.com/latest/Cloud/6Success%20Message.jpg)

### **Edit Template**Â¶

  * In order to edit the template
  * Click the three-dot menu next to a template, a dropdown appears.
  * Click [![alt text](https://docs.enlightcloud.com/latest/Cloud/image-4.png)](https://docs.enlightcloud.com/latest/Cloud/image-4.png) Edit Template option from the dropdown.
  * [![alt text](https://docs.enlightcloud.com/latest/Cloud/7Edit%20template-1.jpg)](https://docs.enlightcloud.com/latest/Cloud/7Edit%20template-1.jpg)

  * After clicking, The **Edit Template** page is displayed.

  * Edit all the required details and save all changes by clicking on the **Submit** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/8.jpg)](https://docs.enlightcloud.com/latest/Cloud/8.jpg)

  * User will get the message as âTemplate updated successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/9.jpg)](https://docs.enlightcloud.com/latest/Cloud/9.jpg)

Note

If the checkbox of restricted resources on the add and edit template page is checked then the disk size will not be editable on create VMs page, if it is not checked then the disk size field will be editable. 

### **Delete Template**Â¶

  * In order to delete a template
  * Click the three-dot menu next to a template, a dropdown appears.
  * Click [![alt text](https://docs.enlightcloud.com/latest/Cloud/image-5.png)](https://docs.enlightcloud.com/latest/Cloud/image-5.png) Delete Template option from the dropdown.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/10.png.jpg)](https://docs.enlightcloud.com/latest/Cloud/10.png.jpg)

  * After clicking, a prompt to confirm the action is displayed.
  * Click **OK.**



[![alt text](https://docs.enlightcloud.com/latest/Cloud/11CP.jpg)](https://docs.enlightcloud.com/latest/Cloud/11CP.jpg)

  * User will get the message asâ Template deleted successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/12.jpg)](https://docs.enlightcloud.com/latest/Cloud/12.jpg)

### **Add Category**Â¶

  * In order to add category
  * Click on the Category List option located at the top left corner of the templates page
  * The **Category List** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/13.jpg)](https://docs.enlightcloud.com/latest/Cloud/13.jpg)

  * Click the Add Category option located at the top left corner of the Category List page
  * The **Add Category** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/14.jpg)](https://docs.enlightcloud.com/latest/Cloud/14.jpg)

  * Enter the category name and click the **Submit** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/15.jpg)](https://docs.enlightcloud.com/latest/Cloud/15.jpg)

  * User will get the success message as âTemplate Category added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/16.jpg)](https://docs.enlightcloud.com/latest/Cloud/16.jpg)

### **Edit Category**Â¶

  * In order to edit category
  * Click the three-dot menu next to the category, a dropdown appears.
  * Click [![alt text](https://docs.enlightcloud.com/latest/Cloud/image-6.png)](https://docs.enlightcloud.com/latest/Cloud/image-6.png) Edit Category option from the dropdown.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/17.jpg)](https://docs.enlightcloud.com/latest/Cloud/17.jpg)

  * After clicking, the **Edit Category** page is displayed.
  * Edit the category name and click the **Submit** button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/18.jpg)](https://docs.enlightcloud.com/latest/Cloud/18.jpg)

  * User will get the message asâ Template Category updated successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/19.jpg)](https://docs.enlightcloud.com/latest/Cloud/19.jpg)

### **Delete Category**Â¶

  * In order to delete a category
  * Click on [![alt text](https://docs.enlightcloud.com/latest/Cloud/image-7.png)](https://docs.enlightcloud.com/latest/Cloud/image-7.png) under action.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/20.jpg)](https://docs.enlightcloud.com/latest/Cloud/20.jpg)

  * A prompt to confirm the action is displayed.
  * Click on OK button.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/21.jpg)](https://docs.enlightcloud.com/latest/Cloud/21.jpg)

  * User will get the message asâ Template Category is deleted successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/22.jpg)](https://docs.enlightcloud.com/latest/Cloud/22.jpg)
