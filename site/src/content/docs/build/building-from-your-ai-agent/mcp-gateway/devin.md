---
title: Devin
description: Add Fastn to Devin Desktop (formerly Windsurf) as a custom MCP server, sign in, and use your Fastn tools from Devin.
gitbook: build/mcp-gateway/devin.md
---

Devin Desktop, formerly Windsurf, adds Fastn from **Customize** as a custom MCP server. Sign in once, then ask for the integration in a Devin session.

:::note
**Before you start:** sign in to Devin Desktop. Running a session uses Devin credits, so you need credits or a paid plan to use Fastn's tools.
:::

## Add Fastn

<div class="gb-stepper">

<div class="gb-step">

#### Open New MCP

In Devin Desktop, click **Customize** in the sidebar and open the **MCPs** tab. Click **+** and choose **New MCP**.

![Devin Desktop's Customize page on the MCPs tab, titled Install MCPs for Myself, with the plus menu open showing New MCP, From plugin marketplace (Recommended) and From MCP marketplace (Legacy)](/assets/mcp-devin-add-menu.webp "Leave Install MCPs for on Myself.")

</div>

<div class="gb-step">

#### Enter Fastn's URL

Enter **Server name** `fastn` and a short description. Under **Connection**, set **Transport type** to **HTTP**, **Server URL** to `https://mcp.fastn.dev/fastn-workspace`, and **Authentication** to **OAuth**, then click **Add**.

![Devin Desktop's New MCP form with Server name fastn, a short description, Transport type HTTP, Server URL https://mcp.fastn.dev/fastn-workspace, Authentication OAuth, an empty Custom headers section, and Cancel and Add buttons](/assets/mcp-devin-add-server.webp "Fastn signs you in with OAuth, so no header is needed.")

Devin shows **Enable MCP integration**. Tick **I understand and want to proceed** and click **Add**. Fastn appears in the list with *Needs connection*.

</div>

<div class="gb-step">

#### Connect and pick the workspace

Click **Connect MCP** on Fastn's row, then **Open** when Devin asks to open the external website. Fastn opens in your browser. Sign in if asked. If you belong to more than one Fastn org, pick the workspace Devin works in and click **Connect**.

![Fastn's page titled Which workspace should Devin use?, with The org selected in Fastn chosen, a list of orgs and a Connect button](/assets/mcp-devin-choose-workspace.webp "The org selected in Fastn follows whichever org you have open in the Fastn dashboard; picking a named org pins Devin to it.")

The browser returns to Devin Desktop, which shows *MCP account linked successfully* and Fastn as **Connected**.

![Devin Desktop's MCPs tab listing Fastn under From plugins as Connected with the URL https://mcp.fastn.dev/fastn-workspace and its toggle switched on](/assets/mcp-devin-connected.webp "The toggle turns Fastn off without removing it.")

</div>

</div>

## Use it

Start a **New session** and ask for the outcome in one sentence. To check the connection first, ask *Who am I in Fastn?*

From here Devin works through the same steps as every AI tool: see [Build from your AI tool](/build/building-from-your-ai-agent).

## Devin CLI

The `devin` CLI adds Fastn with one command and signs in from the terminal:

```
devin mcp add -s user fastn https://mcp.fastn.dev/fastn-workspace
devin mcp login fastn
```

## Troubleshooting

* **Fastn stays on Needs connection.** Click **Connect MCP** again and finish the sign-in in the browser. If the row doesn't change, switch to another tab under **Customize** and back.
* **You ran out of free credits.** Devin needs credits to run a session, including one that only calls Fastn. This message comes from Devin, not Fastn.
* **Devin works on the wrong org.** Remove Fastn under **Customize** → **MCPs**, add it again, and pick the workspace when you sign in.
