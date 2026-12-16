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

* You have the **Owner** or **Admin** role in Fastn, to create an API key with full access.
* Your agent runs on a backend that can keep a secret, and can send custom headers to an MCP server over Streamable HTTP.
* The customer is [registered in Fastn](../embed/embedding/integration-flow.md), and you know [which id to send for them](../tutorials/developer/finding-your-org-identifier.md).
* Your widget has at least one integration for customers to set up. See [Widget builder](../embed/widget-builder/README.md).

## Connect your agent

1. Create an API key. Go to **Embed → API keys** ([Open in Fastn](https://app.fastn.dev/api-keys)), click **Create key**, and set:

   * **Mode:** **Live**, or **Test** while you develop. Test keys act on real data. See [API keys](../manage/api-keys.md).
   * **Permissions:** **Admin**.
   * **Customers it can reach:** **Every customer**.

   **You should see:** your new key. It's shown only once, so store it on your backend, for example as `FASTN_API_KEY`.

   {% hint style="warning" %}
   This key has full access to your Fastn account. Keep it out of your frontend, your agent's prompts, and anything else the model can read.
   {% endhint %}

2. Check the connection by asking the server for its tools. Replace `<your-customer-id>` with your id for the customer:

   ```bash
   # x-user-id: optional
   # x-identity-hmac: optional, recommended
   curl -X POST https://mcp.fastn.dev/fastn-workspace/widget \
     -H "Authorization: Bearer $FASTN_API_KEY" \
     -H "x-org-id: <your-customer-id>" \
     -H "x-user-id: <user-id>" \
     -H "x-identity-hmac: <identityHash(orgId, userId)>" \
     -H "Content-Type: application/json" \
     -H "Accept: application/json, text/event-stream" \
     -H "User-Agent: my-agent/1.0" \
     -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
   ```

   Delete the lines for any optional header you don't use. To learn when to send each one, see [Optional headers](#optional-headers).

   With a Test key, also send `x-fastn-test-mode: true`.

   **You should see:** a list of 19 tools, including `listWidgets` and `openWidget`.

3. In your agent's MCP client, add a Streamable HTTP server with the same URL, the `Authorization` and `x-org-id` headers, and any optional headers you use. Then ask your agent *Which integrations can I set up?*

   Set `x-org-id` from your signed-in session, never from the model or the chat, and open a separate connection for each customer.

   **You should see:** the agent call `listWidgets` and answer with the integrations in your widget.

## Optional headers

| Header | When to send it |
| --- | --- |
| `x-user-id` | To say which person at the customer the agent is acting for. Use the same id you use for them in the widget, and open a separate connection for each person. |
| `x-identity-hmac` | Recommended in production. It proves that your backend chose this customer and user. It's required if the key's identity verification is set to **Enforce**. |

To turn on signing and compute the hash with `identityHash`, see [Verify caller identity](../manage/identity-verification.md).

## Let customers connect their apps

Your agent can't sign in to an app for a customer. The person does that themselves:

1. The agent calls `openWidget` for the integration.
2. In Claude and ChatGPT, the integration's card opens in the chat. In any other agent, the tool returns a link, so have your agent show it to the person.
3. The person clicks **Connect** and signs in to the app.

   **You should see:** the new connection when the agent calls `listConnections`.

## What your agent can do

The agent gets 19 tools. They all act on the one customer named in the headers.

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
| `405` *method not allowed* | Send a `POST` request. This URL doesn't open in a browser. |

## See also

* [Customer MCP URL](../embed/embedding/customer-mcp-url.md): let customers connect their own AI client, such as Claude, instead of your agent.
* [Verify caller identity](../manage/identity-verification.md): compute the hash, and rotate the secret.
* [API keys](../manage/api-keys.md): every key option.
