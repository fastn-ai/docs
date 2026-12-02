---
description: Optional going-live item. Make an app you picked sync or automate something, not just connect.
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

# Build an integration

## Overview

This guide explains how to complete the optional going-live item **Build an integration**.

Picking an app in step 2 lets your customers connect it. An integration makes it do something too, such as adding each new order in your product to the customer's HubSpot. This item earns 20 AI credits.

## Before you start

Before you build an integration, ensure:

* You've finished [Pick your integrations](choose-integrations.md).
* To build in your own AI tool, it's connected to the Fastn MCP server. See [Build from your AI tool](../../build/building-from-your-ai-agent.md). Building with the Fastn agent instead needs the Scale or Enterprise plan.
* If the integration reads or writes your product's own data, you've [connected your product](connect-your-product.md).

## Build an integration

1. On the onboarding page, open **Build an integration**.

   **You should see:** **Make an app do something**, with the apps you picked.

   <figure><img src="../../.gitbook/assets/screens/onboarding-build-an-integration.png" alt="Make an app do something: Choose an app, then what it should do. Jira, ServiceNow and Zendesk listed, each marked In fastn."><figcaption>Choose an app, then what it should do.</figcaption></figure>

2. Choose an app.
3. Choose what it should do from the suggestions, or choose **Something else** and describe it, for example "when a shipment is created, add it to the customer's HubSpot".

   A suggested use case takes about 2 minutes to build, and a new one about 5.

4. Choose who builds it:
   * Your AI tool. Uses no AI credits, on every plan.
   * The Fastn agent. Uses AI credits, on Scale and Enterprise.

   If the app isn't in Fastn yet, its connector is built first. Choose **Your AI tool**, **The fastn agent**, or **Our team**, which builds it for free in a few days.

5. Follow the build, and answer any questions. Approve the plan, the field mappings and the test cases when asked.

   **You should see:** **Build an integration** ticked on the onboarding page, once the workflow runs in one of your widgets.

## See also

* [What an integration is made of](choose-integrations.md#what-its-made-of), and the [ways to build one](choose-integrations.md#ways-to-do-it).
* [Build with the Fastn agent](../../build/agent/README.md).
* [Quickstart: your first integration](../quickstart.md): build and test one from your AI tool.
