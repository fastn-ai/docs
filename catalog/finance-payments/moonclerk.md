---
description: "MoonClerk is a recurring payments and checkout platform. List and read customers, payment forms and payments."
hidden: true
---

# MoonClerk

<img src="../../.gitbook/assets/connectors/lg/moonclerk.png" alt="MoonClerk logo">

| | |
| --- | --- |
| **Category** | [Finance and payments](README.md) |
| **Website** | [moonclerk.com](https://moonclerk.com) |
| **Authentication** | API key |
| **Slug** | `moonclerk` |
| **On fastn.ai** | [Embed MoonClerk in your product](https://fastn.ai/integrations/moonclerk) |

## Setup

Your customers enter their API key for MoonClerk when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect MoonClerk from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **MoonClerk**.
2. Select **Connect** on the MoonClerk card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use MoonClerk's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Get Customer</td><td><code>getCustomer</code></td><td>Retrieves a single MoonClerk customer by its MoonClerk ID. A customer is a subscription (called a "Plan" in the MoonClerk interface) and the response includes the payer, their payment method, any discount, custom field responses, the originating checkout and the subscription's plan and billing dates.</td></tr><tr><td>Get Form</td><td><code>getForm</code></td><td>Retrieves a single MoonClerk payment form by its MoonClerk ID, returning its title, currency, public checkout access token, total payment volume in cents and successful checkout count.</td></tr><tr><td>Get Payment</td><td><code>getPayment</code></td><td>Retrieves a single MoonClerk payment by its MoonClerk ID, returning the amount and Stripe fee in cents, the payment status, the payer and payment method, custom field responses, any coupon, and the related Stripe charge, customer and invoice references.</td></tr><tr><td>List Customers</td><td><code>listCustomers</code></td><td>Lists MoonClerk customers, each of which is a subscription (called a "Plan" in the MoonClerk interface) together with the payer, their payment method, custom field responses, checkout detail and the subscription's plan and billing dates. Filter by form, by subscription status, by checkout date range or by next-payment date range, and page with count and offset.</td></tr><tr><td>List Forms</td><td><code>listForms</code></td><td>Lists the payment forms in your MoonClerk account, newest first, with each form's title, currency, public checkout access token, total payment volume and successful checkout count. Returns 10 forms per page by default; use count and offset to page through larger sets.</td></tr><tr><td>List Payments</td><td><code>listPayments</code></td><td>Lists payments collected through your MoonClerk forms, with amount, Stripe fee, refunded amount, payer details, payment method, custom field responses and the related Stripe charge, customer and invoice references. Filter by form, by customer, by payment status or by charge date range, and page with count and offset. All money fields are in cents.</td></tr></tbody></table>

## Events

Start a workflow when one of these happens, with an [app event trigger](../../build/triggers/README.md).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Payment Created</td><td><code>payment_created</code></td><td>Fires when a payment is created in any state, successful or failed. To receive it, sign in to MoonClerk, choose Settings from the Account dropdown menu, click Webhooks, click Create Webhook Endpoint, paste this trigger's URL (it must be HTTPS), tick the 'Payment Created' topic, leave the state as Active and click Save. The payload carries Payment data. MoonClerk retries a non-2xx response up to 10 times and then sets the endpoint inactive.</td></tr><tr><td>Payment Succeeded</td><td><code>payment_succeeded</code></td><td>Fires when a payment succeeds. To receive it, sign in to MoonClerk, choose Settings from the Account dropdown menu, click Webhooks, click Create Webhook Endpoint, paste this trigger's URL (it must be HTTPS), tick the 'Payment Succeeded' topic, leave the state as Active and click Save. The payload carries Payment data. The slug 'payment_succeeded' is derived from the topic name; MoonClerk's published sample only shows the slug for Payment Created.</td></tr><tr><td>Plan Created</td><td><code>plan_created</code></td><td>Fires when a plan (a recurring subscription) is created. To receive it, sign in to MoonClerk, choose Settings from the Account dropdown menu, click Webhooks, click Create Webhook Endpoint, paste this trigger's URL (it must be HTTPS), tick the 'Plan Created' topic, leave the state as Active and click Save. The payload carries Customer data, including the subscription and its plan.</td></tr><tr><td>Plan Ended</td><td><code>plan_ended</code></td><td>Fires when a plan is canceled or when its set number of billing periods has been exhausted. To receive it, sign in to MoonClerk, choose Settings from the Account dropdown menu, click Webhooks, click Create Webhook Endpoint, paste this trigger's URL (it must be HTTPS), tick the 'Plan Ended' topic, leave the state as Active and click Save. The payload carries Customer data. The slug 'plan_ended' is derived from the topic name; MoonClerk's published sample only shows the slug for Plan Created.</td></tr><tr><td>Plan Payment Failed</td><td><code>plan_payment_failed</code></td><td>Fires when a payment related to a plan has failed. To receive it, sign in to MoonClerk, choose Settings from the Account dropdown menu, click Webhooks, click Create Webhook Endpoint, paste this trigger's URL (it must be HTTPS), tick the 'Plan Payment Failed' topic, leave the state as Active and click Save. The payload carries Customer data. The slug 'plan_payment_failed' is derived from the topic name; MoonClerk's published sample only shows the slug for Plan Created.</td></tr></tbody></table>
