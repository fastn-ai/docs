---
title: Bolt
description: Add Fastn to Bolt as a custom MCP connector, sign in, and use your Fastn tools from Bolt's chat.
gitbook: build/mcp-gateway/bolt.md
---

In bolt.new, Fastn is a custom MCP connector. Sign in once, turn Fastn on for a project, then ask for the integration in Bolt's chat.

## Add Fastn

<div class="gb-stepper">

<div class="gb-step">

#### Open Connectors (MCP)

In bolt.new, click **+** in the chat box, then **Connectors** → **Manage connectors**. On the **Connectors (MCP)** page, click **Custom MCP server**.

![Bolt's Connectors (MCP) settings page with a Custom MCP server card next to pre-configured servers such as Notion, Linear, Miro, Context7, GitHub, Sentry, Granola, Shaders and Jira](/assets/mcp-bolt-custom-server.webp "Custom MCP server is the first card.")

</div>

<div class="gb-step">

#### Enter Fastn's URL

Enter **Name** `fastn` and **URL** `https://mcp.fastn.dev/fastn-workspace`, leave **Transport Type** on **HTTP**, set **Authentication** to **MCP OAuth**, and click **Add MCP server**.

![Bolt's New MCP server form with Name fastn, URL https://mcp.fastn.dev/fastn-workspace, Transport Type HTTP, Authentication MCP OAuth, an Automatically enable for new projects toggle, and Cancel and Add MCP server buttons](/assets/mcp-bolt-add-server.webp "Turn on Automatically enable for new projects to skip step 4 in new projects.")

</div>

<div class="gb-step">

#### Choose Fastn Workspace and authorize

Fastn opens in a new tab. Sign in if asked. On **Choose what Bolt can reach**, search for **Fastn Workspace**, tick it, and click **Authorize Bolt**.

![Fastn's page titled Choose what Bolt can reach, with the search box set to Fastn Workspace, Fastn Workspace ticked with 212 of 212 tools, Gateway Tools ticked, 215 tools selected and an Authorize Bolt button](/assets/mcp-bolt-consent.webp "Tick Fastn Workspace. If you leave it unticked, Bolt gets no Fastn tools.")

Bolt shows a different screen from other clients here: it doesn't tell Fastn which URL it is connecting to, so Fastn asks which apps it may reach rather than which workspace to use. Bolt then lists Fastn as **Connected** with its tools.

![Bolt's Fastn connector page listing tools such as fastnPlatform__cancelSetupLink, fastnPlatform__cancelWorkflowPromotion and fastnPlatform__claimOnboardingCredits with their descriptions, and a View more button](/assets/mcp-bolt-connected.webp "Every tool is on by default. To turn some off, open the … menu and choose Edit.")

</div>

<div class="gb-step">

#### Turn Fastn on for the project

In the chat box, click **+** → **Connectors** and switch **fastn** on.

![Bolt's chat box menu open on Connectors, showing Fastn with its toggle switched on and a Manage connectors link](/assets/mcp-bolt-enable-in-chat.webp "Bolt turns connectors on per project.")

</div>

</div>

## Use it

Ask for the outcome in one sentence. To check the connection first, ask *Using the Fastn connector, who am I in Fastn? Just answer, don't build anything.*

![Bolt's chat answering Using the Fastn connector, who am I in Fastn? with Used Fastn fastnPlatform whoami and a reply naming the signed-in user, role, workspace, plan and environment](/assets/mcp-bolt-answer.webp "Bolt shows which Fastn tool it used above the answer.")

From here Bolt works through the same steps as every AI tool: see [Build from your AI tool](/build/building-from-your-ai-agent).

## Troubleshooting

* **Bolt lists only connection, skill, and feedback.** **Fastn Workspace** wasn't ticked when you authorized. Remove Fastn under **Connectors (MCP)**, add it again, and tick **Fastn Workspace**.
* **Bolt doesn't use Fastn.** Check Fastn is switched on under **+** → **Connectors** in this project, then name it in your message, for example *Using the Fastn connector, …*.
* **Fastn shows Checking or needs sign-in.** Open Fastn under **Connectors (MCP)** and connect it again.
