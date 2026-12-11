---
title: Connect your product
description: Connect your product to Fastn once, so Fastn can move data between your product and each customer's systems.
gitbook: getting-started/onboarding/connect-your-product.md
---

Connect your product to Fastn once. After that, Fastn moves data between your product and each of your customers' systems, such as their CRM, service desk, store or ERP. It always acts as that customer, with their permissions.

This page uses two examples throughout, both connected to their customers' Salesforce: a quoting (CPQ) app, a traditional SaaS product, and an AI voice assistant, a product built around an AI agent.

## What can you connect?

Any product with a way in. It doesn't need a modern API.

| Your product | Connects through | Example |
| --- | --- | --- |
| Traditional SaaS app | Its API and webhooks | The quoting app |
| AI agent | Fastn's actions, used as the agent's tools through MCP or the API | The AI voice assistant |
| Legacy application | Its database, file transfer (SFTP, FTP) or an MCP server | An older order system that drops nightly files over SFTP |

## Which way does the data move?

There are four patterns, and most products use more than one. In each, data moves by push or by pull:

* **Push:** data is sent the moment something happens, by a webhook or an API call.
* **Pull:** Fastn asks for the data through an API, on a schedule or when it's needed.

You pick push or pull for each side. Fastn handles the customer's side, whichever it is.

### Data in

Fastn reads the customer's system and writes into your product.

**Example:** when a rep starts a quote, the account, opportunity and price list come in from the customer's Salesforce.

* **Push:** Salesforce notifies Fastn the moment the opportunity changes, and Fastn sends it to the quoting app's API or webhook.
* **Pull:** Fastn checks Salesforce for changes on a schedule, or the quoting app calls Fastn's API when a rep opens a quote.

### Data out

Fastn takes data from your product and writes it into the customer's system.

**Example:** when the buyer signs the quote, Fastn marks the Salesforce opportunity as won, with the final amount.

* **Push:** the quoting app sends a "quote signed" webhook to Fastn, and Fastn updates Salesforce through its API.
* **Pull:** Fastn checks the quoting app's API for newly signed quotes every few minutes, then updates Salesforce.

### Two-way sync

A change on either side shows up on the other. Records are matched by a key both sides share, such as a product code or an email.

**Example:** products and prices stay matched, whether they change in Salesforce or in the quoting app.

* **How:** it's data in and data out running together. Each side either pushes its changes by webhook or is checked on a schedule, and Fastn writes each change to the other side through its API or webhook.

### AI agents

Your product's own AI agent works directly in each customer's systems through Fastn, reading and updating records with that customer's permissions.

**Example:** a caller asks the AI voice assistant for a demo. While still on the call, the assistant looks up the caller in Salesforce, creates the lead and books the meeting with the right rep.

* **On request:** someone asks the agent, as in the call above. The agent pulls what it needs from Salesforce and writes back through Fastn's actions, right away.
* **Push:** an event triggers the agent. Salesforce notifies Fastn the moment a new lead is assigned, and Fastn wakes the voice assistant to call the lead back within minutes.
* **Pull:** the agent runs on a schedule. Every morning, it checks Salesforce for leads with no follow-up and calls them.

## What can you build?

The same patterns work with every system your customers run. These four need the most per-customer setup, because every company runs them its own way. Each page has one use case for each pattern.

| System of record | Tools | SaaS products that need it |
| --- | --- | --- |
| [CRM](/get-started/onboarding/connect-your-product/crm) | Salesforce, HubSpot, Dynamics 365 | AI sales reps (SDRs), quoting (CPQ), call recording, sales compensation, customer success |
| [Service](/get-started/onboarding/connect-your-product/service) | ServiceNow, Jira, Zendesk | AI support agents, monitoring, security scanning, product management |
| [Commerce](/get-started/onboarding/connect-your-product/commerce) | Shopify, BigCommerce, Akeneo | Shipping, inventory, returns, loyalty, product information (PIM) |
| [ERP](/get-started/onboarding/connect-your-product/erp) | NetSuite, Sage Intacct, SAP | Field service, bill payments (AP automation), subscription billing, financial planning (FP&A) |

## How do you set it up?

You connect your product once, as a [connector](/build/integrations/connectors). Each of your customers then connects their own account.

