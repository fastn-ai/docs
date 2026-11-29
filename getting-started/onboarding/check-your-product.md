---
description: Setup step 1. Fastn reads your product's site, and you confirm what it found.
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

# Check your product

## Overview

This guide explains how to complete setup step 1, **Check your product**.

Fastn reads your product's site to learn what it does, its API, the apps your customers use and your competitors. Fastn uses what it finds to suggest your integrations in step 2 and to build them later, so the more accurate it is, the better the suggestions. This step earns 15 AI credits.

## Before you start

Before you check your product, ensure:

* You've answered the two questions at the start of onboarding: your product's domain, and your role. See [Set up Fastn](README.md#setup-steps).

## Check your product

1. On the onboarding page, next to **Check your product**, click **Start**.

   Fastn reads your product's site. It usually takes one to three minutes.

2. On **Here's what we found**, review each row:
   * What your product does, and who your customers are.
   * **Objects your customers will sync**, such as contacts or orders.
   * **Integrations you offer** today.
   * **Where are your API docs?**
   * **Webhooks** your product sends.

   Where Fastn read something on a page, the row links that page.

3. For each row, click **Looks right**, or click **Edit** to correct it. To add something Fastn missed, click **Add more**. You can also tell the Fastn agent what to change in your own words, or paste a link to your docs for it to read.
4. Click the button to go on.

   **You should see:** step 2, **Pick the integrations your customers need**. If your role isn't a developer or engineering lead, you see two short screens first: what your market says about integrations, and **How your integrations stack up**, which compares the apps your customers use with what you and your competitors offer.

{% hint style="info" %}
If Fastn read the wrong company, click **Use a different domain**. If it couldn't read your site, click **Tell us about your product** and answer a few questions instead.
{% endhint %}

### If Fastn finds no API

If Fastn found no API docs and no webhooks, it asks **How should fastn connect to** your product before you go on. Pick what your product has today:

* **We have an API**: share a docs link, or upload an OpenAPI file if the API isn't public.
* **We send webhooks**: name the events your product sends.
* **We have nothing yet**: Fastn helps you add the bare minimum later. See [Get your product ready to connect](get-your-product-ready-to-connect.md).
* **Connect to our database or files instead**: read-only access, with no code.

<figure><img src="../../.gitbook/assets/screens/onboarding-how-should-fastn-connect.png" alt="How should fastn connect to Osano? Three choices: We have an API, We have nothing yet, and Connect to our database or files instead. Below: Not sure? Talk to us, Other ways to connect, Do it later, and a Choose an option button."><figcaption>The same question, as it appears later under <strong>Connect</strong> your product. In step 1 it also offers <strong>We send webhooks</strong>.</figcaption></figure>

## See also

* [Pick your integrations](choose-integrations.md): setup step 2.
* [Connect your product](connect-your-product.md): how Fastn connects to your product, and the ways to build its connector.
