---
title: AbstractAPI Email Reputation
description: AbstractAPI Email Reputation checks an email address. Get its deliverability, quality score, risk and known data breaches.
hidden: true
gitbook: catalog/search-web/abstract-api-email-reputation.md
---

![AbstractAPI Email Reputation logo](/assets/connectors/lg/abstract-api-email-reputation.png)

| | |
| --- | --- |
| **Category** | [Search and web](/connectors/catalog/search-web) |
| **Website** | [abstractapi.com](https://abstractapi.com) |
| **Authentication** | API key |
| **Slug** | `abstractApiEmailReputation` |

## Setup

Your customers enter their API key for AbstractAPI Email Reputation when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect AbstractAPI Email Reputation from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **AbstractAPI Email Reputation**.
2. Select **Connect** on the AbstractAPI Email Reputation card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use AbstractAPI Email Reputation's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Check Email Reputation</td><td><code>checkEmailReputation</code></td><td>Validates and enriches an email address, returning deliverability status, MX/SMTP checks, a quality score, sender and domain details, risk status, and any known data breaches associated with the address.</td></tr></tbody></table>
