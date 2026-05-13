---
source_url: "https://docs.enlightcloud.com/latest/how_to/ForecastServiceDeploymentGuide/"
title: "Install Predictive Analysis PluginÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:58.173124+00:00"
---

# Install Predictive Analysis PluginÂ¶

## **Overview**Â¶

This guide covers deploying the predictive service using environment variables for all configuration values across three deployment methods:

  * **Local Development** â Direct Python execution
  * **Docker Compose** â Containerized local deployment
  * **Kubernetes** â Production cluster deployment



All configuration values (URLs, organizations, buckets, endpoints, etc.) are dynamic and managed through environment variables.

## **Configuration Architecture**Â¶

### **Environment Variables**Â¶

All pipelines use the following environment variables:

#### **InfluxDB Configuration**Â¶

Variable | Description | Default  
---|---|---  
`INFLUXDB_URL` | InfluxDB server URL | `http://localhost:8086`  
`INFLUXDB_ORG` | Organization name | `enlight360`  
`INFLUXDB_BUCKET` | Bucket name | `monitoring-bucket`  
`INFLUXDB_TOKEN` | Authentication token **(Required â Secret)** | â  
  
#### **MinIO Configuration**Â¶

Variable | Description | Default  
---|---|---  
`MINIO_ENDPOINT` | MinIO server endpoint | `adc-ecos.enlightcloud.com`  
`MINIO_ACCESS_KEY` | Access key **(Required â Secret)** | â  
`MINIO_SECRET_KEY` | Secret key **(Required â Secret)** | â  
`MINIO_SECURE` | Use TLS | `true`  
`MINIO_BUCKET` | Bucket name | `6189-enlight-ai-datalake`  
`MINIO_BASE_PATH` | Base path for data | `influxdb/monitoring-data`  
`MINIO_PREFIX` | Data prefix | `influxdb/monitoring-data`  
  
#### **RabbitMQ Configuration**Â¶

Variable | Description | Default  
---|---|---  
`RABBITMQ_HOST` | RabbitMQ server host | `172.16.22.61`  
`RABBITMQ_PORT` | RabbitMQ server port | `31023`  
`RABBITMQ_USER` | RabbitMQ username | `guest`  
`RABBITMQ_PASSWORD` | RabbitMQ password **(Secret)** | `guest`  
`RABBITMQ_QUEUE_NAME` | Queue name for VM sync | `vm_config_sync`  
  
#### **Optional Configuration**Â¶

Variable | Description | Default  
---|---|---  
`DEV_MODE` | Enable verbose logging | `false`  
`PYTHONUNBUFFERED` | Python output buffering | `1`  
  
## **Method 1: Local Development**Â¶

### **Setup**Â¶

**1\. Copy environment template**
    
    
    cp .env.example .env
    

**2\. Edit`.env` file with your actual values**
    
    
    # InfluxDB Configuration
    INFLUXDB_URL=http://172.16.22.61:30191
    INFLUXDB_ORG=enlight360
    INFLUXDB_BUCKET=monitoring-bucket
    INFLUXDB_TOKEN=your_actual_influxdb_token_here
    
    # MinIO Configuration
    MINIO_ENDPOINT=adc-ecos.enlightcloud.com
    MINIO_ACCESS_KEY=your_actual_access_key
    MINIO_SECRET_KEY=your_actual_secret_key
    MINIO_SECURE=true
    MINIO_BUCKET=6189-enlight-ai-datalake
    MINIO_PREFIX=influxdb/monitoring-data
    
    # RabbitMQ Configuration
    RABBITMQ_HOST=172.16.22.61
    RABBITMQ_PORT=31023
    RABBITMQ_USER=guest
    RABBITMQ_PASSWORD=guest
    
    # Development mode (optional)
    DEV_MODE=true
    

