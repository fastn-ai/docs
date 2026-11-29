---
description: Going-live item. Connect an app in your product as a test customer, the way your customers will.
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

# Your first customer connects

## Overview

This guide explains how to complete the going-live item **Your first customer connects**.

You open your product as a test customer and connect an app in the widget, the way your customers will. It checks your product, the widget, the connection and the integration together. Fastn counts you as live when a customer connects.

## Before you start

Before you connect as your first customer, ensure:

* The widget is in your product. See [Add the widget to your product](embed-the-widget.md#add-the-widget-to-your-product).
* You can sign in to your product as a test customer, and to an account in one of the apps you picked.

## Connect as your first customer

1. On the onboarding page, open **Your first customer connects**.

   **You should see:** **Try it as your first customer**.

2. Click **Open** your product, and sign in as a test customer where the widget is embedded.
3. In the widget, click **Connect** on one of the apps you picked, then sign in to it on the app's own page and approve access.
4. Customize it the way your customers will: what syncs, and which fields. Click **Save**.

   **You should see:** each event from your product under **Live in** your product on the onboarding page: widget loaded, connected, customized and first run.

   <figure><img src="../../.gitbook/assets/screens/onboarding-first-customer.png" alt="Try it as your first customer: three steps in Acme as a test customer, an Open Acme button, and below it Live in Acme, 1 customer connected, with the event cin8 connected Cin7 Core, signed in on Cin7 Core's own page."><figcaption>Each real event from your product appears under <strong>Live in</strong> your product.</figcaption></figure>

5. Click **Finish**. It unlocks once a customer connects.

{% hint style="info" %}
If the customer can't run integrations, check that it's active. A customer in **Pending admin activation** can't run integrations until an admin activates it. See [Customers](../../operate/customers.md).
{% endhint %}

## About customer connections

Each customer connects their own accounts in the widget, and adjusts each integration to how they work. Integrations then run for each customer with that customer's own connections and settings.

### What it's made of

| Component | What it is |
| --- | --- |
| Customer | One of your customers. It must be Active before its integrations run |
| Connection | A customer's signed-in account on one app |
| Configuration | A customer's own direction, field mappings, and filters, copied from the integration's configuration template |
| Widget assistant | The customer describes a change in plain words and reviews it before saving |
| Insights and alerts | Runs, records, errors, and connection health, with failure and threshold alerts |

### Ways to do it

| Way | How the customer connects |
| --- | --- |
| In the widget | **Connect**, sign in on the app's own page, then **Authorize** |
| Shareable link | Opens a link you send |
| Created for them | Your backend creates the connection with credentials you already hold ([Set up and add the widget](embed-the-widget.md)) |
| A second account | **Add another connection**, where the integration allows it |

### Use cases and scenarios

| Use case | What the customer does |
| --- | --- |
| Different field names | Maps their "Region" field to your "Territory" |
| Only some records | Adds a filter, for example only deals above a value |
| One way instead of two | Turns off one direction of a two-way sync |
| A change in plain words | Asks the widget assistant, then reviews each labeled change |
| Something broke | Sees it in **Insights**, or reconnects an expired connection |

### What to know

* **Activate customers.** A customer in **Pending admin activation** can't run integrations until an admin activates it.
* **First-time setup.** A configurable integration needs its first configuration made once by your team (Operator role or higher). Until then, the customer's **Configure** shows "No configuration found for this widget".
* **Changes apply on the next run.** Records already synced keep their old values.
* **The widget assistant** opens from the sparkle button at the bottom right of the widget (**Ask the assistant**). It can add or remove fields, narrow which records sync, fix field pairings, and change direction. It can't add an app you don't offer, re-sync old records, change the schedule, or add custom logic.
* **Limits.** Customers share your plan's limits. Change one customer's in **Settings** → **Billing** → **Customize customer limits**.

## See also

* [Connect your product](connect-your-product.md) and [Build an integration](build-an-integration.md): the optional going-live items.
* [Customize an integration](../../tutorials/end-user/customizing-your-integrations.md): what your customers see.
* [Manage customers](../../tutorials/saas-admin/managing-customers.md) · [Connection statuses](../../build/connections/statuses.md) · [Troubleshooting](../../operate/troubleshooting.md)
