---
source_url: "https://docs.enlightcloud.com/latest/how_to/ForecastSetup/"
title: "Enable Predictive AnalysisÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:56.927238+00:00"
---

# Enable Predictive AnalysisÂ¶

## **Get Started in 5 Minutes**Â¶

Choose your deployment method and follow the steps below.

## **Option 1: Local Development (Fastest)**Â¶

### **Step 1: Setup Configuration**Â¶
    
    
    # 1. Copy environment template
    cp .env.example .env
    
    # 2. Edit .env with your actual secrets
    nano .env
    # Fill in: INFLUXDB_TOKEN, MINIO_ACCESS_KEY, MINIO_SECRET_KEY
    
    # 3. Copy config templates
    cp fetch_data_pipeline/configs/*.example fetch_data_pipeline/configs/
    rename .example '' fetch_data_pipeline/configs/*.example
    
    cp vm_forecasting_pipeline/config/*.example vm_forecasting_pipeline/config/
    rename .example '' vm_forecasting_pipeline/config/*.example
    
    cp forecast_to_influx_pipeline/config/*.example forecast_to_influx_pipeline/config/
    rename .example '' forecast_to_influx_pipeline/config/*.example
    
    # 4. Load environment variables
    export $(grep -v '^#' .env | xargs)
    

### **Step 2: Run Pipelines**Â¶
    
    
    # Pipeline 1: Fetch data from InfluxDB to MinIO
    cd fetch_data_pipeline
    python run_pipeline.py
    
    # Pipeline 2: Generate forecasts
    cd ../vm_forecasting_pipeline
    python run_forecast.py
    
    # Pipeline 3: Sync forecasts back to InfluxDB
    cd ../forecast_to_influx_pipeline
    python run_forecast_sync.py
    

## **Option 2: Docker Compose (Recommended)**Â¶

### **Step 1: Setup Configuration**Â¶
    
    
    # 1. Copy environment template
    cp .env.example .env
    
    # 2. Edit .env with your actual secrets
    nano .env
    # Fill in: INFLUXDB_TOKEN, MINIO_ACCESS_KEY, MINIO_SECRET_KEY
    
    # 3. Copy config templates (same as Option 1 above)
    

### **Step 2: Deploy**Â¶
    
    
    # Build images
    docker-compose build
    
    # Start all services
    docker-compose up -d
    
    # View logs
    docker-compose logs -f
    
    # Check status
    docker-compose ps
    

### **Step 3: Manage**Â¶
    
    
    # Stop services
    docker-compose down
    
    # Restart a service
    docker-compose restart fetch-data-pipeline
    
    # View logs for specific service
    docker-compose logs -f vm-forecasting-pipeline
    

## **Option 3: Kubernetes (Production)**Â¶

### **Step 1: Create Namespace**Â¶
    
    
    kubectl create namespace forecast-service
    

### **Step 2: Create Secrets**Â¶
    
    
    # InfluxDB secret
    kubectl create secret generic influxdb-secret \
      --from-literal=token='YOUR_INFLUXDB_TOKEN' \
      --namespace=forecast-service
    
    # MinIO secret
    kubectl create secret generic minio-secret \
      --from-literal=access_key='YOUR_MINIO_ACCESS_KEY' \
      --from-literal=secret_key='YOUR_MINIO_SECRET_KEY' \
      --namespace=forecast-service
    
    # RabbitMQ secret
    kubectl create secret generic rabbitmq-secret \
      --from-literal=password='YOUR_RABBITMQ_PASSWORD' \
      --namespace=forecast-service
    

### **Step 3: Apply Configuration**Â¶
    
    
    # Environment ConfigMap
    kubectl apply -f k8s-yamls/forecast-env-configmap.yaml
    
    # Pipeline ConfigMaps
    kubectl apply -f k8s-yamls/fetch-data-pipeline-cm0-configmap.yaml
    kubectl apply -f k8s-yamls/vm-forecasting-pipeline-configmap.yaml
    kubectl apply -f k8s-yamls/forecast-to-influx-pipeline-configmap.yaml
    

### **Step 4: Deploy Services**Â¶
    
    
    # Deploy all pipelines
    kubectl apply -f k8s-yamls/fetch-data-pipeline.yaml
    kubectl apply -f k8s-yamls/vm-forecasting-pipeline.yaml
    kubectl apply -f k8s-yamls/forecast-to-influx-pipeline.yaml
    

### **Step 5: Verify**Â¶
    
    
    # Check pod status
    kubectl get pods -n forecast-service
    
    # View logs
    kubectl logs -f -n forecast-service <pod-name>
    
    # Check events
    kubectl get events -n forecast-service --sort-by='.lastTimestamp'
    

## **Required Secrets**Â¶

You **MUST** provide these secrets in your `.env` file or K8s secrets:

Secret | Where to Get It | Example  
---|---|---  
`INFLUXDB_TOKEN` | InfluxDB UI â Data â API Tokens | `bP-SQi1J1t9ZBN...`  
`MINIO_ACCESS_KEY` | MinIO/S3 Console â Access Keys | `7KWWG0m2MCakeTRE3GDj`  
`MINIO_SECRET_KEY` | MinIO/S3 Console â Access Keys | `h4vjSnOGrbIi34DBZ...`  
`RABBITMQ_PASSWORD` | RabbitMQ Admin Console | `guest` (default)  
  
## **Environment Variables (Optional Overrides)**Â¶

These have sensible defaults but can be overridden:
    
    
    # InfluxDB
    INFLUXDB_URL=http://172.16.22.61:30191    # Default: http://localhost:8086
    INFLUXDB_ORG=enlight360                   # Default: enlight360
    INFLUXDB_BUCKET=monitoring-bucket         # Default: monitoring-bucket
    
    # MinIO
    MINIO_ENDPOINT=adc-ecos.enlightcloud.com  # Default: adc-ecos.enlightcloud.com
    MINIO_SECURE=true                         # Default: true
    MINIO_BUCKET=6189-enlight-ai-datalake     # Default: 6189-enlight-ai-datalake
    MINIO_PREFIX=influxdb/monitoring-data     # Default: influxdb/monitoring-data
    
    # RabbitMQ
    RABBITMQ_HOST=172.16.22.61                # Default: 172.16.22.61
    RABBITMQ_PORT=31023                       # Default: 31023
    RABBITMQ_USER=guest                       # Default: guest
    RABBITMQ_QUEUE_NAME=vm_config_sync        # Default: vm_config_sync
    
    # Development
    DEV_MODE=false                            # Default: false (set true for verbose logs)
    

## **Verification Checklist**Â¶

After deployment, verify:
    
    
    # For Local/Docker
    # 1. Check logs for "Successfully connected to InfluxDB"
    # 2. Check logs for "Successfully connected to MinIO"
    # 3. Verify data files in MinIO bucket
    # 4. Check forecast data in InfluxDB
    
    # For Kubernetes
    kubectl get pods -n forecast-service                                    # All pods Running
    kubectl logs -n forecast-service <pod-name> | grep "Success"            # Connection success
    kubectl exec -n forecast-service <pod-name> -- env | grep INFLUXDB      # Env vars set
    

## **Common Issues**Â¶

### **Issue:`ModuleNotFoundError: No module named 'pika'`**Â¶
    
    
    # Solution: Rebuild Docker images
    docker-compose build --no-cache
    

### **Issue: "Permission denied" on MinIO**Â¶
    
    
    # Solution: Check MinIO credentials
    echo $MINIO_ACCESS_KEY  # Should show your key
    echo $MINIO_SECRET_KEY  # Should show your secret
    

### **Issue: "Connection refused" to InfluxDB**Â¶
    
    
    # Solution: Verify InfluxDB URL is accessible
    curl $INFLUXDB_URL/health
    

### **Issue: Environment variables not loading**Â¶
    
    
    # For local: Re-export variables
    export $(grep -v '^#' .env | xargs)
    
    # For Docker: Restart containers
    docker-compose down && docker-compose up -d
    
    # For K8s: Restart pods
    kubectl rollout restart deployment/<deployment-name> -n forecast-service
    

## **Documentation**Â¶

  * **Full Deployment Guide:** [DEPLOYMENT_GUIDE.md](https://docs.enlightcloud.com/latest/how_to/ForecastSetup/DEPLOYMENT_GUIDE.md)
  * **Migration Summary:** [CONFIGURATION_MIGRATION_SUMMARY.md](https://docs.enlightcloud.com/latest/how_to/ForecastSetup/CONFIGURATION_MIGRATION_SUMMARY.md)
  * **Security Guide:** [CONFIG_SECURITY_GUIDE.md](https://docs.enlightcloud.com/latest/how_to/ForecastSetup/CONFIG_SECURITY_GUIDE.md)
  * **K8s Cleanup:** [K8S_CLEANUP_RECOMMENDATIONS.md](https://docs.enlightcloud.com/latest/how_to/ForecastSetup/K8S_CLEANUP_RECOMMENDATIONS.md)



* * *

## **What Each Pipeline Does**Â¶

Pipeline | Description  
---|---  
**fetch-data-pipeline** | Fetches VM metrics from InfluxDB and stores raw data in MinIO for processing  
**vm-forecasting-pipeline** | Reads data from MinIO, trains ML models, generates 15-day forecasts, and saves results to MinIO  
**forecast-to-influx-pipeline** | Reads forecasts from MinIO, writes forecast data back to InfluxDB, and converts timestamps to IST timezone  
  
* * *

## **Security Reminders**Â¶

| Rule  
---|---  
â | **NEVER** commit `.env` file to git  
â | **NEVER** commit actual config YAML files (only `.example` files)  
â  | **ALWAYS** use `.env.example` as template  
â  | **ALWAYS** store secrets in K8s Secrets for production  
â  | **ALWAYS** verify `.gitignore` is working  
      
    
    # Verify nothing sensitive is staged
    git status
    git diff --cached
    

## **Pro Tips**Â¶

**1\. Use DEV_MODE for debugging**
    
    
    export DEV_MODE=true
    # Enables verbose logging for IST conversion
    

**2\. Test config before deploying**
    
    
    # Verify env vars are set
    env | grep -E "INFLUXDB|MINIO"
    

**3\. Monitor logs in real-time**
    
    
    # Docker
    docker-compose logs -f --tail=100
    
    # Kubernetes
    kubectl logs -f -n forecast-service <pod-name> --tail=100
    

**4\. Quick config updates in K8s**
    
    
    # Edit ConfigMap directly
    kubectl edit configmap forecast-env-config -n forecast-service
    
    # Restart to apply changes
    kubectl rollout restart deployment/<deployment-name> -n forecast-service
    

## **Emergency Rollback**Â¶

If something goes wrong:
    
    
    # Docker
    docker-compose down
    # Fix .env or config files
    docker-compose up -d
    
    # Kubernetes
    kubectl rollout undo deployment/<deployment-name> -n forecast-service
    kubectl get pods -n forecast-service  # Check status
    
