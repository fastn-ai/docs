---
description: Setup step 2. Pick the apps your customers use, so they can connect them in your widget.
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

## Overview

This guide explains how to complete setup step 2, **Pick your integrations**.

You pick the apps your customers use. Each app that has a connector in Fastn appears in your widget, ready for your customers to connect, with nothing to build. To make an app sync or automate something too, you [build an integration](build-an-integration.md) later. This step earns 10 AI credits.

## Before you start

Before you pick your integrations, ensure:

* You've finished [Check your product](check-your-product.md). Fastn suggests apps from what it found there.

## Pick your integrations

1. On the onboarding page, open **Pick your integrations**.

   **You should see:** **Pick the integrations your customers need**, with the apps your customers use.

2. Tick every app your customers need. Each row has two badges:
   * Whether your product offers that app: **You offer it**, **You don't offer it**, or **Needs work** when customers have complained about it.
   * Whether Fastn has a connector for it: **In fastn** or **Not in fastn yet**.

   <figure><img src="../../.gitbook/assets/screens/onboarding-pick-integrations.png" alt="Apps to pick, each with a checkbox and two badges: HubSpot, Snowflake and Google BigQuery marked You don't offer it and In fastn, and Amazon Redshift marked Not in fastn yet. Below: Add another app, Turn on the whole fastn catalog, and a disabled Pick at least one button."><figcaption>Each app shows whether you offer it, and whether Fastn has a connector for it.</figcaption></figure>

3. To add an app that isn't listed, click **Add another app**. To offer every app in Fastn instead, click **Turn on the whole fastn catalog**.
4. Click the next-step button. You can't skip this step: the button reads **Pick at least one** until you tick an app.

   **You should see:** step 3, **Your widget, inside** your product, with your picks in the preview.

{% hint style="info" %}
If you picked an app that isn't in Fastn yet, Fastn asks what to do with it. Build its connector now, or continue without it: continuing asks Fastn's connector team to build it, and you can add it to your widget later. If none of your picks is in Fastn, the button reads **Pick an app that is in fastn**.
{% endhint %}

## About integrations

Picking an app gives your customers a connection to it. An integration does more: it's a connector, a connection, its triggers and the workflow logic around them, so it moves data between your product and the customer's app and does a job there.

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

## See also

* [Set up the widget](embed-the-widget.md#set-up-the-widget): setup step 3.
* [Build an integration](build-an-integration.md): make an app sync or automate something.
* [Workflows](../../build/workflows/README.md) · [Triggers](../../build/triggers/README.md) · [Unified APIs](../../build/unified-apis/README.md) · [Customers and isolation](../../tutorials/developer/understanding-tenancy.md)
