---
source_url: "https://docs.enlightcloud.com/latest/Quota_Module/Quota/"
title: "Quota"
breadcrumbs: ""
scraped_at: "2026-05-06T08:56:42.374395+00:00"
---

# Quota

Quotas are restrictions or limitations set by the admin for a user group regarding resource/IP utilization. To prevent the resource/IP limit. This helps you to define a quota of resources as per budget allocations to control overall expenditure.

From this tab, you can access the following options: \- View Quota Usage \- Request Resource

## View Quota UsageÂ¶

  * In order to view quota usage
  * Select the required project whose view quota usage is to be seen.
  * Click on View Quota Usage under the Quota tab.



[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/view%20Quota%20usage.png)](https://docs.enlightcloud.com/latest/Quota_Module/view%20Quota%20usage.png)

  * After clicking, the **View Quota Usage** page is displayed.



User will get the details as given in the table below:

**Option** | **Description**  
---|---  
Particular | Shows the particular name.  
Used | Shows how much space the particular takes up.  
Reserve | Shows how much space the particular reserves.  
Free | Shows the free space of the particular.  
Indicator | Shows the status of particulars.  
**Red** \- Shows the particular doesnât have enough space.  
**Green** \- Shows the particular space is available.  
  
  * User can download the view quota usage report by clicking on it [![alt text](https://docs.enlightcloud.com/latest/Quota_Module/image-2.png)](https://docs.enlightcloud.com/latest/Quota_Module/image-2.png).
  * To reload the quota usage, click the **Refresh**[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/image-11.png)](https://docs.enlightcloud.com/latest/Quota_Module/image-11.png) button located at the top left corner of the page.



[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/View%20Quota%20usage1.png)](https://docs.enlightcloud.com/latest/Quota_Module/View%20Quota%20usage1.png)

Note

Quota, Admin and System tabs are only visible to the superadmin user.

### Request ResourceÂ¶

Only tenant admin and tenant owner can make a request for resources.

  * In order to request a resources
  * Click on Request Resource under Quota.



[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/Request%20Resource2.png)](https://docs.enlightcloud.com/latest/Quota_Module/Request%20Resource2.png)

  * After clicking, the Request Resource page is displayed.
  * Click on **Request** at the middle left corner of the page.
  * The **Request Resource** page is displayed.



[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/Req%20Res3.png)](https://docs.enlightcloud.com/latest/Quota_Module/Req%20Res3.png)

Enter all the required details as given in the table below:

**Option** | **Description**  
---|---  
AD Service | Enter the number of Active Directory Services you can request.  
Application Monitoring | Allows up to 20 monitoring instances for tracking application performance.  
CPU | Number of virtual CPUs allocated.  
DB Service | Provides 11 database service instances for applications.  
Firewall Policy | Allows creation of up to 100 firewall policies to control network traffic.  
Firewall Rule | Supports 100 individual firewall rules under the policies.  
Public IP | Allows up to 100 public IP addresses for external access.  
VM | Maximum of 100 virtual machines can be provisioned.  
Network | Only 2 virtual networks are allowed.  
RAM (GB) | A total of 1024 GB RAM is available for allocation.  
Router | Allows up to 3 virtual routers.  
Security Groups | Maximum of 50 security groups can be created.  
Subnet | Indicates subnet quota issue or unlimited quota (value -1 usually means not set or unrestricted).  
URL | Enter the URL.  
Disk | Total of 5120 GB disk storage available for use.  
  
  * Click the **Request** button.



[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/Resrc%20Req%20Details.png)](https://docs.enlightcloud.com/latest/Quota_Module/Resrc%20Req%20Details.png)

  * After clicking, the user will get the message as âQuota request added successfullyâ.



[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/Req%20Res%20-%20Success%20Message.png)](https://docs.enlightcloud.com/latest/Quota_Module/Req%20Res%20-%20Success%20Message.png)

  * User can see all added requests on the Request Resource page.



[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/Res%20req%20-%20All%20details.png)](https://docs.enlightcloud.com/latest/Quota_Module/Res%20req%20-%20All%20details.png)

User can see the following data on the request resource page.

**Option** | **Description**  
---|---  
Request ID | Shows the unique ID which is generated automatically.  
Requestor | Shows the name of the requestor who requests the resource.  
To Project | Shows the name of the project for which the request has been sent.  
Request Description | Shows the request resource description.  
State | Shows the status of the request.  
[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/image-8.png)](https://docs.enlightcloud.com/latest/Quota_Module/image-8.png) \- Superadmin grants the request.  
[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/image-9.png)](https://docs.enlightcloud.com/latest/Quota_Module/image-9.png)\- Request is in progressing state.  
[![alt text](https://docs.enlightcloud.com/latest/Quota_Module/image-10.png)](https://docs.enlightcloud.com/latest/Quota_Module/image-10.png) \- Superadmin denies the request.  
Date | Specifies the date on which the resource request has been sent.
