---
description: Add Fastn to VS Code in one click and use it from GitHub Copilot's agent mode.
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

# VS Code

VS Code runs Fastn as an MCP server for GitHub Copilot's **Agent** mode. Add it once from Fastn, sign in, then ask Copilot for the integration in the Chat panel.

{% hint style="info" %}
**Before you start:** you need VS Code with GitHub Copilot signed in. MCP servers are only used in Copilot's **Agent** mode, not in Ask or Edit.
{% endhint %}

## Add Fastn

{% stepper %}
{% step %}
#### Click Install in VS Code

In Fastn, click **Connect your AI tool** in the top bar (or open **Embed → MCP server**), pick the **VS Code** tile and click **Install in VS Code**. When your browser asks to open Visual Studio Code, allow it.

<figure><img src="../../.gitbook/assets/mcp-fastn-tab-vscode.webp" alt="Fastn's MCP server page with the VS Code tile selected, showing an Install in VS Code button, a note that VS Code keys this object servers not mcpServers, a code --add-mcp command and a .vscode/mcp.json snippet"><figcaption>The VS Code tile also has a command and a file, if you prefer those.</figcaption></figure>
{% endstep %}

{% step %}
#### Install the server

VS Code opens an **MCP Server: Fastn** page with the URL `https://mcp.fastn.dev/fastn-workspace`. Click **Install** to add Fastn for all your projects, or **Install in Workspace** to add it to the open folder only.

<figure><img src="../../.gitbook/assets/mcp-vscode-install.webp" alt="VS Code's MCP Server: Fastn page with Install and Install in Workspace buttons, and a configuration showing Name fastn, Type http and URL https://mcp.fastn.dev/fastn-workspace"><figcaption><strong>Install</strong> writes Fastn to your user <code>mcp.json</code>; <strong>Install in Workspace</strong> writes <code>.vscode/mcp.json</code> in the folder.</figcaption></figure>
{% endstep %}

{% step %}
#### Start it and sign in

Installing does not start the server. Press **Cmd+Shift+P** (**Ctrl+Shift+P** on Windows and Linux), run **MCP: List Servers**, pick **fastn**, and choose **Start Server**.

The first time, VS Code asks to let Fastn authenticate. Click **Allow**. Fastn opens in your browser: sign in and, if you belong to more than one Fastn organization, pick the workspace VS Code works in and click **Connect**. See [Choose the workspace](README.md#choose-the-workspace).

<figure><img src="../../.gitbook/assets/mcp-vscode-choose-workspace.webp" alt="Fastn's page titled Which workspace should Visual Studio Code (vscode.dev) use?, with The org selected in Fastn chosen, a list of organizations and a Connect button"><figcaption>With more than one Fastn organization, pick the one VS Code works in.</figcaption></figure>

The browser then hands you back to VS Code.

<figure><img src="../../.gitbook/assets/mcp-vscode-signin-done.webp" alt="A browser page reading Sign-in successful! Returning to Visual Studio Code... If you're not redirected automatically, click here or close this page."><figcaption>You can close this tab.</figcaption></figure>

If you signed in to Fastn from VS Code before, the server starts without asking. **MCP: List Servers** then shows Fastn as **Running**.
{% endstep %}
{% endstepper %}

## Use it

1. Open the Chat panel and set the mode to **Agent**.
2. Click the tools icon in the chat box and check that **fastn** is ticked.
3. Ask for the outcome in one sentence. To check the connection first, ask *Who am I in Fastn?*
4. Copilot asks before it runs a Fastn tool. Click **Allow** (or **Continue**).

<figure><img src="../../.gitbook/assets/mcp-vscode-agent-answer.webp" alt="Copilot's chat in VS Code answering the question Who am I in Fastn after completing 6 steps, naming the signed-in user, their role and the Fastn organization it is acting in"><figcaption>Copilot answers with the Fastn organization you picked when signing in.</figcaption></figure>

From here Copilot works through the same steps as every AI tool: see [Build from your AI tool](../building-from-your-ai-agent.md).

## Add it by hand

Instead of the button, run this from a terminal:

```
code --add-mcp "{\"name\":\"fastn\",\"type\":\"http\",\"url\":\"https://mcp.fastn.dev/fastn-workspace\"}"
```

Or add Fastn to `.vscode/mcp.json` in a project. VS Code's key is `servers`, not `mcpServers`:

```json
{
  "servers": {
    "fastn": {
      "type": "http",
      "url": "https://mcp.fastn.dev/fastn-workspace"
    }
  }
}
```

## Troubleshooting

* **Fastn is installed but Copilot never uses it.** Check the chat is in **Agent** mode and that Fastn is ticked under the tools icon. Then run **MCP: List Servers** and make sure Fastn is **Running**.
* **The list shows servers you did not add, or asks you to pick an MCP server "for this session".** That is a GitHub Copilot CLI session, which reads its own config (`~/.copilot/mcp-config.json`). Start a local chat instead.
* **Copilot works on the wrong organization.** Run **MCP: List Servers** → **fastn** → **Stop Server**, sign out of Fastn from the **Accounts** menu (bottom left), then start the server again and pick the workspace.
