---
title: Build
description: Describe an integration in plain words, from your AI tool or the dashboard, and Fastn builds, tests, and publishes it.
gitbook: build/README.md
---

![Stage 1, Build: the integration builder describes the integration and Fastn writes and tests it](/assets/lifecycle/fastn-lifecycle-1-build.svg "Where Build fits in the integration lifecycle")

## What does it do?

Build turns a plain-language description into a working integration. You say what should happen, for example *when a deal closes in HubSpot, create the customer in Stripe*, and Fastn picks the connectors, writes the workflow, proposes the field mappings, and writes and runs test cases. You approve each step, then publish it so your customers can turn it on.

## Who is it for?

| Role | What they use Build for |
| --- | --- |
| **Integration or solutions engineer** | Build and test integrations from a description |
| **Product manager** | Describe an integration and review its plan and test cases, without writing code |
| **Developer** | Read the generated workflow code where code view is on for your organization, and edit it or write it yourself where code editing is also on |

## How do I use it?

<div class="gb-tabs">

<div class="gb-tab" data-title="Your AI tool">

Add Fastn to Claude, Cursor, Codex, or another MCP client, then ask for the integration in the chat. Your AI tool follows the same steps as the dashboard and asks you to approve each one. It uses no Fastn AI credits.

```bash
claude mcp add --transport http fastn https://mcp.fastn.dev/fastn-workspace
```

[Connect your AI tool](/build/building-from-your-ai-agent/mcp-gateway) · [What happens when you ask](/build/building-from-your-ai-agent)

</div>

<div class="gb-tab" data-title="Fastn agent">

Open **Integrations → Create integration → Build with fastn agent** in the dashboard, or type into the prompt on Home, and describe the integration. The Fastn agent runs in the browser. It needs a paid plan (Scale or Enterprise) and uses AI credits. On Launch, build from your AI tool instead.

[Build with fastn agent](/build/agent) · [Create a workflow with the Fastn agent, step by step](/build/agent/creating-a-workflow-via-ai)

</div>

<div class="gb-tab" data-title="Code">

Every workflow is a JavaScript module you can test with sample input and version. Reading the code in the workflow editor needs code view to be switched on for your organization (Fastn turns it on), and editing it needs code editing as well. Where code view is off, the editor shows diagrams and docs only, and you change a workflow by describing the change to the Fastn agent.

[Workflows](/build/integrations/workflows) · [Write a workflow in code](/build/integrations/workflows/configuring-a-workflow-in-code)

</div>

</div>

## Example prompts

Paste these into your AI tool or the Fastn agent, and adjust the apps and fields.

| Job | Prompt |
| --- | --- |
| Sync records | *When a deal is closed-won in HubSpot, create a customer in Stripe and post it to Slack.* |
| React to your product | *When an order is created in our app, create the matching sales order in NetSuite.* |
| Schedule | *Every night, copy new Zendesk tickets into a Google Sheet.* |
| Change an integration | *Only sync contacts whose lifecycle stage is customer, and add their company domain.* |
| Check before publishing | *Run the test cases for the order sync and tell me what failed.* |

## The building blocks

| Block | What it is |
| --- | --- |
| [Connectors](/build/integrations/connectors) | The apps your customers can connect, with their actions, auth, and webhooks |
| [Connect your product](/build/saas-connectors) | Your own product's API and webhooks, as the connector that is yours |
| [Workflows](/build/integrations/workflows) | The code that moves and transforms data between apps |
| [Triggers](/build/integrations/triggers) | What starts a workflow: a webhook, a schedule, or an app event |
| [Unified APIs](/build/integrations/unified-apis) | One endpoint per business object (contact, deal, ticket) across many apps |

## Questions?

* New to a screen? **Help (?) → Take a tour** in the dashboard walks you through it.
* Common answers: [FAQs](/reference/faqs) and [Troubleshooting](/operate/troubleshooting).
* Stuck? **Help (?) → Contact support** in the dashboard reaches the team.

## Works with

* [Embed](/embed/embed): put what you build in front of your customers.
* [Test and release](/build/lifecycle): test, publish, and deploy across environments.
* [Operate](/operate/overview): watch every customer's integrations once they are live.

## All Build pages

Build is where integrations are made. The pages follow the **Build** section of the dashboard sidebar: **Connect your product** and **Integrations**.

Four of them match a tab under **Build → Integrations**: Connectors, Unified APIs, Workflows, and Triggers. **Connections** lives under **Operate → Connections**, and **Pending updates** is a tab on **Operate → Health**. The Fastn agent has no sidebar row: open it from **Integrations → Create integration → Build with fastn agent** or the *What should your customers be able to do?* prompt on Home. *Build from your AI tool*, the *Fastn MCP server*, and *Common patterns* have no screen of their own; they cut across several. The **Widget** lives under Embed and is documented under [Embed](/embed/embed).

<div class="gb-card">

[Build with fastn agent](/build/agent)

</div>

<div class="gb-card">

[Build from your AI tool](/build/building-from-your-ai-agent)

</div>

<div class="gb-card">

[Fastn MCP server](/build/building-from-your-ai-agent/mcp-gateway)

</div>

<div class="gb-card">

[Connect your product](/build/saas-connectors)

</div>

<div class="gb-card">

[Integrations](/build/integrations)

</div>

<div class="gb-card">

[Connectors](/build/integrations/connectors)

</div>

<div class="gb-card">

[Unified APIs](/build/integrations/unified-apis)

</div>

<div class="gb-card">

[Workflows](/build/integrations/workflows)

</div>

<div class="gb-card">

[Triggers](/build/integrations/triggers)

</div>

<div class="gb-card">

[Test and release](/build/lifecycle)

</div>

<div class="gb-card">

[Common patterns](/build/patterns)

</div>
