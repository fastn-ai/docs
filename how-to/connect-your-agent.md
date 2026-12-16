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

You set this up once. Every customer uses the same URL, and the headers on each request say which customer and user the agent is acting for.

{% hint style="info" %}
This server manages integrations. It has no tools that act inside a customer's apps, such as creating a HubSpot contact. For those, use [Fastn Connect](../build/fastn-connect.md). To compare the MCP servers, see [Which MCP do I need?](../getting-started/architecture.md#which-mcp-do-i-need)
{% endhint %}

## Before you start

Before you connect your agent, ensure:

* You have the **Owner** or **Admin** role in Fastn, to create an API key with full access.
* Your agent runs on a backend that can keep a secret, and can send custom headers to an MCP server over Streamable HTTP.
* The customer is [registered in Fastn](../embed/embedding/integration-flow.md), and you know [which id to send for them](../tutorials/developer/finding-your-org-identifier.md).
* Your widget has at least one integration for customers to set up. See [Widget builder](../embed/widget-builder/README.md).
* Node.js 20 or newer is installed, to run the sample in step 4.

## Connect your agent

1. Create an API key for your agent.

   1.1. Go to **Embed → API keys** ([Open in Fastn](https://app.fastn.dev/api-keys)) and click **Create key**.

   1.2. In **Mode**, select **Live**, or **Test** while you develop. Test keys act on real data. See [API keys](../manage/api-keys.md).

   1.3. In **Permissions**, select **Admin**. In **Customers it can reach**, leave **Every customer** selected.

   1.4. Tick **Verify caller identity (HMAC)**, and click **Create key**.

   **You should see:** a dialog with the API key and the identity secret. Both are shown only once.

2. Store both values on your backend, for example as `FASTN_API_KEY` and `FASTN_IDENTITY_SECRET`.

   {% hint style="warning" %}
   This key has full access to your Fastn account. Keep the key and the secret out of your frontend, your agent's prompts, and anything else the model can read.
   {% endhint %}

3. Check the connection by asking the server for its tools. Replace the two ids with your own:

   ```bash
   ORG_ID="northwind"    # your id for the customer
   USER_ID="user_42"     # your id for the person using the agent
   HMAC=$(printf '%s\n%s' "$ORG_ID" "$USER_ID" | openssl dgst -sha256 -hmac "$FASTN_IDENTITY_SECRET" -hex | sed 's/^.* //')

   curl -X POST https://mcp.fastn.dev/fastn-workspace/widget \
     -H "Authorization: Bearer $FASTN_API_KEY" \
     -H "x-org-id: $ORG_ID" \
     -H "x-user-id: $USER_ID" \
     -H "x-identity-hmac: $HMAC" \
     -H "Content-Type: application/json" \
     -H "Accept: application/json, text/event-stream" \
     -H "User-Agent: my-agent/1.0" \
     -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
   ```

   With a Test key, also send `x-fastn-test-mode: true`.

   `x-identity-hmac` proves that your backend chose this customer and user. To learn how it works, see [Verify caller identity](../manage/identity-verification.md).

   **You should see:** a list of 19 tools, including `listWidgets` and `openWidget`.

4. Connect your agent's MCP client to the same URL, with the same headers.

   This sample uses the MCP TypeScript SDK. Install it with `npm install @modelcontextprotocol/sdk`, and save the code as `agent-tools.mjs`:

   ```javascript
   import crypto from "node:crypto";
   import { Client } from "@modelcontextprotocol/sdk/client/index.js";
   import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

   // Take both ids from your signed-in session, never from the model or the chat.
   export async function connectToFastn({ orgId, userId }) {
     const apiKey = process.env.FASTN_API_KEY;
     const hmac = crypto
       .createHmac("sha256", process.env.FASTN_IDENTITY_SECRET)
       .update(`${orgId}\n${userId}`)
       .digest("hex");

     const headers = {
       Authorization: `Bearer ${apiKey}`,
       "x-org-id": orgId,
       "x-user-id": userId,
       "x-identity-hmac": hmac,
       "User-Agent": "my-agent/1.0",
     };
     if (apiKey.startsWith("fsk_test_")) headers["x-fastn-test-mode"] = "true";

     const client = new Client({ name: "my-agent", version: "1.0.0" });
     await client.connect(
       new StreamableHTTPClientTransport(
         new URL("https://mcp.fastn.dev/fastn-workspace/widget"),
         { requestInit: { headers } },
       ),
     );
     return client;
   }

   const client = await connectToFastn({ orgId: "northwind", userId: "user_42" });
   const { tools } = await client.listTools();
   console.log(tools.map((tool) => tool.name));
   await client.close();
   ```

   Open a separate client for each customer and user, because the headers fix who the agent acts for. With another MCP SDK, set the same headers on its HTTP transport.

   **You should see:** the same tool names as in step 3.

5. Pass the tools to your agent, and ask it *Which integrations can I set up?*

   **You should see:** the agent call `listWidgets` and answer with the integrations in your widget.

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
| `400` *Name the customer in x-org-id (and the user in x-user-id).* | Send both headers on every request, not only the first. |
| `401` *Send your fastn API key as Authorization: Bearer fsk_…* | Send the API key in `Authorization`. Other tokens, such as embed tokens, don't work here. |
| `401` *Invalid API key* | Check that the key was copied in full and hasn't been revoked or expired. |
| `405` *method not allowed* | Send a `POST` request. This URL doesn't open in a browser. |

## See also

* [Customer MCP URL](../embed/embedding/customer-mcp-url.md): let customers connect their own AI client, such as Claude, instead of your agent.
* [Verify caller identity](../manage/identity-verification.md): compute the hash, and rotate the secret.
* [API keys](../manage/api-keys.md): every key option.
