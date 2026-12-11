---
title: Ceramic AI
description: Ceramic AI is a web search service built for AI agents. Run keyword or natural-language web searches.
hidden: true
gitbook: catalog/search-web/ceramic-ai.md
---

![Ceramic AI logo](/assets/connectors/lg/ceramic-ai.png)

| | |
| --- | --- |
| **Category** | [Search and web](/connectors/catalog/search-web) |
| **Website** | [ceramic.ai](https://ceramic.ai) |
| **Authentication** | Access token |
| **Slug** | `ceramicAi` |

## Setup

Your customers enter their access token for Ceramic AI when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Ceramic AI from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Ceramic AI**.
2. Select **Connect** on the Ceramic AI card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Ceramic AI's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Search Web</td><td><code>searchWeb</code></td><td>Searches the web with Ceramic Search and returns ranked results, each with a page title, URL and a content snippet. The query should be in keyword form and contain between 1 and 50 words. Each call consumes one search credit.</td></tr></tbody></table>
