---
description: Onboarding's three setup steps and four going-live items, what each one does, and the AI credits it earns.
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

Onboarding takes you from signing up to a customer connecting an app inside your product. It opens after you sign up, at **Your integrations, from setup to live** (`/onboarding`), and has two parts: **Setup**, three steps you do in Fastn, and **Go live**, four items that happen in your product, two of them optional.

Each item ticks itself when it's done, wherever you do it: in onboarding, elsewhere in the dashboard, or from your AI tool.

<figure><img src="../../.gitbook/assets/screens/onboarding-plan.png" alt="The onboarding page, Your integrations, from setup to live, 5 of 7 done. Setup: Check your product with a Start button, then Pick your integrations and Set up the widget, both ticked. Go live: Add the widget to Acme and Your first customer connects, both ticked."><figcaption>The onboarding page. Each item shows what it did once it's done.</figcaption></figure>

### Before setup

The first time you open onboarding, Fastn asks two questions:

1. **Is this your product?** Confirm your product's domain, or enter it if you signed up with a personal email. Fastn reads that site in step 1.
2. **What's your role?** Pick **Founder or CEO**, **CTO or engineering lead**, **Developer or solutions engineer**, **Product or partnerships**, or **Something else**.

Your role changes the path. A CTO, engineering lead or developer gets a shorter step 1 and is pointed to their AI tool first, because they add the widget themselves. Anyone else also sees **How your integrations stack up**: the apps your customers use, compared with what you and your competitors offer.

### Setup

| Step | What you do | Done when | AI credits |
| --- | --- | --- | --- |
| **1. Check your product** | Fastn reads your product's site for your API, your competitors and the apps your customers use. It takes one to three minutes. Then, on **Here's what we found**, click **Looks right** or edit each row. If Fastn found no API docs and no webhooks, it asks **How should fastn connect to** your product: **We have an API**, **We send webhooks**, **We have nothing yet**, or **Connect to our database or files instead**. | You confirm what Fastn found | 15 |
| **2. Pick your integrations** | Pick every app your customers need. Each app that has a connector in Fastn appears in your widget, ready for customers to connect, with nothing to build. You need at least one pick to go on. See [Pick your integrations](choose-integrations.md). | Your widget offers at least one app, or the whole catalog is on | 10 |
| **3. Set up the widget** | Make the widget match your product, and choose who adds it: **I'll add it**, **My developer** or **My AI tool**. See [Set up and add the widget](embed-the-widget.md). | The widget loads in your product, or a customer connects through it | 5 |

### Go live

| Item | What happens | Done when | AI credits |
| --- | --- | --- | --- |
| **Add the widget to** your product | Your developer follows four parts: create an API key, register each customer, get an embed token, and add the iframe. See [Set up and add the widget](embed-the-widget.md#developer-setup). | The widget loads on a page of your product | 0 |
| **Your first customer connects** | You open your product as a test customer and connect an app in the widget. See [Your first customer connects](customers-connect-and-customize.md). | A customer connects an app | 0 |
| **Connect** your product (optional) | An admin connects your product's API to Fastn as a connector. Needed when an integration reads or writes your product's data. See [Connect your product](connect-your-product.md). | Your product is connected | 0 |
| **Build an integration** (optional) | Pick an app and say what it should do, so it syncs or automates, not just connects. Build it in your AI tool on every plan, or with the Fastn agent on Scale and Enterprise. See [Pick your integrations](choose-integrations.md#build-an-integration). | A workflow runs in one of your widgets | 20 |

### Track your progress

The **Get started** card at the bottom of the sidebar shows how many of the seven items are done. Click it to open the checklist. Each item shows what it did, a **Docs** link, and where it lives in the dashboard, under **In the app**. **See all steps** opens the onboarding page, and **Do the steps in your AI tool** shows how to do them from your AI tool instead.

<figure><img src="../../.gitbook/assets/screens/onboarding-get-started-panel.png" alt="The Get started panel, 5 of 7 done and 35 of 50 AI credits earned. Check your product is expanded with a Start button, a Docs link and In the app: Settings, General. The other items are listed below, then Do the steps in your AI tool and See all steps."><figcaption>The <strong>Get started</strong> checklist, opened from the sidebar.</figcaption></figure>

### AI credits

Onboarding can earn up to 50 AI credits: 15, 10, and 5 for the setup steps, and 20 for building an integration. The top bar of the onboarding page shows how many you've earned. They are used after any monthly credits and never expire. Launch has no monthly AI credits from 1 December 2026, and Launch accounts created from 25 November 2026 start with none, so these are a Launch account's only AI credits. Building in your own AI tool uses none. See [Billing and limits](../../manage/billing.md#credits).

To build a first integration outside onboarding, see [Quickstart: your first integration](../quickstart.md).

To find out if Fastn fits your use case before you build, see [Find out if Fastn fits your use case](../plan-your-integration.md).

**Get help:** ask the Fastn agent questions at `/agent`, on every plan (on Launch, Home links to it as **Ask the Fastn agent a question**), or contact the Fastn team from the help menu in Fastn.

### In this section

* [Pick your integrations](choose-integrations.md)
* [Set up and add the widget](embed-the-widget.md)
* [Your first customer connects](customers-connect-and-customize.md)
* [Connect your product](connect-your-product.md)
