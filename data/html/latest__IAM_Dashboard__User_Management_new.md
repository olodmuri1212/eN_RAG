---
source_url: "https://docs.enlightcloud.com/latest/IAM_Dashboard/User_Management_new/"
title: "User Management"
breadcrumbs: ""
scraped_at: "2026-05-06T08:56:16.271942+00:00"
---

# User Management

## Identity & Access Management (IAM)Â¶

The **IAM Module** is the identity and governance layer of Enlight 360Â°. It controls who can access the platform, what services they can use, and in what organisational context they operate. Configuring IAM is a prerequisite before any other platform module can be used.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_1.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_1.png)

The IAM module is made up of six sub-modules:

Sub-Module | Purpose  
---|---  
**Organizations** | Top-level containers that group users and resources  
**Users** | Individual accounts with assigned roles and credentials  
**Groups** | Collections of users for bulk access management  
**Projects** | Workspaces that define resource and user access boundaries  
**Modules** | Service modules (VM, Billing, IPAM, etc.) registered on the platform  
**Regions** | Geographic or logical zones for resource deployment  
**Roles** | System-defined roles fetched from the roles master that determine user permissions  
**PAT** | Personal Access Tokens for programmatic and API-based platform access  
  
* * *

### Common UI ElementsÂ¶

The following elements are consistent across all IAM pages:

Element | Description  
---|---  
**\+ Create** | Opens the creation panel on the right side of the screen  
**Refresh** | Reloads the list with the latest data  
**Search bar** | Filters records in real time by name  
**â¯ menu** | Row-level context menu with available actions (Edit, Delete, Toggle Status, etc.)  
**â± (asterisk)** | Marks a mandatory field â form cannot be submitted if blank  
**Pagination bar** | Navigate pages and control records per page (default: 10)  
  
* * *

### OrganizationsÂ¶

An **Organization** is the top-level container for users and resources on Enlight 360Â°. Every user must belong to an organization. Organizations help enforce access boundaries and enable resource segregation across customers or internal teams.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_12.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_12.png)

#### Viewing OrganizationsÂ¶

Navigate to **Home > Organizations** from the left navigation panel. The Organizations page lists all registered organizations with their **Name** and **Description**. The list supports search filtering and column sorting.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_2.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_2.png)

#### Creating an OrganizationÂ¶

  * On the Organizations page, click **\+ Create**. The _Add Organization_ panel opens on the right.
  * Enter the **Name** â a unique display name for the organization.
  * Enter the **Description** â a brief explanation of the organization's purpose.
  * Click **Submit** to save, or **Cancel** to discard.



[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_3.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_3.png)

Warning

Organization names must be unique across the platform. Attempting to create a duplicate name will result in a validation error.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_4.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_4.png)

#### Editing an OrganizationÂ¶

  * On the Organizations list, click the **â¯** menu on the organization row.
  * Select **Edit**. The _Edit Organization_ panel opens pre-populated with existing values.
  * Update the **Name** or **Description** as required.
  * Click **Submit** to save changes.



#### Deleting an OrganizationÂ¶

  * Click the **â¯** menu on the organization row.
  * Select **Delete** and confirm when prompted.



Danger

Deleting an organization is irreversible. Ensure no active users, projects, or resources are assigned to it before deletion.

* * *

### UsersÂ¶

The **Users** page is where platform administrators create and manage individual user accounts. Each user is assigned a **Role** that determines their permissions and an **Organization** that defines their resource boundary.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_13.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_13.png)

#### Viewing UsersÂ¶

Navigate to **Home > Users**. The Users list displays each user's **Full Name** , **Username** , and **Email** address. The list supports search filtering, column sorting, and pagination.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_5.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_5.png)

#### Creating a UserÂ¶

  * On the Users page, click **\+ Create**. The _Add User_ panel opens on the right.
  * Enter the user's **First Name** and **Last Name**.
  * Enter the user's **Email** address.
  * Enter a unique **Username**. This is the login identifier and cannot be changed after creation.
  * Enter a **Password** and re-enter it in the **Confirm Password** field. Use the ð icon to toggle visibility.
  * Select the user's **Role** from the dropdown.
  * Select the **Organization** the user belongs to from the dropdown.
  * Click **Submit** to create the account.



[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_6.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_6.png)

Tip

Set a strong password that includes uppercase, lowercase, numbers, and special characters. Advise the user to change their password on first login.

Note

The **Username** cannot be modified after the account is created. If a username change is required, a new user account must be created.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_7.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_7.png)

