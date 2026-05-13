---
source_url: "https://docs.enlightcloud.com/latest/Getting_Started/upgrade/"
title: "Upgrade"
breadcrumbs: ""
scraped_at: "2026-05-06T08:56:11.623611+00:00"
---

# Upgrade

## 1\. Install Enlight 360Â° Auto Upgrade PanelÂ¶

**Step 1** : Login into the eNlight 360Â° VM via SSH using root credentials and follow the steps below: 

**Step 2** : Meanwhile, switch to the auto-upgrade directory to set up the Enlight 360Â° auto upgrade panel. 
    
    
    cd /tmp/kubernetes-yaml-scripts-v9.5.1/auto-upgrade/
    

**Step 3** : Run `auto-upgrade-installation.sh` to start the panel setup. 
    
    
    sh auto-upgrade-installation.sh 
    

\- After successful installation, you will get the installation panel URL. \- e.g., `http://<IP>/` \- Enter Username: `admin` \- Enter Password: `[********]` (Please get these details from your contact person).

[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/image-7.png)](https://docs.enlightcloud.com/latest/Getting_Started/image-7.png)

[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/image-8.png)](https://docs.enlightcloud.com/latest/Getting_Started/image-8.png)

Now you need to update configuration details such as Kubernetes, Docker, SSH for the default node. For that, go to the Nodes list page from the top right Settings -> Nodes menu.  
On the Node list page, click on the edit icon of the Default node.

[![alt text](https://docs.enlightcloud.com/latest/Getting_Started/image-24.png)](https://docs.enlightcloud.com/latest/Getting_Started/image-24.png)

A list of available versions will be displayed. Select the target version you want to upgrade to.
