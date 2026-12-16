---
description: "Which id names a customer in x-org-id or orgId, where to find it in the dashboard, and how to use it in your backend."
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

# Find a customer's id

## Overview

This guide explains which id to send when a call acts for one of your customers, and where to find it.

You name a customer in the `x-org-id` header, or in `orgId` in a request body: on the embed token request, on a workflow run, and on other calls made for a customer. The iframe URL doesn't need it, because the embed token already carries the customer.

## Which id to send

Two ids name the same customer. Send either one:

| Id | What it is | Where it comes from |
| --- | --- | --- |
| **Your own id** (External ID) | The id you gave the customer when you registered it. If you didn't give one, Fastn used the customer's slug. | `x-org-id` or `orgId` on the token request that [registered the customer](../../embed/embedding/integration-flow.md), `orgId` on `POST /v1/orgs`, or **External ID** on the customer in the dashboard |
| **Fastn's id** | The id Fastn assigned to the customer. | The customer's page in the dashboard, or the response when you registered it |

Use your own id where you can, so you never have to store Fastn's. Pick one and use it everywhere: changing later means updating every call.

**The exception:** a key limited to a single customer only takes Fastn's id, in `orgId` in the body. With that key, your own id returns `404 Tenant not found`.

An id that matches none of your customers returns `404`: `IDENTITY_ORG_NOT_FOUND` for `x-org-id`, or `Tenant not found` for `orgId`.

## Find a customer's id in the dashboard

1. Go to **Operate → Customers**, and click the customer.

   **You should see:** the customer's page. The address bar reads `app.fastn.dev/customers/<id>`.

2. Copy the id you need:
   * For Fastn's id, copy the last part of the address.
   * For your own id, copy the **External ID** shown on the customer.

To register a customer from your backend, see [Register customers](../../embed/embedding/integration-flow.md). To do it by hand, see [Manage customers](../saas-admin/managing-customers.md).

{% hint style="info" %}
Create a separate test customer for development, and use its id locally, so test connections never land on a real customer.
{% endhint %}

## Use it in your backend

In production, look the id up on each request, from the signed-in person's company, so each customer gets their own token. For local testing against one test customer, an environment variable is fine:

```
FASTN_ORG_ID=<test-customer-id>
```

## See also

* [Generate embed tokens](generating-embed-tokens.md): send the id on the token request.
* [Customers and isolation](understanding-tenancy.md): how the id keeps each customer's data apart.
* [HTTP API](../../reference/api.md#scoping-a-call-to-a-customer): name the customer on other calls.
