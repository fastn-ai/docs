---
title: AbstractAPI Phone Intelligence
description: AbstractAPI Phone Intelligence validates a phone number. Get its format, carrier, line type, location and risk signals.
hidden: true
gitbook: catalog/search-web/abstract-api-phone-intelligence.md
---

![AbstractAPI Phone Intelligence logo](/assets/connectors/lg/abstract-api-phone-intelligence.png)

| | |
| --- | --- |
| **Category** | [Search and web](/connectors/catalog/search-web) |
| **Website** | [abstractapi.com](https://abstractapi.com) |
| **Authentication** | API key |
| **Slug** | `abstractApiPhoneIntelligence` |

## Setup

Your customers enter their API key for AbstractAPI Phone Intelligence when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect AbstractAPI Phone Intelligence from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **AbstractAPI Phone Intelligence**.
2. Select **Connect** on the AbstractAPI Phone Intelligence card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use AbstractAPI Phone Intelligence's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Validate Phone Number</td><td><code>validatePhoneNumber</code></td><td>Validates and enriches a phone number, returning its formatting, carrier and line type, geographic location, SMS messaging address, registration name, risk level, and any known data breaches associated with it.</td></tr></tbody></table>