**3\. Copy config templates**
    
    
    # Fetch data pipeline
    cp fetch_data_pipeline/configs/influxdb.yaml.example fetch_data_pipeline/configs/influxdb.yaml
    cp fetch_data_pipeline/configs/minio.yaml.example fetch_data_pipeline/configs/minio.yaml
    cp fetch_data_pipeline/configs/rabbitmq.yaml.example fetch_data_pipeline/configs/rabbitmq.yaml
    cp fetch_data_pipeline/configs/pipeline.yaml.example fetch_data_pipeline/configs/pipeline.yaml
    cp fetch_data_pipeline/configs/vm_source.yaml.example fetch_data_pipeline/configs/vm_source.yaml
    
    # VM forecasting pipeline
    cp vm_forecasting_pipeline/config/minio.yaml.example vm_forecasting_pipeline/config/minio.yaml
    cp vm_forecasting_pipeline/config/pipeline.yaml.example vm_forecasting_pipeline/config/pipeline.yaml
    
    # Forecast to influx pipeline
    cp forecast_to_influx_pipeline/config/influxdb.yaml.example forecast_to_influx_pipeline/config/influxdb.yaml
    cp forecast_to_influx_pipeline/config/minio.yaml.example forecast_to_influx_pipeline/config/minio.yaml
    

**4\. Load environment variables**
    
    
    # Option 1: Source the .env file
    export $(grep -v '^#' .env | xargs)
    
    # Option 2: Use python-dotenv (automatic if installed)
    pip install python-dotenv
    

**5\. Run pipelines**
    
    
    # Pipeline 1: Fetch data
    cd fetch_data_pipeline
    python run_pipeline.py
    
    # Pipeline 2: Generate forecasts
    cd vm_forecasting_pipeline
    python run_forecast.py
    
    # Pipeline 3: Sync to InfluxDB
    cd forecast_to_influx_pipeline
    python run_forecast_sync.py
    

### **Notes**Â¶

  * Config YAML files automatically substitute `${VAR}` placeholders with environment variable values.
  * Supports default values using the syntax: `${VAR:-default_value}`
  * Secrets are **never** committed to git (protected by `.gitignore`).



## **Method 2: Docker Compose**Â¶

### **Setup**Â¶

**1\. Create`.env` file** (same as Method 1)
    
    
    cp .env.example .env
    # Edit with your actual values
    

**2\. Copy config templates** (same as Method 1)
    
    
    # Run the same cp commands from Method 1 above
    

**3\. Build and run**
    
    
    # Build images (first time or after code changes)
    docker-compose build
    
    # Start all services
    docker-compose up -d
    
    # View logs
    docker-compose logs -f
    
    # Stop services
    docker-compose down
    

### **Environment Variables**Â¶

Docker Compose automatically loads the `.env` file and passes variables to containers. The `docker-compose.yml` file includes all necessary environment variables for each pipeline.

### **Troubleshooting**Â¶
    
    
    # Rebuild without cache
    docker-compose build --no-cache
    
    # Remove old containers and restart
    docker-compose down
    docker-compose up -d
    
    # Check container status
    docker-compose ps
    
    # Access container shell
    docker-compose exec fetch-data-pipeline /bin/bash
    

## **Method 3: Kubernetes**Â¶

### **Prerequisites**Â¶

  * Kubernetes cluster with `kubectl` configured
  * Namespace `forecast-service` created:


    
    
    kubectl create namespace forecast-service
    

### **Setup**Â¶

#### **Step 1: Create Secrets**Â¶

**Option A: From command line (recommended)**
    
    
    kubectl create secret generic influxdb-secret \
      --from-literal=token='your_influxdb_token' \
      --namespace=forecast-service
    
    kubectl create secret generic minio-secret \
      --from-literal=access_key='your_minio_access_key' \
      --from-literal=secret_key='your_minio_secret_key' \
      --namespace=forecast-service
    
    kubectl create secret generic rabbitmq-secret \
      --from-literal=password='your_rabbitmq_password' \
      --namespace=forecast-service
    

