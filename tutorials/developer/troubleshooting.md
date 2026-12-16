---
description: "Common errors when embedding Fastn, from a blank iframe to 401 and 404 token requests, with their likely causes and fixes."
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

# Troubleshooting

Common errors when embedding Fastn, with their causes and fixes.

### Blank embed or iframe renders nothing

**Most likely cause:** an expired or hardcoded token.

Embed tokens expire after 8 hours. If a token is hardcoded into your frontend or cached and reused, it works until it expires, then the iframe loads blank with no obvious error.

**Fix:** Generate a fresh token from your backend on each page load. Never hardcode or cache tokens. See [Generate embed tokens](generating-embed-tokens.md#generate-a-token-for-each-page-load).

**Also check:** In production, confirm `FASTN_API_KEY` is bound on the runtime, not only present in CI. An undefined API key means token generation fails silently. See [Deployment](deployment.md).

### 404 on the token request

**Most likely cause:** the wrong customer identifier.

`x-org-id` returns `404 IDENTITY_ORG_NOT_FOUND`, or `orgId` returns `404 Tenant not found`, when the id matches none of your customers.

**Fix:** If the customer is new, [register it](../../embed/embedding/integration-flow.md), for example by adding `createIfMissing` to the token request. Otherwise, send Fastn's customer id or the customer's External ID. With a key limited to a single customer, only Fastn's id works, in `orgId`. See [Find a customer's id](finding-your-org-identifier.md).

### 401 on the token request

**Most likely cause:** an API key set to **Enforce** under **Verify caller identity (HMAC)**, called without signed identity headers.

Such a key refuses a token request that names the customer only in the body, or in `x-org-id` with no hash: `401 IDENTITY_HEADERS_REQUIRED` when there are no identity headers, `401 IDENTITY_HMAC_INVALID` when the hash is missing or wrong.

**Fix:** Send `x-org-id`, `x-user-id`, and `x-identity-hmac`, computed with the key's identity secret. See [Generate embed tokens](generating-embed-tokens.md) and [Embed token API](../../embed/embedding/token-api.md#errors).

### Requests fail with a test key

**Most likely cause:** the missing test-mode header.

Requests made with a `fsk_test_` key require the header `X-fastn-Test-Mode: true`. Without it, requests fail with 403 `Test API keys require X-fastn-Test-Mode: true header`.

**Fix:** Add `X-fastn-Test-Mode: true` for test keys. Remove it for live keys. See [Authentication](authentication-and-api-keys.md).

### "Failed to fetch" in the widget

**Most likely cause:** the token is missing, expired, or for a different customer.

The iframe URL takes the token alone (`?token=<token>`); an older snippet that also passes a `tenant-id` or customer parameter can disagree with the customer the token was minted for.

**Fix:** Drop any parameter other than `token` from the iframe URL (see [Customers and isolation](understanding-tenancy.md)), and check that the token was minted with the right `x-org-id` and identity headers. Confirm the backend token pattern is being used rather than a hardcoded token.

### Empty response token

**Most likely cause:** reading the token from the wrong place in the response.

The token is nested under `data` in the response: `response.data.token`, not `response.token`.

**Fix:** Read `json.data.token`. See [Embed token API](../../embed/embedding/token-api.md#response).
