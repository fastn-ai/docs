---
description: "Add a backend function that mints an embed token for the signed-in customer, and hand the token to your page."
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

# Generate embed tokens

## Overview

This guide explains how to mint an embed token from your backend for each customer who opens the widget, and hand it to your page.

An embed token opens the widget for one of your customers. It lasts eight hours, and the widget refreshes it for up to seven days. Your backend mints a new one each time the page loads, so your API key never reaches the browser. For every header, field and error, see the [Embed token API](../../embed/embedding/token-api.md).

## Before you start

Before you generate embed tokens, ensure:

* You have an API key, and its identity secret if the key verifies caller identity. Creating a key under **Embed → API keys** needs the Owner or Admin role. See [Set up authentication](set-up-authentication.md).
* You know which id to send for each customer. See [Find a customer's id](finding-your-org-identifier.md). The customer doesn't have to be registered yet: step 2 shows how to register it on its first request.
* Your backend can make an HTTP request with a secret key. Tokens are never minted in the browser.

## Generate a token for each page load

1. **Store your credentials on your backend.** Set them as environment variables, never in frontend code:

   ```bash
   FASTN_API_KEY=fsk_live_...
   FASTN_IDENTITY_SECRET=...   # only for a key that verifies caller identity
   ```

   With a `fsk_test_` key, also send the header `X-fastn-Test-Mode: true` on every request.

2. **Add a function that mints a token.** It takes the signed-in person's customer and user ids from your own session, signs them, and returns the token. The examples use a key set to **Enforce** under **Verify caller identity (HMAC)**:

   {% tabs %}
   {% tab title="Node.js" %}
   ```javascript
   const crypto = require("crypto");

   async function getFastnToken({ customerId, userId }) {
     const hmac = crypto.createHmac("sha256", process.env.FASTN_IDENTITY_SECRET)
       .update(`${customerId}\n${userId}`)
       .digest("hex");

     const res = await fetch("https://api.fastn.dev/v1/embed/token", {
       method: "POST",
       headers: {
         "Authorization": `Bearer ${process.env.FASTN_API_KEY}`,
         "Content-Type": "application/json",
         "x-org-id": customerId, // your id for the customer, or Fastn's
         "x-user-id": userId,
         "x-identity-hmac": hmac,
       },
       body: "{}",
     });

     if (!res.ok) {
       throw new Error(`Token request failed: ${res.status}`);
     }
     return (await res.json()).data.token;
   }
   ```
   {% endtab %}
   {% tab title="Python" %}
   ```python
   import hashlib
   import hmac
   import os

   import requests


   def get_fastn_token(customer_id, user_id):
       signature = hmac.new(
           os.environ["FASTN_IDENTITY_SECRET"].encode(),
           f"{customer_id}\n{user_id}".encode(),
           hashlib.sha256,
       ).hexdigest()

       res = requests.post(
           "https://api.fastn.dev/v1/embed/token",
           headers={
               "Authorization": f"Bearer {os.environ['FASTN_API_KEY']}",
               "Content-Type": "application/json",
               "x-org-id": customer_id,  # your id for the customer, or Fastn's
               "x-user-id": user_id,
               "x-identity-hmac": signature,
           },
           data="{}",
       )
       res.raise_for_status()
       return res.json()["data"]["token"]
   ```
   {% endtab %}
   {% tab title="Go" %}
   ```go
   import (
   	"crypto/hmac"
   	"crypto/sha256"
   	"encoding/hex"
   	"encoding/json"
   	"fmt"
   	"net/http"
   	"os"
   	"strings"
   )

   func GetFastnToken(customerID, userID string) (string, error) {
   	mac := hmac.New(sha256.New, []byte(os.Getenv("FASTN_IDENTITY_SECRET")))
   	mac.Write([]byte(customerID + "\n" + userID))

   	req, err := http.NewRequest("POST", "https://api.fastn.dev/v1/embed/token", strings.NewReader("{}"))
   	if err != nil {
   		return "", err
   	}
   	req.Header.Set("Authorization", "Bearer "+os.Getenv("FASTN_API_KEY"))
   	req.Header.Set("Content-Type", "application/json")
   	req.Header.Set("x-org-id", customerID) // your id for the customer, or Fastn's
   	req.Header.Set("x-user-id", userID)
   	req.Header.Set("x-identity-hmac", hex.EncodeToString(mac.Sum(nil)))

   	res, err := http.DefaultClient.Do(req)
   	if err != nil {
   		return "", err
   	}
   	defer res.Body.Close()
   	if res.StatusCode < 200 || res.StatusCode > 299 {
   		return "", fmt.Errorf("token request failed: %d", res.StatusCode)
   	}

   	var out struct {
   		Data struct {
   			Token string `json:"token"`
   		} `json:"data"`
   	}
   	if err := json.NewDecoder(res.Body).Decode(&out); err != nil {
   		return "", err
   	}
   	return out.Data.Token, nil
   }
   ```
   {% endtab %}
   {% tab title="curl" %}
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
     -d '{}'
   ```
   {% endtab %}
   {% endtabs %}

   With a key that doesn't verify caller identity, leave out `x-user-id` and `x-identity-hmac`, and send the user in the body instead: `{ "userId": "<user id>" }`.

   **To register new customers automatically,** replace the empty body with `{ "createIfMissing": true, "customerName": "<customer name>" }`. Fastn registers the customer on its first request and mints the token. Without it, a customer who isn't registered gets a `404`. See [Register customers](../../embed/embedding/integration-flow.md).

   **You should see:** a `200` response with the token in `data.token`, starting `emb_`. If you get a `401` or `404`, see [Troubleshooting](troubleshooting.md).

3. **Expose an endpoint your page calls.** Look up the signed-in person's customer and user id, call the function, and return only the token, as `{ "token": "emb_..." }`. Never return the API key or the identity secret.

4. **Fetch a new token on every page load.** Call your endpoint when the page that hosts the widget renders, and pass the token to the [iframe](../../embed/embedding/iframe.md) or the [SDK](../../embed/embedding/sdk.md). Don't hardcode a token or cache it: it works until it expires, then the widget goes blank with no clear error.

   **You should see:** the widget load for that customer, showing their integrations and connections only.

5. **Start a new session after seven days.** The widget refreshes its own token, but no longer than seven days. At that point it posts `fastn:session-expired` to the parent window. Listen for that message, and fetch a new token from your endpoint.

## See also

* [Embed token API](../../embed/embedding/token-api.md): every header, body field and error, and refresh.
* [Customers and isolation](understanding-tenancy.md): how the token keeps each customer, and each person, apart.
* [Verify caller identity](../../manage/identity-verification.md): turn on signed headers for a key.
* [Embedding quickstart](embedding-quickstart.md): the whole embed, start to finish.
