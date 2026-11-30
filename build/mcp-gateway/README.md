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

Not sure Fastn fits your use case? [Find out if Fastn fits your use case](../../getting-started/plan-your-integration.md) shows how to ask your AI agent through this server.

This page is about the **Fastn MCP server**, `https://mcp.fastn.dev/fastn-workspace`, which your team uses to build and manage integrations. Fastn has a second MCP address, **Fastn Connect**, for AI agents that use your customers' connected apps. For which one you need, see [Which MCP do I need?](../../getting-started/architecture.md#which-mcp-do-i-need)

<figure><img src="../../.gitbook/assets/diagrams/mcp-server-and-gateway.svg" alt="Two MCP addresses. Your team, and your customers if you allow it, connect an AI tool to the Fastn MCP server to build and manage integrations. Your AI agent connects to the Fastn MCP gateway, Fastn Connect, to use each customer's apps as tools with their own sign-in."><figcaption><p>The MCP server builds integrations. The MCP gateway lets AI agents use them.</p></figcaption></figure>

Your customers can get their own one-time URL to this server from the widget, if you allow it. See [Customer MCP URL](../../embed/embedding/customer-mcp-url.md).

### Open the connect dialog

Click **Connect your AI tool** in the top bar, or open **Embed → MCP server**. Both show the same picker: **Use fastn from Claude or any MCP client**. Both need the **Developer** role or above; below that, neither is shown.

<figure><img src="../../.gitbook/assets/screens/connect-your-ai-tool.webp" alt="The dialog titled Use fastn from Claude or any MCP client: Claude recommended with an Add to Claude button, tiles for Claude, Cursor, VS Code, GitHub Copilot, Codex, Antigravity, Cline, Devin, ChatGPT, Lovable and Bolt under Other, the MCP server URL https://mcp.fastn.dev/fastn-workspace with a Copy button, and Authentication: OAuth 2.0 with dynamic client registration"><figcaption><strong>Add to Claude</strong> is the one-click path. Every other client uses the same URL.</figcaption></figure>

Every client uses the same MCP server URL, shown at the bottom of the dialog with a **Copy** button:

```
https://mcp.fastn.dev/fastn-workspace
```

### How your AI tool connects

You add Fastn as an MCP server at that URL. The client sends you to Fastn to sign in, so no API key is needed. The **MCP server** page names the method: OAuth 2.0 with dynamic client registration, so leave any Client ID and Client Secret fields empty. If you belong to more than one Fastn organization, Fastn also asks which one the client works in. See [Choose the workspace](#choose-the-workspace).

| Client | Where you add Fastn |
| --- | --- |
| [Claude](claude.md) | **Customize** → **Connectors** → **Add custom connector**, or **Add to Claude** in Fastn |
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

### Choose the workspace

When your AI tool signs in, Fastn asks **Which workspace should** your AI tool **use?** if you belong to more than one Fastn organization. With one organization, Fastn skips this screen.

<figure><img src="../../.gitbook/assets/mcp-claude-choose-workspace.webp" alt="Fastn's page titled Which workspace should Claude (claude.ai) use?, with The org selected in Fastn chosen and described as Now Docs-test, moves when you switch org in the Fastn dashboard, a list of other organizations, and a Connect button"><figcaption>The list shows every organization you belong to.</figcaption></figure>

| Choice | What your AI tool works in |
| --- | --- |
| **The org selected in Fastn** | Whichever organization you have open in the Fastn dashboard. Switch organization in the dashboard, and your AI tool follows. |
| A named organization | Always that organization, whatever you have open in the dashboard. |

**To change it later,** sign your AI tool out of Fastn and sign in again, then pick again. Each client page's **Troubleshooting** section has the steps for that client.

### Permissions

Your AI tool acts as you. It works with your own role in the organization it's connected to, so it can do what you can do in the dashboard, and nothing more.

{% hint style="warning" %}
Your AI tool can change real things in your organization, the same as you can. Review each tool call before you approve it, and sign the tool out when you stop using it.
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