**Option B: From YAML file**
    
    
    # Copy template
    cp k8s-yamls/secrets-template.yaml k8s-yamls/secrets.yaml
    
    # Edit secrets.yaml with base64-encoded values
    # Encode: echo -n 'your_secret' | base64
    nano k8s-yamls/secrets.yaml
    
    # Apply secrets
    kubectl apply -f k8s-yamls/secrets.yaml
    
    # Delete the file immediately (security)
    rm k8s-yamls/secrets.yaml
    

#### **Step 2: Apply ConfigMaps**Â¶
    
    
    # Environment configuration (non-sensitive values)
    kubectl apply -f k8s-yamls/forecast-env-configmap.yaml
    
    # Pipeline-specific configs
    kubectl apply -f k8s-yamls/fetch-data-pipeline-cm0-configmap.yaml
    kubectl apply -f k8s-yamls/vm-forecasting-pipeline-configmap.yaml
    kubectl apply -f k8s-yamls/forecast-to-influx-pipeline-configmap.yaml
    

#### **Step 3: Deploy Pipelines**Â¶
    
    
    kubectl apply -f k8s-yamls/fetch-data-pipeline.yaml
    kubectl apply -f k8s-yamls/vm-forecasting-pipeline.yaml
    kubectl apply -f k8s-yamls/forecast-to-influx-pipeline.yaml
    

#### **Step 4: Verify Deployment**Â¶
    
    
    # Check pods status
    kubectl get pods -n forecast-service
    
    # View logs
    kubectl logs -f -n forecast-service <pod-name>
    
    # Check environment variables
    kubectl exec -n forecast-service <pod-name> -- env | grep -E "INFLUXDB|MINIO"
    
    # Describe pod (useful for troubleshooting)
    kubectl describe pod -n forecast-service <pod-name>
    

### **Updating Configuration**Â¶

**Update Non-Sensitive Values**
    
    
    # Edit ConfigMap
    kubectl edit configmap forecast-env-config -n forecast-service
    
    # Or apply updated YAML
    kubectl apply -f k8s-yamls/forecast-env-configmap.yaml
    
    # Restart pods to pick up changes
    kubectl rollout restart deployment/fetch-data-pipeline -n forecast-service
    kubectl rollout restart deployment/vm-forecasting-pipeline -n forecast-service
    kubectl rollout restart deployment/forecast-to-influx-pipeline -n forecast-service
    

**Update Secrets**
    
    
    # Delete old secret
    kubectl delete secret influxdb-secret -n forecast-service
    
    # Create new secret
    kubectl create secret generic influxdb-secret \
      --from-literal=token='new_token' \
      --namespace=forecast-service
    
    # Restart pods
    kubectl rollout restart deployment/forecast-to-influx-pipeline -n forecast-service
    

### **Troubleshooting**Â¶
    
    
    # Check secret values (base64 encoded)
    kubectl get secret influxdb-secret -n forecast-service -o yaml
    
    # Decode secret
    kubectl get secret influxdb-secret -n forecast-service -o jsonpath='{.data.token}' | base64 -d
    
    # Check ConfigMap
    kubectl get configmap forecast-env-config -n forecast-service -o yaml
    
    # View events
    kubectl get events -n forecast-service --sort-by='.lastTimestamp'
    
    # Access pod shell
    kubectl exec -it -n forecast-service <pod-name> -- /bin/bash
    

## **Security Best Practices**Â¶

| Rule  
---|---  
â  | Use `.env` file for local development (already in `.gitignore`)  
â  | Use Kubernetes Secrets for sensitive data in production  
â  | Rotate secrets regularly  
â  | Use `.example` files as templates (committed to git)  
â  | Verify `.gitignore` excludes actual config files  
â  | Use environment-specific values (dev/staging/prod)  
â | Commit `.env` files to git  
â | Commit actual config YAML files (only `.example` files)  
â | Hardcode secrets in ConfigMaps  
â | Share secrets via chat or email  
â | Use production secrets in development  
â | Leave `secrets.yaml` file on disk after applying to K8s  
  
## **Configuration Files Reference**Â¶

