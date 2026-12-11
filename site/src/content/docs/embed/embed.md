---
title: Embed
description: Put the integrations widget inside your product, scoped to each customer, with an iframe, the SDK or a share link.
gitbook: embed/README.md
---

![Stage 3, Embed: the app developer embeds the widget and issues a token per customer](/assets/lifecycle/fastn-lifecycle-3-embed.svg "Where Embed fits in the integration lifecycle")

## What does it do?

Embed puts one widget inside your product. Your customers browse the integrations you offer, sign in to their own accounts, and adapt each integration to how they work, under your branding and without a Fastn account. Each session is scoped to one customer by a token your backend issues, so customers only ever see their own connections.

## Who is it for?

| Role | What they use Embed for |
| --- | --- |
| **App developer** | Add the widget to the product and issue a token per customer from the backend |
| **Product owner** | Choose which integrations customers see, what they may change, and how the widget looks |
| **Customer success** | Send a share link so a customer can connect before the embed ships |

## How do I use it?

<div class="gb-tabs">

<div class="gb-tab" data-title="Iframe">

One HTML tag, with a token minted by your backend for the signed-in customer.

```html
<iframe
  src="https://api.fastn.dev/v1/embed/iframe?token=YOUR_EMBED_TOKEN"
  style="width:100%; height:600px; border:none"
  allow="clipboard-write"
  referrerpolicy="strict-origin-when-cross-origin"
></iframe>
```

[Iframe](/embed/embedding/iframe) · [Embed token API](/embed/embedding/token-api) · [Embedding quickstart](/embed/embedding/embedding-quickstart)

</div>

<div class="gb-tab" data-title="SDK">

The SDK mounts the same widget and adds events when a customer connects an app, silent token refresh, live theming and modal mode.

[SDK](/embed/embedding/sdk) · [SDK reference](/reference/sdk)

</div>

<div class="gb-tab" data-title="Share link">

No code. In **Embed → Widget → Embed**, pick a customer and create a share link with an expiry. Right for pilots and for customers who are waiting on your embed. Treat the link as a secret.

[Shareable links](/embed/embedding)

</div>

</div>

## Before you go live

Mint tokens per customer on your backend, brand the OAuth consent screen with your own OAuth app, and test as a real customer. The full list is in the [Go-live checklist](/embed/production-checklist).

## Example prompts

Your AI tool can set up the customer-facing side too:

| Job | Prompt |
| --- | --- |
| Create the widget | *Create a widget offering the HubSpot and Stripe integrations, and give me the embed snippet.* |
| Add a test customer | *Create a test customer called Acme so I can try the widget as them.* |
| Check what customers see | *Which integrations does the widget offer, and which can customers change?* |

## Questions?

* Who can see what: [Customers and isolation](/embed/embedding/understanding-tenancy).
* Keys and headers: [API keys](/embed/api-keys).
* What your customers see: [Using integrations in the widget](/for-your-customers/end-user).

## Works with

* [Build](/build/build): the integrations the widget offers.
* [Operate](/operate/overview): each customer's health once they connect.

## The widget screen

**Embed → Widget** · `/widgets`

Everything under Build exists so that this screen can do its job. The widget is the only part of Fastn your customers ever touch: they browse the integrations you offer, authorize their own accounts, and configure what syncs, inside your product, under your branding.

Two pages cover it:

<div class="gb-card">

[Widget builder](/embed/widget-builder)

</div>

<div class="gb-card">

[Embedding the widget](/embed/embedding)

</div>

### There is no widget list

**Widget** in the sidebar opens `/widgets`, which *is* the builder. There is no separate list page: the **INTEGRATIONS** panel inside the builder is the list of what your widget offers. The badge in the builder header reads **Live** when everything is saved, and **Unsaved changes** while you have edits that are not published yet.

### The preview

The preview renders the widget at **Mobile**, **Tablet** and **Desktop** widths, with **Tablet** selected by default. The customer selector at the top right, defaulting to **View as admin**, renders the widget as any one of your customers, so you can see their actual connection states rather than a mock-up.

A **Preview language** switch, defaulting to **English**, shows the widget as a customer whose page is set to that language would see it. It lists the common languages plus every language you translated. A view picker (**Saved configs**, **Custom pages**) opens on the UI that is live for customers; pick another to get **Use for customers**, or **Review draft** for a draft. Viewing as a customer, the picker shows the live UI with a **Live** badge.

**Preview** opens the widget on its own page in a new tab, away from the builder panel, at `/widgets/hub` (it carries the customer picked in the selector). Use it to see the widget at full size, or to check it without the configuration panel beside it.

:::caution
**The preview is not a link you can send to a customer.** It is a page inside your own dashboard and it needs a Fastn login, so a customer opening it sees nothing. To put the widget in front of someone who has no Fastn account, create a [shareable link](/embed/embedding#shareable-links) instead - that is the one that works for them.
:::

### Saving, discarding and resetting

The sticky footer carries **Reset** on the left, **Discard changes** (only while you have unsaved edits) and **Save and publish** on the right.

* **Save and publish** pushes your changes to the live widget.
* **Discard changes** drops your unsaved edits and puts the builder back to the configuration that is published right now. Nothing your customers see changes.
* **Reset** (and **Widget actions** ⋯ → **Reset to defaults**, which does the same) opens **Reset widget to defaults?**. After you type `RESET`, it throws away the whole configuration (sections, integrations, templates and theme) and publishes the defaults straight away.

:::caution
**Reset is not undo.** It publishes the defaults to every customer using the widget, immediately, with no draft step, and it cannot be undone. To abandon edits you have not saved, use **Discard changes** instead.
:::
