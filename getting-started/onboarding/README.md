---
description: Set up Fastn from sign-up to your first customer connecting an app in your product. Seven items, in order, with who does each.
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

# Set up Fastn

## Introduction

This guide takes you from signing up to your first customer connecting an app inside your product. Fastn walks you through it in the dashboard, on the onboarding page, **Your integrations, from setup to live**. It opens when you first sign in.

When you finish, your product shows the Fastn widget, and your customers can connect the apps you picked.

<figure><img src="../../.gitbook/assets/screens/onboarding-plan.png" alt="The onboarding page, Your integrations, from setup to live, 5 of 7 done. Setup: Check your product with a Start button, then Pick your integrations and Set up the widget, both ticked. Go live: Add the widget to Acme and Your first customer connects, both ticked."><figcaption>The onboarding page. An item ticks on its own when it's done.</figcaption></figure>

## Overview

Onboarding has seven items: three **Setup** steps you do in Fastn, then four **Go live** items in your product. Two of the Go live items are optional.

| # | Item | Who does it | Done when | AI credits |
| --- | --- | --- | --- | --- |
| 1 | [Check your product](check-your-product.md) | You | You confirm what Fastn found about your product | 15 |
| 2 | [Pick your integrations](choose-integrations.md) | You | Your widget offers at least one app | 10 |
| 3 | [Set up the widget](embed-the-widget.md#set-up-the-widget) | You | The widget loads in your product | 5 |
| 4 | [Add the widget to your product](embed-the-widget.md#add-the-widget-to-your-product) | Your developer | The widget loads on a page of your product | – |
| 5 | [Your first customer connects](customers-connect-and-customize.md) | You, as a test customer | A customer connects an app | – |
| 6 | [Connect your product](connect-your-product.md) (optional) | An admin | Your product's connector is registered | – |
| 7 | [Build an integration](build-an-integration.md) (optional) | You | A workflow runs in one of your widgets | 20 |

Each item ticks when it's done, wherever you do it: on the onboarding page, elsewhere in the dashboard, or from your AI tool. The AI credits you earn are added to your account. See [Billing and limits](../../manage/billing.md#credits).

## Before you begin

Before you start onboarding, ensure you have:

* **A Fastn account.** Sign up at [app.fastn.dev](https://app.fastn.dev/?signup=1). The free Launch plan is enough, except for building with the Fastn agent, which needs Scale or Enterprise.
* **Your product's domain,** such as `yourproduct.com`. Fastn reads your product's site in step 1.
* **An AI tool, such as Claude, ChatGPT or Cursor** (recommended). You can do most steps from it, and building in your own AI tool uses no AI credits. See [Build from your AI tool](../../build/building-from-your-ai-agent.md).
* **A developer, or access to your product's code,** for item 4.

## Setup steps

The first time you open onboarding, Fastn asks two questions:

1. **Is this your product?** Confirm your product's domain, or enter it if you signed up with a personal email.
2. **What's your role?** Pick **Founder or CEO**, **CTO or engineering lead**, **Developer or solutions engineer**, **Product or partnerships**, or **Something else**.

   Your role changes the path. A CTO, engineering lead or developer gets a shorter step 1 and is pointed to their AI tool first, because they add the widget themselves. Anyone else also sees how your integrations compare with your competitors'.

Then follow the items in order:

1. **[Check your product](check-your-product.md).** Fastn reads your product's site, and you confirm what it found.
2. **[Pick your integrations](choose-integrations.md).** Pick the apps your customers use. Each one that's in Fastn appears in your widget, ready for customers to connect.
3. **[Set up the widget](embed-the-widget.md#set-up-the-widget).** Make the widget match your product, and choose who adds it.
4. **[Add the widget to your product](embed-the-widget.md#add-the-widget-to-your-product).** Your developer creates an API key, adds two backend calls and adds one iframe.
5. **[Your first customer connects](customers-connect-and-customize.md).** You open your product as a test customer, and connect an app in the widget.
6. **[Connect your product](connect-your-product.md)** (optional). Needed only when an integration reads or writes your product's own data.
7. **[Build an integration](build-an-integration.md)** (optional). Makes an app sync or automate something, not just connect.

## Check that it worked

You're live when both of these are true:

* Item 4 shows **Widget found in** your product.
* Item 5 shows **Live in** your product, with at least one customer connected.

To see your progress at any time, click **Get started** at the bottom of the sidebar. The checklist shows each item, what it did, a **Docs** link, and where it lives in the dashboard, under **In the app**. **See all steps** opens the onboarding page.

<figure><img src="../../.gitbook/assets/screens/onboarding-get-started-panel.png" alt="The Get started panel, 5 of 7 done and 35 of 50 AI credits earned. Check your product is expanded with a Start button, a Docs link and In the app: Settings, General. The other items are listed below, then Do the steps in your AI tool and See all steps."><figcaption>The <strong>Get started</strong> checklist, opened from the sidebar.</figcaption></figure>

## Troubleshooting

### Fastn couldn't read your product's site

The research failed, or found too little. Click **Tell us about your product** and answer a few questions instead, or click **Use a different domain**. See [Check your product](check-your-product.md).

### Fastn found no API for your product

Fastn asks **How should fastn connect to** your product. If your product has no API or webhooks yet, choose **We have nothing yet**. See [Get your product ready to connect](get-your-product-ready-to-connect.md).

### The button reads "Pick an app that is in fastn"

None of the apps you picked has a connector in Fastn yet, so none can go in your widget. Pick at least one app marked **In fastn**. See [Pick your integrations](choose-integrations.md).

### The widget isn't found

Item 4 ticks only when the widget loads on a page of your product, not in the preview. Check that the page is on a domain listed in the widget builder's **Allowed Origins**. See [Troubleshooting](../../tutorials/developer/troubleshooting.md).

## Next steps

* [Quickstart: your first integration](../quickstart.md): build and test an integration from your AI tool in about five minutes.
* [Find out if Fastn fits your use case](../plan-your-integration.md): ask your AI agent how to build what you need.
* [Set up your organization](../../tutorials/saas-admin/setting-up-your-organization.md): invite your team and review your plan.

For help, ask the Fastn agent at `/agent`, or contact the Fastn team from the help menu in the dashboard.
