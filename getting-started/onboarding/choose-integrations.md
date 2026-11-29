---
description: Setup step 2. Pick the apps your customers get in your widget, then optionally build an integration for them.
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

# Pick your integrations

Choose the integrations your customers get inside your product, and optionally build the first one. You pick an app your customers use and say what the integration should do; the Fastn agent, or your AI tool, builds it. An integration is a connector, a connection, its triggers, and the workflow logic around them: it moves data between your product and the customer's app and does a job there.

**Setup step 2.** Pick the apps your customers need: each one that is in Fastn appears in your widget for customers to connect. Building an integration for an app, so it syncs or automates something, is optional. Describe it as a job, for example "when a shipment is created, add it to the customer's HubSpot".

### What it's made of

| Component | What it is | Example |
| --- | --- | --- |
| Connectors | Your product's connector and the connector for the customer's app | Your product and HubSpot |
| Workflow | The code that reads, transforms, and writes data | Turn a shipment into a HubSpot deal |
| Trigger | What starts the workflow: an event in a connected app, a webhook, or a schedule | A shipment is created |
| Configuration template | The default field mappings and rules each customer starts from | Shipment status → deal stage |
| Test cases | Checks the agent runs before publishing | One deal per shipment |
| Versions | Publishing saves a numbered copy you can go back to; deploying sends it to Test (to try it) or Live (where it runs for customers) | v3 in Live |

### Ways to do it

| Way | Best when | What you do |
| --- | --- | --- |
| Fastn agent | You want it built and tested for you | Describe the job, or pick a suggested use case. Review the plan, answer its questions, and approve the mappings and tests. Paid plans only (Scale, Enterprise). Uses AI credits |
| Your AI tool | Your team works in Claude, ChatGPT, Cursor, or similar | Describe the job in your AI tool through Fastn's MCP server, and approve each step in the chat |
| Connectors only | Customers only need to connect an app your own code or agents use | Add the connector to the widget, with no workflow |
| Unified API | Customers use different apps for the same job | Add a category such as CRM: one "create contact" call works with HubSpot, Salesforce, or another CRM |
| Whole catalog | Self-serve products, or you don't know yet what customers need | Turn on **Catalog connectors** in the widget builder, and build integrations later |
| By hand | You want full control | Create the workflow and trigger, then add it to the widget. Code editing is off by default (Fastn turns it on per organization), so until then you change code by asking the Fastn agent or your AI tool |

### Use cases and scenarios

| Use case | Example | Trigger |
| --- | --- | --- |
| Push events out | A shipment created in your product is added to the customer's HubSpot | Event from your product |
| Pull data in | The customer's Jira issues are imported into your product | Schedule |
| Notifications | A message goes to the customer's Slack when something critical happens | Event from your product |
| Personal apps | Meetings booked in your product go to the user's Google Calendar | Event from your product |

### Scope

When you add apps in the widget builder, the **Add Integrations** dialog offers **Scope:** **Organization level** (captioned *Shared connections*, the default) or **User level** (*Per-customer connections*). The choice sets the new integration's starting sync direction (two-way for Organization level, inbound for User level) and is passed to the agent as context. It does not decide who shares a connection: which customer's connections an integration uses comes from the embed token, which your backend mints for one customer. Each customer's connections stay separate either way.

### In the onboarding

Setup step 2, **Pick the integrations your customers need**, lists the apps your customers use, from what Fastn found in step 1.

1. Tick every app your customers need. Each row has two badges: whether your product offers that app (**You offer it**, **You don't offer it**, or **Needs work** when customers have complained about it), and whether Fastn has a connector for it (**In fastn** or **Not in fastn yet**).
2. To add an app that isn't listed, click **Add another app**. To offer every app in Fastn instead, click **Turn on the whole fastn catalog**.
3. Click the next-step button. It reads **Pick at least one** until you tick an app, and **Pick an app that is in fastn** if none of your picks has a connector yet. This step can't be skipped.

<figure><img src="../../.gitbook/assets/screens/onboarding-pick-integrations.png" alt="Apps to pick, each with a checkbox and two badges: HubSpot, Snowflake and Google BigQuery marked You don't offer it and In fastn, and Amazon Redshift marked Not in fastn yet. Below: Add another app, Turn on the whole fastn catalog, and a disabled Pick at least one button."><figcaption>Each app shows whether you offer it, and whether Fastn has a connector for it.</figcaption></figure>

Each pick that is in Fastn appears in your widget, ready for customers to connect, with nothing built. If you pick an app that isn't in Fastn yet, Fastn asks what to do with it: build its connector now, or continue without it. Continuing asks Fastn's connector team for it, and you can add it later.

The step earns 10 AI credits.

### Build an integration

Picking an app lets customers connect it. To make it sync or automate something, build an integration: the optional going-live item **Build an integration**.

1. On **Make an app do something**, choose an app.
2. Choose what it should do from the suggestions, or choose **Something else** and describe it. A suggested use case takes about 2 minutes to build, and a new one about 5.
3. Choose who builds it: your AI tool (no AI credits, on every plan), or the Fastn agent (uses AI credits, on Scale and Enterprise).

If the app isn't in Fastn yet, its connector is built first. Choose **Your AI tool** (no AI credits), **The fastn agent** (on paid plans, uses AI credits), or **Our team**, which builds it for free in a few days.

<figure><img src="../../.gitbook/assets/screens/onboarding-build-an-integration.png" alt="Make an app do something: Choose an app, then what it should do. Jira, ServiceNow and Zendesk listed, each marked In fastn."><figcaption>Choose an app, then what it should do.</figcaption></figure>

The item counts once one of your widgets runs a workflow, and earns 20 AI credits.

### Related docs

[Build with fastn agent](../../build/agent/README.md) · [Create a workflow with the Fastn agent](../../tutorials/saas-admin/creating-a-workflow-via-ai.md) · [Workflows](../../build/workflows/README.md) · [Triggers](../../build/triggers/README.md) · [Unified APIs](../../build/unified-apis/README.md) · [Customers and isolation](../../tutorials/developer/understanding-tenancy.md)
