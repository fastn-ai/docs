---
title: Fathom MCP
description: Fathom is an AI meeting notetaker. Read meetings, teams and team members, and fetch recording summaries and transcripts.
hidden: true
gitbook: catalog/communication/fathom-mcp.md
---

![Fathom MCP logo](/assets/connectors/lg/fathom-mcp.png)

| | |
| --- | --- |
| **Category** | [Communication](/connectors/catalog/communication) |
| **Website** | [fathom.video](https://fathom.video) |
| **Authentication** | OAuth 2.0 |
| **Slug** | `fathomMcp` |

## Setup

Your customers sign in to Fathom MCP through Fastn's own OAuth app, so nothing needs setting up first. To show your own app on the consent screen instead, add your OAuth app on the connector's **Auth** tab under **Manage providers**.

## Connect in Fastn

Your customers connect Fathom MCP from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Fathom MCP**.
2. Select **Connect** on the Fathom MCP card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Keep the **Default** auth provider, or choose your own OAuth app if you added one. Pick the **Scopes** you need, select **Authorize**, then sign in to Fathom MCP and approve access in the window that opens.

   ![The Connect Salesforce dialog for OAuth 2.0 with the Default auth provider, an optional account name, the Scopes selector and an Authorize button](/assets/connector-guides/fastn/connect-oauth.png "A connect form for OAuth 2.0. Salesforce is shown here.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Fathom MCP's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).
