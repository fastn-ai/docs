---
description: Connect the AI agent in your product to the widget MCP server, so it can set up and manage integrations for each customer.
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

# Connect your AI agent to the widget MCP server

## Overview

This guide explains how to connect your own AI agent to the Fastn widget MCP server.

Use it when your product has an AI agent and you want customers to set up and manage their integrations by chatting with it. The agent can do what a customer does in the [widget](../embed/README.md): connect an app, turn on an integration, change its settings, and check its runs.

You set this up once. Every customer uses the same URL, and a header on each request says which customer the agent is acting for.

{% hint style="info" %}
This server manages integrations. It has no tools that act inside a customer's apps, such as creating a HubSpot contact. For those, use [Fastn Connect](../build/fastn-connect.md). To compare the MCP servers, see [Which MCP do I need?](../getting-started/architecture.md#which-mcp-do-i-need)
{% endhint %}

## Before you start

Before you connect your agent, ensure:

* You have the **Owner**, **Admin**, **Maintainer**, **Developer** or **Embed** role in Fastn, to create an API key with the **Embed backend** preset. An Embed member makes Test keys only; a Live key needs a Maintainer, Admin or Owner.
* Your agent runs on a backend that can keep a secret, and can send custom headers to an MCP server over Streamable HTTP.
* The customer is [registered in Fastn](../embed/embedding/integration-flow.md), and you know [which id to send for them](../tutorials/developer/finding-your-org-identifier.md).
* Your widget has at least one integration for customers to set up. See [Widget builder](../embed/widget-builder/README.md).

## Connect your agent

1. Create an API key.

   Go to **Embed → API keys** ([Open in Fastn](https://app.fastn.dev/api-keys)) and click **Create key**. Set **Permissions** to **Embed backend** and **Customers it can reach** to **Every customer**. This preset gives the key **Connectors: read**, **Connections: read** and **Customers: create**, which is all the agent needs.

   **You should see:** your new key. Copy it now, because it's shown only once.

   {% hint style="warning" %}
   This key can act for every customer you have. Keep it on your backend, and never give it to the model.
   {% endhint %}

2. Connect your agent.

   In your agent's MCP client, add the server with this URL and these headers. As a curl request, it looks like this:

   ```bash
   curl -X POST https://mcp.fastn.dev/fastn-workspace/widget \
     -H "Authorization: Bearer <your-api-key>" \
     -H "x-org-id: <your-customer-id>" \
     -H "x-user-id: <user-id>" \
     -H "x-identity-hmac: <identityHash(orgId, userId)>" \
     -H "Content-Type: application/json" \
     -H "Accept: application/json, text/event-stream" \
     -H "User-Agent: my-agent/1.0" \
     -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
   ```

   `x-user-id` and `x-identity-hmac` are optional, but `x-identity-hmac` is recommended. See [Optional headers](#optional-headers).

## Optional headers

| Header | When to send it |
| --- | --- |
| `x-user-id` | To say which person at the customer the agent is acting for. Use the same id you use for them in the widget, and open a separate connection for each person. |
| `x-identity-hmac` | Recommended in production. It proves that your backend chose this customer and user. It's required if the key's identity verification is set to **Enforce**. |
| `x-fastn-test-mode: true` | Required if you use a Test key. Test keys act on real data. See [API keys](../manage/api-keys.md). |

To turn on signing and compute the hash with `identityHash`, see [Verify caller identity](../manage/identity-verification.md).

## Let customers connect their apps

Your agent can't sign in to an app for a customer. The person does that themselves:

1. The agent calls `openWidget` for the integration.
2. In Claude and ChatGPT, the integration's card opens in the chat. In any other agent, the tool returns a link, so have your agent show it to the person.
3. The person clicks **Connect** and signs in to the app.

   **You should see:** the new connection when the agent calls `listConnections`.

## What your agent can do

The server has 19 tools. Some are off until you turn them on: see [Widget MCP server](../build/widget-mcp-server.md#turn-on-tools-for-your-agent). They all act on the one customer named in `x-org-id`. Use a separate connection for each customer, and set `x-org-id` from your signed-in session, not from the chat.

| To | Tools |
| --- | --- |
| Find and set up integrations | `listWidgets`, `getWidget`, `createInstallation`, `listInstallations`, `getInstallation`, `updateInstallationFormValues`, `deleteInstallation` |
| Manage connections | `listConnections`, `getConnection`, `deleteConnections` |
| Change per-record settings | `listConfigEntries`, `getConfigEntry`, `createConfigEntry`, `updateConfigEntry`, `getConfigFieldOptions` |
| Check runs | `listWorkflowExecutions`, `getWorkflowExecution` |
| Show Fastn's screens | `openWidget` (connect, turn on, and manage an integration), `openInstallationSettings` (the settings of one integration the customer has set up) |

{% hint style="warning" %}
`deleteConnections` and `deleteInstallation` remove a customer's connection or integration setup. Have your agent ask the person to confirm before it calls either one.
{% endhint %}

## If the connection fails

| Response | What to do |
| --- | --- |
| `400` *Name the customer in x-org-id (and the user in x-user-id).* | Send `x-org-id` on every request, not only the first. `x-user-id` is optional. |
| `401` *Send your fastn API key as Authorization: Bearer fsk_…* | Send the API key in `Authorization`. Other tokens, such as embed tokens, don't work here. |
| `401` *Invalid API key* | Check that the key was copied in full and hasn't been revoked or expired. |
| `403` | The key is missing a permission the agent needs. Create it with the **Embed backend** preset, which has **Connectors: read**, **Connections: read** and **Customers: create**. |
| `405` *method not allowed* | Send a `POST` request. This URL doesn't open in a browser. |

## See also

* [Customer MCP URL](../embed/embedding/customer-mcp-url.md): let customers connect their own AI client, such as Claude, instead of your agent.
* [Verify caller identity](../manage/identity-verification.md): compute the hash, and rotate the secret.
* [API keys](../manage/api-keys.md): every key option.
