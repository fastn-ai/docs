---
description: Your product has no API or webhooks yet. Your AI coding tool works out what it should expose, builds it in your code, and connects it to Fastn.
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

# Get your product ready to connect

## Overview

This guide explains how to connect your product to Fastn when it has no API and no webhooks yet.

Fastn builds your product's connector from its API, so a product without one has nothing to build from. Instead, Fastn gives you a prompt to run in your AI coding tool, inside your product's code. It uses the **product\_integration\_surface** skill from the Fastn MCP server to work out the smallest set of endpoints and events your integrations need, build them in your code, and register them in Fastn as your product's connector.

Your product stays generic: it exposes its own events, endpoints and records. Everything specific to HubSpot, Salesforce or any other app stays in Fastn.

## Before you start

Before you get your product ready to connect, ensure:

* You've picked your integrations in [setup step 2](choose-integrations.md). The skill builds what those integrations need, and stops if you haven't picked any.
* You have the Owner or Admin role in Fastn. Only an admin can register your product's connector.
* An AI coding tool, such as Claude Code, Cursor or GitHub Copilot, is open in your product's repository and connected to the [Fastn MCP server](../../build/building-from-your-ai-agent.md).

If your product has an API but its docs aren't public, you don't need this guide: upload an OpenAPI file instead. See [Connect your product](connect-your-product.md).

## Make your product ready and connect it

1. In onboarding, go to **Connect** your product, and click **Open**.

   If Fastn has no API docs for your product, it asks **How should fastn connect to** your product?

   <figure><img src="../../.gitbook/assets/screens/onboarding-how-should-fastn-connect.png" alt="How should fastn connect to Osano? Three choices: We have an API, We have nothing yet, and Connect to our database or files instead. Below: Not sure? Talk to us, Other ways to connect, Do it later, and a Choose an option button."><figcaption>Pick what your product has today.</figcaption></figure>

2. Select **We have nothing yet**, and click **Continue**.

   **You should see:** **Get** your product **ready to connect**, with a prompt for your AI tool.

   <figure><img src="../../.gitbook/assets/screens/onboarding-get-ready-to-connect.png" alt="Get Osano ready to connect: Osano has no API or webhooks yet. A prompt card with Your AI tool set to Claude, the line Run it inside Osano's code, a three-line prompt that uses fastn's product_integration_surface skill, Copy the prompt and Open Claude buttons, and a link reading fastn not in Claude yet? Add it. Below: Have API docs or an OpenAPI file now? Add them, and Do it later."><figcaption>The prompt to run in your product's code.</figcaption></figure>

3. In **Your AI tool**, select the tool you'll use. If Fastn isn't connected to it yet, click **fastn not in** your tool **yet? Add it**.
4. Click **Copy the prompt**. The prompt reads:

   ```
   Make <your product> ready for fastn integrations.
   Use fastn's product_integration_surface skill. It reads my fastn setup journey (getSetupJourney).
   Ask me anything it can't work out from the code, then build it.
   ```

5. Paste the prompt into your AI coding tool, in your product's repository.

   The skill reads what you set up in Fastn: your product, the integrations you picked, and the data they move. Then it reads your code: your stack, how each customer's data is kept apart, your auth, and any events, endpoints or audit logs you already have.

6. Answer its questions. It asks at most five, in one message, each with a recommended default, for example whether changes should sync in real time or on a schedule.
7. Review the plan, and reply **yes** to build it. The plan lists the events, endpoints and data mappings it will add, what it reuses from your code, and the defaults it assumed. It writes no code until you approve.

   **You should see:** the skill building in your repository, then running its tests.

8. Let the skill register the result in Fastn. It creates your product's connector with an action for each endpoint and a trigger for each event, maps standard records such as contacts to Fastn's unified APIs, and registers the connector as your product.
9. Watch the onboarding screen while the skill tests each flow. Each event and action ticks as it reaches Fastn.

   **You should see:** **Connect** your product ticked on the onboarding page.

The skill never pushes, deploys or opens a pull request unless you ask it to. Review its changes and ship them through your usual process.

{% hint style="info" %}
If you find API docs or an OpenAPI file later, click **Have API docs or an OpenAPI file now? Add them** on the same screen, and Fastn builds the connector from them instead.
{% endhint %}

## What the skill builds

The skill reuses what your product already has before it adds anything. It builds only what your picked integrations need:

| Your integrations need to | The skill adds |
| --- | --- |
| Send changes from your product as they happen | Events recorded with each change, and signed webhook delivery to Fastn, with retries |
| Read records from your product | List endpoints that return only what changed since a given time, and get-by-id endpoints |
| Write into your product | Endpoints for each action, such as create or update, that are safe to repeat |
| Match records across apps | Upserts by a shared key, such as an email |
| Connect each customer | API keys for each of your customers, and their connection in Fastn, created when the customer is |

Every endpoint is limited to one customer's data, and the skill tests that a second customer can't see the first one's. It also serves an OpenAPI document, so your API docs stay in step with the code.

## See also

* [Connect your product](connect-your-product.md): the data patterns, and the other ways to connect.
* [Build from your AI tool](../../build/building-from-your-ai-agent.md): connect your AI tool to the Fastn MCP server.
* [Unified APIs](../../build/unified-apis/README.md): how one mapping serves every app in a category.