### 1. Build the connector

During onboarding, Fastn researches your product and shows what it found: what it does, its data, its API and its webhooks. You confirm or edit it, then pick how to build the connector:

* **Already in Fastn's catalog:** nothing to build.
* **From your AI tool:** build it from Claude, ChatGPT, Gemini or Cursor, through the [Fastn MCP server](/build/building-from-your-ai-agent). No Fastn AI credits used.
* **With the Fastn agent:** Fastn builds it from your API docs or OpenAPI file. Uses Fastn AI credits, on the Scale and Enterprise plans.
* **By hand:** add actions one by one, or paste a curl command.
* **Import:** bring in a connector from another Fastn workspace.
* **Request:** Fastn's team builds it for you.

Private API? Upload its OpenAPI file, or build it from your AI tool or by hand, and add your webhooks so your events reach Fastn. No API or webhooks at all? Your AI coding tool can build them in your product's code: see [Get your product ready to connect](/get-started/onboarding/connect-your-product/get-your-product-ready-to-connect). Or connect through your database, file transfer or an MCP server.

### 2. Test, publish and register

1. **Test:** connect your own test account and run each action until it shows **Live tested**.
2. **Publish:** publish the connector to Live. Go to **Integrations → Connectors**, open your connector, and on **Overview → Versions** click **Publish to live**. Customers only run the Live version.
3. **Register:** add it as your [product connector](/build/saas-connectors), so your customers can connect to it. Go to **Build → Connect your product**, click **Connect your product**, pick your connector, add its connection scopes, then click **Add connector**.

## In the onboarding

Connecting your product is the optional going-live item **Connect** followed by your product's name. An admin does it.

1. On the onboarding page, click **Open** next to **Connect** your product. Fastn checks whether it already has a connector for your product. If it does, there's nothing to build.
2. If Fastn has no API docs for your product, it asks **How should fastn connect to** your product? first. Pick what you have today, then click **Continue**:
   * **We have an API**: paste a docs link, or upload an OpenAPI file if the API isn't public. Fastn builds the connector from it.
   * **We have nothing yet**: Fastn gives you a prompt that has your AI coding tool build the bare minimum in your product's code. See [Get your product ready to connect](/get-started/onboarding/connect-your-product/get-your-product-ready-to-connect).
   * **Connect to our database or files instead**: Fastn reads the data directly through a database or SFTP connection, with no code. Good for syncing data out; real-time events and writing back need an API or webhooks.

   Not sure? **Talk to us** emails the Fastn team.

   ![How should fastn connect to Osano? Three choices: We have an API, We have nothing yet, and Connect to our database or files instead. Below: Not sure? Talk to us, Other ways to connect, Do it later, and a Choose an option button.](/assets/screens/onboarding-how-should-fastn-connect.png "When Fastn has no API docs for your product, it asks what you have.")
3. Choose who builds the connector:
   * **Your AI tool** (recommended): Claude, ChatGPT, Gemini, Cursor and more. About 25 minutes, and no Fastn AI credits.
   * **The Fastn agent**: does it for you, using Fastn AI credits. On Scale and Enterprise. On Launch, this option reads **Upgrade to use the fastn agent**.
   * **Start small**: the Fastn agent builds two actions now, and the rest later. Also on Scale and Enterprise.

**Do it later** leaves the item for later. It earns no Fastn AI credits.

## Common questions

### Does work have to start from an event in my product?

No. Work can start from an event in your product, a change in the customer's system, a schedule, or an AI agent.

### Do I need webhooks?

No. Pull works with your API alone. Webhooks make it instant.

### What if my API is private, or I don't have one?

For a private API, upload its OpenAPI file, or build the connector from your AI tool or by hand. With no API or webhooks at all, your AI coding tool can add them to your product's code: see [Get your product ready to connect](/get-started/onboarding/connect-your-product/get-your-product-ready-to-connect). You can also connect through your database, file transfer or an MCP server.

### Can each of my customers use a different system?

Yes. Each customer connects the system they already use, set up their own way.

### My product is an AI agent. Does this work?

Yes. Your agent uses Fastn's actions as its tools, through MCP or the API, and acts in each customer's systems with their permissions.
