---
description: Connect your AI tool to the Fastn MCP server to build and manage integrations from a chat.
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

# Fastn MCP server

Everything you build in Fastn (connectors, actions, workflows) can be used from an AI client over the Model Context Protocol. The client sees your Fastn workflows and the Fastn platform tools, and reaches your connectors' actions through those platform tools, with the same customer scoping and the same permission model as everything else. Your AI tool can also build new integrations for you, right in the chat: see [Build from your AI tool](../building-from-your-ai-agent.md).

{% hint style="info" %}
**Which MCP do I need?** To build and manage integrations from Claude, Cursor, or another AI tool, use the **Fastn MCP server** (`https://mcp.fastn.dev/fastn-workspace`). To let your AI agent, or a customer's AI client, use a customer's connected apps, use **Fastn Connect**, the MCP gateway. See [Architecture](../../getting-started/architecture.md#which-mcp-do-i-need).
{% endhint %}

Not sure Fastn fits your use case? [Find out if Fastn fits your use case](../../getting-started/plan-your-integration.md) shows how to ask your AI agent through this server.

Fastn has three MCP addresses, for three different jobs. This diagram shows the first two in the table below, the Fastn MCP server and Fastn Connect:

<figure><img src="../../.gitbook/assets/diagrams/mcp-server-and-gateway.svg" alt="Two MCP addresses. Your team, and your customers if you allow it, connect an AI tool to the Fastn MCP server to build and manage integrations. Your AI agent connects to the Fastn MCP gateway, Fastn Connect, to use each customer's apps as tools with their own sign-in."><figcaption><p>The MCP server builds integrations. The MCP gateway lets AI agents use them.</p></figcaption></figure>

The third, the widget MCP server, lets your own AI agent set up and manage integrations for each customer:

<figure><img src="../../.gitbook/assets/diagrams/widget-mcp-server.svg" alt="A customer asks your AI agent for an integration. Your agent calls the widget MCP server with signed customer and user ids, and the server manages that one customer's integrations, settings and runs. To connect an app, the customer signs in through a card or link that your agent shows."><figcaption><p>Your agent manages one customer's setup at a time. The customer connects their own apps.</p></figcaption></figure>

| Address | What it is for | Who connects |
| --- | --- | --- |
| `https://mcp.fastn.dev/fastn-workspace` | **Fastn MCP server** (this page): build and manage integrations from a chat | Your team, from Claude, Cursor, or another AI tool. Your customers get their own one-time URL from the widget, if you allow it: see [Customer MCP URL](../../embed/embedding/customer-mcp-url.md) |
| `https://mcp.fastn.dev/<your-org>` | **Fastn Connect** (the MCP gateway): AI agents use each customer's connected apps as tools | Your AI agents |
| `https://mcp.fastn.dev/fastn-workspace/widget` | **Widget MCP server**: AI agents set up and manage a customer's integrations, as the customer would in the widget | Your AI agents. See [Connect your AI agent to the widget MCP server](../../how-to/connect-your-agent.md) |

### Open the connect dialog

Click **Connect your AI tool** in the top bar, or open **Embed → MCP server**. Both show the same picker: **Use fastn from Claude or any MCP client**. Both need the **Developer** role or above; below that, neither is shown.

<figure><img src="../../.gitbook/assets/screens/connect-your-ai-tool.webp" alt="The dialog titled Use fastn from Claude or any MCP client: Claude recommended with an Add to Claude button, tiles for Claude, Cursor, VS Code, GitHub Copilot, Codex, Antigravity, Cline, Devin, ChatGPT, Lovable and Bolt under Other, the MCP server URL https://mcp.fastn.dev/fastn-workspace with a Copy button, and Authentication: OAuth 2.0 with dynamic client registration"><figcaption><strong>Add to Claude</strong> is the one-click path. Every other client uses the same URL.</figcaption></figure>

Every client uses the same MCP server URL, shown at the bottom of the dialog with a **Copy** button:

```
https://mcp.fastn.dev/fastn-workspace
```

### How your AI tool connects

You add Fastn as an MCP server at that URL. The client sends you to Fastn to sign in, so no API key is needed. The **MCP server** page names the method: OAuth 2.0 with dynamic client registration, so leave any Client ID and Client Secret fields empty. If you belong to more than one Fastn org, Fastn also asks which workspace the client works in; with one org it connects straight away.

| Client | Where you add Fastn |
| --- | --- |
| [Claude](claude.md) | **Settings** → **Connectors** → **Add custom connector**, or **Add to Claude** in Fastn |
| [Claude Code](claude-code.md) | `claude mcp add --transport http fastn <URL>` |
| [ChatGPT](chatgpt.md) | **Plugins** → **Add** → **Add custom MCP server** |
| [Cursor](cursor.md) | **Add to Cursor** in Fastn, or **Customize** → **MCPs** |
| [VS Code](vscode.md) | **Install in VS Code** in Fastn, or `.vscode/mcp.json` |
| [GitHub Copilot](github-copilot.md) | VS Code, Visual Studio, JetBrains, Xcode, or Eclipse: the editor's `mcp.json` |
| [Codex](codex.md) | `codex mcp add fastn --url <URL>` |
| [Antigravity](antigravity.md) | `~/.gemini/config/mcp_config.json`, then **Customizations** → **Authenticate** |
| [Devin](devin.md) | **Customize** → **MCPs** → **New MCP** |
| [Cline](cline.md) | **MCP** → **Add Remote Server**, or `cline_mcp_settings.json` |
| [Lovable](lovable.md) | **Connectors** → **Add custom** → **MCP server** |
| [Bolt](bolt.md) | **Connectors (MCP)** → **Custom MCP server** |

#### Any other MCP client

Any client that speaks Streamable HTTP and OAuth can add Fastn the same way: give it the URL above and sign in when it asks.

### Scope and permissions

A client that signs in acts as you. Its Fastn tools run in the workspace you signed in to (or picked, if you belong to more than one org), with your own role in that org, so it can do what you can do in the dashboard and nothing more. Picking **The org selected in Fastn** makes it follow whichever org you switch to in the dashboard; picking a named org pins it there.

{% hint style="warning" %}
An MCP client can change real things in your org, the same as you can. Review each tool call before you approve it, and sign the client out when you stop using it.
{% endhint %}

### Monitor activity

Activity from the MCP server lands in the same places as everything else: runs appear in **Operate → Logs → [Executions](../../operate/executions.md)**, with the calling identity in the **Triggered by** column.

An MCP client spends no Fastn AI credits. The **By agent** breakdown in the credits popover in the top bar covers Fastn's own agents, such as the Fastn agent, not your AI tool.

### The A2A option

The widget's Embed tab lists **A2A** (agent-to-agent), alongside Iframe and SDK, marked *soon*. That is the customer-facing counterpart: your customer's own agent reaching the integrations you offer. See [Embed in your product](../../embed/embedding/README.md).

### In this section

* [Claude](claude.md)
* [Claude Code](claude-code.md)
* [ChatGPT](chatgpt.md)
* [Cursor](cursor.md)
* [VS Code](vscode.md)
* [GitHub Copilot](github-copilot.md)
* [Codex](codex.md)
* [Antigravity](antigravity.md)
* [Devin](devin.md)
* [Cline](cline.md)
* [Lovable](lovable.md)
* [Bolt](bolt.md)
