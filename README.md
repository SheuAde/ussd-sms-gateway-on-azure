# USSD / SMS Gateway endpoint on Azure and connecting it to Africa's Talking Agreegator

This project demonstrate how cloud computing can be used to improve access to agricultural sservices.
By combining Azure, Python, Fast API, Azure SQL, and Africa's Talking Agreegator.
The solution enables Farmers to access useful infornation using simple mobile phones without requiring internet connectivity.

## Architecture

![Project Architecture](./screenshorts/azure.drawio.png)

## Files

- `app.py` — HTTP routes: `/api/ussd`
- `ussd.py` — USSD menu state via the official `africastalking` SDK
- `sms.py` — inbound/outbound SMS via the official `africastalking` SDK
- `database.py` — SQl server abd database session persistence
- `.env` — includes Environment variables like place holder values and app settings
- `config.py` — connecting to environment variable to replace placeholders with saved values
- `requirements.txt` — Python dependencies requirements

## Deployment

### Create Azure Resource Group

![USSD/SMS GATEWAY RESOURCE GROUP](./screenshorts/Azure-resource-group.png)

### Create SQL database an SQL server inside the Resource Group

![SQL DB CONFIGURATION](./screenshorts/sql-database.png)

### Create Azure App Service and select a pricing plan

![Azure App Service ](./screenshorts/app-service.png)

### Deploy project to Azure App Service using vscode extension

![Azure App Service Deployment on vs code ](./screenshorts/vscode.png)

![Azure App Service ](./screenshorts/vscode-azure-deployment.png)

### Create a ussd channel and link the callback url to Azure App service url

![Azure App Service ](./screenshorts/AfricasTalking-callback-url.png)

## Testing Project on Africa's Talking Simulator Sandbox

### Africa's Talking Simulator Sandbox (inputting the ussd code)

![Azure App Service ](./screenshorts/AfricasTalking-Sandbox-Simulator.png)

### Africa's Talking Simulator Sandbox: getting reply from the app

Reply from Azure after dailing the the ussd code
![Azure App Service ](./screenshorts/AfricasTalking-Sandbox-Simulator-reply-from-server.png)

### Africa's Talking Simulator Sandbox: other interface on the app

![Azure App Service ](./screenshorts/AfricasTalking-Sandbox-Simulator-server-reply.png)
![Azure App Service ](./screenshorts/AfricasTalking-Sandbox-Simulator-other-interface-reply.png)