#### Editing a UserÂ¶

  * Click the **â¯** menu on the user row and select **Edit**.
  * Update the required fields in the _Edit User_ panel.
  * Click **Submit** to save.



#### Toggling User StatusÂ¶

Use **Toggle Status** to temporarily deactivate a user without deleting the account. An inactive user cannot log in until their status is toggled back to active.

  * Click the **â¯** menu on the user row.
  * Select **Toggle Status**. The user's status switches between **Active** and **Inactive**.



* * *

### GroupsÂ¶

**Groups** are logical collections of users that simplify bulk access management. Instead of assigning users to projects one by one, you can associate a group â all users within that group gain access automatically.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_14.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_14.png)

#### Viewing GroupsÂ¶

Navigate to **Home > Groups**. The Groups list displays each group's **Name** and **Description**.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_8.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_8.png)

#### Creating a GroupÂ¶

  * On the Groups page, click **\+ Create**. The _Add Group_ panel opens on the right.
  * Enter a **Name** for the group.
  * Optionally enter a **Description**.
  * Click **Submit**.



[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_9.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_9.png)

#### Editing a GroupÂ¶

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_10.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_10.png)

  * Click the **â¯** menu on the group row and select **Edit**.
  * Update the **Name** or **Description**.
  * Click **Submit**.



#### Assigning Users to a GroupÂ¶

  * Click the **â¯** menu on the group row.
  * Select **Assign Users**.
  * In the assignment panel, search for and select the users to add.
  * Save the changes. All assigned users will now be members of this group.



#### Deleting a GroupÂ¶

  * Click the **â¯** menu on the group row and select **Delete**.
  * Confirm the deletion when prompted.



Warning

Deleting a group removes all user-group memberships permanently. Projects that relied on this group for access will need to be updated manually.

* * *

### ProjectsÂ¶

A **Project** is a workspace that defines the boundary for resource allocation, user access, and billing. Cloud resources such as Virtual Machines are created within the context of a project. Projects support both individual user membership and group-based access.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_15.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_15.png)

#### Viewing ProjectsÂ¶

Navigate to **Home > Projects**. The Projects list displays each project's **Name** , **Community** , **Description** , and **Status** (Active or Inactive). Use **Add Filter** to filter by community or status.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_16.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_16.png)

#### Creating a ProjectÂ¶

  * On the Projects page, click **\+ Create**. The _Add Project_ panel opens on the right.
  * Enter the **Name** for the project.
  * Optionally enter a **Community** (a higher-level governance grouping).
  * Enter a **Description** for the project.
  * Click **Submit**. The project is created with **Active** status by default.



[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_17.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_17.png)

Note

Projects prefixed with `EN_KY_` are automatically provisioned by the platform when a Keycloak-integrated user is created. These are system-managed projects and should not be deleted manually.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_18.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_18.png)

#### Editing a ProjectÂ¶

  * Click the **â¯** menu on the project row and select **Edit**.
  * Update the **Name** , **Community** , or **Description**.
  * Click **Submit**.



#### Toggling Project StatusÂ¶

  * Click the **â¯** menu on the project row.
  * Select **Toggle Status**. The project switches between **Active** and **Inactive**.



An inactive project cannot be used for new resource provisioning.

#### Managing Project MembersÂ¶

Add individual users to a project to grant them access to its resources.

  * Click the **â¯** menu on the project row.
  * Select **Manage Project Members**.
  * Search for and add the users who should have access.
  * Save the changes.



#### Managing Group MembersÂ¶

Associate user groups with a project so that all group members gain project access at once.

  * Click the **â¯** menu on the project row.
  * Select **Manage Group Members**.
  * Search for and select the groups to associate.
  * Save the changes.



#### Deleting a ProjectÂ¶

  * Click the **â¯** menu on the project row and select **Delete**.
  * Confirm the deletion when prompted.



Danger

Ensure all resources within the project are decommissioned before deletion. Deleting an active project may leave resources in an inaccessible state.

* * *

### ModulesÂ¶

The **Modules** page is the central registry for all service modules available on Enlight 360Â°. Modules registered here become accessible to users through the portal. Each module can have multiple **Links** that define its internal navigation routes.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_23.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_23.png)

The following modules are available by default:

  * Virtual Machine
  * Enlight Directory Service
  * Enlight DB Service
  * URLs
  * Patch Manager
  * Monitoring
  * IPAM
  * SIEM
  * Cloud Billing
  * Invoice



#### Viewing ModulesÂ¶

Navigate to **Home > Modules**. The Modules list displays each module's **Name**.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_24.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_24.png)

