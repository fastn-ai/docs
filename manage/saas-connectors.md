---
description: The ways to connect your own product to Fastn, by sending its events, through its API or with callbacks, and the scopes your customers connect under.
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

# Connect your product

**Build → Connect your product → API connector**

<figure><img src="../.gitbook/assets/screens/connect-your-product.webp" alt="Build, Connect your product before setup: tabs API connector and Webhooks, and a panel reading Your product is not connected yet with a Connect your product button"><figcaption><strong>Build → Connect your product</strong> before your product is connected.</figcaption></figure>

> Connect your product through its API or webhooks, so each customer's connection to it can be scoped, and tell fastn where to call your product back. Integrations can't go live until your product is connected.

Every other connector in Fastn represents someone else's app: Shopify, HubSpot, Jira. This page is for the opposite case: **your own product**, through its API or webhooks, registered so that each of your customers has a connection to your product, scoped the way your product is organized.

An integration usually has two ends. One end is the app your customer uses, picked from **Integrations**. The other end is your product, connected here. Workflows read and write both through the same kind of connection. You can explore and build before this is done, but no integration goes live until your product is connected.

### Ways to connect your product

Most products use more than one of these.

| Way | Direction | What you set up |
| --- | --- | --- |
| **Send your product's events to Fastn** | Your product → Fastn | One webhook URL per customer. Each event runs your workflow for that customer's installations. The most common way. See [Send your product's events to Fastn](#send-your-products-events-to-fastn). |
| **Let Fastn call your product's API** | Fastn → your product | Your product's connector and its connection scopes, on the **API connector** tab. See [Register your product's connector](#register-your-products-connector). |
| **Get callbacks from Fastn** | Fastn → your product | A URL on your server that Fastn posts to when something happens for a customer, on the **Webhooks** tab. See [Webhooks](saas-webhooks.md). |

### Send your product's events to Fastn

When something happens in your product for a customer, such as a new order or a signed quote, your product sends it to a webhook URL for that customer, and Fastn runs your workflow with that customer's connections.

You build the webhook once, as a template, and give each customer an instance of it:

1. In **Build → Integrations → Triggers**, create a webhook trigger that runs your workflow.
2. Under **Advanced options**, set **Scope** to **Per installation** to run once for each of the customer's installations, or to **Per connector** to run only for the installations that use, for example, HubSpot.
3. For each customer, call `POST /v1/triggers/<TEMPLATE_ID>/instances` with the customer's `x-org-id`. The response has the customer's own `triggerUrl`.
4. Have your product send that customer's events to their `triggerUrl`.

The full steps, the scopes and the limits are on [Webhook instances and scope](../build/triggers/webhook-instances.md).

The sidebar row shows for Owners and Admins. The page itself opens for Owners, Admins, Developers and Operators, but only Owners and Admins can save a connector or its scopes. The **Webhooks** tab shows for Owners, Admins and Developers; Operators see the connector tab only.

With nothing registered the page reads:

> Your product is not connected yet. Pick the connector for your product, through its API or webhooks, and define connection scopes (e.g. inventory, product) that your customers' connections to it are created under.

### Register your product's connector

**Connect your product** opens the **Connect your product** panel, which takes two things.

| Field | Notes |
| ----- | ----- |
| **Connector \*** | A picker over every connector you can see, except ones already registered here (*Select your product's connector…*). Its helper text is the important part: *"The connector for your own product, through its API or webhooks: the one your customers' connections are made against."* This is not the app you are integrating **with**; it is the one representing **you**. If your product is not in the catalog yet, create its connector first from **Integrations → Connectors → Create connector**. |
| **Connection scopes** | A free-text field with an **Add** button beside it (press Enter or click **Add**). The list starts empty; `inventory` is only the placeholder text. Scopes are lowercased and can be at most 50 characters. Add as many as you need. |

The panel closes with **Cancel** and **Add connector**.

### What a scope is for

The helper text under the scopes field states the rule directly:

> Each customer holds at most one connection per scope (e.g. inventory, product). A widget tags your product's connector with a scope, and installation pins the customer's matching connection.

Three consequences worth being deliberate about:

* **One connection per customer per scope.** A scope is the uniqueness key. A customer cannot hold two `inventory` connections to your product, so a scope is how you stop a customer from accidentally wiring the same thing twice.
* **Widgets tag against a scope.** The [widget](../embed/widget-builder/README.md) names the scope it wants, which is what lets one widget resolve to the right connection for whichever customer is looking at it.
* **Turning on an integration pins the match.** When a customer turns on an integration, the connection matching that scope is the one bound, so the scopes you choose here decide how granular each customer's setup can be.

Pick scopes that name a *capability boundary* in your own product (`inventory`, `product`, `billing`), rather than one scope per customer. Customers are already one axis; scopes are the second axis crossing it.

{% hint style="info" %}
This page sits under **Build**, beside Integrations rather than inside it. Integrations is the catalog of other companies' apps; this is the one connector that is yours. It moved here from Settings (where it was called **SaaS Connectors**), and the old Settings address redirects. Its other tab, **Webhooks**, is where Fastn calls your product back: see [Webhooks](saas-webhooks.md).
{% endhint %}

{% hint style="warning" %}
How a scope behaves once connections exist against it (whether it can be renamed or removed with live customer connections attached) is not documented here. Register a scope you intend to keep, and confirm the behavior in your own workspace before restructuring one that is in use.
{% endhint %}
