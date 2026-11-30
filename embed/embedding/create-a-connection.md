---
description: Connect an app for one of your customers from your backend, when you already hold their credentials.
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

# Create a connection for a customer

## Overview

This guide explains how to connect an app for one of your customers from your backend.

Usually a customer connects their apps themselves, in the widget. Use this when you already hold the customer's credentials, such as a token for your own product, so they don't have to sign in again.

## Before you start

Before you create a connection for a customer, ensure:

* The customer is registered in Fastn. See [Register customers](integration-flow.md).
* You have an API key with full access: the **Admin** preset. The call needs `connections.create`, and the lookups need `connectors.read` and `settings.read`. An **Embed backend** key has neither `connections.create` nor `settings.read`.
* You have the customer's credentials for the app.

## Create the connection

1. **Find the connector.** For your own product, list it with `GET /v1/saas-connectors`. Copy its id.

2. **Find the auth method and its fields.** List the connector's auth methods, and copy the id of the one the credentials are for:

   ```bash
   curl "https://api.fastn.dev/v1/auth-methods?connectorId=$CONNECTOR_ID" \
     -H "Authorization: Bearer $FASTN_API_KEY"
   ```

   **You should see:** each auth method, with the credential fields it takes under `inputContract.properties`. This one takes a `token`:

   ```json
   {
     "data": [
       {
         "id": "<AUTH_METHOD_ID>",
         "type": "API_KEY",
         "inputContract": {
           "type": "object",
           "required": ["token"],
           "properties": { "token": { "type": "string" } }
         }
       }
     ]
   }
   ```

3. **Create the connection.** Send the customer, the connector, the auth method and the credentials, using the field names from step 2:

   ```bash
   curl -X POST https://api.fastn.dev/v1/connections \
     -H "Authorization: Bearer $FASTN_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "connectorId": "<CONNECTOR_ID>",
       "authMethodId": "<AUTH_METHOD_ID>",
       "orgId": "northwind",
       "name": "Northwind production",
       "credentials": { "token": "<THE_CUSTOMERS_TOKEN>" }
     }'
   ```

   | Field | Required | Description |
   | --- | --- | --- |
   | `connectorId` | Yes | The connector, from step 1. |
   | `authMethodId` | Yes | The auth method, from step 2. |
   | `credentials` | Yes | The values for the auth method's fields. |
   | `orgId` | No | The customer: your own id for it, or Fastn's id for it. Use it instead of the `x-org-id` header. If you send both, they must match. |
   | `name` | No | A display name, unique for this connector and customer. Leave it out, and Fastn makes one. |

   {% hint style="warning" %}
   **Name the customer.** With neither `orgId` nor `x-org-id`, the connection is created on your own organization, not the customer's.
   {% endhint %}

   **You should see:** `201` with the new connection.

To replace the credentials later, such as when you rotate a token, call `PUT /v1/connections/{id}` with the new `credentials`. `POST` only creates.

### With a key set to Enforce

Every call needs identity headers, including the two lookups. See [Verify caller identity](../../manage/identity-verification.md).

* **For the lookups,** send `x-user-id`, and sign it with an empty customer id, as in [Register with an enforcing key](integration-flow.md#register-with-an-enforcing-key).
* **For the create call,** send and sign `x-org-id` as well, and leave `orgId` out of the body, so the hash covers the customer.

### Errors

| Response | Cause |
| --- | --- |
| `400` | The body has `connectionScope`, which this call doesn't accept. |
| `400 IDENTITY_ORG_MISMATCH` | `orgId` names a different customer from `x-org-id`. |
| `401 IDENTITY_HEADERS_REQUIRED`, `401 IDENTITY_HMAC_INVALID` | The key is set to Enforce, and the identity headers are missing or wrong. |
| `403 Access denied` | `orgId` isn't one of your customers. |
| `403 CONNECTION_LIMIT_REACHED` | The customer is at the connection limit you set for them. |
| `403 quota_exceeded` | Your customers already have as many connections as your plan includes. |
| `403` | The key doesn't have `connections.create`. |
| `404 IDENTITY_ORG_NOT_FOUND` | `x-org-id` isn't one of your customers. |
| `409` | The `name` is already in use for this connector and customer. |
| `422` | The app rejected the credentials, so nothing was saved. Check the field names and values. |
| `504` | Fastn timed out while saving. The response says whether it's safe to try again. |

## See also

* [Connections](../../build/connections/README.md): how connections work.
* [Connections API](../../reference/rest/connections.md): every connection endpoint.
