---
title: Google Pay & Wallet Developer
description: Google Pay and Wallet Developer helps businesses build Google Pay and Google Wallet integrations. Use its tools to work with your Google Pay and Wallet setup.
hidden: true
gitbook: catalog/finance-payments/google-pay-wallet-developer.md
---

![Google Pay & Wallet Developer logo](/assets/connectors/lg/google-pay-wallet-developer.png)

| | |
| --- | --- |
| **Category** | [Finance and payments](/connectors/catalog/finance-payments) |
| **Website** | [paydeveloper.googleapis.com](https://paydeveloper.googleapis.com) |
| **Authentication** | OAuth 2.0 |
| **Slug** | `googlePayWalletDeveloper` |

## Setup

Your customers sign in to Google Pay & Wallet Developer through Fastn's own OAuth app, so nothing needs setting up first. To show your own app on the consent screen instead, add your OAuth app on the connector's **Auth** tab under **Manage providers**.

## Connect in Fastn

Your customers connect Google Pay & Wallet Developer from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Google Pay & Wallet Developer**.
2. Select **Connect** on the Google Pay & Wallet Developer card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Keep the **Default** auth provider, or choose your own OAuth app if you added one. Pick the **Scopes** you need, select **Authorize**, then sign in to Google Pay & Wallet Developer and approve access in the window that opens.

   ![The Connect Salesforce dialog for OAuth 2.0 with the Default auth provider, an optional account name, the Scopes selector and an Authorize button](/assets/connector-guides/fastn/connect-oauth.png "A connect form for OAuth 2.0. Salesforce is shown here.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Google Pay & Wallet Developer's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).
