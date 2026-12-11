---
title: Integrations
description: 'The four building blocks of every integration: connectors, unified APIs, workflows, and triggers.'
gitbook: build/integrations.md
---

**Build → Integrations** ([open in app](https://app.fastn.dev/integrations)).

An integration is a connector, a connection, the trigger that starts it, and the workflow logic around them. The **Integrations** page in the dashboard has a tab for each building block, and a **Create integration** menu in its header: **Build with fastn agent** (*Describe it in plain words. Uses AI credits.*; on Launch it reads *On paid plans. Upgrade to use it.*) and **Build in your AI tool** (*Claude, Cursor or any MCP client. 0 AI credits.*).

![The Create integration menu open at the top right of Integrations, with two items: Build with fastn agent, On paid plans. Upgrade to use it., and Build in your AI tool, Claude, Cursor or any MCP client. 0 AI credits.](/assets/screens/create-integration-menu.webp "The Create integration menu on the Launch plan.")

| Building block | What it is | When you touch it |
| --- | --- | --- |
| [Connectors](/build/integrations/connectors) | The apps your customers can connect, with their actions, auth methods, and webhooks | Finding an app, adding your own OAuth app, or creating a connector for an app that isn't in the catalog |
| [Unified APIs](/build/integrations/unified-apis) | One endpoint per business object (contact, deal, ticket) across every app that holds it | When your product should work the same way whichever CRM or helpdesk a customer uses |
| [Workflows](/build/integrations/workflows) | The code that moves and transforms data between apps | Reviewing what was built, changing logic, testing, and publishing |
| [Triggers](/build/integrations/triggers) | What starts a workflow: a webhook, a schedule, or an app event | Deciding when an integration runs |

Most of the time you don't create these one by one. Describe the integration to [the Fastn agent](/build/agent) or [your AI tool](/build/building-from-your-ai-agent), and Fastn picks the connectors, writes the workflow, and sets the trigger. These pages are where you look at, adjust, and debug what was built.

The connections your customers create live under [Operate → Connections](/operate/connections).
