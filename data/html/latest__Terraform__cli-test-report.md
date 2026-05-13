---
source_url: "https://docs.enlightcloud.com/latest/Terraform/cli-test-report/"
title: "testtttÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:40.568600+00:00"
---

# testtttÂ¶

# CLI Test Report â eNlight 360Â° APIsÂ¶

**Date:** 2026-04-28  
**Tester:** Automated CLI test script (`test_cli.py`)  
**Environment:** `172.16.22.80` (internal eNlight cluster)  
**Token:** PAT (Personal Access Token) 

* * *

## SummaryÂ¶

Spec | URL | Total | Tested | â Pass | â Env/Data | â± Timeout | â CLI Fail | â Skip  
---|---|---|---|---|---|---|---|---  
Cloud | `http://172.16.22.80:30157` | 199 | 84 | 48 | 36 | 0 | 0 | 115  
Quota | `http://172.16.22.80:30104` | 24 | 12 | 4 | 8 | 0 | 0 | 12  
Network | `http://172.16.22.80:30105` | 158 | 34 | 16 | 18 | 0 | 0 | 124  
Alerts | `http://172.16.22.80:30106` | 47 | 15 | 12 | 3 | 0 | 0 | 32  
IAM | `http://172.16.22.80:30142` | 56 | 17 | 10 | 7 | 0 | 0 | 39  
Identity_Service | `http://172.16.22.80:30147` | 89 | 57 | 23 | 34 | 0 | 0 | 32  
enlight | `(per-spec)` | 504 | 184 | 88 | 96 | 0 | 0 | 320  
**Total** |  | **1077** | **403** | **201** | **202** | **0** | **0** | **674**  
  
> **â Env/Data** = CLI ran and reached the API but got a data/config error â not a CLI bug.  
>  **â± Timeout** = API did not respond within the configured timeout.  
>  **â CLI Fail** = CLI crashed or produced a Python/Click error before reaching the API.  
>  **â Skip** = Command requires mandatory options (e.g. `--vm-guid`) â not testable without real data.

* * *

## Detailed Results by SpecÂ¶

* * *

### Cloud â `http://172.16.22.80:30157`Â¶

**48â pass / 36â env\/data / 0â± timeout / 0â fail / 115â skip out of 199 commands**

