---
description: Find, create, and update contacts in whichever CRM a customer connected, with one piece of code.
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

# Read and write a customer's CRM records

## Overview

This guide explains how to find, create and update contacts in a customer's CRM from your backend, with the Fastn SDK.

Use it when your product works with contacts in each customer's CRM, and your customers use different CRMs. With the [unified API](../build/unified-apis/README.md), a contact has the same fields in HubSpot, Salesforce and every other CRM, so the same code works for every customer.

## Before you start

Before you read or write CRM records, ensure:

* You have an API key that can act for more than one customer. See [Authentication](../tutorials/developer/authentication-and-api-keys.md).
* A customer has connected a CRM, in the widget or with a [connection you created for them](../embed/embedding/integration-flow.md#create-a-connection-for-a-customer).
* Node.js 20 or newer is installed, for the SDK.

## Read and write contacts

1. Install the Fastn SDK.

   ```bash
   npm install @fastn-ai/sdk
   ```

2. Create a client, and name the customer with your own id for them.

   ```typescript
   import { FastnClient } from "@fastn-ai/sdk";

   const fastn = new FastnClient({ apiKey: process.env.FASTN_API_KEY! });

   // One object per customer, named by YOUR id for that customer
   const customer = fastn.customer("acme_customer_42");
   ```

3. Find a contact by email, and create it if none matches.

   The SDK uses whichever CRM the customer connected. If they connected more than one CRM, pass `provider` as the last argument on calls about a single record, for example `{ provider: "hubspot" }`.

   ```typescript
   const { records } = await customer.crm.contacts.find({ email: "jane@example.com" });

   const contact = records[0]
     ?? (await customer.crm.contacts.create({ first_name: "Jane", last_name: "Doe", email: "jane@example.com" }));
   ```

   **You should see:** a contact with an `id`, and a new contact in the customer's CRM if none matched.

4. Add a note to the contact.

   ```typescript
   await customer.crm.notes.add({ body: "Signed up for the annual plan", parent_id: contact.id, parent_type: "contact" });
   ```

   **You should see:** the note on the contact in the customer's CRM.

5. List the customer's contacts, one page at a time.

   ```typescript
   let cursor: string | undefined;
   do {
     const page = await customer.crm.contacts.list({ page_size: 100, cursor });
     for (const r of page.records ?? []) console.log(r.id, r.data);
     cursor = page.hasMore ? (page.nextCursor ?? undefined) : undefined;
   } while (cursor);
   ```

   **You should see:** the `id` and fields of each contact, printed page by page.

{% hint style="info" %}
To call the unified API without the SDK, open **Integrations → Unified APIs**, pick the category, and click **Copy curl** on the row you need. Name the customer in the `x-org-id` header. See [Unified endpoints](../reference/api.md#unified-endpoints).
{% endhint %}

## See also

* [crm-contacts-node](https://github.com/fastn-ai/docs/tree/main/examples/crm-contacts-node): this guide as a runnable project.
* [Unified records](../reference/sdk/unified-records.md): every entity, `records()`, and the live catalog.
* [Calendar and CRM](../reference/sdk/calendar-and-crm.md): every typed method, including deals and tasks.
* [Errors, retries, and options](../reference/sdk/errors-and-options.md).
