---
description: Register each of your customers in Fastn from your backend, when they first open the widget or ahead of time.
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

# Register customers

## Overview

This guide explains how to register your customers in Fastn from your backend.

Fastn keeps each customer's connections and data apart, so each customer has to exist in Fastn before the widget can open for them. You register a customer once, under your own id for them, and use that id on every later call.

There are two ways to do it:

| | When they first open the widget (recommended) | Ahead of time |
| --- | --- | --- |
| **How** | Add `createIfMissing` to the embed token request you already make | Call `POST /v1/orgs` |
| **Use it when** | You want no separate sign-up step | You set the customer's tier or limits from your backend, or need the customer in Fastn before they open the widget, such as to [create a connection for them](create-a-connection.md) |
| **API key** | **Embed backend** preset | **Admin** preset |
| **Sets a tier or limits** | No. Set them later under **Operate → Customers** | Yes |

You can use both: `createIfMissing` does nothing for a customer who is already registered under the same id.

To register customers by hand instead, use **Operate → Customers**. See [Manage customers](../../tutorials/saas-admin/managing-customers.md).

## Before you start

Before you register a customer, ensure:

* You have an API key with the preset in the table above. See [Set up authentication](../../tutorials/developer/set-up-authentication.md).
* If the key is set to **Monitor only** or **Enforce** under **Verify caller identity (HMAC)**, you have its identity secret. See [Verify caller identity](../../manage/identity-verification.md).
* You've chosen your own id for the customer, such as the id in your database. Use one that never changes: a different id registers a second customer.

## Register a customer when they first open the widget

1. **Add two fields to your token request.** In the function that [mints an embed token](../../tutorials/developer/generating-embed-tokens.md), send `createIfMissing` and the customer's name in the body. Keep naming the customer in `x-org-id`, as you do for any other token:

   ```bash
   ORG_ID="northwind"    # your id for the customer
   USER_ID="user_42"     # your id for the person
   HMAC=$(printf '%s\n%s' "$ORG_ID" "$USER_ID" | openssl dgst -sha256 -hmac "$FASTN_IDENTITY_SECRET" -hex | sed 's/^.* //')

   curl -X POST https://api.fastn.dev/v1/embed/token \
     -H "Authorization: Bearer $FASTN_API_KEY" \
     -H "Content-Type: application/json" \
     -H "x-org-id: $ORG_ID" \
     -H "x-user-id: $USER_ID" \
     -H "x-identity-hmac: $HMAC" \
     -d '{ "createIfMissing": true, "customerName": "Northwind" }'
   ```

   With a key that doesn't verify caller identity, leave out `x-user-id` and `x-identity-hmac`, and add `"userId"` to the body instead.

   **You should see:** a `200` response with the token in `data.token`, and the customer in **Operate → Customers**, with your id as its External ID.

2. **Send the same request every time.** The first request registers the customer and mints the token. Later ones only mint the token, so your backend doesn't need to track who is registered.

If the request returns `404 IDENTITY_ORG_NOT_FOUND`, the customer wasn't created. Check that:

* `createIfMissing` is `true`.
* The key can reach **Every customer**. A key limited to some customers can't add one.
* With a key set to **Monitor only**, `x-identity-hmac` is correct. A wrong or missing hash still works for a customer who exists, but never creates one.

For the other errors, see [Embed token API](token-api.md#errors).

## Register a customer ahead of time

1. **Send the customer to Fastn.** Call `POST /v1/orgs` from your backend, with your own id for the customer in `orgId`:

   ```bash
   curl -X POST https://api.fastn.dev/v1/orgs \
     -H "Authorization: Bearer $FASTN_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Northwind",
       "orgId": "northwind",
       "tier": "pro"
     }'
   ```

   | Field | Required | Description |
   | --- | --- | --- |
   | `name` | Yes | The customer's name, up to 200 characters. |
   | `orgId` | No | Your own id for the customer, up to 256 characters. Fastn stores it as the customer's External ID, and you use it later as `x-org-id`. Leave it out, and Fastn uses the customer's slug. |
   | `tier` | No | One of your customer tiers, by id or name. |
   | `limits` | No | Limits for this customer, such as `{ "connections": 5 }`. They can't be above your plan's. |

   Don't send `plan`: a paid plan here returns `403`.

   With a key set to **Enforce**, also send identity headers. See [Register with an enforcing key](#register-with-an-enforcing-key).

   **You should see:** `201` with the new customer, and the customer in **Operate → Customers**.

2. **Use your id from now on.** Name the customer as `x-org-id`, with the `orgId` you sent, on every call for them. See [Find a customer's id](../../tutorials/developer/finding-your-org-identifier.md).

### Register with an enforcing key

A key set to **Enforce** refuses a call with no identity headers (`401 IDENTITY_HEADERS_REQUIRED`), but the customer doesn't exist yet, so there's no customer to sign. Sign the user only:

1. Send `x-user-id` with a stable id for your provisioning service, since no user exists yet.
2. Leave out `x-org-id`. On this endpoint it must name a customer that already exists, so sending the new customer's id returns `404 IDENTITY_ORG_NOT_FOUND`.
3. Send `x-identity-hmac`, computed over an empty customer id and the user id: `hmac("\n" + userId)`.

```bash
USER_ID="provisioning-service"
HMAC=$(printf '\n%s' "$USER_ID" | openssl dgst -sha256 -hmac "$FASTN_IDENTITY_SECRET" -hex | sed 's/^.* //')

curl -X POST https://api.fastn.dev/v1/orgs \
  -H "Authorization: Bearer $FASTN_API_KEY" \
  -H "Content-Type: application/json" \
  -H "x-user-id: $USER_ID" \
  -H "x-identity-hmac: $HMAC" \
  -d '{ "name": "Northwind", "orgId": "northwind" }'
```

### Errors from `POST /v1/orgs`

| Response | Cause |
| --- | --- |
| `400` | A field is invalid, or the slug is already taken. |
| `400 limit_above_plan` | A value in `limits` is above your plan's. |
| `401 IDENTITY_HEADERS_REQUIRED`, `401 IDENTITY_HMAC_INVALID` | The key is set to Enforce, and the identity headers are missing or wrong. |
| `403` | The key doesn't have full access, `plan` names a paid plan, or your account is at its customer limit. |
| `404 IDENTITY_ORG_NOT_FOUND` | `x-org-id` was sent, and names a customer that doesn't exist. Leave it out. |

## After you register a customer

### Mint a token

Mint an embed token for the customer each time they open the page with the widget. See [Generate embed tokens](../../tutorials/developer/generating-embed-tokens.md).

### Create a connection for a customer

If you already hold the customer's credentials, such as a token for your own product, you can connect an app for them so they don't have to. See [Create a connection for a customer](create-a-connection.md).

## See also

* [Customers and isolation](../../tutorials/developer/understanding-tenancy.md): how Fastn keeps each customer apart.
* [Embedding quickstart](../../tutorials/developer/embedding-quickstart.md): the whole embed, start to finish.