Command | Status | Notes  
---|---|---  
`cloud-advisor list` | â | {  
`commvaultsetting get` | â | Requires mandatory options â not testable without real data  
`commvaultsetting update` | â | Requires mandatory options â not testable without real data  
`commvaultsettings create` | â | Requires mandatory options â not testable without real data  
`commvaultsettings list` | â | {  
`compute create` | â | Requires mandatory options â not testable without real data  
`compute delete` | â | Requires mandatory options â not testable without real data  
`compute list` | â | {  
`compute update` | â | Requires mandatory options â not testable without real data  
`compute-data list` | â  | â Error: VMM ID field is required.  
`compute-list list` | â | {  
`computesummery list` | â | {  
`countsocket list` | â  | â Error: <!doctype html> Server Error (500)

# Server Error  
  
`default-vm-deletion-configuration list` | â | {  
`default-vm-deletion-configuration update` | â | Requires mandatory options â not testable without real data  
`Default` | â  | Usage: python -m enlight_cli.cli [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli --help' for help. Error: No  
`default-vmm list` | â | {  
`diskqos create` | â | Requires mandatory options â not testable without real data  
`diskqos delete` | â | Requires mandatory options â not testable without real data  
`diskqos get` | â | Requires mandatory options â not testable without real data  
`diskqos list` | â | {  
`diskqos update` | â | Requires mandatory options â not testable without real data  
`disks create` | â | Requires mandatory options â not testable without real data  
`disks delete` | â  | â Add --confirm flag to confirm the delete operation  
`disks get` | â | Requires mandatory options â not testable without real data  
`disks update` | â | Requires mandatory options â not testable without real data  
`entitytags create` | â | Requires mandatory options â not testable without real data  
`entitytags list` | â  | â Error: Entity field is requird.  
`freeupresources delete` | â | Requires mandatory options â not testable without real data  
`gpu gpuassign-list` | â | {  
`gpu inventory-get` | â | Requires mandatory options â not testable without real data  
`gpu inventory-list` | â | {  
`gpu inventory-update` | â | Requires mandatory options â not testable without real data  
`gpu models-create` | â | Requires mandatory options â not testable without real data  
`gpu models-get` | â | Requires mandatory options â not testable without real data  
`gpu models-list` | â | {  
`gpu models-update` | â | Requires mandatory options â not testable without real data  
`gpu vendors-categories-list` | â | â Error: Categories retrieved successfully  
`gpu vendors-get` | â | Requires mandatory options â not testable without real data  
`gpu vendors-gpu-models-get` | â | Requires mandatory options â not testable without real data  
`gpu vendors-list` | â | {  
`gpu-requests create` | â | Requires mandatory options â not testable without real data  
`gpu-requests delete` | â | Requires mandatory options â not testable without real data  
`gpu-requests get` | â | Requires mandatory options â not testable without real data  
`gpu-requests history-delete` | â | Requires mandatory options â not testable without real data  
`gpu-requests history-get` | â | Requires mandatory options â not testable without real data  
`gpu-requests history-patch` | â | Requires mandatory options â not testable without real data  
`gpu-requests history-update` | â | Requires mandatory options â not testable without real data  
`gpu-requests list` | â | {  
`gpu-requests patch` | â | Requires mandatory options â not testable without real data  
`gpu-requests update` | â | Requires mandatory options â not testable without real data  
`guest-os list` | â | {  
`guest-os-category list` | â | {  
`hsgs create` | â | Requires mandatory options â not testable without real data  
`hsgs delete` | â | Requires mandatory options â not testable without real data  
`hsgs get` | â | Requires mandatory options â not testable without real data  
`hsgs list` | â  | â Error: VMM ID field is required  
`hsgs update` | â | Requires mandatory options â not testable without real data  
`hypervisor list` | â | {  
`job create` | â | Requires mandatory options â not testable without real data  
`job delete` | â | Requires mandatory options â not testable without real data  
`job get` | â | Requires mandatory options â not testable without real data  
`job list` | â | {  
`job update` | â | Requires mandatory options â not testable without real data  
`lag-time list` | â  | â Error: Serial Number or sr_uuid is required  
`nutanix network-ips-list` | â  | â Error: Compute URL is required.  
`nutanix networks-list` | â  | â Error: Compute URL is required.  
`podshovel create` | â | Requires mandatory options â not testable without real data  
`project-vm-deletion-configuration create` | â | Requires mandatory options â not testable without real data  
`project-vm-deletion-configuration get` | â | Requires mandatory options â not testable without real data  
`project-vm-deletion-configuration list` | â | {  
`Project` | â  | Usage: python -m enlight_cli.cli [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli --help' for help. Error: No  
`projects vms-get` | â | Requires mandatory options â not testable without real data  
`queue get` | â | Requires mandatory options â not testable without real data  
`queue list` | â | {  
`queue update` | â | Requires mandatory options â not testable without real data  
`queue-filters list` | â  | â Error: Error: filter type is required.  
`report disklist-list` | â  | â Error: VMs are not available.  
`report vmdisk-list` | â | {  
`reports vm-uptime-list` | â  | â Error: Error: VM GUID is required.  
`securitygroups create` | â | Requires mandatory options â not testable without real data  
`securitygroups delete` | â | Requires mandatory options â not testable without real data  
`securitygroups list` | â | {  
`securitygroups update` | â | Requires mandatory options â not testable without real data  
`socketcount list` | â  | â Error: VMM ID field is required.  
`ssh-keys create` | â | Requires mandatory options â not testable without real data  
`ssh-keys delete` | â | Requires mandatory options â not testable without real data  
`ssh-keys list` | â | {  
`storage update` | â | Requires mandatory options â not testable without real data  
`storages list` | â | {  
`storagesummery list` | â | {  
`svm create` | â | Requires mandatory options â not testable without real data  
`svm delete` | â | Requires mandatory options â not testable without real data  
`svm get` | â | Requires mandatory options â not testable without real data  
`svm list` | â | {  
`svm update` | â | Requires mandatory options â not testable without real data  
`svmlist create` | â | Requires mandatory options â not testable without real data  
`svmlist delete` | â | Requires mandatory options â not testable without real data  
`svmlist get` | â | Requires mandatory options â not testable without real data  
`svmlist list` | â  | â Error: Access Denied. Invalid Token.  
`svmlist update` | â | Requires mandatory options â not testable without real data  
`system vmm-list` | â | {  
`system vms-list` | â | {  
`systemsetting create` | â | Requires mandatory options â not testable without real data  
`systemsetting get` | â | Requires mandatory options â not testable without real data  
`systemsetting list` | â | {  
`template-categories create` | â | Requires mandatory options â not testable without real data  
`template-categories delete` | â | Requires mandatory options â not testable without real data  
`template-categories get` | â | Requires mandatory options â not testable without real data  
`template-categories list` | â | {  
`template-categories update` | â | Requires mandatory options â not testable without real data  
`templates create` | â | Requires mandatory options â not testable without real data  
`templates delete` | â | Requires mandatory options â not testable without real data  
`templates get` | â | Requires mandatory options â not testable without real data  
`templates list` | â | {  
`templates metadata-list` | â  | â Error: Template id is required.  
`templates metadata-master-list` | â | {  
`templates sub-types-get` | â | Requires mandatory options â not testable without real data  
`templates sync-create` | â | Requires mandatory options â not testable without real data  
`templates sync-delete` | â  | â Add --confirm flag to confirm the delete operation  
`templates sync-destroy-2-delete` | â | Requires mandatory options â not testable without real data  
`templates sync-get` | â | Requires mandatory options â not testable without real data  
`templates sync-list` | â  | â Error: Url is required.  
`templates sync-update` | â | Requires mandatory options â not testable without real data  
`templates update` | â | Requires mandatory options â not testable without real data  
`v2 compute-data-list` | â  | â Error: Hypervisor or Template ID field is required.  
`v3 cloudservices-list` | â | {  
`v3 disks-create` | â | Requires mandatory options â not testable without real data  
`v3 disks-delete` | â  | â Add --confirm flag to confirm the delete operation  
`v3 flavors-create` | â | Requires mandatory options â not testable without real data  
`v3 flavors-delete` | â | Requires mandatory options â not testable without real data  
`v3 flavors-get` | â | Requires mandatory options â not testable without real data  
`v3 flavors-list` | â | {  
`v3 flavors-update` | â | Requires mandatory options â not testable without real data  
`v3 hsg-logs-list` | â  | â Error: HSG UUID is required.  
`v3 job-get` | â | Requires mandatory options â not testable without real data  
`v3 job-list` | â | {  
`v3 recipes-create` | â | Requires mandatory options â not testable without real data  
`v3 recipes-delete` | â | Requires mandatory options â not testable without real data  
`v3 recipes-get` | â | Requires mandatory options â not testable without real data  
`v3 recipes-list` | â | {  
`v3 recipes-update` | â | Requires mandatory options â not testable without real data  
`v3 storage-list` | â  | â Error: Missing vmm_id  
`v3 transaction-get` | â | Requires mandatory options â not testable without real data  
`v3 vif-list` | â  | â Error: Missing vmm_id  
`v3 vmactivitydata-list` | â  | â Error: VM GUID is required  
`v3 vmm-delete` | â | Requires mandatory options â not testable without real data  
`veeamsettings create` | â | Requires mandatory options â not testable without real data  
`veeamsettings list` | â | {  
`vif create` | â | Requires mandatory options â not testable without real data  
`vif delete` | â  | â Add --confirm flag to confirm the delete operation  
`vif list` | â  | â Error: VM GUID field is required.  
`vm encryption-update` | â | Requires mandatory options â not testable without real data  
`vm-config list` | â | {  
`vm-config update` | â | Requires mandatory options â not testable without real data  
`vm-filters list` | â  | â Error: Error: table and enum_field both are required.  
`vm-policies list` | â | {  
`vm-snapshot create` | â | Requires mandatory options â not testable without real data  
`vm-snapshot delete` | â | Requires mandatory options â not testable without real data  
`vm-snapshot get` | â | Requires mandatory options â not testable without real data  
`vm-snapshot update` | â | Requires mandatory options â not testable without real data  
`vmactivitydata list` | â  | â Error: VM GUID is required  
`vmavailability delete` | â  | â Add --confirm flag to confirm the delete operation  
`vmavailability list` | â  | â Error: ['vm_guids : This field is required.']  
`vmavailabilitygraph delete` | â  | â Add --confirm flag to confirm the delete operation  
`vmavailabilitygraph list` | â  | â Error: Access Denied. Invalid Token.  
`vmbackups get` | â | Requires mandatory options â not testable without real data  
`vmdata list` | â  | â Error: VMM ID is required  
`vmdiskdata list` | â  | â Error: VM GUID field is required.  
`vmm create` | â | Requires mandatory options â not testable without real data  
`vmm delete` | â  | â Add --confirm flag to confirm the delete operation  
`vmm get` | â | Requires mandatory options â not testable without real data  
`vmm list` | â | {  
`vmm update` | â | Requires mandatory options â not testable without real data  
`vms actions-update` | â | Requires mandatory options â not testable without real data  
`vms actions-workflow-callback-update` | â | Requires mandatory options â not testable without real data  
`vms Update` | â  | Usage: python -m enlight_cli.cli vms [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli vms --help' for help. E  
`vms clone-create` | â | Requires mandatory options â not testable without real data  
`vms create` | â | Requires mandatory options â not testable without real data  
`vms delete` | â | Requires mandatory options â not testable without real data  
`vms get` | â | Requires mandatory options â not testable without real data  
`vms inventory-os-list` | â | {  
`vms inventory-os-project-list` | â | {  
`vms list` | â | {  
`vms operations-update` | â | Requires mandatory options â not testable without real data  
`vms restore-update` | â | Requires mandatory options â not testable without real data  
`vms update` | â | Requires mandatory options â not testable without real data  
`vms workflow-callback-create` | â | Requires mandatory options â not testable without real data  
`vms workflow-callback-list` | â | {  
`vmsetting config-create` | â | Requires mandatory options â not testable without real data  
`vmsetting config-delete` | â | Requires mandatory options â not testable without real data  
`vmsetting config-get` | â | Requires mandatory options â not testable without real data  
`vmsetting config-list` | â | {  
`vmsetting configaction-get` | â | Requires mandatory options â not testable without real data  
`vmsetting configaction-list` | â | {  
`vmsetting configrel-get` | â | Requires mandatory options â not testable without real data  
`vmsetting configrel-list` | â | {  
`vmsummery list` | â | {  
`vmvloumedetails get` | â | Requires mandatory options â not testable without real data  
  
* * *

### Quota â `http://172.16.22.80:30104`Â¶

**4â pass / 8â env\/data / 0â± timeout / 0â fail / 12â skip out of 24 commands**

Command | Status | Notes  
---|---|---  
`admin configurequota-create` | â | Requires mandatory options â not testable without real data  
`admin configurequota-delete` | â  | â Add --confirm flag to confirm the delete operation  
`admin default-quota-create` | â | Requires mandatory options â not testable without real data  
`admin default-quota-list` | â | {  
`admin reservation-commit-create` | â | Requires mandatory options â not testable without real data  
`configurequotamigration create` | â | Requires mandatory options â not testable without real data  
`logsquota get` | â | Requires mandatory options â not testable without real data  
`logsquota list` | â | {  
`quotamanage list` | â  | â Error: error: Restapi.apicall() takes from 3 to 4 positional arguments but 5 were given  
`quotaresourceusage list` | â  | â Error: error: 'project_id' is required  
`quotas list` | â  | â Error: error: 'project_id' is required  
`quotaset list` | â | {  
`quotausage create` | â | Requires mandatory options â not testable without real data  
`quotausage list` | â  | â Error: error: 'project_id' is required  
`requestquota create` | â | Requires mandatory options â not testable without real data  
`requestquota delete` | â  | â Add --confirm flag to confirm the delete operation  
`requestquota list` | â | {  
`requestquota update` | â | Requires mandatory options â not testable without real data  
`requestquota update-2-update` | â | Requires mandatory options â not testable without real data  
`reservation commit-create` | â | Requires mandatory options â not testable without real data  
`reservation create` | â | Requires mandatory options â not testable without real data  
`reservation delete` | â  | â Add --confirm flag to confirm the delete operation  
`vmutilization create` | â | Requires mandatory options â not testable without real data  
`vmutilization list` | â  | â Error: error: 'Request' object has no attribute 'masteradmin'  
  
* * *

### Network â `http://172.16.22.80:30105`Â¶

**16â pass / 18â env\/data / 0â± timeout / 0â fail / 124â skip out of 158 commands**

Command | Status | Notes  
---|---|---  
`admin floatingip-allocate-create` | â | Requires mandatory options â not testable without real data  
`admin floatingip-allocate-list` | â | {  
`admin floatingip-associate-delete` | â | Requires mandatory options â not testable without real data  
`admin floatingip-associate-get` | â | Requires mandatory options â not testable without real data  
`admin floatingip-associate-update` | â | Requires mandatory options â not testable without real data  
`admin floatingip-create` | â | Requires mandatory options â not testable without real data  
`admin floatingip-delete` | â | Requires mandatory options â not testable without real data  
`admin floatingip-get` | â | Requires mandatory options â not testable without real data  
`admin floatingip-list` | â | {  
`admin floatingip-release-delete` | â | Requires mandatory options â not testable without real data  
`admin floatingip-release-get` | â | Requires mandatory options â not testable without real data  
`admin floatingip-release-update` | â | Requires mandatory options â not testable without real data  
`admin floatingip-update` | â | Requires mandatory options â not testable without real data  
`admin ip-free-list` | â  | â Error:  
`admin ippool-create` | â | Requires mandatory options â not testable without real data  
`admin ippool-delete` | â | Requires mandatory options â not testable without real data  
`admin ippool-get` | â | Requires mandatory options â not testable without real data  
`admin ippool-list` | â  | â Error:  
`admin ippool-update` | â | Requires mandatory options â not testable without real data  
`admin ips-reservation-commit-delete` | â | Requires mandatory options â not testable without real data  
`admin ips-reservation-commit-update` | â | Requires mandatory options â not testable without real data  
`admin network-move-create` | â | Requires mandatory options â not testable without real data  
`admin network-move-update` | â | Requires mandatory options â not testable without real data  
`admin networks-create` | â | Requires mandatory options â not testable without real data  
`admin networks-delete` | â | Requires mandatory options â not testable without real data  
`admin networks-get` | â | Requires mandatory options â not testable without real data  
`admin networks-list` | â | {  
`admin networks-update` | â | Requires mandatory options â not testable without real data  
`admin port-create` | â | Requires mandatory options â not testable without real data  
`admin port-delete` | â | Requires mandatory options â not testable without real data  
`admin port-get` | â | Requires mandatory options â not testable without real data  
`admin port-list` | â  | â Error:  
`admin sdn-ips-reservation-commit-delete` | â | Requires mandatory options â not testable without real data  
`admin Delete` | â  | Usage: python -m enlight_cli.cli admin [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli admin --help' for help  
`admin sdn-ips-reservation-commit-update` | â | Requires mandatory options â not testable without real data  
`admin Update` | â  | Usage: python -m enlight_cli.cli admin [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli admin --help' for help  
`admin sdn-network-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-network-delete` | â | Requires mandatory options â not testable without real data  
`admin sdn-network-get` | â | Requires mandatory options â not testable without real data  
`admin sdn-network-list` | â | {  
`admin sdn-networks-assign-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-networks-assign-update` | â | Requires mandatory options â not testable without real data  
`admin sdn-networks-move-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-networks-move-update` | â | Requires mandatory options â not testable without real data  
`admin sdn-routers-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-routers-delete` | â | Requires mandatory options â not testable without real data  
`admin sdn-routers-get` | â | Requires mandatory options â not testable without real data  
`admin sdn-routers-list` | â | {  
`admin sdn-subnet-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-subnet-delete` | â | Requires mandatory options â not testable without real data  
`admin sdn-subnet-get` | â | Requires mandatory options â not testable without real data  
`admin sdn-subnet-list` | â | {  
`admin sdn-subnet-update` | â | Requires mandatory options â not testable without real data  
`assign-vlans create` | â | Requires mandatory options â not testable without real data  
`assignedips get` | â | Requires mandatory options â not testable without real data  
`assignedips list` | â  | â Error: Pool ID is required  
`assignedips list-get` | â  | â Error: Pool ID is required  
`controller create` | â | Requires mandatory options â not testable without real data  
`controller delete` | â | Requires mandatory options â not testable without real data  
`controller get` | â | Requires mandatory options â not testable without real data  
`controller list` | â | {  
`controller update` | â | Requires mandatory options â not testable without real data  
`controllerverify create` | â | Requires mandatory options â not testable without real data  
`default-sdn list` | â | {  
`default-sdn update` | â | Requires mandatory options â not testable without real data  
`floatingip allocate-create` | â | Requires mandatory options â not testable without real data  
`floatingip allocate-list` | â | {  
`floatingip associate-delete` | â | Requires mandatory options â not testable without real data  
`floatingip associate-get` | â | Requires mandatory options â not testable without real data  
`floatingip associate-update` | â | Requires mandatory options â not testable without real data  
`floatingip create` | â | Requires mandatory options â not testable without real data  
`floatingip delete` | â | Requires mandatory options â not testable without real data  
`floatingip get` | â | Requires mandatory options â not testable without real data  
`floatingip list` | â | {  
`floatingip release-delete` | â | Requires mandatory options â not testable without real data  
`floatingip release-get` | â | Requires mandatory options â not testable without real data  
`floatingip release-update` | â | Requires mandatory options â not testable without real data  
`floatingip update` | â | Requires mandatory options â not testable without real data  
`ip delete` | â | Requires mandatory options â not testable without real data  
`ip get` | â | Requires mandatory options â not testable without real data  
`ip list` | â  | â Error:  
`ippool create` | â | Requires mandatory options â not testable without real data  
`ippool delete` | â | Requires mandatory options â not testable without real data  
`ippool get` | â | Requires mandatory options â not testable without real data  
`ippool list` | â  | â Error:  
`ippool update` | â | Requires mandatory options â not testable without real data  
`ips reservation-commit-delete` | â | Requires mandatory options â not testable without real data  
`ips reservation-commit-update` | â | Requires mandatory options â not testable without real data  
`ips reservation-create` | â | Requires mandatory options â not testable without real data  
`ips reservation-delete` | â | Requires mandatory options â not testable without real data  
`ips reservation-update` | â | Requires mandatory options â not testable without real data  
`logsipam get` | â | Requires mandatory options â not testable without real data  
`logsipam list` | â  | â Error: error: (1146, "Table 'network.user_activity_logs' doesn't exist")  
`network assign-create` | â | Requires mandatory options â not testable without real data  
`network assign-update` | â | Requires mandatory options â not testable without real data  
`networks allocate-create` | â  | â Error: Network is not available to allocate to you, please try again later.  
`networks create` | â | Requires mandatory options â not testable without real data  
`networks delete` | â | Requires mandatory options â not testable without real data  
`networks get` | â | Requires mandatory options â not testable without real data  
`networks list` | â | {  
`networks update` | â | Requires mandatory options â not testable without real data  
`port create` | â | Requires mandatory options â not testable without real data  
`port delete` | â | Requires mandatory options â not testable without real data  
`port get` | â | Requires mandatory options â not testable without real data  
`port list` | â  | â Error:  
`project-sdn create` | â | Requires mandatory options â not testable without real data  
`project-sdn get` | â | Requires mandatory options â not testable without real data  
`project-sdn list` | â | {  
`sdn assignedips-get` | â | Requires mandatory options â not testable without real data  
`sdn assignedips-list` | â  | â Error: Subnet ID is required  
`sdn assignedips-list-get` | â  | â Error: Subnet ID is required  
`sdn firewall-groups-create` | â | Requires mandatory options â not testable without real data  
`sdn firewall-groups-delete` | â | Requires mandatory options â not testable without real data  
`sdn firewall-groups-get` | â | Requires mandatory options â not testable without real data  
`sdn firewall-groups-list` | â  | â Error: POD ID is required.  
`sdn firewall-groups-update` | â | Requires mandatory options â not testable without real data  
`sdn firewall-policies-create` | â | Requires mandatory options â not testable without real data  
`sdn firewall-policies-delete` | â | Requires mandatory options â not testable without real data  
`sdn firewall-policies-get` | â | Requires mandatory options â not testable without real data  
`sdn firewall-policies-list` | â  | â Error: POD ID is required.  
`sdn firewall-policies-update` | â | Requires mandatory options â not testable without real data  
`sdn firewall-rules-create` | â | Requires mandatory options â not testable without real data  
`sdn firewall-rules-delete` | â | Requires mandatory options â not testable without real data  
`sdn firewall-rules-get` | â | Requires mandatory options â not testable without real data  
`sdn firewall-rules-list` | â  | â Error: POD ID is required.  
`sdn firewall-rules-update` | â | Requires mandatory options â not testable without real data  
`sdn ips-get` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-commit-delete` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-commit-update` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-create` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-delete` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-update` | â | Requires mandatory options â not testable without real data  
`sdn network-create` | â | Requires mandatory options â not testable without real data  
`sdn network-delete` | â | Requires mandatory options â not testable without real data  
`sdn network-get` | â | Requires mandatory options â not testable without real data  
`sdn network-list` | â | {  
`sdn networks-allocate-create` | â | Requires mandatory options â not testable without real data  
`sdn networks-assign-create` | â | Requires mandatory options â not testable without real data  
`sdn networks-assign-update` | â | Requires mandatory options â not testable without real data  
`sdn router-ports-list` | â  | â Error: POD ID is required.  
`sdn routers-create` | â | Requires mandatory options â not testable without real data  
`sdn routers-delete` | â | Requires mandatory options â not testable without real data  
`sdn routers-get` | â | Requires mandatory options â not testable without real data  
`sdn routers-interfaces-delete` | â | Requires mandatory options â not testable without real data  
`sdn routers-interfaces-get` | â | Requires mandatory options â not testable without real data  
`sdn routers-interfaces-get-get` | â | Requires mandatory options â not testable without real data  
`sdn routers-list` | â | {  
`sdn subnet-create` | â | Requires mandatory options â not testable without real data  
`sdn subnet-delete` | â | Requires mandatory options â not testable without real data  
`sdn subnet-get` | â | Requires mandatory options â not testable without real data  
`sdn subnet-list` | â | {  
`sdn subnet-update` | â | Requires mandatory options â not testable without real data  
`vlan release-delete` | â | Requires mandatory options â not testable without real data  
`vlans create` | â | Requires mandatory options â not testable without real data  
`vlans delete` | â | Requires mandatory options â not testable without real data  
`vlans get` | â | Requires mandatory options â not testable without real data  
`vlans list` | â | {  
`vlans update` | â | Requires mandatory options â not testable without real data  
  
* * *

### Alerts â `http://172.16.22.80:30106`Â¶

**12â pass / 3â env\/data / 0â± timeout / 0â fail / 32â skip out of 47 commands**

Command | Status | Notes  
---|---|---  
`admin notifications-create` | â | Requires mandatory options â not testable without real data  
`alerts list` | â | {  
`alerts-stats list` | â | {  
`checks create` | â | Requires mandatory options â not testable without real data  
`checks delete` | â | Requires mandatory options â not testable without real data  
`checks get` | â | Requires mandatory options â not testable without real data  
`checks list` | â | {  
`checksconfig create` | â | Requires mandatory options â not testable without real data  
`checksconfig delete` | â | Requires mandatory options â not testable without real data  
`checksconfig get` | â | Requires mandatory options â not testable without real data  
`checksconfig list` | â | {  
`checksconfig update` | â | Requires mandatory options â not testable without real data  
`checksmaster create` | â | Requires mandatory options â not testable without real data  
`checksmaster delete` | â | Requires mandatory options â not testable without real data  
`checksmaster get` | â | Requires mandatory options â not testable without real data  
`checksmaster list` | â | {  
`checksmaster update` | â | Requires mandatory options â not testable without real data  
`checksmasters create` | â | Requires mandatory options â not testable without real data  
`checksmasters list` | â  | â Error: Access Denied. Invalid Token.  
`checksstatus create` | â | Requires mandatory options â not testable without real data  
`checksstatus delete` | â | Requires mandatory options â not testable without real data  
`checksstatus get` | â | Requires mandatory options â not testable without real data  
`checksstatus list` | â | {  
`checksstatus update` | â | Requires mandatory options â not testable without real data  
`configure-checks get` | â | Requires mandatory options â not testable without real data  
`notificationlogs create` | â | Requires mandatory options â not testable without real data  
`notificationlogs get` | â | Requires mandatory options â not testable without real data  
`notifications create` | â | Requires mandatory options â not testable without real data  
`notifications list` | â | {  
`notifications update` | â | Requires mandatory options â not testable without real data  
`notifyendpoint create` | â | Requires mandatory options â not testable without real data  
`notifyendpoint delete` | â | Requires mandatory options â not testable without real data  
`notifyendpoint get` | â | Requires mandatory options â not testable without real data  
`notifyendpoint list` | â | {  
`notifyendpoint update` | â | Requires mandatory options â not testable without real data  
`notifyrule create` | â | Requires mandatory options â not testable without real data  
`notifyrule delete` | â | Requires mandatory options â not testable without real data  
`notifyrule get` | â | Requires mandatory options â not testable without real data  
`notifyrule list` | â | {  
`notifyrule notify-rule-update-update` | â | Requires mandatory options â not testable without real data  
`notifyrule update` | â | Requires mandatory options â not testable without real data  
`reports cluster-utilization-list` | â | {  
`reports disk-list` | â  | â Error: <!doctype html> Server Error (500)

# Server Error  
  
`reports insight-vm-utilization-list` | â | {  
`reports vm-utilization-hv-list` | â | {  
`utilization list` | â  | â Error: {'vm_guid': ['This field is required.'], 'entity_type': ['This field is required.'], 'checks': ['This field is  
`vmdelete delete` | â | Requires mandatory options â not testable without real data  
  
* * *

### IAM â `http://172.16.22.80:30142`Â¶

**10â pass / 7â env\/data / 0â± timeout / 0â fail / 39â skip out of 56 commands**

Command | Status | Notes  
---|---|---  
`groups get-projects-create` | â | Requires mandatory options â not testable without real data  
`groups projects-assign-group-create` | â | Requires mandatory options â not testable without real data  
`groups remove-project-create` | â | Requires mandatory options â not testable without real data  
`module-links modulelinks-add-create` | â | Requires mandatory options â not testable without real data  
`module-links modulelinks-create` | â | Requires mandatory options â not testable without real data  
`module-links modulelinks-delete-create` | â | Requires mandatory options â not testable without real data  
`module-links modulelinks-edit-create` | â | Requires mandatory options â not testable without real data  
`module-links modulelinks-update-create` | â | Requires mandatory options â not testable without real data  
`modules add-create` | â | Requires mandatory options â not testable without real data  
`modules create` | â | â Success  
`modules delete-create` | â | Requires mandatory options â not testable without real data  
`modules edit-create` | â | Requires mandatory options â not testable without real data  
`modules get-modules-by-user-id-create` | â | Requires mandatory options â not testable without real data  
`modules getmodulebykey-create` | â | Requires mandatory options â not testable without real data  
`modules installer-update-module-urls-create` | â | Requires mandatory options â not testable without real data  
`modules Installer` | â  | Usage: python -m enlight_cli.cli modules [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli modules --help' for  
`modules installermodules-create` | â | â Success  
`modules update-create` | â | Requires mandatory options â not testable without real data  
`personal-access-tokens--pat- personal-access-tokens-create` | â | â Success  
`personal-access-tokens--pat- personal-access-tokens-create-create` | â  | â Error:  
`personal-access-tokens--pat- Create` | â  | Usage: python -m enlight_cli.cli personal-access-tokens--pat- [OPTIONS] COMMAND [ARGS]... Try 'python -m enl  
`personal-access-tokens--pat- personal-access-tokens-delete-create` | â | Requires mandatory options â not testable without real data  
`personal-access-tokens--pat- Delete` | â  | Usage: python -m enlight_cli.cli personal-access-tokens--pat- [OPTIONS] COMMAND [ARGS]... Try 'python -m enl  
`projects assign-create` | â | Requires mandatory options â not testable without real data  
`projects changestatus-create` | â | Requires mandatory options â not testable without real data  
`projects clear-session-token-from-redis-list` | â | â Error: Session token not found in redis.  
`projects Clear` | â  | Usage: python -m enlight_cli.cli projects [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli projects --help' fo  
`projects community-create` | â | â Success  
`projects create` | â | â Success  
`projects delete-create` | â | Requires mandatory options â not testable without real data  
`projects edit-create` | â | Requires mandatory options â not testable without real data  
`projects get-groups-create` | â | Requires mandatory options â not testable without real data  
`projects get-projects-details-create` | â | Requires mandatory options â not testable without real data  
`projects get-user-projects-by-user-id-create` | â | Requires mandatory options â not testable without real data  
`projects Get` | â  | Usage: python -m enlight_cli.cli projects [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli projects --help' fo  
`projects get-user-projects-create` | â | â Success  
`projects get-user-projects-redis-list` | â | {  
`projects get-users-create` | â | Requires mandatory options â not testable without real data  
`projects multi-actions-create` | â | Requires mandatory options â not testable without real data  
`projects remove-group-create` | â | Requires mandatory options â not testable without real data  
`projects remove-group-module-create` | â | Requires mandatory options â not testable without real data  
`projects remove-user-create` | â | Requires mandatory options â not testable without real data  
`projects remove-user-module-create` | â | Requires mandatory options â not testable without real data  
`projects set-active-project-create` | â | Requires mandatory options â not testable without real data  
`projects set-user-module-projects-to-redis-create` | â | â Success  
`projects Set` | â  | Usage: python -m enlight_cli.cli projects [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli projects --help' fo  
`projects store-create` | â | Requires mandatory options â not testable without real data  
`projects update-create` | â | Requires mandatory options â not testable without real data  
`projects update-groups-create` | â | Requires mandatory options â not testable without real data  
`projects update-users-create` | â | Requires mandatory options â not testable without real data  
`regions add-create` | â | Requires mandatory options â not testable without real data  
`regions create` | â | â Success  
`regions delete-create` | â | Requires mandatory options â not testable without real data  
`regions edit-create` | â | Requires mandatory options â not testable without real data  
`regions update-create` | â | Requires mandatory options â not testable without real data  
`users get-projects-create` | â | Requires mandatory options â not testable without real data  
  
* * *

### Identity_Service â `http://172.16.22.80:30147`Â¶

**23â pass / 34â env\/data / 0â± timeout / 0â fail / 32â skip out of 89 commands**

Command | Status | Notes  
---|---|---  
`authentication login-auth-token-post-create` | â  | â Error: username: Field required; password: Field required  
`clients create-client-clients-post-create` | â  | â Error: Malformed Bearer token  
`clients ...` | â | Usage: python -m enlight_cli.cli clients [OPTIONS] COMMAND [ARGS]...  
`clients create-client-role-clients--client-uuid--roles-post-create` | â | Requires mandatory options â not testable without real data  
`clients ...` | â | Usage: python -m enlight_cli.cli clients [OPTIONS] COMMAND [ARGS]...  
`clients delete-client-clients--client-id--delete` | â | Requires mandatory options â not testable without real data  
`clients ...` | â | Usage: python -m enlight_cli.cli clients [OPTIONS] COMMAND [ARGS]...  
`clients get-client-clients--client-id--get-get` | â | Requires mandatory options â not testable without real data  
`clients ...` | â | Usage: python -m enlight_cli.cli clients [OPTIONS] COMMAND [ARGS]...  
`clients get-client-role-by-name-clients--client-uuid--roles-by-name-get-get` | â | Requires mandatory options â not testable without real data  
`clients ...` | â | Usage: python -m enlight_cli.cli clients [OPTIONS] COMMAND [ARGS]...  
`clients list-client-roles-clients--client-uuid--roles-get-get` | â | Requires mandatory options â not testable without real data  
`clients ...` | â | Usage: python -m enlight_cli.cli clients [OPTIONS] COMMAND [ARGS]...  
`clients list-clients-clients-get-list` | â  | â Error: Malformed Bearer token  
`clients update-client-clients--client-id--put-update` | â | Requires mandatory options â not testable without real data  
`clients ...` | â | Usage: python -m enlight_cli.cli clients [OPTIONS] COMMAND [ARGS]...  
`group-membership add-users-to-group-group-membership-add--group-id--put-update` | â | Requires mandatory options â not testable without real data  
`group-membership Add...` | â  | Usage: python -m enlight_cli.cli group-membership [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli group-membe  
`group-membership list-group-members-group-membership-members--group-id--get-get` | â | Requires mandatory options â not testable without real data  
`group-membership List...` | â  | Usage: python -m enlight_cli.cli group-membership [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli group-membe  
`group-membership remove-users-from-group-group-membership-remove--group-id--delete` | â | Requires mandatory options â not testable without real data  
`group-membership ...` | â | Usage: python -m enlight_cli.cli group-membership [OPTIONS] COMMAND [ARGS]...  
`groups create-group-groups-post-create` | â  | â Error: Malformed Bearer token  
`groups Create` | â  | Usage: python -m enlight_cli.cli groups [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli groups --help' for he  
`groups delete-group-groups--group-id--delete` | â | Requires mandatory options â not testable without real data  
`groups Delete` | â  | Usage: python -m enlight_cli.cli groups [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli groups --help' for he  
`groups get-group-groups--group-id--get-get` | â | Requires mandatory options â not testable without real data  
`groups Get` | â  | Usage: python -m enlight_cli.cli groups [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli groups --help' for he  
`groups list-groups-groups-get-list` | â  | â Error: Malformed Bearer token  
`groups update-group-groups--group-id--put-update` | â | Requires mandatory options â not testable without real data  
`groups Update` | â  | Usage: python -m enlight_cli.cli groups [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli groups --help' for he  
`identity resolve-identity-identity-resolve-post-create` | â  | â Error: Malformed Bearer token  
`identity Resolve` | â  | Usage: python -m enlight_cli.cli identity [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli identity --help' fo  
`organization-membership add-members-to-organization-organization-membership-add--org-id--put-update` | â | Requires mandatory options â not testable without real data  
`organization-membership ...` | â | Usage: python -m enlight_cli.cli organization-membership [OPTIONS] COMMAND  
`organization-membership list-organization-members-organization-membership-members--org-id--get-get` | â | Requires mandatory options â not testable without real data  
`organization-membership ...` | â | Usage: python -m enlight_cli.cli organization-membership [OPTIONS] COMMAND  
`organization-membership remove-members-from-organization-organization-membership-remove--org-id--delete` | â | Requires mandatory options â not testable without real data  
`organization-membership ...` | â | Usage: python -m enlight_cli.cli organization-membership [OPTIONS] COMMAND  
`organizations create-organization-organizations-post-create` | â  | â Error: Malformed Bearer token  
`organizations Create` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`organizations delete-organization-organizations--org-id--delete` | â | Requires mandatory options â not testable without real data  
`organizations Delete` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`organizations get-organization-organizations--org-id--get-get` | â | Requires mandatory options â not testable without real data  
`organizations Get` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`organizations list-organizations-organizations-get-list` | â  | â Error: Malformed Bearer token  
`organizations List` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`organizations update-organization-organizations--org-id--put-update` | â | Requires mandatory options â not testable without real data  
`organizations Update` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`project-organizations create-project-organization-project-organizations--post-create` | â  | â Error: Malformed Bearer token  
`project-organizations ...` | â | Usage: python -m enlight_cli.cli project-organizations [OPTIONS] COMMAND  
`project-organizations delete-project-organization-project-organizations--mapping-id--delete` | â | Requires mandatory options â not testable without real data  
`project-organizations ...` | â | Usage: python -m enlight_cli.cli project-organizations [OPTIONS] COMMAND  
`project-organizations get-organization-projects-project-organizations-organizations--keycloak-org-id--projects-get-get` | â | Requires mandatory options â not testable without real data  
`project-organizations ...` | â | Usage: python -m enlight_cli.cli project-organizations [OPTIONS] COMMAND  
`project-organizations get-project-organization-project-organizations--mapping-id--get-get` | â | Requires mandatory options â not testable without real data  
`project-organizations ...` | â | Usage: python -m enlight_cli.cli project-organizations [OPTIONS] COMMAND  
`project-organizations get-project-organizations-project-organizations-projects--project-id--organizations-get-get` | â | Requires mandatory options â not testable without real data  
`project-organizations ...` | â | Usage: python -m enlight_cli.cli project-organizations [OPTIONS] COMMAND  
`project-organizations list-project-organizations-project-organizations--get-list` | â  | â Error: Malformed Bearer token  
`project-organizations ...` | â | Usage: python -m enlight_cli.cli project-organizations [OPTIONS] COMMAND  
`project-organizations update-project-organization-project-organizations--mapping-id--put-update` | â | Requires mandatory options â not testable without real data  
`project-organizations ...` | â | Usage: python -m enlight_cli.cli project-organizations [OPTIONS] COMMAND  
`roles assign-realm-role-to-group-roles-assign-group--group-id--post-create` | â | Requires mandatory options â not testable without real data  
`roles ...` | â | Usage: python -m enlight_cli.cli roles [OPTIONS] COMMAND [ARGS]...  
`roles assign-realm-role-to-user-roles-assign-user--user-id--post-create` | â | Requires mandatory options â not testable without real data  
`roles ...` | â | Usage: python -m enlight_cli.cli roles [OPTIONS] COMMAND [ARGS]...  
`roles create-role-roles-post-create` | â  | â Error: Malformed Bearer token  
`roles delete-role-roles--role-name--delete` | â | Requires mandatory options â not testable without real data  
`roles ...` | â | Usage: python -m enlight_cli.cli roles [OPTIONS] COMMAND [ARGS]...  
`roles get-role-roles--role-name--get-get` | â | Requires mandatory options â not testable without real data  
`roles ...` | â | Usage: python -m enlight_cli.cli roles [OPTIONS] COMMAND [ARGS]...  
`roles list-roles-roles-get-list` | â  | â Error: Malformed Bearer token  
`roles update-role-roles--role-name--put-update` | â | Requires mandatory options â not testable without real data  
`roles ...` | â | Usage: python -m enlight_cli.cli roles [OPTIONS] COMMAND [ARGS]...  
`users create-user-users-post-create` | â  | â Error: Malformed Bearer token  
`users delete-user-users--user-id--delete` | â | Requires mandatory options â not testable without real data  
`users Delete` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users get-user-by-username-users-by-username--username--get-get` | â | Requires mandatory options â not testable without real data  
`users Get` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users get-user-users--user-id--get-get` | â | Requires mandatory options â not testable without real data  
`users Get` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users get-users-by-ids-users-batch-post-create` | â  | â Error: Malformed Bearer token  
`users Get` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users get-users-by-internal-uuids-users-batch-by-uuid-post-create` | â  | â Error: Malformed Bearer token  
`users Get` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users list-users-users-get-list` | â  | â Error: Malformed Bearer token  
`users update-user-users--user-id--put-update` | â | Requires mandatory options â not testable without real data  
`users Update` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
  
* * *

### enlight â `(per-spec)`Â¶

**88â pass / 96â env\/data / 0â± timeout / 0â fail / 320â skip out of 504 commands**

Command | Status | Notes  
---|---|---  
`admin configurequota-create` | â | Requires mandatory options â not testable without real data  
`admin configurequota-delete` | â  | â Add --confirm flag to confirm the delete operation  
`admin default-quota-create` | â | Requires mandatory options â not testable without real data  
`admin default-quota-list` | â | {  
`admin floatingip-allocate-create` | â | Requires mandatory options â not testable without real data  
`admin floatingip-allocate-list` | â | {  
`admin floatingip-associate-delete` | â | Requires mandatory options â not testable without real data  
`admin floatingip-associate-get` | â | Requires mandatory options â not testable without real data  
`admin floatingip-associate-update` | â | Requires mandatory options â not testable without real data  
`admin floatingip-create` | â | Requires mandatory options â not testable without real data  
`admin floatingip-delete` | â | Requires mandatory options â not testable without real data  
`admin floatingip-get` | â | Requires mandatory options â not testable without real data  
`admin floatingip-list` | â | {  
`admin floatingip-release-delete` | â | Requires mandatory options â not testable without real data  
`admin floatingip-release-get` | â | Requires mandatory options â not testable without real data  
`admin floatingip-release-update` | â | Requires mandatory options â not testable without real data  
`admin floatingip-update` | â | Requires mandatory options â not testable without real data  
`admin ip-free-list` | â  | â Error:  
`admin ippool-create` | â | Requires mandatory options â not testable without real data  
`admin ippool-delete` | â | Requires mandatory options â not testable without real data  
`admin ippool-get` | â | Requires mandatory options â not testable without real data  
`admin ippool-list` | â  | â Error:  
`admin ippool-update` | â | Requires mandatory options â not testable without real data  
`admin ips-reservation-commit-delete` | â | Requires mandatory options â not testable without real data  
`admin ips-reservation-commit-update` | â | Requires mandatory options â not testable without real data  
`admin network-move-create` | â | Requires mandatory options â not testable without real data  
`admin network-move-update` | â | Requires mandatory options â not testable without real data  
`admin networks-create` | â | Requires mandatory options â not testable without real data  
`admin networks-delete` | â | Requires mandatory options â not testable without real data  
`admin networks-get` | â | Requires mandatory options â not testable without real data  
`admin networks-list` | â | {  
`admin networks-update` | â | Requires mandatory options â not testable without real data  
`admin notifications-create` | â | Requires mandatory options â not testable without real data  
`admin port-create` | â | Requires mandatory options â not testable without real data  
`admin port-delete` | â | Requires mandatory options â not testable without real data  
`admin port-get` | â | Requires mandatory options â not testable without real data  
`admin port-list` | â  | â Error:  
`admin reservation-commit-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-ips-reservation-commit-delete` | â | Requires mandatory options â not testable without real data  
`admin Delete` | â  | Usage: python -m enlight_cli.cli admin [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli admin --help' for help  
`admin sdn-ips-reservation-commit-update` | â | Requires mandatory options â not testable without real data  
`admin Update` | â  | Usage: python -m enlight_cli.cli admin [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli admin --help' for help  
`admin sdn-network-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-network-delete` | â | Requires mandatory options â not testable without real data  
`admin sdn-network-get` | â | Requires mandatory options â not testable without real data  
`admin sdn-network-list` | â | {  
`admin sdn-networks-assign-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-networks-assign-update` | â | Requires mandatory options â not testable without real data  
`admin sdn-networks-move-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-networks-move-update` | â | Requires mandatory options â not testable without real data  
`admin sdn-routers-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-routers-delete` | â | Requires mandatory options â not testable without real data  
`admin sdn-routers-get` | â | Requires mandatory options â not testable without real data  
`admin sdn-routers-list` | â | {  
`admin sdn-subnet-create` | â | Requires mandatory options â not testable without real data  
`admin sdn-subnet-delete` | â | Requires mandatory options â not testable without real data  
`admin sdn-subnet-get` | â | Requires mandatory options â not testable without real data  
`admin sdn-subnet-list` | â | {  
`admin sdn-subnet-update` | â | Requires mandatory options â not testable without real data  
`alerts list` | â | {  
`alerts-stats list` | â | {  
`assign-vlans create` | â | Requires mandatory options â not testable without real data  
`assignedips get` | â | Requires mandatory options â not testable without real data  
`assignedips list` | â  | â Error: Pool ID is required  
`assignedips list-get` | â  | â Error: Pool ID is required  
`checks create` | â | Requires mandatory options â not testable without real data  
`checks delete` | â | Requires mandatory options â not testable without real data  
`checks get` | â | Requires mandatory options â not testable without real data  
`checks list` | â | {  
`checksconfig create` | â | Requires mandatory options â not testable without real data  
`checksconfig delete` | â | Requires mandatory options â not testable without real data  
`checksconfig get` | â | Requires mandatory options â not testable without real data  
`checksconfig list` | â | {  
`checksconfig update` | â | Requires mandatory options â not testable without real data  
`checksmaster create` | â | Requires mandatory options â not testable without real data  
`checksmaster delete` | â | Requires mandatory options â not testable without real data  
`checksmaster get` | â | Requires mandatory options â not testable without real data  
`checksmaster list` | â | {  
`checksmaster update` | â | Requires mandatory options â not testable without real data  
`checksmasters create` | â | Requires mandatory options â not testable without real data  
`checksmasters list` | â  | â Error: Access Denied. Invalid Token.  
`checksstatus create` | â | Requires mandatory options â not testable without real data  
`checksstatus delete` | â | Requires mandatory options â not testable without real data  
`checksstatus get` | â | Requires mandatory options â not testable without real data  
`checksstatus list` | â | {  
`checksstatus update` | â | Requires mandatory options â not testable without real data  
`cloud-advisor list` | â | {  
`commvaultsetting get` | â | Requires mandatory options â not testable without real data  
`commvaultsetting update` | â | Requires mandatory options â not testable without real data  
`commvaultsettings create` | â | Requires mandatory options â not testable without real data  
`commvaultsettings list` | â | {  
`compute create` | â | Requires mandatory options â not testable without real data  
`compute delete` | â | Requires mandatory options â not testable without real data  
`compute list` | â | {  
`compute update` | â | Requires mandatory options â not testable without real data  
`compute-data list` | â  | â Error: VMM ID field is required.  
`compute-list list` | â | {  
`computesummery list` | â | {  
`configure-checks get` | â | Requires mandatory options â not testable without real data  
`configurequotamigration create` | â | Requires mandatory options â not testable without real data  
`controller create` | â | Requires mandatory options â not testable without real data  
`controller delete` | â | Requires mandatory options â not testable without real data  
`controller get` | â | Requires mandatory options â not testable without real data  
`controller list` | â | {  
`controller update` | â | Requires mandatory options â not testable without real data  
`controllerverify create` | â | Requires mandatory options â not testable without real data  
`countsocket list` | â  | â Error: <!doctype html> Server Error (500)

# Server Error  
  
`default-sdn list` | â | {  
`default-sdn update` | â | Requires mandatory options â not testable without real data  
`default-vm-deletion-configuration list` | â | {  
`default-vm-deletion-configuration update` | â | Requires mandatory options â not testable without real data  
`Default` | â  | Usage: python -m enlight_cli.cli [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli --help' for help. Error: No  
`default-vmm list` | â | {  
`diskqos create` | â | Requires mandatory options â not testable without real data  
`diskqos delete` | â | Requires mandatory options â not testable without real data  
`diskqos get` | â | Requires mandatory options â not testable without real data  
`diskqos list` | â | {  
`diskqos update` | â | Requires mandatory options â not testable without real data  
`disks create` | â | Requires mandatory options â not testable without real data  
`disks delete` | â  | â Add --confirm flag to confirm the delete operation  
`disks get` | â | Requires mandatory options â not testable without real data  
`disks update` | â | Requires mandatory options â not testable without real data  
`entitytags create` | â | Requires mandatory options â not testable without real data  
`entitytags list` | â  | â Error: Entity field is requird.  
`floatingip allocate-create` | â | Requires mandatory options â not testable without real data  
`floatingip allocate-list` | â | {  
`floatingip associate-delete` | â | Requires mandatory options â not testable without real data  
`floatingip associate-get` | â | Requires mandatory options â not testable without real data  
`floatingip associate-update` | â | Requires mandatory options â not testable without real data  
`floatingip create` | â | Requires mandatory options â not testable without real data  
`floatingip delete` | â | Requires mandatory options â not testable without real data  
`floatingip get` | â | Requires mandatory options â not testable without real data  
`floatingip list` | â | {  
`floatingip release-delete` | â | Requires mandatory options â not testable without real data  
`floatingip release-get` | â | Requires mandatory options â not testable without real data  
`floatingip release-update` | â | Requires mandatory options â not testable without real data  
`floatingip update` | â | Requires mandatory options â not testable without real data  
`freeupresources delete` | â | Requires mandatory options â not testable without real data  
`gpu gpuassign-list` | â | {  
`gpu inventory-get` | â | Requires mandatory options â not testable without real data  
`gpu inventory-list` | â | {  
`gpu inventory-update` | â | Requires mandatory options â not testable without real data  
`gpu models-create` | â | Requires mandatory options â not testable without real data  
`gpu models-get` | â | Requires mandatory options â not testable without real data  
`gpu models-list` | â | {  
`gpu models-update` | â | Requires mandatory options â not testable without real data  
`gpu vendors-categories-list` | â | â Error: Categories retrieved successfully  
`gpu vendors-get` | â | Requires mandatory options â not testable without real data  
`gpu vendors-gpu-models-get` | â | Requires mandatory options â not testable without real data  
`gpu vendors-list` | â | {  
`gpu-requests create` | â | Requires mandatory options â not testable without real data  
`gpu-requests delete` | â | Requires mandatory options â not testable without real data  
`gpu-requests get` | â | Requires mandatory options â not testable without real data  
`gpu-requests history-delete` | â | Requires mandatory options â not testable without real data  
`gpu-requests history-get` | â | Requires mandatory options â not testable without real data  
`gpu-requests history-patch` | â | Requires mandatory options â not testable without real data  
`gpu-requests history-update` | â | Requires mandatory options â not testable without real data  
`gpu-requests list` | â | {  
`gpu-requests patch` | â | Requires mandatory options â not testable without real data  
`gpu-requests update` | â | Requires mandatory options â not testable without real data  
`group-membership add-users-to-group-group-membership-add--group-id--put-update` | â | Requires mandatory options â not testable without real data  
`group-membership Add...` | â  | Usage: python -m enlight_cli.cli group-membership [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli group-membe  
`group-membership list-group-members-group-membership-members--group-id--get-get` | â | Requires mandatory options â not testable without real data  
`group-membership List...` | â  | Usage: python -m enlight_cli.cli group-membership [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli group-membe  
`group-membership remove-users-from-group-group-membership-remove--group-id--delete` | â | Requires mandatory options â not testable without real data  
`group-membership ...` | â | Usage: python -m enlight_cli.cli group-membership [OPTIONS] COMMAND [ARGS]...  
`groups create-group-groups-post-create` | â  | â Error: Malformed Bearer token  
`groups Create` | â  | Usage: python -m enlight_cli.cli groups [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli groups --help' for he  
`groups delete-group-groups--group-id--delete` | â | Requires mandatory options â not testable without real data  
`groups Delete` | â  | Usage: python -m enlight_cli.cli groups [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli groups --help' for he  
`groups get-group-groups--group-id--get-get` | â | Requires mandatory options â not testable without real data  
`groups Get` | â  | Usage: python -m enlight_cli.cli groups [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli groups --help' for he  
`groups get-projects-create` | â | Requires mandatory options â not testable without real data  
`groups list-groups-groups-get-list` | â  | â Error: Malformed Bearer token  
`groups projects-assign-group-create` | â | Requires mandatory options â not testable without real data  
`groups remove-project-create` | â | Requires mandatory options â not testable without real data  
`groups update-group-groups--group-id--put-update` | â | Requires mandatory options â not testable without real data  
`groups Update` | â  | Usage: python -m enlight_cli.cli groups [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli groups --help' for he  
`guest-os list` | â | {  
`guest-os-category list` | â | {  
`hsgs create` | â | Requires mandatory options â not testable without real data  
`hsgs delete` | â | Requires mandatory options â not testable without real data  
`hsgs get` | â | Requires mandatory options â not testable without real data  
`hsgs list` | â  | â Error: VMM ID field is required  
`hsgs update` | â | Requires mandatory options â not testable without real data  
`hypervisor list` | â | {  
`identity resolve-identity-identity-resolve-post-create` | â  | â Error: Malformed Bearer token  
`identity Resolve` | â  | Usage: python -m enlight_cli.cli identity [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli identity --help' fo  
`ip delete` | â | Requires mandatory options â not testable without real data  
`ip get` | â | Requires mandatory options â not testable without real data  
`ip list` | â  | â Error:  
`ippool create` | â | Requires mandatory options â not testable without real data  
`ippool delete` | â | Requires mandatory options â not testable without real data  
`ippool get` | â | Requires mandatory options â not testable without real data  
`ippool list` | â  | â Error:  
`ippool update` | â | Requires mandatory options â not testable without real data  
`ips reservation-commit-delete` | â | Requires mandatory options â not testable without real data  
`ips reservation-commit-update` | â | Requires mandatory options â not testable without real data  
`ips reservation-create` | â | Requires mandatory options â not testable without real data  
`ips reservation-delete` | â | Requires mandatory options â not testable without real data  
`ips reservation-update` | â | Requires mandatory options â not testable without real data  
`job create` | â | Requires mandatory options â not testable without real data  
`job delete` | â | Requires mandatory options â not testable without real data  
`job get` | â | Requires mandatory options â not testable without real data  
`job list` | â | {  
`job update` | â | Requires mandatory options â not testable without real data  
`lag-time list` | â  | â Error: Serial Number or sr_uuid is required  
`logsipam get` | â | Requires mandatory options â not testable without real data  
`logsipam list` | â  | â Error: error: (1146, "Table 'network.user_activity_logs' doesn't exist")  
`logsquota get` | â | Requires mandatory options â not testable without real data  
`logsquota list` | â | {  
`module-links modulelinks-add-create` | â | Requires mandatory options â not testable without real data  
`module-links modulelinks-create` | â | Requires mandatory options â not testable without real data  
`module-links modulelinks-delete-create` | â | Requires mandatory options â not testable without real data  
`module-links modulelinks-edit-create` | â | Requires mandatory options â not testable without real data  
`module-links modulelinks-update-create` | â | Requires mandatory options â not testable without real data  
`modules add-create` | â | Requires mandatory options â not testable without real data  
`modules create` | â | â Success  
`modules delete-create` | â | Requires mandatory options â not testable without real data  
`modules edit-create` | â | Requires mandatory options â not testable without real data  
`modules get-modules-by-user-id-create` | â | Requires mandatory options â not testable without real data  
`modules getmodulebykey-create` | â | Requires mandatory options â not testable without real data  
`modules installer-update-module-urls-create` | â | Requires mandatory options â not testable without real data  
`modules Installer` | â  | Usage: python -m enlight_cli.cli modules [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli modules --help' for  
`modules installermodules-create` | â | â Success  
`modules update-create` | â | Requires mandatory options â not testable without real data  
`network assign-create` | â | Requires mandatory options â not testable without real data  
`network assign-update` | â | Requires mandatory options â not testable without real data  
`networks allocate-create` | â  | â Error: Network is not available to allocate to you, please try again later.  
`networks create` | â | Requires mandatory options â not testable without real data  
`networks delete` | â | Requires mandatory options â not testable without real data  
`networks get` | â | Requires mandatory options â not testable without real data  
`networks list` | â | {  
`networks update` | â | Requires mandatory options â not testable without real data  
`notificationlogs create` | â | Requires mandatory options â not testable without real data  
`notificationlogs get` | â | Requires mandatory options â not testable without real data  
`notifications create` | â | Requires mandatory options â not testable without real data  
`notifications list` | â | {  
`notifications update` | â | Requires mandatory options â not testable without real data  
`notifyendpoint create` | â | Requires mandatory options â not testable without real data  
`notifyendpoint delete` | â | Requires mandatory options â not testable without real data  
`notifyendpoint get` | â | Requires mandatory options â not testable without real data  
`notifyendpoint list` | â | {  
`notifyendpoint update` | â | Requires mandatory options â not testable without real data  
`notifyrule create` | â | Requires mandatory options â not testable without real data  
`notifyrule delete` | â | Requires mandatory options â not testable without real data  
`notifyrule get` | â | Requires mandatory options â not testable without real data  
`notifyrule list` | â | {  
`notifyrule notify-rule-update-update` | â | Requires mandatory options â not testable without real data  
`notifyrule update` | â | Requires mandatory options â not testable without real data  
`nutanix network-ips-list` | â  | â Error: Compute URL is required.  
`nutanix networks-list` | â  | â Error: Compute URL is required.  
`organization-membership add-members-to-organization-organization-membership-add--org-id--put-update` | â | Requires mandatory options â not testable without real data  
`organization-membership ...` | â | Usage: python -m enlight_cli.cli organization-membership [OPTIONS] COMMAND  
`organization-membership list-organization-members-organization-membership-members--org-id--get-get` | â | Requires mandatory options â not testable without real data  
`organization-membership ...` | â | Usage: python -m enlight_cli.cli organization-membership [OPTIONS] COMMAND  
`organization-membership remove-members-from-organization-organization-membership-remove--org-id--delete` | â | Requires mandatory options â not testable without real data  
`organization-membership ...` | â | Usage: python -m enlight_cli.cli organization-membership [OPTIONS] COMMAND  
`organizations create-organization-organizations-post-create` | â  | â Error: Malformed Bearer token  
`organizations Create` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`organizations delete-organization-organizations--org-id--delete` | â | Requires mandatory options â not testable without real data  
`organizations Delete` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`organizations get-organization-organizations--org-id--get-get` | â | Requires mandatory options â not testable without real data  
`organizations Get` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`organizations list-organizations-organizations-get-list` | â  | â Error: Malformed Bearer token  
`organizations List` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`organizations update-organization-organizations--org-id--put-update` | â | Requires mandatory options â not testable without real data  
`organizations Update` | â  | Usage: python -m enlight_cli.cli organizations [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli organizations  
`personal-access-tokens--pat- personal-access-tokens-create` | â | â Success  
`personal-access-tokens--pat- personal-access-tokens-create-create` | â  | â Error:  
`personal-access-tokens--pat- Create` | â  | Usage: python -m enlight_cli.cli personal-access-tokens--pat- [OPTIONS] COMMAND [ARGS]... Try 'python -m enl  
`personal-access-tokens--pat- personal-access-tokens-delete-create` | â | Requires mandatory options â not testable without real data  
`personal-access-tokens--pat- Delete` | â  | Usage: python -m enlight_cli.cli personal-access-tokens--pat- [OPTIONS] COMMAND [ARGS]... Try 'python -m enl  
`podshovel create` | â | Requires mandatory options â not testable without real data  
`port create` | â | Requires mandatory options â not testable without real data  
`port delete` | â | Requires mandatory options â not testable without real data  
`port get` | â | Requires mandatory options â not testable without real data  
`port list` | â  | â Error:  
`project-sdn create` | â | Requires mandatory options â not testable without real data  
`project-sdn get` | â | Requires mandatory options â not testable without real data  
`project-sdn list` | â | {  
`project-vm-deletion-configuration create` | â | Requires mandatory options â not testable without real data  
`project-vm-deletion-configuration get` | â | Requires mandatory options â not testable without real data  
`project-vm-deletion-configuration list` | â | {  
`Project` | â  | Usage: python -m enlight_cli.cli [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli --help' for help. Error: No  
`projects vms-get` | â | Requires mandatory options â not testable without real data  
`queue get` | â | Requires mandatory options â not testable without real data  
`queue list` | â | {  
`queue update` | â | Requires mandatory options â not testable without real data  
`queue-filters list` | â  | â Error: Error: filter type is required.  
`quotamanage list` | â  | â Error: error: Restapi.apicall() takes from 3 to 4 positional arguments but 5 were given  
`quotaresourceusage list` | â  | â Error: error: 'project_id' is required  
`quotas list` | â  | â Error: error: 'project_id' is required  
`quotaset list` | â | {  
`quotausage create` | â | Requires mandatory options â not testable without real data  
`quotausage list` | â  | â Error: error: 'project_id' is required  
`regions add-create` | â | Requires mandatory options â not testable without real data  
`regions create` | â | â Success  
`regions delete-create` | â | Requires mandatory options â not testable without real data  
`regions edit-create` | â | Requires mandatory options â not testable without real data  
`regions update-create` | â | Requires mandatory options â not testable without real data  
`report disklist-list` | â  | â Error: VMs are not available.  
`report vmdisk-list` | â | {  
`reports cluster-utilization-list` | â | {  
`reports disk-list` | â  | â Error: <!doctype html> Server Error (500)

# Server Error  
  
`reports insight-vm-utilization-list` | â | {  
`reports vm-uptime-list` | â  | â Error: Error: VM GUID is required.  
`reports vm-utilization-hv-list` | â | {  
`requestquota create` | â | Requires mandatory options â not testable without real data  
`requestquota delete` | â  | â Add --confirm flag to confirm the delete operation  
`requestquota list` | â | {  
`requestquota update` | â | Requires mandatory options â not testable without real data  
`requestquota update-2-update` | â | Requires mandatory options â not testable without real data  
`reservation commit-create` | â | Requires mandatory options â not testable without real data  
`reservation create` | â | Requires mandatory options â not testable without real data  
`reservation delete` | â  | â Add --confirm flag to confirm the delete operation  
`sdn assignedips-get` | â | Requires mandatory options â not testable without real data  
`sdn assignedips-list` | â  | â Error: Subnet ID is required  
`sdn assignedips-list-get` | â  | â Error: Subnet ID is required  
`sdn firewall-groups-create` | â | Requires mandatory options â not testable without real data  
`sdn firewall-groups-delete` | â | Requires mandatory options â not testable without real data  
`sdn firewall-groups-get` | â | Requires mandatory options â not testable without real data  
`sdn firewall-groups-list` | â  | â Error: POD ID is required.  
`sdn firewall-groups-update` | â | Requires mandatory options â not testable without real data  
`sdn firewall-policies-create` | â | Requires mandatory options â not testable without real data  
`sdn firewall-policies-delete` | â | Requires mandatory options â not testable without real data  
`sdn firewall-policies-get` | â | Requires mandatory options â not testable without real data  
`sdn firewall-policies-list` | â  | â Error: POD ID is required.  
`sdn firewall-policies-update` | â | Requires mandatory options â not testable without real data  
`sdn firewall-rules-create` | â | Requires mandatory options â not testable without real data  
`sdn firewall-rules-delete` | â | Requires mandatory options â not testable without real data  
`sdn firewall-rules-get` | â | Requires mandatory options â not testable without real data  
`sdn firewall-rules-list` | â  | â Error: POD ID is required.  
`sdn firewall-rules-update` | â | Requires mandatory options â not testable without real data  
`sdn ips-get` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-commit-delete` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-commit-update` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-create` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-delete` | â | Requires mandatory options â not testable without real data  
`sdn ips-reservation-update` | â | Requires mandatory options â not testable without real data  
`sdn network-create` | â | Requires mandatory options â not testable without real data  
`sdn network-delete` | â | Requires mandatory options â not testable without real data  
`sdn network-get` | â | Requires mandatory options â not testable without real data  
`sdn network-list` | â | {  
`sdn networks-allocate-create` | â | Requires mandatory options â not testable without real data  
`sdn networks-assign-create` | â | Requires mandatory options â not testable without real data  
`sdn networks-assign-update` | â | Requires mandatory options â not testable without real data  
`sdn router-ports-list` | â  | â Error: POD ID is required.  
`sdn routers-create` | â | Requires mandatory options â not testable without real data  
`sdn routers-delete` | â | Requires mandatory options â not testable without real data  
`sdn routers-get` | â | Requires mandatory options â not testable without real data  
`sdn routers-interfaces-delete` | â | Requires mandatory options â not testable without real data  
`sdn routers-interfaces-get` | â | Requires mandatory options â not testable without real data  
`sdn routers-interfaces-get-get` | â | Requires mandatory options â not testable without real data  
`sdn routers-list` | â | {  
`sdn subnet-create` | â | Requires mandatory options â not testable without real data  
`sdn subnet-delete` | â | Requires mandatory options â not testable without real data  
`sdn subnet-get` | â | Requires mandatory options â not testable without real data  
`sdn subnet-list` | â | {  
`sdn subnet-update` | â | Requires mandatory options â not testable without real data  
`securitygroups create` | â | Requires mandatory options â not testable without real data  
`securitygroups delete` | â | Requires mandatory options â not testable without real data  
`securitygroups list` | â | {  
`securitygroups update` | â | Requires mandatory options â not testable without real data  
`socketcount list` | â  | â Error: VMM ID field is required.  
`ssh-keys create` | â | Requires mandatory options â not testable without real data  
`ssh-keys delete` | â | Requires mandatory options â not testable without real data  
`ssh-keys list` | â | {  
`storage update` | â | Requires mandatory options â not testable without real data  
`storages list` | â | {  
`storagesummery list` | â | {  
`svm create` | â | Requires mandatory options â not testable without real data  
`svm delete` | â | Requires mandatory options â not testable without real data  
`svm get` | â | Requires mandatory options â not testable without real data  
`svm list` | â | {  
`svm update` | â | Requires mandatory options â not testable without real data  
`svmlist create` | â | Requires mandatory options â not testable without real data  
`svmlist delete` | â | Requires mandatory options â not testable without real data  
`svmlist get` | â | Requires mandatory options â not testable without real data  
`svmlist list` | â  | â Error: Access Denied. Invalid Token.  
`svmlist update` | â | Requires mandatory options â not testable without real data  
`system vmm-list` | â | {  
`system vms-list` | â | {  
`systemsetting create` | â | Requires mandatory options â not testable without real data  
`systemsetting get` | â | Requires mandatory options â not testable without real data  
`systemsetting list` | â | {  
`template-categories create` | â | Requires mandatory options â not testable without real data  
`template-categories delete` | â | Requires mandatory options â not testable without real data  
`template-categories get` | â | Requires mandatory options â not testable without real data  
`template-categories list` | â | {  
`template-categories update` | â | Requires mandatory options â not testable without real data  
`templates create` | â | Requires mandatory options â not testable without real data  
`templates delete` | â | Requires mandatory options â not testable without real data  
`templates get` | â | Requires mandatory options â not testable without real data  
`templates list` | â | {  
`templates metadata-list` | â  | â Error: Template id is required.  
`templates metadata-master-list` | â | {  
`templates sub-types-get` | â | Requires mandatory options â not testable without real data  
`templates sync-create` | â | Requires mandatory options â not testable without real data  
`templates sync-delete` | â  | â Add --confirm flag to confirm the delete operation  
`templates sync-destroy-2-delete` | â | Requires mandatory options â not testable without real data  
`templates sync-get` | â | Requires mandatory options â not testable without real data  
`templates sync-list` | â  | â Error: Url is required.  
`templates sync-update` | â | Requires mandatory options â not testable without real data  
`templates update` | â | Requires mandatory options â not testable without real data  
`users create-user-users-post-create` | â  | â Error: Malformed Bearer token  
`users delete-user-users--user-id--delete` | â | Requires mandatory options â not testable without real data  
`users Delete` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users get-projects-create` | â | Requires mandatory options â not testable without real data  
`users get-user-by-username-users-by-username--username--get-get` | â | Requires mandatory options â not testable without real data  
`users Get` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users get-user-users--user-id--get-get` | â | Requires mandatory options â not testable without real data  
`users Get` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users get-users-by-ids-users-batch-post-create` | â  | â Error: Malformed Bearer token  
`users Get` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users get-users-by-internal-uuids-users-batch-by-uuid-post-create` | â  | â Error: Malformed Bearer token  
`users Get` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`users list-users-users-get-list` | â  | â Error: Malformed Bearer token  
`users update-user-users--user-id--put-update` | â | Requires mandatory options â not testable without real data  
`users Update` | â  | Usage: python -m enlight_cli.cli users [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli users --help' for help  
`utilization list` | â  | â Error: {'vm_guid': ['This field is required.'], 'entity_type': ['This field is required.'], 'checks': ['This field is  
`v2 compute-data-list` | â  | â Error: Hypervisor or Template ID field is required.  
`v3 cloudservices-list` | â | {  
`v3 disks-create` | â | Requires mandatory options â not testable without real data  
`v3 disks-delete` | â  | â Add --confirm flag to confirm the delete operation  
`v3 flavors-create` | â | Requires mandatory options â not testable without real data  
`v3 flavors-delete` | â | Requires mandatory options â not testable without real data  
`v3 flavors-get` | â | Requires mandatory options â not testable without real data  
`v3 flavors-list` | â | {  
`v3 flavors-update` | â | Requires mandatory options â not testable without real data  
`v3 hsg-logs-list` | â  | â Error: HSG UUID is required.  
`v3 job-get` | â | Requires mandatory options â not testable without real data  
`v3 job-list` | â | {  
`v3 recipes-create` | â | Requires mandatory options â not testable without real data  
`v3 recipes-delete` | â | Requires mandatory options â not testable without real data  
`v3 recipes-get` | â | Requires mandatory options â not testable without real data  
`v3 recipes-list` | â | {  
`v3 recipes-update` | â | Requires mandatory options â not testable without real data  
`v3 storage-list` | â  | â Error: Missing vmm_id  
`v3 transaction-get` | â | Requires mandatory options â not testable without real data  
`v3 vif-list` | â  | â Error: Missing vmm_id  
`v3 vmactivitydata-list` | â  | â Error: VM GUID is required  
`v3 vmm-delete` | â | Requires mandatory options â not testable without real data  
`veeamsettings create` | â | Requires mandatory options â not testable without real data  
`veeamsettings list` | â | {  
`vif create` | â | Requires mandatory options â not testable without real data  
`vif delete` | â  | â Add --confirm flag to confirm the delete operation  
`vif list` | â  | â Error: VM GUID field is required.  
`vlan release-delete` | â | Requires mandatory options â not testable without real data  
`vlans create` | â | Requires mandatory options â not testable without real data  
`vlans delete` | â | Requires mandatory options â not testable without real data  
`vlans get` | â | Requires mandatory options â not testable without real data  
`vlans list` | â | {  
`vlans update` | â | Requires mandatory options â not testable without real data  
`vm encryption-update` | â | Requires mandatory options â not testable without real data  
`vm-config list` | â | {  
`vm-config update` | â | Requires mandatory options â not testable without real data  
`vm-filters list` | â  | â Error: Error: table and enum_field both are required.  
`vm-policies list` | â | {  
`vm-snapshot create` | â | Requires mandatory options â not testable without real data  
`vm-snapshot delete` | â | Requires mandatory options â not testable without real data  
`vm-snapshot get` | â | Requires mandatory options â not testable without real data  
`vm-snapshot update` | â | Requires mandatory options â not testable without real data  
`vmactivitydata list` | â  | â Error: VM GUID is required  
`vmavailability delete` | â  | â Add --confirm flag to confirm the delete operation  
`vmavailability list` | â  | â Error: ['vm_guids : This field is required.']  
`vmavailabilitygraph delete` | â  | â Add --confirm flag to confirm the delete operation  
`vmavailabilitygraph list` | â  | â Error: Access Denied. Invalid Token.  
`vmbackups get` | â | Requires mandatory options â not testable without real data  
`vmdata list` | â  | â Error: VMM ID is required  
`vmdelete delete` | â | Requires mandatory options â not testable without real data  
`vmdiskdata list` | â  | â Error: VM GUID field is required.  
`vmm create` | â | Requires mandatory options â not testable without real data  
`vmm delete` | â  | â Add --confirm flag to confirm the delete operation  
`vmm get` | â | Requires mandatory options â not testable without real data  
`vmm list` | â | {  
`vmm update` | â | Requires mandatory options â not testable without real data  
`vms actions-update` | â | Requires mandatory options â not testable without real data  
`vms actions-workflow-callback-update` | â | Requires mandatory options â not testable without real data  
`vms Update` | â  | Usage: python -m enlight_cli.cli vms [OPTIONS] COMMAND [ARGS]... Try 'python -m enlight_cli.cli vms --help' for help. E  
`vms clone-create` | â | Requires mandatory options â not testable without real data  
`vms create` | â | Requires mandatory options â not testable without real data  
`vms delete` | â | Requires mandatory options â not testable without real data  
`vms get` | â | Requires mandatory options â not testable without real data  
`vms inventory-os-list` | â | {  
`vms inventory-os-project-list` | â | {  
`vms list` | â | {  
`vms operations-update` | â | Requires mandatory options â not testable without real data  
`vms restore-update` | â | Requires mandatory options â not testable without real data  
`vms update` | â | Requires mandatory options â not testable without real data  
`vms workflow-callback-create` | â | Requires mandatory options â not testable without real data  
`vms workflow-callback-list` | â | {  
`vmsetting config-create` | â | Requires mandatory options â not testable without real data  
`vmsetting config-delete` | â | Requires mandatory options â not testable without real data  
`vmsetting config-get` | â | Requires mandatory options â not testable without real data  
`vmsetting config-list` | â | {  
`vmsetting configaction-get` | â | Requires mandatory options â not testable without real data  
`vmsetting configaction-list` | â | {  
`vmsetting configrel-get` | â | Requires mandatory options â not testable without real data  
`vmsetting configrel-list` | â | {  
`vmsummery list` | â | {  
`vmutilization create` | â | Requires mandatory options â not testable without real data  
`vmutilization list` | â  | â Error: error: 'Request' object has no attribute 'masteradmin'  
`vmvloumedetails get` | â | Requires mandatory options â not testable without real data  
  
* * *

## How to Re-runÂ¶
    
    
    cd code-generator
    python3 test_cli.py                        # all specs
    python3 test_cli.py --specs Cloud Quota    # specific specs
    python3 test_cli.py --timeout 120          # longer timeout
    python3 test_cli.py --output my-report.md  # custom output
    