#### Creating a ModuleÂ¶

  * On the Modules page, click **\+ Create**. The _Add Module_ panel opens on the right.
  * Enter the **Module Name** , **Module Key** , and **Module Description**.
  * Optionally enter the **Module Callback URL** and **Module Post Logout URL**.
  * Click **Submit**.



[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_25.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_25.png)

#### Editing a ModuleÂ¶

  * Click the **â¯** menu on the module row and select **Edit**.
  * Update the required fields. Note: the **Module Key** is read-only after creation.
  * Click **Submit**.



#### Adding a Module LinkÂ¶

Module Links define the navigable URL endpoints within a module â for example, the VM listing page or VM overview page.

  * Click the **â¯** menu on the module row. The **Module Link** panel opens on the right, showing existing links.
  * Click **\+ Create** inside the Module Link panel. The _Add Link_ dialog appears.
  * The **Module** field is pre-selected. Enter the **Link Name** and the **Link** URL.
  * Click **Submit**.



#### Deleting a ModuleÂ¶

  * Click the **â¯** menu on the module row and select **Delete**.
  * Confirm the deletion when prompted.



* * *

### RegionsÂ¶

**Regions** represent the physical data centre locations or logical deployment zones available on Enlight 360Â°. When a user provisions a cloud resource such as a Virtual Machine, they select a Region as part of the deployment configuration. Regions also underpin data residency control.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_19.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_19.png)

#### Viewing RegionsÂ¶

Navigate to **Home > Regions**. The Regions list displays each region's **Region Name** and **Description**.

#### Creating a RegionÂ¶

  * On the Regions page, click **\+ Create**. The _Add Region_ panel opens on the right.
  * Enter the **Region Name**.
  * Enter the **Description**.
  * Click **Submit**.



[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_20.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_20.png)

#### Editing a RegionÂ¶

  * Click the **â¯** menu on the region row and select **Edit**.
  * The _Edit Region_ panel opens pre-populated with existing values.
  * Update the **Region Name** or **Description**.
  * Click **Submit**.



#### Deleting a RegionÂ¶

  * Click the **â¯** menu on the region row and select **Delete**.
  * Confirm the deletion when prompted.



Warning

Do not delete the `Default Region` â it is a system-level region. Deleting a region with active resource deployments will affect those resources' region associations.

### RolesÂ¶

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_11.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_11.png)

The **Roles** page displays the list of predefined roles available on the Enlight 360Â° platform. Roles are fetched from the roles master and define the level of access and permissions granted to a user. Roles are assigned to users during user creation or while editing a user account.

Note

Roles are system-defined and are managed centrally through the roles master. They cannot be created or deleted from this page. The Roles page is read-only and is provided for reference.

#### Viewing RolesÂ¶

Navigate to **Home > Roles**. The Roles page lists all available roles with their **Name** and **Description**. The list supports search filtering and shows the total record count.

### Personal Access Tokens (PAT)Â¶

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_26.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_26.png)

A **Personal Access Token (PAT)** is a secure, user-generated token that allows programmatic access to the Enlight 360Â° platform APIs without using a password. PATs are commonly used for automation scripts, CI/CD pipelines, API integrations, and third-party tool connections. Each token is associated with the user who created it and inherits that user's permissions.

#### Viewing PATsÂ¶

Navigate to **Home > PAT**. The PAT page lists all personal access tokens with their **Token Name** , the **Username** of the user who created the token, and the **Created** timestamp.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_27.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_27.png)

#### Creating a PATÂ¶

  * On the PAT page, click **\+ Create**. The _Add PAT_ panel opens.
  * Enter a **Token Name** â a meaningful label that identifies what this token is used for.
  * Click **Submit**. The token is generated and displayed.



[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_28.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_28.png)

Warning

Copy and save the generated token immediately after creation. For security reasons, the full token value is shown **only once** and cannot be retrieved again. If lost, you must delete the token and create a new one.

Tip

Use descriptive token names that reflect the integration or purpose. Example: _"techteam"_ , _"AHCP-Token"_ , _"CI-Pipeline-Prod"_. This makes it easier to identify and revoke tokens when no longer needed.

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_29.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_29.png)

#### Deleting a PATÂ¶

[![alt text](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_31.png)](https://docs.enlightcloud.com/latest/IAM_Dashboard/New_Management_Images/IAM_31.png)

  * On the PAT list, locate the token to delete.
  * Click the **â¯** menu at the end of the token row.
  * Select **Delete** and confirm when prompted. The token is immediately revoked and any integrations using it will lose access.



Danger

Deleting a PAT immediately revokes access for any application, script, or integration that uses it. Ensure you have updated all dependent integrations before deleting a token.
