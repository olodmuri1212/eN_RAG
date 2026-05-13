---
source_url: "https://docs.enlightcloud.com/latest/eNlightCLI/eNlightCLI_Setup/"
title: "Setup"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:35.183877+00:00"
---

# Setup

## Enlight Command Line Interface (CLI)Â¶

The **Enlight CLI** is a command-line interface tool that enables users to interact with the eNlight 360Â° platform directly from the terminal. It is designed to support automation, scripting, and seamless integration with DevOps workflows and CI/CD pipelines.

## CLI Tool OverviewÂ¶

  * Command-line access to Enlight 360Â° resources
  * Supports automation, scripting, and repeatable operations
  * Reduces dependency on the graphical user interface
  * Ideal for DevOps, SRE, and platform engineering teams



## Key capabilities of the Enlight CLI include:Â¶

  * Terminal-based access to core Enlight platform services 
  * Automation of infrastructure provisioning and lifecycle management 
  * Reduced dependency on the graphical user interface 
  * Consistent and repeatable operations across environments 
  * Easy integration with CI/CD pipelines and scripting tools 



## Enlight CLI â Installation, Configuration & ExamplesÂ¶

The Enlight CLI is generated as part of the platform specification and can be installed locally for immediate use.

### Prerequisite:Â¶

  * Python 3.x installed on the system 
  * Network connectivity to the eNlight platform



### Installation & Configuration:Â¶
    
    
    wget http://release.enlightcloud.com/enlightcli/enlightcli
    
    
    
    mv enlightcli /usr/local/bin
    
    
    
    chmod +x /usr/local/bin/enlightcli
    
    
    
    enlightcli --version
    

[![alt text](https://docs.enlightcloud.com/latest/eNlightCLI/Configuration_1.png)](https://docs.enlightcloud.com/latest/eNlightCLI/Configuration_1.png)
    
    
    enlightcli config init
    

[![alt text](https://docs.enlightcloud.com/latest/eNlightCLI/Configuration1.png)](https://docs.enlightcloud.com/latest/eNlightCLI/Configuration1.png)

### Examples:Â¶
    
    
    enlightcli help 
    

[![alt text](https://docs.enlightcloud.com/latest/eNlightCLI/Help.png)](https://docs.enlightcloud.com/latest/eNlightCLI/Help.png)
    
    
    enlightcli vms list 
    

[![alt text](https://docs.enlightcloud.com/latest/eNlightCLI/vmlist.png)](https://docs.enlightcloud.com/latest/eNlightCLI/vmlist.png)
    
    
    enlightcli vms get 503be9db-e70e-11f0-bb8a-6e4a4ba3fcdc 
    

[![alt text](https://docs.enlightcloud.com/latest/eNlightCLI/vmdetails.png)](https://docs.enlightcloud.com/latest/eNlightCLI/vmdetails.png)
    
    
    enlightcli storages list
    

[![alt text](https://docs.enlightcloud.com/latest/eNlightCLI/storage.png)](https://docs.enlightcloud.com/latest/eNlightCLI/storage.png)
    
    
    enlightcli gpu inventory-list
    

[![alt text](https://docs.enlightcloud.com/latest/eNlightCLI/gpuinventory.png)](https://docs.enlightcloud.com/latest/eNlightCLI/gpuinventory.png)
    
    
    enlightcli gpu models-list
    

[![alt text](https://docs.enlightcloud.com/latest/eNlightCLI/models.png)](https://docs.enlightcloud.com/latest/eNlightCLI/models.png)
    
    
    enlightcli gpu vendors-list
    

[![alt text](https://docs.enlightcloud.com/latest/eNlightCLI/vendors.png)](https://docs.enlightcloud.com/latest/eNlightCLI/vendors.png)