### **Directory Structure**Â¶
    
    
    forecast-service/
    âââ .env.example                                    # Environment variables template
    âââ .gitignore                                      # Excludes secrets and config files
    âââ docker-compose.yml                              # Docker deployment with env vars
    â
    âââ fetch_data_pipeline/
    â   âââ configs/
    â       âââ influxdb.yaml.example                   # Template (in git)
    â       âââ minio.yaml.example                      # Template (in git)
    â       âââ pipeline.yaml.example                   # Template (in git)
    â       âââ vm_source.yaml.example                  # Template (in git)
    â       âââ influxdb.yaml                           # Actual config (gitignored)
    â       âââ minio.yaml                              # Actual config (gitignored)
    â       âââ pipeline.yaml                           # Actual config (gitignored)
    â       âââ vm_source.yaml                          # Actual config (gitignored)
    â
    âââ vm_forecasting_pipeline/
    â   âââ config/
    â       âââ minio.yaml.example                      # Template (in git)
    â       âââ pipeline.yaml.example                   # Template (in git)
    â       âââ minio.yaml                              # Actual config (gitignored)
    â       âââ pipeline.yaml                           # Actual config (gitignored)
    â
    âââ forecast_to_influx_pipeline/
    â   âââ config/
    â       âââ influxdb.yaml.example                   # Template (in git)
    â       âââ minio.yaml.example                      # Template (in git)
    â       âââ influxdb.yaml                           # Actual config (gitignored)
    â       âââ minio.yaml                              # Actual config (gitignored)
    â
    âââ k8s-yamls/
        âââ forecast-env-configmap.yaml                 # Non-sensitive env vars
        âââ secrets-template.yaml                       # Secret template (in git)
        âââ fetch-data-pipeline-cm0-configmap.yaml      # Pipeline config
        âââ vm-forecasting-pipeline-configmap.yaml      # Pipeline config
        âââ forecast-to-influx-pipeline-configmap.yaml  # Pipeline config
        âââ fetch-data-pipeline.yaml                    # Deployment
        âââ vm-forecasting-pipeline.yaml                # Deployment
        âââ forecast-to-influx-pipeline.yaml            # Deployment
    

### **What's in Git vs Gitignored**Â¶

**Committed to Git:** \- `*.example` files (templates without secrets) \- `secrets-template.yaml` (template only) \- `docker-compose.yml` (with env var references) \- Deployment YAML files (reference ConfigMaps/Secrets) \- `.gitignore` (protects secrets)

**Gitignored (NOT in git):** \- `.env` (local environment variables) \- All `*.yaml` config files in pipeline config directories \- `logs/`, `data/`, `models/` directories \- Any file with actual secrets

## **Verification Checklist**Â¶

After deployment, verify:

  * [ ] All pods are running: `kubectl get pods -n forecast-service`
  * [ ] Environment variables are set correctly in containers
  * [ ] No secrets are hardcoded in ConfigMaps
  * [ ] Actual config files are gitignored
  * [ ] `.env` file is gitignored
  * [ ] Logs show successful connections to InfluxDB and MinIO
  * [ ] Data is being fetched and processed correctly



## **Common Issues**Â¶

**Issue: Config values not substituted** Ensure environment variables are exported before running Python scripts or verify they're passed to containers.

**Issue: Permission denied on MinIO** Verify `MINIO_ACCESS_KEY` and `MINIO_SECRET_KEY` are correct and have proper permissions.

**Issue: InfluxDB connection refused** Check `INFLUXDB_URL` is accessible from your environment and `INFLUXDB_TOKEN` has write permissions.

**Issue: Kubernetes pod`CrashLoopBackOff`**
    
    
    # Check logs
    kubectl logs -n forecast-service <pod-name>
    
    # Verify secrets exist
    kubectl get secrets -n forecast-service
    
    # Verify ConfigMaps
    kubectl get configmaps -n forecast-service
    
    #  Check environment variables in pod
    kubectl exec -n forecast-service <pod-name> -- env
    

## **Support**Â¶

For issues or questions:

  1. Check logs for error messages
  2. Verify environment variables are set correctly
  3. Ensure secrets are properly configured
  4. Review this deployment guide


