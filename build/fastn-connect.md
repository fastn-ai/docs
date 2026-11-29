---
description: Fastn Connect, formerly the Unified Context Layer (UCL), is Fastn's MCP gateway. It gives AI agents each customer's connected apps as tools.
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

# Fastn Connect: the unified context layer (UCL)

## What is a unified context layer?

A unified context layer (UCL) sits between AI agents and the apps they act in. Fastn Connect is Fastn's unified context layer, run as an MCP gateway. It gives an AI agent the apps a customer has connected, such as Slack, Jira or HubSpot, as tools it can call. Each call runs with that customer's own account, is checked against your policies, and is logged.

Earlier docs called it simply the **Unified Context Layer (UCL)**. The product is the same, and those pages now point here.

| Address | Who connects |
| --- | --- |
| `https://mcp.fastn.dev/<your-org>` | Your AI agents |
| A one-time [customer MCP URL](../embed/embedding/customer-mcp-url.md) | A customer's own AI client, such as Claude or Cursor, connected as that customer |

## Why do SaaS products need a unified context layer?

The Model Context Protocol (MCP) standardizes how an AI agent describes a tool call. It does not run the call for you. To act in real apps, an agent in your product still needs:

* **A connection per customer.** Each customer uses a different mix of apps. One sends reminders through Slack, another through Microsoft Teams, a third through Gmail.
* **The right account for every call.** A call for one customer must use that customer's credentials, never another customer's.
* **Sign-in and token refresh** for every app.
* **A record of what the agent did**, so you can answer for it.

Without a gateway, you build and run that layer yourself, for every app and every customer. Fastn Connect is that layer: the agent sends the call, and Fastn picks the customer's connection, signs in to the app, runs the action and returns the result.

### An example

You add task reminders to your product, and an AI agent sends them:

1. A user asks the agent to remind their team about a task.
2. The agent calls Fastn Connect as that customer.
3. Fastn uses the messaging app that customer connected (Slack for one customer, Microsoft Teams for another) and sends the message.
4. The agent reports back to the user.

Your agent has one tool to call. You write no per-app or per-customer code.

## How it relates to MCP and the Fastn MCP server

| | MCP on its own | Fastn Connect |
| --- | --- | --- |
| **What it is** | An open protocol for how AI agents call tools | A hosted MCP gateway that runs the calls |
| **Hosting** | You host and run the servers | Fastn hosts it |
| **Customers** | Not covered by the protocol | Each customer's calls use only that customer's connections |
| **App sign-in** | You build it per app | Fastn holds each connection's credentials, encrypted |
| **Apps** | One server per app you build or install | Every app in the [connector catalog](../catalog/README.md), plus connectors you create |
| **Audit** | You build it | Every call is logged |

Fastn Connect is not the **Fastn MCP server**. You connect your own AI tool to the [Fastn MCP server](mcp-gateway/README.md) to build and manage integrations in your Fastn workspace. Your AI agents connect to Fastn Connect to act in your customers' apps. See [Which MCP do I need?](../getting-started/architecture.md#which-mcp-do-i-need)

## What's next

* [Customer MCP URL](../embed/embedding/customer-mcp-url.md): connect a customer's AI client as that customer.
* [Customers and isolation](../tutorials/developer/understanding-tenancy.md): how Fastn keeps each customer's connections apart.
* [Connect Cursor to Notion](../how-to/notion-from-cursor.md): try your own connected apps from an AI tool.
