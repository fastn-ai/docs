---
title: Lovable
description: Add Fastn to Lovable as a custom MCP server, sign in, and use your Fastn tools from Lovable's chat.
gitbook: build/mcp-gateway/lovable.md
---

In Lovable, Fastn is a chat connector. It gives Lovable's chat your Fastn tools while you build. It attaches to you and your chats, not to the app you publish.

:::note
**Before you start:** custom MCP servers work on every Lovable plan. On Business and Enterprise, a workspace admin can turn them off; if **MCP server** is grayed out, ask your admin. The connection is yours alone: each teammate adds Fastn for themselves.
:::

## Add Fastn

<div class="gb-stepper">

<div class="gb-step">

#### Add a custom MCP server

In Lovable, open **Connectors** in the sidebar. Click **Add custom** at the top right and choose **MCP server**.

</div>

<div class="gb-step">

#### Enter Fastn's URL

Enter **Server name** `fastn` and **Server URL** `https://mcp.fastn.dev/fastn-workspace`. If your workspace shows a **Connection** list, keep **Direct connection**. Leave **Authentication** on **OAuth (default)**, with no client ID or secret, and click **Add & authorize**.

![Lovable's Add MCP server form with Server name fastn, Server URL https://mcp.fastn.dev/fastn-workspace, Authentication set to OAuth (default) with Bearer token or API key and No authentication as the other options, and Cancel and Add and authorize buttons](/assets/mcp-lovable-add-server.webp "Keep OAuth. Fastn signs you in, so no token is needed.")

</div>

<div class="gb-step">

#### Pick the workspace

Fastn opens in a popup. Sign in if asked. If you belong to more than one Fastn org, pick the workspace Lovable works in and click **Connect**.

![Fastn's page titled Which workspace should Lovable (api.lovable.dev) use?, with The org selected in Fastn chosen, a list of orgs and a Connect button](/assets/mcp-lovable-choose-workspace.webp "The org selected in Fastn follows whichever org you have open in the Fastn dashboard; picking a named org pins Lovable to it.")

The popup closes and Lovable shows *MCP server added successfully*, with Fastn marked **Connected** and its tools listed.

![Lovable's Fastn connector page showing Fastn Connected and Chat, an Always allow all tools from this connection toggle, and Manage my agent's permissions listing Fastn tools such as fastnPlatform__cancelWorkflowPromotion, fastnPlatform__createAction and fastnPlatform__createAlert](/assets/mcp-lovable-connected.webp "Set per-tool approvals here, or turn on Always allow all tools from this connection.")

</div>

</div>

## Use it

Start a chat or open a project and ask for the outcome in one sentence. To check the connection first, ask *Using the Fastn connector, who am I in Fastn?* Lovable answers with the org you picked when signing in.

![Lovable's chat answering Using the Fastn connector, who am I in Fastn? with Checked your identity in Fastn and a list of name, email, role, organization, environment and plan](/assets/mcp-lovable-answer.webp "Read-only Fastn tools run straight away. Lovable asks before any tool that changes something.")

From here Lovable works through the same steps as every AI tool: see [Build from your AI tool](/build/building-from-your-ai-agent).

## Troubleshooting

* **Nothing happens after Add & authorize.** Your browser blocked the sign-in popup. Allow popups for lovable.dev and click **Add & authorize** again.
* **Lovable doesn't use Fastn.** Name it in your message, for example *Using the Fastn connector, …*.
* **Lovable works on the wrong org.** Open Fastn under **Connectors**, click **Disconnect Fastn**, add it again, and pick the workspace when you sign in.
