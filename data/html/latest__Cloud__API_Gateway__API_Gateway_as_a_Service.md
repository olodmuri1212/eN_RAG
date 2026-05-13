---
source_url: "https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_Gateway_as_a_Service/"
title: "API Gateway as a ServiceÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:56:26.129225+00:00"
---

# API Gateway as a ServiceÂ¶

## OverviewÂ¶

API Gateway as a Service is a new capability introduced in Enlight 360Â° that enables customers to create and manage modern API gateways for their existing back-end services â hosted anywhere.

  * Provides a centralized gateway through which customers can take full control of their APIs, handling request routing, traffic management, authentication, and access control â all from a single self-service interface.

  * Supports multiple authentication methods, plugin-based security, and consumer-level access management â ensuring every API interaction is secure, reliable, and scalable.

  * Whether your back-end services are hosted on-premise, in the cloud, or in a hybrid environment, Enlight 360Â° API Gateway as a Service acts as the intelligent layer between your clients and your services â giving you complete visibility and control. It provides a centralized, self-service platform for request routing, traffic control, authentication, and consumer access management â ensuring every API is secure, reliable, and scalable. Acting as the intelligent layer between clients and back-end services, it gives customers complete visibility and control over their entire API ecosystem.




* * *

### Accessing API GatewayÂ¶

  * Follow the steps below to navigate to the API Gateway section:

  * Login to Platform

  * Log in to your **Enlight 360Â°** account using your username and password.
  * After successful login, you will be redirected to the **main dashboard**.

  * Navigate to Services

  * On the **left-hand side navigation menu** , locate the **SERVICES** section.

  * Open Gateways

  * Under the **SERVICES** section, click on **"Gateways"**.
  * This will redirect you to the **API Gateway management page**.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_1.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_1.png)

  * After clicking on **"Gateways"** , you will be redirected to the **Gateway Manager** page where all configured gateways are listed.

  * A **Gateway** acts as the **entry point of your API setup**.  
You must create a gateway before configuring:

  * Upstreams 
  * Routes 
  * Consumers 



At the top of the page, you will see summary cards providing a quick overview:

Card | Description  
---|---  
Total Gateways | Total number of gateways created in your account  
Active | Number of gateways currently active and running  
Inactive | Number of gateways that are not active  
  
* * *

### Gateway List TableÂ¶

Below the summary cards, a table displays detailed information for each gateway:

Column | Description  
---|---  
Name | Name assigned to the gateway  
Pod | Infrastructure pod where the gateway is deployed  
Status | Indicates whether the gateway is Active or Inactive  
Description | Optional description or note about the gateway  
Created By | User ID of the creator  
Created | Date and time when the gateway was created  
  
[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_2.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_2.png)

#### The following actions are available on the Gateways listing page:Â¶

  * **\+ Create** â Create a new gateway 
  * **Refresh** â Reload the list to view the latest updates 
  * **Remove Filter** â Clear any applied filters 
  * **Search** â Find a specific gateway by name 



#### Open Create PanelÂ¶

  * On the Gateways listing page, click the **"+ Create"** button at the top left.
  * A **side panel** will open from the right side of the screen.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_3.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_3.png)

#### Fill in the required details in the **Create Gateway panel** :Â¶

Field | Required | Description  
---|---|---  
Gateway Name | Yes | Enter a unique name (e.g., _Secure API Gateway_)  
Pod | Yes | Select a pod from the dropdown (choose _default_ if unsure)  
Description | No | Add a short description (e.g., _Gateway for payment APIs_)  
  
### Important NotesÂ¶

  * Gateway Name must be **unique**.
  * Duplicate gateway names are **not allowed**.



#### Create GatewayÂ¶

  * After filling all required fields, click **"Create Gateway"**.
  * To exit without saving, click **"Cancel"**.



#### ConfirmationÂ¶

  * Once created successfully, the gateway will be added to the list.
  * A confirmation message will be displayed indicating **successful creation**.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_4.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_4.png)

  * After clicking **"Create Gateway"** , you will be redirected back to the **Gateways listing page**.



#### What You Will SeeÂ¶

  * Your newly created gateway will appear in the list 
  * **Status:** Active (displayed in green) 
  * All entered gateway details will be correctly reflected 



**Your Gateway has been created successfully!**

#### Access Gateway DetailsÂ¶

  * On the Gateways listing page, click on the **gateway name** (displayed as a blue link).
  * This will open the **Gateway Detail View**.



[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_5.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_5.png)

#### Gateway Detail Page OverviewÂ¶

  * The **Gateway Detail Page** provides detailed information and management options for a selected gateway.



