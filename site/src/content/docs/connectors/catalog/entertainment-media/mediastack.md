---
title: Mediastack
description: Mediastack provides live and historical news from thousands of sources worldwide. Get live and past news and search news sources.
hidden: true
gitbook: catalog/entertainment-media/mediastack.md
---

![Mediastack logo](/assets/connectors/lg/mediastack.png)

| | |
| --- | --- |
| **Category** | [Entertainment and media](/connectors/catalog/entertainment-media) |
| **Website** | [mediastack.com](https://mediastack.com) |
| **Authentication** | API key |
| **Slug** | `mediastack` |

## Setup

Your customers enter their API key for Mediastack when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Mediastack from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Mediastack**.
2. Select **Connect** on the Mediastack card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Mediastack's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Get Historical News</td><td><code>getHistoricalNews</code></td><td>Returns past news articles for a specific historical date or date range, optionally filtered by source, category, country, language, or keyword. Historical lookups are documented as a Standard-plan feature; on the connected Free-plan account this call was live-verified to succeed.</td></tr><tr><td>Get Live News</td><td><code>getLiveNews</code></td><td>Returns the most recent real-time news articles from Mediastack's worldwide sources, optionally filtered by source, category, country, language, or keyword. Free-plan accounts receive live news with a 30-minute publication delay.</td></tr><tr><td>Search News Sources</td><td><code>searchNewsSources</code></td><td>Searches Mediastack's directory of supported news sources by keyword, optionally filtered by country, language, or category. Returns source metadata including the source code used to filter live and historical news requests.</td></tr></tbody></table>
