---
title: Start an integration from your product's events
description: Start a workflow for the right customer whenever something happens in your product.
gitbook: how-to/events-from-your-product.md
---

## Overview

This guide explains how to run a workflow for a customer whenever something happens in your product, such as a new order.

Use it when an event in your product should update a customer's apps, for example adding each new order to their HubSpot. Your backend sends the event to a webhook trigger, signed for that customer, and Fastn runs the workflow with that customer's setup.

![Running an integration for one customer: your backend calls Fastn with x-org-id, Fastn loads that customer's setup, calls their apps, and returns the result or an execution id.](/assets/diagrams/run-for-a-customer.svg "The signed x-org-id tells Fastn whose setup to use.")

## Before you start

Before you send events to Fastn, ensure:

* You have a published workflow that takes the event as its input. See [Test and release](/build/lifecycle).
* You have an API key with **Verify caller identity (HMAC)** set to **Monitor only** or **Enforce**, and its identity secret. See [Verify caller identity](/embed/api-keys/identity-verification).
* The customer has connected the apps the workflow uses.

## Send your product's events to a workflow

### Create the webhook trigger

1. Go to **Integrations → Triggers**, and click **Add trigger → Webhook**.
2. Enter a name for the trigger.
3. Add a route, and select your workflow as its **Workflow**.
4. Under **Advanced options**, set **Authentication** to API key.
5. Click **Create trigger**.
6. In the trigger's row menu, click **Copy URL**, and store the URL in your backend's environment, such as `FASTN_ORDER_WEBHOOK_URL`.

   **You should see:** the new trigger in the list.

You can also ask the Fastn agent to create the trigger: *"Add a webhook trigger that runs the add-order-to-HubSpot workflow."*

### Send events from your backend

:::caution
`x-org-id` names the customer only when the key's identity verification is **Monitor only** or **Enforce**, or the call carries `x-identity-hmac`. Otherwise, the headers are only passed through to the workflow, and don't name the customer.
:::

1. In your backend, sign the customer and user ids with your identity secret, and send the event to the trigger's URL. Name the customer in `x-org-id` and the user in `x-user-id`.

   The JSON body arrives in the workflow as `ctx.input`.

   ```javascript
   const crypto = require("crypto");

   async function sendOrderEvent({ customerId, userId, order }) {
     const hmac = crypto.createHmac("sha256", process.env.FASTN_IDENTITY_SECRET)
       .update(`${customerId}\n${userId}`)
       .digest("hex");

     await fetch(process.env.FASTN_ORDER_WEBHOOK_URL, {
       method: "POST",
       headers: {
         "Content-Type": "application/json",
         "x-api-key": process.env.FASTN_API_KEY,
         "x-org-id": customerId,
         "x-user-id": userId,
         "x-identity-hmac": hmac,
       },
       body: JSON.stringify(order),
     });
   }
   ```

2. Trigger an event in your product, such as placing a test order.

   **You should see:** the event in **Operate → Logs → Events**, and the run in **Operate → Logs → Executions**.

:::note
If a delivery fails, Fastn retries it with the trigger's **Max attempts** and **Backoff strategy**. Deliveries that run out of retries wait in the dead-letter queue, and the trigger's row counts them as **Dead-lettered**. To replay or delete them, go to **Operate → Logs → Monitoring**.
:::

## See also

* [webhook-event-node](https://github.com/fastn-ai/docs/tree/main/examples/webhook-event-node): this guide as a runnable project.
* [Call a webhook trigger](/operate/operate/triggers/using-a-webhook-trigger): every header and response.
* [Webhook triggers](/build/integrations/triggers/webhooks): routes, retries, deduplication and execution mode.
* [Run an integration for one customer](/how-to-guides/how-to/run-for-a-customer): call a workflow directly and read its result.