#### Navigation MenuÂ¶

  * On the left side of the page, you will find the following sections:

Menu Item | Description  
---|---  
Overview | Displays gateway summary details such as Name, Status, ID, etc.  
Upstreams | Configure backend server connections for this gateway  
Routes | Define traffic routing rules for incoming API requests  
Consumers | Manage users or applications allowed to access the gateway  
  
#### Overview TabÂ¶

  * The **Overview** tab is displayed by default when you open a gateway.

  * It provides a summary of the selected gateway:


Field | Description  
---|---  
Gateway Name | Name of the gateway  
Status | Current status (Active / Inactive)  
Gateway ID | Unique system-generated identifier  
Pod | Infrastructure pod where the gateway is deployed  
Description | Description provided during gateway creation  
  
[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_4.1.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_4.1.png)

#### Edit or Delete a GatewayÂ¶

  * To manage an existing gateway:

  * Locate the gateway in the **Gateways listing page**

  * Click on the **"..." (three dots)** icon on the right side of the gateway row
  * A menu will appear with the following options:

Option | Description  
---|---  
Edit | Opens the gateway details for modification  
Delete | Permanently removes the selected gateway  
  
#### Deleting a gateway will also remove all associated:Â¶

  * Upstreams 
  * Routes 
  * Consumers 
  * This action is **permanent and cannot be undone**
  * Please confirm before proceeding with deletion 



#### Accessing UpstreamsÂ¶

  * Open the **Gateway Detail Page**
  * Click on **"Upstreams"** from the left navigation menu



#### Upstream List ViewÂ¶

You will see a list of all upstreams associated with the selected gateway:

Column | Description  
---|---  
Name | Name of the upstream  
Type | Load balancing method (e.g., Round Robin)  
Scheme | Protocol used (http or https)  
Nodes | Backend server address and port  
Created By | User who created the upstream  
Created | Date and time of creation  
  
#### Creating an UpstreamÂ¶

  * On the **Upstreams page** , click the **"+ Create"** button 
  * A **Create Upstream panel** will open from the right side



[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_6.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_6.png)

  * Fill in the following details in the **Basic Section** :

Field | Required | Description  
---|---|---  
Name | Yes | Enter a unique upstream name (e.g., _user-service-upstream_)  
Type | Yes | Select load balancing method (e.g., _Round Robin_ for equal distribution)  
Scheme | Yes | Choose protocol (_http_ or _https_) based on backend setup  
Retries | No | Number of retry attempts if request fails (Default: 2)  
Description | No | Add a short description for the upstream  
  
* * *

#### Backend Nodes ConfigurationÂ¶

  * Provide details of backend servers:

Field | Required | Description  
---|---|---  
Host | Yes | Server IP or domain (e.g., _192.168.1.10_)  
Port | Yes | Server port (e.g., _76_)  
Weight | No | Traffic distribution weight (Default: 1)  
Priority | No | Node priority when multiple nodes exist (Default: 0)  
  
* * *

#### Create UpstreamÂ¶

  * After entering all required details, click **"Create Upstream"**
  * A success message will appear:  
**"Upstream created successfully"**
  * The upstream will be added to the **Upstreams list** with all configured details



[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_7.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_7.png)

#### Managing UpstreamsÂ¶

  * To edit or delete an upstream:

  * Click on the **"..." (three dots)** icon on the right side of the upstream row


Option | Description  
---|---  
Edit | Modify upstream details such as nodes, timeouts, or configuration  
Delete | Permanently remove the upstream  
  
[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_8.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_8.png)

#### Important NoteÂ¶

  * If an upstream is linked to any **Route** , deleting it will break the route
  * Ensure no active routes are using the upstream before deletion



### Managing RoutesÂ¶

#### Accessing RoutesÂ¶

  * Open the **Gateway Detail Page**
  * Click on **"Routes"** from the left navigation menu



[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_9.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_9.png)

#### Routes ViewÂ¶

  * If no routes are created, you will see:  
**"No Routes found"**

  * Once routes are created, the **Routes list table** will display all configured routing rules




#### Routes OverviewÂ¶

  * If no routes have been created, you will see:  
**"No Routes found"**



#### Routes List TableÂ¶

Column | Description  
---|---  
Name | Name of the route  
Path | URL path handled (e.g., `/api/v1/payments/*`)  
Methods | Supported HTTP methods (GET, POST, PUT, etc.)  
Upstream | Backend service mapped to the route  
Auth | Indicates if authentication is enabled  
Created By | User who created the route  
Created At | Date and time of creation  
  
#### Creating a RouteÂ¶

  * Open Create Panel
  * Click **"+ New Route"** on the Routes page 



