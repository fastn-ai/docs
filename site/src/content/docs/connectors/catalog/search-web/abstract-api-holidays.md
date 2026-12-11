---
title: AbstractAPI Holidays
description: AbstractAPI Holidays lists public and religious holidays for over 200 countries. Get the holidays for a country on a given date.
hidden: true
gitbook: catalog/search-web/abstract-api-holidays.md
---

![AbstractAPI Holidays logo](/assets/connectors/lg/abstract-api-holidays.png)

| | |
| --- | --- |
| **Category** | [Search and web](/connectors/catalog/search-web) |
| **Website** | [abstractapi.com](https://abstractapi.com) |
| **Authentication** | API key |
| **Slug** | `abstractApiHolidays` |

## Setup

Your customers enter their API key for AbstractAPI Holidays when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect AbstractAPI Holidays from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **AbstractAPI Holidays**.
2. Select **Connect** on the AbstractAPI Holidays card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use AbstractAPI Holidays's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Get Holidays</td><td><code>getHolidays</code></td><td>Returns the public, religious, and observance holidays for a country on a given date. The free plan only accepts a single exact day (country, year, month, and day all supplied together) - a year-only or month-only query</td></tr></tbody></table>
