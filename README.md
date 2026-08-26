# USSD / SMS Gateway endpoint on Azure and connecting it to Africa's Talking Agreegator

This project demonstrate how cloud computing can be used to improve access to agricultural sservices.
By combining Azure, Python, Fast API, Azure SQL, and Africa's Talking Agreegator.
The solution enables Farmers to access useful infornation using simple mobile phones without requiring internet connectivity.

## Architecture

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

![SQL DB CONFIGURATION](<img src="./screenshorts/sql-database.png" alt="SQL DB CONFIGURATION" style="width:60%; height:auto;">)

### Create Azure App Service and select a pricing plan

![ ](<img src="./screenshorts/app-service.png" alt="Azure App Service" style="width:60%; height:auto;">)

### Deploy project to Azure App Service using vscode extension

### Create a ussd channel and link the callback url to Azure App service url

## Testing Project on Africa's Talking Simulator Sandbox

### Africa's Talking Simulator Sandbox (inputting the ussd code)

### Africa's Talking Simulator Sandbox

### Africa's Talking Simulator Sandbox
