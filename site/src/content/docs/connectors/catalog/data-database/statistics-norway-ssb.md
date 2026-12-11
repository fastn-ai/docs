---
title: Statistics Norway (SSB)
description: Statistics Norway publishes Norway's official statistics. Search tables, read table data and codelists, and work with saved queries.
hidden: true
gitbook: catalog/data-database/statistics-norway-ssb.md
---

![Statistics Norway (SSB) logo](/assets/connectors/lg/statistics-norway-ssb.png)

| | |
| --- | --- |
| **Category** | [Data and databases](/connectors/catalog/data-database) |
| **Website** | [ssb.no](https://ssb.no) |
| **Authentication** | No sign-in needed |
| **Slug** | `statisticsNorwaySsb` |

## Setup

Statistics Norway (SSB) needs no sign-in, so there is nothing to set up. Add it and use its actions.

## Connect in Fastn

Your customers connect Statistics Norway (SSB) from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Statistics Norway (SSB)**.
2. Select **Connect** on the Statistics Norway (SSB) card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Statistics Norway (SSB) needs no credentials. Select **Connect** in the dialog that opens.

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Statistics Norway (SSB)'s actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Saved Query</td><td><code>createSavedQuery</code></td><td>Create Saved Query. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Get API Configuration</td><td><code>getApiConfig</code></td><td>Get API Configuration. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Get Codelist</td><td><code>getCodelist</code></td><td>Get Codelist. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Get Saved Query</td><td><code>getSavedQuery</code></td><td>Get Saved Query. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Get Saved Query Data</td><td><code>getSavedQueryData</code></td><td>Get Saved Query Data. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Get Saved Query Selection</td><td><code>getSavedQuerySelection</code></td><td>Get Saved Query Selection. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Get Table</td><td><code>getTable</code></td><td>Get Table. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Get Table Data (Default Selection)</td><td><code>getTableDataDefault</code></td><td>Get Table Data (Default Selection). Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Get Table Default Selection</td><td><code>getTableDefaultSelection</code></td><td>Get Table Default Selection. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Get Table Metadata</td><td><code>getTableMetadata</code></td><td>Get Table Metadata. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr></tbody></table>

<details>

<summary>View 2 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Query Table Data</td><td><code>queryTableData</code></td><td>Get data from a table for an explicit selection of variables and values Returns JSON-stat 2.0 by default. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr><tr><td>Search Tables</td><td><code>searchTables</code></td><td>Search Tables. Docs: https://www.ssb.no/en/api/pxwebapi</td></tr></tbody></table>

</details>
