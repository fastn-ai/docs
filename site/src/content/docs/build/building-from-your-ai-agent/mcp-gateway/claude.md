---
title: Claude
description: Add Fastn to Claude as a custom connector, then build integrations from a Claude chat.
gitbook: build/mcp-gateway/claude.md
---

Add Fastn to Claude once, sign in, then ask for the integration in a chat. This works in claude.ai in the browser and in the Claude desktop app, which share the same connectors.

:::note
**Before you start:** on a Claude Team or Enterprise plan, only an organization owner can add a custom connector. Members connect their own account once the owner has added Fastn. See [Team and Enterprise plans](#team-and-enterprise-plans).
:::

## Add Fastn

<div class="gb-stepper">

<div class="gb-step">

#### Open Add to Claude from Fastn

In Fastn, click **Connect your AI tool** in the top bar (or open **Embed → MCP server**) and click **Add to Claude**. You need the **Developer** role or above. Claude opens the **Add custom connector** form with the name and URL already filled in.

![Claude's Add custom connector form opened from a link, with the warning This connector was suggested by an external link, the name fastn, the URL https://mcp.fastn.dev/fastn-workspace, Connects to mcp.fastn.dev, and Cancel and Continue buttons](/assets/mcp-claude-add-custom-connector.webp "Claude warns that the connector came from a link. Check the URL is https://mcp.fastn.dev/fastn-workspace, then click Continue.")

To add it by hand instead: in Claude, open **Customize** → **Connectors**, click **Add** → **Add custom connector**, and enter the name `Fastn` and the URL `https://mcp.fastn.dev/fastn-workspace`.

</div>

<div class="gb-step">

#### Keep the detected sign-in settings

Claude checks the server and preselects how to sign in. Leave **Sign in now** and **Use Claude's published identity** selected (both marked **Detected**), and click **Add**. You do not need request headers or your own OAuth client.

![Claude's Add custom connector form after Continue: Authentication with Sign in now selected and marked Detected, Sign in when needed and No sign-in; OAuth client with Use Claude's published identity selected and marked Detected, Register automatically and Use your own OAuth client; and a Request headers section](/assets/mcp-claude-auth-options.webp "Both defaults are right for Fastn.")

</div>

<div class="gb-step">

#### Connect

Claude opens the new connector and shows *You're not connected to fastn yet*. Click **Connect**.

![Claude's Fastn connector page showing the Fastn logo, the URL https://mcp.fastn.dev/fastn-workspace, the text You're not connected to fastn yet, and a Connect button](/assets/mcp-claude-not-connected.webp "The connector is added but not signed in yet.")

</div>

<div class="gb-step">

#### Pick the workspace

Fastn opens in a new tab. Sign in if you are not already. If you belong to more than one Fastn org, pick the workspace Claude works in (with one org, Fastn skips this screen). **The org selected in Fastn** follows whichever org you have open in the Fastn dashboard; picking a named org pins Claude to it. Click **Connect**.

![Fastn's page titled Which workspace should Claude (claude.ai) use?, with The org selected in Fastn chosen and described as Now Docs-test, moves when you switch org in the Fastn dashboard, a list of other orgs, and a Connect button](/assets/mcp-claude-choose-workspace.webp "The list shows every org you belong to. You can change the choice later on the Tools page in Connect.")

</div>

<div class="gb-step">

#### Check the tools

Back in Claude, a *Connected to Fastn* notice appears and the connector lists Fastn's tools under **Tool permissions**. Choose for each group whether Claude may use the tools without asking, needs your approval, or may not use them.

![Claude's Fastn connector page after connecting, with a Disconnect button, the URL, and Tool permissions listing 75 read-only tools such as fastnPlatform__getAction and fastnPlatform__getConnector, each with allow, needs approval and block icons, and a Needs approval setting for the group](/assets/mcp-claude-connected-tools.webp "Every Fastn tool starts on Needs approval.")

</div>

</div>

## Use it in a chat

1. In a new chat, click **+** → **Connectors** and make sure **fastn** is switched on.

![Claude's chat + menu open on Connectors, with Fastn switched on](/assets/mcp-claude-chat-connectors.png "Switch Fastn on for the chat.")

2. Ask for the outcome in one sentence. To check the connection first, ask *What can Fastn do for me?* or *List my workflows*.

![A Claude message reading: Using Fastn, save invoice emails from Gmail to a Google Sheet. Test it, then add it to my widget.](/assets/mcp-claude-prompt.png "Name the apps, what starts it and what moves.")

[Write a good first message](/build/agent#write-a-good-first-message) has more examples.

3. Each time Claude wants to use a Fastn tool, it asks first: **Decline**, **Always allow**, or **Allow once**.

![Claude asking Claude wants to use fastnPlatform__listWorkflows from Fastn, with the argument Sort status, and Decline, Always allow and Allow once buttons](/assets/mcp-claude-tool-approval.webp "The prompt names the tool and the connector it comes from.")

4. Claude then asks only the business questions it can't answer itself, with its recommended answer already selected.

![Claude asking What counts as an invoice email?, with Subject or body mentions invoice marked recommended](/assets/mcp-claude-question-invoice.png "A business question, with the recommended answer first.")

From here Claude works through the same steps as every AI tool: see [Build from your AI tool](/build/building-from-your-ai-agent).

## Team and Enterprise plans

Only an organization owner can add a custom connector. Members see the note below in place of **Add custom connector**, and connect their own account once the owner has added Fastn.

![Claude's Add custom connector option grayed out, with the note Ask an organization owner to add this for your team](/assets/mcp-claude-team-owner-only.png "What a Team or Enterprise member sees.")

Owners can use **Add for the whole organization** on the second **Claude** tile, under **Other**, on Fastn's **MCP server** page instead of **Add to Claude**.

If you belong to more than one Claude workspace (for example Personal and a Team), add Fastn in the one you chat in. A connector only shows in the workspace it was added to.

## Troubleshooting

* *A connector with this URL already exists in your organization.* Someone in your Claude organization already added Fastn. Open **Customize** → **Connectors** and connect that one instead of adding another.
* **Fastn works on the wrong org.** Open the connector, click **Disconnect**, then **Connect** again, and pick the workspace (the picker appears when you belong to more than one Fastn org). If you chose **The org selected in Fastn**, switch org in the Fastn dashboard instead.
* **Claude Code or the Claude desktop config file.** These are set up separately: see [Claude Code](/build/building-from-your-ai-agent/mcp-gateway/claude-code).

:::note
This page is for your own team. Your customers reach their integrations from Claude a different way: see [Connect Claude and other AI clients](/for-your-customers/end-user/connecting-claude).
:::
