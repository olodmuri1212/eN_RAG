---
source_url: "https://docs.enlightcloud.com/latest/how_to/Keycloak/"
title: "Keycloak Login IntegrationÂ¶"
breadcrumbs: ""
scraped_at: "2026-05-06T08:57:55.732857+00:00"
---

# Keycloak Login IntegrationÂ¶

## **Keycloak Configuration**Â¶

### **Realm Setup**Â¶

  * Create or select a Realm
  * Configure:
  * Realm name
  * Login settings (email / username)
  * Token settings (access token lifespan, refresh token lifespan)



### **Create Client for Enlight 360Â°**Â¶

Go to: `Clients â Create Client`

Configure:

Parameter | Value  
---|---  
**Client Type** | OpenID Connect  
**Client ID** | enlight360  
**Root URL** | `https://{your-ip-or-domain}/iam`  
**Valid Redirect URIs** | `https://{your-ip-or-domain}/iam/auth/keycloak/callback`  
**Web Origins** | `https://{your-ip-or-domain}` or `*`  
  
Enable the following:

  * Client Authentication
  * Standard Flow
  * Direct Access Grants
  * Standard Token Exchange
  * OAuth 2.0 Device Authorization Grant



Save and copy:

  * Client ID
  * Client Secret



## **IAM Backend Configuration**Â¶

In the IAM Laravel deployment file (`iam-laravel-app.yml`), configure the following environment variables:

Variable | Value  
---|---  
`ENABLE_LOGIN_WITH_KEYCLOAK` | `true`  
`KEYCLOAK_BASE_URL` | Keycloak setup URL  
`KEYCLOAK_REALM` | Realm name  
`KEYCLOAK_CLIENT_ID` | Client ID  
`KEYCLOAK_CLIENT_SECRET` | Client Secret  
`KEYCLOAK_REDIRECT_URI` | `https://{your-ip-or-domain}/iam/auth/keycloak/callback`  
  
**Example:**
    
    
    env:
      - name: ENABLE_LOGIN_WITH_KEYCLOAK
        value: "true"
      - name: KEYCLOAK_BASE_URL
        value: "your-keycloak-url"
      - name: KEYCLOAK_REALM
        value: "your-realm"
      - name: KEYCLOAK_CLIENT_ID
        value: "your-client-id"
      - name: KEYCLOAK_CLIENT_SECRET
        value: "your-client-secret"
      - name: KEYCLOAK_REDIRECT_URI
        value: "https://{your-ip-or-domain}/iam/auth/keycloak/callback"
    

After updating the deployment file, reapply:
    
    
    kubectl replace -f laravel/iam-laravel-app.yml
    

After successful deployment, the **Login using ESDS** button will appear on the Enlight360 login page.

## **Login Flow**Â¶

  1. Click **Login using ESDS**.
  2. You will be redirected to the Keycloak login page.
  3. After successful authentication, you will be redirected to the Enlight360 dashboard.



### **Important Notes**Â¶

  * The user must exist in both Keycloak and Enlight360 with the same username or email.
  * The user must have at least one project with required module access in Enlight360.
  * The Enlight360 user account must be in **active** state.


