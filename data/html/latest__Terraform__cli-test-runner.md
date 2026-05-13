---
source_url: "https://docs.enlightcloud.com/latest/Terraform/cli-test-runner/"
title: "CLI Test Runner â Usage GuideÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:38.859752+00:00"
---

# CLI Test Runner â Usage GuideÂ¶

`test_cli.py` is an automated test script that discovers every command in every generated CLI, runs each one against the live eNlight API, classifies the result, and writes a Markdown report.

* * *

## PrerequisitesÂ¶

Requirement | Notes  
---|---  
Python >= 3.8 | Same Python used to run the generated CLIs  
`pyyaml` | `pip install pyyaml`  
Generated CLIs | Run `make generate` first so `generated/<Spec>/cli/` exists  
Network access | Must be able to reach the eNlight cluster (set URLs via env vars â see below)  
  
* * *

## LocationÂ¶
    
    
    code-generator/
    âââ test_cli.py          â the test runner
    âââ docs/
        âââ cli-test-report.md   â report output (auto-generated)
    

* * *

## Running the TestsÂ¶

### Test all specs (default)Â¶
    
    
    cd code-generator
    python3 test_cli.py
    

### Test specific specs onlyÂ¶
    
    
    python3 test_cli.py --specs Cloud Quota
    python3 test_cli.py --specs Network Alerts IAM
    

### Custom request timeoutÂ¶
    
    
    python3 test_cli.py --timeout 60     # seconds per command (default: 30)
    python3 test_cli.py --timeout 120    # for slow API endpoints
    

### Custom report output pathÂ¶
    
    
    python3 test_cli.py --output /tmp/my-report.md
    

### Skip additional command groupsÂ¶

By default, the `config` group is always skipped (it modifies local config, not the API). To skip additional groups:
    
    
    python3 test_cli.py --skip-groups config debug internal
    

### Combining optionsÂ¶
    
    
    python3 test_cli.py --specs Cloud Network --timeout 60 --output reports/cloud-network.md
    

* * *

## Available SpecsÂ¶

API URLs are read from environment variables. Set them before running:
    
    
    export ENLIGHT_CLOUD_URL=http://<cloud-host>:<port>
    export ENLIGHT_QUOTA_URL=http://<quota-host>:<port>
    export ENLIGHT_NETWORK_URL=http://<network-host>:<port>
    export ENLIGHT_ALERTS_URL=http://<alerts-host>:<port>
    export ENLIGHT_IAM_URL=http://<iam-host>:<port>
    export ENLIGHT_IDENTITY_SERVICE_URL=http://<identity-service-host>:<port>
    export ENLIGHT_PAT=<your-bearer-token>
    

Spec name | Env var  
---|---  
`Cloud` | `ENLIGHT_CLOUD_URL`  
`Quota` | `ENLIGHT_QUOTA_URL`  
`Network` | `ENLIGHT_NETWORK_URL`  
`Alerts` | `ENLIGHT_ALERTS_URL`  
`IAM` | `ENLIGHT_IAM_URL`  
`Identity_Service` | `ENLIGHT_IDENTITY_SERVICE_URL`  
  
* * *

## How It WorksÂ¶

  1. **Config** â writes `~/.enlight/config.yaml` with the correct API URL and PAT token for each spec before running its commands.
  2. **Discovery** â runs `enlight --help` to get all command groups, then `enlight <group> --help` to get subcommands.
  3. **Execution** â runs each command with `--format json`. For commands that don't accept `--format` (create/update/delete), retries without it.
  4. **Classification** â classifies each result into one of five statuses (see below).
  5. **Report** â writes a Markdown report with a summary table and per-spec detail tables.



* * *

## Result Status CodesÂ¶

Icon | Status | Meaning  
---|---|---  
â | **PASS** | Command ran and API returned success data  
â  | **ENV** | CLI reached the API but got a data/config error â not a CLI bug  
â± | **TIMEOUT** | API did not respond within the configured timeout  
â | **FAIL** | CLI crashed or produced a Python/Click error before reaching the API  
â | **SKIP** | Command requires mandatory options (e.g. `--vm-guid`) â cannot test without real data  
  
**Priority order** : SKIP > FAIL > TIMEOUT > PASS > ENV

### What each status means for actionÂ¶

  * **PASS** â working correctly, no action needed
  * **ENV** â CLI is fine; the API returned an error (missing config, no data, server error) â investigate the API or environment
  * **TIMEOUT** â API endpoint unresponsive; check if the service is running on the cluster
  * **FAIL** â genuine CLI bug; investigate the error shown in the Notes column
  * **SKIP** â expected; these commands need `--vm-guid`, `--id`, etc. â test manually with real values



* * *

## Reading the ReportÂ¶

The report (`docs/cli-test-report.md`) has two sections:

### Summary tableÂ¶
    
    
    | Spec  | URL                           | Total | Tested | â Pass | â  Env/Data | â± Timeout | â CLI Fail | â Skip |
    

  * **Total** â all commands discovered
  * **Tested** â commands that were actually run (Total minus Skip)
  * **â Pass** â confirmed working against the live API
  * **â Env/Data** â reached API, got an error response
  * **â± Timeout** â API unreachable or too slow
  * **â CLI Fail** â CLI-level crash (should be 0)
  * **â Skip** â skipped because required args not available



### Per-spec detail tablesÂ¶

Each spec section lists every command with its status icon and a short note from the CLI output.

### CLI Failures blockÂ¶

If any **â FAIL** results exist, a dedicated section at the bottom collects them for easy triage.

* * *

## AuthenticationÂ¶

The script uses a hardcoded PAT (Personal Access Token) defined at the top of `test_cli.py`:
    
    
    PAT = os.environ.get("ENLIGHT_PAT", "")  # set ENLIGHT_PAT env var
    

To use a different token, edit the `PAT` constant in `test_cli.py` before running.

* * *

## TroubleshootingÂ¶

Problem | Cause | Fix  
---|---|---  
`Directory not found: generated/Cloud/cli` | CLI not generated yet | Run `make generate` or `python3 generate.py` first  
All commands show â± TIMEOUT | Cannot reach the API host | Verify `ENLIGHT_*_URL` env vars point to the correct hosts  
All commands show â FAIL | Python import error in generated CLI | Check `generated/<Spec>/cli/` with `python3 -m enlight_cli.cli --help`  
`Unknown specs: ['Foo']` | Invalid spec name passed to `--specs` | Use exact names: `Cloud Quota Network Alerts IAM Identity_Service`  
Report not written | Output directory does not exist | The script creates it automatically; check write permissions  
  
* * *

## See AlsoÂ¶

  * [CLI Tool Guide](https://docs.enlightcloud.com/latest/Terraform/cli-test-runner/02-cli-tool.md) â how to use the generated CLI manually
  * [CLI Test Report](https://docs.enlightcloud.com/latest/Terraform/cli-test-report/) â latest auto-generated test results


