---
description: What the widget MCP server is, and how to choose which tools it gives your product's AI agent to manage each customer's integrations.
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: false
  pagination:
    visible: true
---

# Widget MCP server

The widget MCP server lets the AI agent in your product manage one customer's integrations for them, the same things the customer does in your [widget](../embed/README.md). Your customers can then ask your agent to connect an app, turn on an integration, change its settings or check why a run failed.

It is a different server from the one you build with:

| MCP server | URL | Who uses it |
| --- | --- | --- |
| [Fastn MCP server](mcp-gateway/README.md) | `https://mcp.fastn.dev/fastn-workspace` | You and your team, to build integrations from your AI tool |
| Widget MCP server | `https://mcp.fastn.dev/fastn-workspace/widget` | Your product's AI agent, acting for one customer at a time |

The widget MCP server can't build connectors, workflows or widgets, can't act inside a customer's apps (for example, create a HubSpot contact), and can't reach any other customer. To act inside a customer's apps, use [Fastn Connect](fastn-connect.md).

**Embed → MCP server → Your customers' widget** · [Open in Fastn](https://app.fastn.dev/mcp-server?tab=widget)

<figure><img src="../.gitbook/assets/screens/mcp-server-widget.png" alt="The MCP server page on the Your customers' widget tab: what the agent can and cannot do, and the URL https://mcp.fastn.dev/fastn-workspace/widget with a Copy button"><figcaption>The <strong>Your customers' widget</strong> tab of the <strong>MCP server</strong> page.</figcaption></figure>

To connect your agent (API key, headers and code), see [Connect your AI agent to the widget MCP server](../how-to/connect-your-agent.md). This page covers which tools your agent gets.

## Before you start

* You have the **Developer** role or above in Fastn, to open **Embed → MCP server**.
* Your widget has at least one integration. See [Widget builder](../embed/widget-builder/README.md).

## Turn on tools for your agent

The tools act on a customer's connections (their signed-in accounts), installations (their setup of each integration) and configuration (the settings each installation runs with). See [Core concepts](../getting-started/concepts.md#the-building-blocks) for what each one is.

By default, your agent can see the customer's integrations, setups and connected accounts, and show the customer the widget to connect an app, set up an integration and change its settings. Everything else is off until you turn it on.

1. Open the tab.

   Go to **Embed → MCP server** and click **Your customers' widget**. Scroll to **Agent tools**.

   **You should see:** four groups of tools, each with a count such as **0 of 4** and a switch.

2. Choose the tools.

   Turn on a whole group with its switch, or click the arrow next to the group's name and select single tools.

   | Group | Lets your agent | Tools |
   | --- | --- | --- |
   | **Change without the widget** | Turn integrations on and off, change their settings and remove accounts, without showing the widget | `createInstallation`, `updateInstallationFormValues`, `deleteInstallation`, `deleteConnections` |
   | **Runs** | See what the customer's integrations ran, and why a run failed | `listWorkflowExecutions`, `getWorkflowExecution` |
   | **Per-record settings** | Read and change settings kept as a list of rows, such as one per mapping | `listConfigEntries`, `getConfigEntry`, `createConfigEntry`, `updateConfigEntry`, `getConfigFieldOptions` |
   | **Details** | Read one integration, setup or connected account in full | `getWidget`, `getInstallation`, `getConnection` |

   `deleteInstallation` and `deleteConnections` remove a customer's setup or connection. If you turn them on, see [what your agent can do](../how-to/connect-your-agent.md#what-your-agent-can-do).

3. Click **Save**.

   **You should see:** the count next to each group shows the tools you turned on, for example **2 of 2**. Connected agents get the new tools within 10 minutes.

<figure><img src="../.gitbook/assets/screens/widget-mcp-agent-tools.png" alt="Agent tools: Change without the widget 0 of 4, Runs switched on with List runs and Get a run selected (2 of 2), Per-record settings 0 of 5, Details 0 of 3, and the Save and Reset to defaults buttons"><figcaption>The <strong>Runs</strong> group turned on, before <strong>Save</strong>.</figcaption></figure>

To go back to the default tools, click **Reset to defaults**.

Turn on only what your agent needs. With the defaults, your agent shows the customer the widget for every change, so the customer sees and confirms it.

## What's next

* [Connect your AI agent to the widget MCP server](../how-to/connect-your-agent.md): create the API key and send the headers.
* [Customer MCP URL](../embed/embedding/customer-mcp-url.md): let a customer connect their own AI client, such as Claude, instead of your agent.
