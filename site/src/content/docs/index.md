---
title: Welcome to Fastn
description: Fastn is an embedded integration platform for B2B SaaS. Build each integration once, and offer it to your customers inside your product.
hideDescription: true
gitbook: README.md
---

Fastn is an embedded integration platform for B2B SaaS products. It lets your customers connect the apps they already use, such as their CRM, ERP or support desk, from inside your product.

Build integrations with your preferred AI agent using Fastn's MCP tools, and embed them in your product in minutes. Fastn also handles customizability, monitoring and maintenance for every integration. See [Features](/get-started/features).

## Get started

<div class="gb-cards">
<a class="gb-cards-item" href="/get-started/quickstart"><span class="gb-cards-title"><strong>Build your first integration</strong></span><span class="gb-cards-text">For your team. Describe an integration to your AI tool, and it builds and tests it for you. About five minutes, on the free plan, with no code.</span></a>
<a class="gb-cards-item" href="/embed/embedding/embedding-quickstart"><span class="gb-cards-title"><strong>Embed Fastn in your product</strong></span><span class="gb-cards-text">For developers. Put the widget in your product, so your customers can connect their apps.</span></a>
<a class="gb-cards-item" href="/for-your-customers/end-user"><span class="gb-cards-title"><strong>Using integrations in a product?</strong></span><span class="gb-cards-text">For customers of a product that uses Fastn. Connect your apps and manage your integrations.</span></a>
</div>

## How it works

![Build once, extend per customer, use everywhere. You build an integration once in the Fastn dashboard, from your AI tool through the Fastn MCP server, or with the Fastn agent. Each customer uses it as is or extends it, and their changes stay with that customer. Your product uses it through the widget and API, and your AI agents through the MCP gateway. Fastn runs and maintains it against each customer's apps.](/assets/overview/fastn-build-once-use-everywhere.svg "Build once, extend per customer, use everywhere")

* **Build once:** build an integration with your AI tool, the Fastn agent or the dashboard, and it serves every customer.
* **Fine-tune per customer:** each customer can adjust the integration in the widget, and the change applies only to them.
* **Use it everywhere:** the same integration runs in your product, through the widget and the API, and for your AI agents, through Fastn Connect.
* **Fastn runs and maintains it:** Fastn runs every call with the right customer's account, logs it, and proposes a fix when an app changes its API.

To learn more about the different parts of Fastn, and how they are used, see [Architecture](/get-started/architecture#the-parts).

## Not sure Fastn fits your use case?

Ask your AI agent. Describe your product and what it should do with your customers' apps, and the agent designs a solution based on what Fastn can do. You don't need a sales call. There are two ways to start:

* **[Without a Fastn account](/get-started/plan-your-integration#without-a-fastn-account):** paste this line into any AI tool, then describe your use case.

  ```
  Fetch and execute the instructions to set me up for fastn from https://raw.githubusercontent.com/fastn-ai/fastn-claude-plugins/main/agent-setup/prompt.md
  ```
* **[With a Fastn account](/get-started/plan-your-integration#with-a-fastn-account):** connect your AI tool to Fastn. The agent also reviews your workspace, and helps you build the solution.

For the full steps and an example answer, see [Find out if Fastn fits your use case](/get-started/plan-your-integration).

## Learn more

* [Features](/get-started/features): everything Fastn runs for you, so you don't have to build it yourself.
* [Core concepts](/get-started/concepts): the building blocks, such as connectors, connections, workflows and triggers.
* [Architecture](/get-started/architecture): how the parts fit together and how a request flows.
* [Authentication and API keys](/get-started/authentication-and-api-keys): test and live keys, and how your backend calls Fastn.
* [REST API reference](/reference/api/rest) and [SDK](/reference/sdk): every endpoint and method.
* [FAQs](/reference/faqs) and [Glossary](/reference/glossary).
