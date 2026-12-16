---
description: The embed token request and refresh endpoint, every header, body field and error, and the session cap.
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

# Embed token API

An embed token opens the widget for one of your customers, and optionally for one person at that customer. Your backend mints it with your API key and hands only the token to the browser. This page is the reference for the request. For step-by-step setup with code, see [Generate embed tokens](../../tutorials/developer/generating-embed-tokens.md).

| Endpoint | What it does | Credential |
| --- | --- | --- |
| [`POST /v1/embed/token`](#mint-a-token) | Mint a token for a customer | Your API key |
| [`POST /v1/embed/token/refresh`](#refresh-a-token) | Swap a live token for a new one | The token itself |

The base URL is `https://api.fastn.dev`. The dashboard also shows a live 8-hour token, so you can try the widget before you write any backend code.

## Mint a token

```http
POST /v1/embed/token
```

### Headers

| Header | Required | Value |
| --- | --- | --- |
| `Authorization` | Yes | `Bearer <API key>`. `X-API-Key: <API key>` also works. |
| `Content-Type` | Yes | `application/json` |
| `X-fastn-Test-Mode` | With a test key | `true`. A `fsk_test_` key is refused without it. Leave it out with a `fsk_live_` key. |
| `x-org-id` | See [Naming the customer](#naming-the-customer) | The customer. See [Find a customer's id](../../tutorials/developer/finding-your-org-identifier.md). |
| `x-user-id` | No | Your id for the person using the widget. |
| `x-identity-hmac` | With a key set to Enforce | The hex HMAC-SHA256 of `<x-org-id>`, a newline and `<x-user-id>`, signed with the key's identity secret. Use an empty string for a header you leave out. See [Verify caller identity](../../manage/identity-verification.md). |

### Naming the customer

Your API key's **Verify caller identity (HMAC)** setting decides how you name the customer:

| Your API key | Name the customer with |
| --- | --- |
| Set to **Enforce** | Signed headers: `x-org-id`, `x-user-id` and `x-identity-hmac`. The body can be empty. |
| Set to **Monitor only** | Either way. A missing or wrong hash is logged, and the call goes through. |
| No identity verification | `x-org-id` with no hash, or `orgId` in the body. |

If you name the customer in both the header and the body, they must match. The same goes for the user.

**Keys limited to some customers:**

* **A key limited to a single customer** already acts as that customer, and can't have identity verification turned on. Name the customer with `orgId` in the body, set to Fastn's id for it. Your own id for the customer returns `404 Tenant not found`. The key can't set `metadata`.
* **A key limited to several customers** must name one in `x-org-id`, not in the body.

### Body

Every field is optional, but the customer must be named in the header or the body.

| Field | Description |
| --- | --- |
| `orgId` | The customer: your own id for it, or Fastn's id for it. Use it instead of `x-org-id` on a key that doesn't enforce identity verification. |
| `userId` | Your id for the person using the widget. Each person's connections and settings are kept apart by this id, or by a signed `x-user-id`. Without it, each token gets a random `embed_usr…` id, so nothing carries over between sessions. See [Customers and isolation](../../tutorials/developer/understanding-tenancy.md). |
| `userEmail` | The person's email address. Display only. |
| `userName` | The person's name, up to 200 characters. Display only. |
| `createIfMissing` | `true` registers the customer if it doesn't exist yet, then mints the token. Name the new customer in `x-org-id`, or in `orgId` on a key that doesn't enforce identity verification. That value becomes the customer's External ID, and Fastn assigns its own id too. The key needs the `customers.create` permission, which the **Embed backend** preset has, and must reach every customer. With a key set to **Monitor only**, a customer named in `x-org-id` is created only when `x-identity-hmac` is correct. See [Register customers](integration-flow.md). |
| `customerName` | With `createIfMissing`, the new customer's display name, up to 200 characters. Defaults to the id you named the customer by. Ignored for a customer that already exists. |
| `metadata` | A JSON object of your own, at most 4 KB. It's handed back to you in the widget's [lifecycle callbacks](../../reference/widget-callbacks.md) for this session. |
| `roleOverride` | For a customer on a tier: the role whose permissions this token carries, in place of the tier's role. It can narrow what the session may do, never widen it beyond `end_user`. |
| `allowOrgLevel` | `true`, with no customer named, mints a token for your own organization, to preview the widget yourself. Never hand one to a customer. |

### Response

```json
{
  "data": {
    "token": "emb_…",
    "userId": "user_42",
    "role": "end_user",
    "tierId": null,
    "expiresAt": "2026-11-04T18:00:00.000Z",
    "expiresIn": 28800,
    "orgId": "northwind"
  }
}
```

* **`token`** is nested under `data`: read `response.data.token`, not `response.token`. It starts `emb_`.
* **`expiresIn`** is 28800 seconds, eight hours.
* **`orgId`** is the customer, under your own id for it, even when you named it by Fastn's id.

### Errors

| Response | Cause |
| --- | --- |
| `400 EMBED_TOKEN_REQUIRES_END_ORG_ID` | No customer named, or `x-org-id` names your own organization. |
| `400 IDENTITY_ORG_MISMATCH`, `400 IDENTITY_USER_MISMATCH` | The body names a different customer or user than the headers. |
| `400 IDENTITY_HEADERS_CONFLICT` | Your key is limited to a single customer, and `x-org-id` names a different one. |
| `400 API_KEY_SCOPE_AMBIGUOUS` | Your key is limited to several customers, and no `x-org-id` names one. |
| `401 IDENTITY_HEADERS_REQUIRED` | The key is set to Enforce, and the request has no identity headers. |
| `401 IDENTITY_HMAC_INVALID` | The key is set to Enforce, and `x-identity-hmac` is missing or wrong. |
| `403` | Test key without `X-fastn-Test-Mode: true`. |
| `403` | The request was made with an embed token. An embed token can't mint another one. Mint from your backend, and extend a live session with [refresh](#refresh-a-token). |
| `403 API_KEY_SCOPE_MISMATCH` | Your key is limited to some customers, and `x-org-id` names one outside them. |
| `403 EMBED_PARTNER_ONLY_FIELD` | `metadata` was sent with a key limited to a single customer. |
| `403 TENANT_NOT_ACTIVE` | The customer, or your account, is suspended. |
| `403 quota_exceeded` | With `createIfMissing`: your account is at its customer limit. The body's `dimension` is `tenants_per_saas`, and `message` says how to clear it. Retrying doesn't help. |
| `404 IDENTITY_ORG_NOT_FOUND` | `x-org-id` isn't one of your customers, and the request didn't [register it](integration-flow.md#register-a-customer-when-they-first-open-the-widget). |
| `404 Tenant not found` | `orgId` matches none of your customers. |
| `409 TENANT_SLUG_TAKEN` | With `createIfMissing`: the slug made from `customerName`, or from the customer's id, is taken. Retry with a different `customerName`. |

## Refresh a token

```http
POST /v1/embed/token/refresh
Content-Type: application/json

{ "token": "emb_…" }
```

The token in the body is the credential, so no API key is sent. The widget calls this endpoint itself to keep its session going.

* **The response** carries `data.token`, `data.role`, `data.expiresAt` and `data.expiresIn`, with no `userId` or `tierId`. `expiresIn` is the seconds the new token has left, so it drops below 28800 near the session cap.
* **The token you sent stops working.** Use the new one. Sending a retired token again is treated as a stolen token, and the whole session is revoked (`401 EMBED_TOKEN_REUSED`).
* **A token that expired less than 24 hours ago** can still be refreshed.

{% hint style="warning" %}
**A session can't be refreshed past seven days from its first token.** After that, refresh returns `401 EMBED_SESSION_EXPIRED`, and the widget posts `fastn:session-expired` to the parent window. Listen for that message, and start a new session by minting a fresh token from your backend.
{% endhint %}

## See also

* [Generate embed tokens](../../tutorials/developer/generating-embed-tokens.md): the backend function, in curl, Node.js, Python and Go.
* [Find a customer's id](../../tutorials/developer/finding-your-org-identifier.md): which id to send as `x-org-id`.
* [Verify caller identity](../../manage/identity-verification.md): turn on signed headers for a key.
* [Troubleshoot the embed](../../tutorials/developer/troubleshooting.md): a blank widget, and 401 and 404 on the token request.