[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_10.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_10.png)

  * A side panel will open from the right 



#### Basic ConfigurationÂ¶

Field | Required | Description  
---|---|---  
Route Name | Yes | Unique route name (e.g., _user-api-route_)  
Paths | Yes | API path (e.g., `/api/v1/users/*`)  
Methods | No | Select HTTP methods (GET, POST, PUT, DELETE, etc.)  
Upstream | Yes | Select backend upstream  
Hosts | No | Domain-based routing (e.g., `api.company.com`)  
Priority | No | Route priority (higher value takes precedence, default: 0)  
Description | No | Short description of the route  
  
#### Create RouteÂ¶

  * Click **"Create Route"**
  * Success message: **"Route created successfully"**
  * Route will appear in the list 



#### Configuring Route PluginsÂ¶

#### OverviewÂ¶

  * Plugins enhance API functionality by adding:
  * Security 
  * Authentication 
  * Traffic control 



### Access PluginsÂ¶

  * Click **"..." â Edit** on a route 
  * Open **Plugins** tab 



> Plugins execute automatically in priority order

[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_13.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_13.png)

#### Security PluginsÂ¶

Plugin | Description | Use Case  
---|---|---  
IP Restriction | Allow/block specific IPs | Restrict access to trusted IPs  
URI Blocker | Block specific URL patterns | Prevent restricted path access  
  
* * *

#### Authentication PluginsÂ¶

Plugin | Description | Use Case  
---|---|---  
OpenID Connect (OAuth 2.0) | Secure login via OAuth | Enterprise authentication  
Basic Auth | Username/password authentication | Internal APIs  
JWT Auth | Token-based authentication | Modern API security  
API Key Auth | API key-based access | Client authentication  
Consumer Restriction | Allow only selected consumers | Controlled access  
  
* * *

#### Traffic Control PluginsÂ¶

Plugin | Description | Use Case  
---|---|---  
Concurrent Connections | Limit simultaneous connections | Prevent overload  
Request Count | Limit total requests | Control usage quota  
Request Rate | Limit request speed | Prevent traffic spikes  
  
* * *

#### Save Plugin ConfigurationÂ¶

  * Click **"Update Route"** to apply changes 



[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_12.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_12.png)

#### Managing RoutesÂ¶

Option | Description  
---|---  
Edit | Update route settings or plugins  
Delete | Permanently remove the route  
  
> **Note:** Deleting a route stops API traffic for that path.

#### Managing ConsumersÂ¶

#### OverviewÂ¶

  * A **Consumer** represents a user or application that accesses APIs.

  * Each consumer uses credentials (e.g., API Key)

  * Required for authentication and access control



#### Access ConsumersÂ¶

  * Go to **Gateway Detail Page â Consumers**
  * If none exist: **"No consumers found"**



* * *

### Consumers List TableÂ¶

Column | Description  
---|---  
Username | Unique consumer name  
Description | Consumer details  
Created By | Creator  
Created | Creation date  
  
#### Creating a ConsumerÂ¶

#### Open Create PanelÂ¶

  * Click on **"+ Create"**



* * *

#### Basic InfoÂ¶

Field | Required | Description  
---|---|---  
Username | Yes | Unique name (e.g., _mobile-app-client_)  
Description | No | Consumer description  
  
* * *

#### CredentialsÂ¶

Field | Required | Description  
---|---|---  
Credential Type | Yes | Select authentication type (e.g., API Key)  
API Key | Yes | Secret key (e.g., _mob-app-xyz-12345-secure-key_)  
  
[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_15.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_15.png)

#### Consumer PluginsÂ¶

Plugin | Description  
---|---  
IP Restriction | Restrict by IP  
Concurrent Connections | Limit connections  
Request Count | Limit total requests  
Request Rate | Limit request speed  
  
* * *

#### Create ConsumerÂ¶

  * Click **"Create Consumer"**
  * Success message: **"Consumer created successfully"**



* * *

[![alt text](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_17.png)](https://docs.enlightcloud.com/latest/Cloud/API_Gateway/API_17.png)

#### Managing ConsumersÂ¶

Option | Description  
---|---  
Edit | Update credentials or plugins  
Delete | Remove consumer  
  
  * API Gateway as a Service on Enlight 360Â° is a unified platform that helps businesses manage, secure, and control their APIs with ease. It brings together Gateways, Upstreams, Routes, and Consumers â making it simple to connect backend services and define who can access them. With built-in security, authentication, and traffic control plugins, every API is protected and optimized from day one. It ensures the right users reach the right services â securely, reliably, and at scale.


