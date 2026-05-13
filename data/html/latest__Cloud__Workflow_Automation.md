---
source_url: "https://docs.enlightcloud.com/latest/Cloud/Workflow_Automation/"
title: "Workflow"
breadcrumbs: ""
scraped_at: "2026-05-06T08:56:24.858208+00:00"
---

# Workflow

## Workflow AutomationÂ¶

Workflow Automation is a systematic and rule-driven approach to designing, managing, and executing business or IT processes using predefined logic, approval hierarchies, and automated triggers.

It transforms manual, repetitive, and approval-dependent tasks into structured digital workflows that operate with minimal human intervention.

Through clearly defined conditions and execution paths, workflow automation ensures that each task progresses in a controlled and sequential manner â from initiation to final completion. Every stage is governed by predefined rules, validation checks, and authorization controls to deliver consistent, secure, and predictable outcomes.

## Accessing Workflow AutomationÂ¶

### User LoginÂ¶

  * Log in to the **Enlight 360** portal using valid credentials.
  * Upon successful authentication, the dashboard will be displayed.



### Navigate to Workflow SectionÂ¶

  * From the **Menu Bar** , click on **Workflow**.
  * Select **Workflow** from the submenu.
  * The **Create Workflow** page will open.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/WA1.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/WA1.jpg)

### Create New WorkflowÂ¶

  * Click on the **Create Workflow** tab.
  * The system will display the list of available **predefined workflow templates**.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/WA2.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/WA2.jpg)

  * Select the required template based on the desired action.
  * (e.g., VM Create with Approval, VM Start with Approval, VM Stop with Approval).



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/WA3.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/WA3.jpg)

### Configure Request ApprovalÂ¶

After selecting the template:

  * The **Configure Request Approval** page will open.
  * Select the appropriate **Approver (Assign To)** from the dropdown list.
  * Configure any additional parameters, if applicable.
  * Click **Save Workflow**.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/WA4.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/WA4.jpg)

### ConfirmationÂ¶

  * A confirmation message will be displayed:  
**"Workflow created successfully."**
  * The workflow is now active and ready to process requests.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/WA5.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/WA5.jpg)

### Workflow Execution ProcessÂ¶

### Workflow TriggeringÂ¶

  * When a VM operation such as **Create** , **Start** , or **Stop** is initiated:

  * The linked workflow is automatically triggered.

  * A corresponding entry is generated for tracking.



### View Workflow JobsÂ¶

To track workflow execution:

  * From the **Menu Bar** , click on **Workflow**.
  * Select **Workflow Jobs** from the submenu.
  * The **Workflow Jobs** page will open.
  * The triggered workflow request will appear as a new entry in the list.



This section provides visibility into workflow status, execution progress, and request tracking.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/WA6.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/WA6.jpg)

### Workflow Tasks SectionÂ¶

The **Workflow Tasks** section serves as the central approval dashboard for all workflow requests.  
It provides visibility into pending, approved, and rejected requests based on user roles and permissions.

### Accessing Workflow TasksÂ¶

  * Navigate to the **Menu Bar**.
  * Click on **Workflow Tasks**.
  * The system displays a list of workflow requests categorized by status:
  * Pending 
  * Approved 
  * Rejected 



### Request VisibilityÂ¶

For each workflow request, the following details are available:

  * Workflow Name 
  * Request Type (VM Create / Start / Stop) 
  * Requestor Name 
  * Assigned Approver 
  * Submission Date & Time 
  * Current Status 



### Review ProcessÂ¶

The assigned approver can:

  * Open the workflow request 
  * Review VM configuration details 
  * Verify justification or request comments 
  * Check associated parameters and impact scope 



After reviewing the request, the approver can take one of the following actions:

### Approval ActionsÂ¶

If the request meets operational and governance requirements:

  * The workflow request status is updated to **Approved**.
  * The associated VM operation (Create / Start / Stop) is triggered.
  * The execution engine processes the request automatically.
  * System-generated execution logs are recorded.
  * The workflow entry is updated in **Workflow Jobs** and history logs.



### RejectÂ¶

If the request does not meet approval criteria:

  * The workflow request status is updated to **Rejected**.
  * The VM operation is halted and not executed.
  * Rejection remarks (if provided) are recorded.
  * Audit logs capture the rejection event along with timestamp and approver details.



This structured approval mechanism ensures governance control, operational transparency, and complete audit traceability.

[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/WA7.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/WA7.jpg)

### Workflow TemplatesÂ¶

The system provides predefined, standardized workflow templates to manage VM lifecycle operations through structured approval mechanisms.

## Available Workflow TemplatesÂ¶

Template Name | Purpose  
---|---  
VM Start with Approval | Controls and governs VM start actions through an approval process  
VM Stop with Approval | Controls and governs VM stop actions through an approval process  
VM Create with Approval | Controls and governs VM provisioning through an approval workflow  
  
### Key Benefits of Standardized TemplatesÂ¶

These predefined templates ensure:

  * Standardized approval flow 
  * Centralized governance 
  * Operational consistency 
  * Audit compliance 
  * Reduced configuration errors 



[![alt text](https://docs.enlightcloud.com/latest/Cloud/Images/WA8.jpg)](https://docs.enlightcloud.com/latest/Cloud/Images/WA8.jpg)

The **Workflow Management System** in Enlight 360 delivers a structured and governance-driven approach to managing VM lifecycle operations.

By leveraging predefined templates and approval mechanisms, the system:

  * Enhances operational control 
  * Enforces compliance policies 
  * Provides complete traceability of infrastructure actions 
  * Minimizes risk through controlled execution workflows 


