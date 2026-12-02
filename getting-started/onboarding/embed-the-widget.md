---
description: Setup step 3 and the going-live item after it. Make the widget match your product, then add it to a page of your product.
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

# Set up and add the widget

## Overview

This guide explains how to complete setup step 3, **Set up the widget**, and the going-live item **Add the widget to** your product.

The widget is the panel in your product where your customers find, connect and customize integrations, under your brand, without signing in to Fastn. You add it once. Integrations you add later, and changes to the widget, appear in it without a release of your product.

## Before you start

Before you set up the widget, ensure:

* You've finished [Pick your integrations](choose-integrations.md), so the widget has apps in it.
* To add the widget, you or your developer can change your product's backend and frontend code.
* To create the API key, you have the Owner or Admin role.

## Set up the widget

1. On the onboarding page, open **Set up the widget**.

   **You should see:** **Your widget, inside** your product: a live preview of what your customers see.

2. Make the widget match your product. Click **Customize it in** your AI tool to match your brand, change what the widget shows and says, or build your own layout from a screenshot or a design. Or click **Or change it in the widget builder**.
3. Under **Who adds it to** your product, choose one:
   * **I'll add it**: an API key, two backend calls and one iframe. About 15 minutes.
   * **My developer**: Fastn invites them to your account with the Developer role, and they get the steps ready to copy.
   * **My AI tool**: your AI tool adds the widget to your product's code. Uses no AI credits.

   <figure><img src="../../.gitbook/assets/screens/onboarding-set-up-widget.png" alt="Customize it in Claude and Or change it in the widget builder, then Who adds it to Acme with three choices: I'll add it, selected, My developer, and My AI tool. Below, Next: Go live."><figcaption>Choose who adds the widget to your product.</figcaption></figure>

4. Click **Next: Go live**.

   **You should see:** the onboarding page. **Set up the widget** ticks, and earns 5 AI credits, once the widget loads in your product.

## Add the widget to your product

On the onboarding page, click **Manage widget** next to **Add the widget to** your product. The page has the four parts below, with your own values filled in, ready to copy. To hand it over, click **Send to your developer**, which copies a link to the page.

<figure><img src="../../.gitbook/assets/screens/onboarding-add-widget-developer.png" alt="Add the widget to Acme: four parts, once. Create an API key, In fastn, with a Create a live API key button. Then Register each customer (Backend, once each), Get an embed token (Backend, each sign-in) and Add the iframe to your page (Frontend, once)."><figcaption>The developer's page: four parts, each done once.</figcaption></figure>

### Developer setup

Keep the API key and identity secret on your backend. Only the embed token reaches the browser.

1. **Create an API key.** Click **Create a live API key**. It's a live, full-access key for your backend, with identity verification required. Copy the key and its identity secret: they're shown only once. Store them on your backend, for example as `FASTN_API_KEY` and `FASTN_IDENTITY_SECRET`.

   To give your backend a narrower key, create one with the **Embed backend** preset in **Embed → API keys** instead. It can't call step 2. It registers each customer the first time it gets a token for them, with `createIfMissing`. See [Set up authentication](../../tutorials/developer/set-up-authentication.md) and [Generate embed tokens](../../tutorials/developer/generating-embed-tokens.md).

2. **Register each customer** (backend, once per customer). Send your own id for the customer in `orgId`, and optionally a `tier`. There's no customer yet, so sign only the user: the identity hash is of an empty customer id and the user id, `hmac("\n" + userId)`.

   ```bash
   curl -X POST https://api.fastn.dev/api/v1/orgs \
     -H "Authorization: Bearer $FASTN_API_KEY" \
     -H "x-user-id: <USER_ID>" \
     -H "x-identity-hmac: <IDENTITY_HMAC>" \
     -H "Content-Type: application/json" \
     -d '{"name": "Northwind", "orgId": "northwind", "tier": "pro"}'
   ```

   Later calls name the customer in `x-org-id`, with your `orgId` or Fastn's id for the customer. See [Register with an enforcing key](../../embed/embedding/integration-flow.md#register-with-an-enforcing-key).

3. **Get an embed token** (backend, each time a customer signs in). Name the customer and the user, and sign both with your identity secret. The widget keeps the token fresh for up to 7 days.

   ```javascript
   const hmac = crypto.createHmac("sha256", process.env.FASTN_IDENTITY_SECRET)
     .update(`${orgId}\n${userId}`).digest("hex");   // orgId + "\n" + userId

   const res = await fetch("https://api.fastn.dev/api/v1/embed/token", {
     method: "POST",
     headers: {
       Authorization: `Bearer ${process.env.FASTN_API_KEY}`,
       "x-org-id": orgId,     // your orgId from step 2, or Fastn's customer id
       "x-user-id": userId,
       "x-identity-hmac": hmac,
     },
   });
   const token = (await res.json()).data.token;
   ```

   See [Generate embed tokens](../../tutorials/developer/generating-embed-tokens.md) for every field and error.

4. **Add the iframe** (frontend, once), on the page where customers manage settings:

   ```html
   <iframe
     src="https://api.fastn.dev/api/v1/embed/iframe?token=<token>"
     style="width:100%;height:600px;border:none"
     allow="clipboard-write">
   </iframe>
   ```

5. **Allow your domains.** In the widget builder, set **Allowed Origins** to your product's domains.

   **You should see:** **Widget found in** your product on the developer page, once the widget loads on a page of your product. The preview in Fastn doesn't count.

To start an integration when something happens in your product, your backend also calls a webhook trigger on each event. See [Start an integration from your product's events](../../how-to/events-from-your-product.md).

## About the widget

### What it's made of

| Component | Where it lives | What it does |
| --- | --- | --- |
| Widget | Inside your product | The panel your customers use to connect and customize integrations |
| Widget builder | Fastn | Sets the widget's look, features, and **Allowed Origins** (which sites can show it) |
| API key and identity secret | Your backend | Authenticate your server, and sign which customer and user each call is for |
| Customer | Fastn, registered by your backend | One of your customers; their connections and data stay separate |
| Embed token | Your backend, then your page | Short-lived and for one customer; a new one on every page load |
| Iframe or SDK | Your frontend | Shows the widget with the embed token |

### Ways to do it

| Way | Best when |
| --- | --- |
| Iframe | Anywhere you control HTML: one tag with the embed token |
| SDK | You want events, token refresh, live theming, or your own UI (check the docs for availability) |
| Shareable link | No developer yet: send a customer a link, and revoke it when done |
| MCP URL | Customers want their own AI tools to use their connections |

### Use cases and scenarios

| Use case | How you set it up |
| --- | --- |
| Settings page in a B2B product | The iframe on your settings page, with each embed token minted for the signed-in customer |
| Plans and tiers | Register each customer with a tier and connection limit; show some integrations to specific customers only |
| Integrations that start from your product | Your backend calls a webhook trigger on each event (step 5 of the developer setup) |

## See also

* [Your first customer connects](customers-connect-and-customize.md): the next going-live item.
* [Embedding quickstart](../../tutorials/developer/embedding-quickstart.md): the same setup with a Test key, step by step.
* [How embedding works](../../tutorials/developer/how-embedding-works.md) · [API keys](../../manage/api-keys.md) · [Widget builder](../../embed/widget-builder/README.md)
