---
title: Authentication
description: How your backend, your frontend and your customers authenticate with Fastn, and where to start.
gitbook: tutorials/developer/authentication-and-api-keys.md
---

Your backend holds an API key and uses it for every call to Fastn. Your frontend only ever gets a short-lived embed token for one customer. Fastn keeps each customer's sign-in to their apps, so your code never handles them.

![How authentication works: your backend mints an embed token from Fastn with your API key, passes only the token to your frontend, which opens the widget; the customer signs in to their app and Fastn saves the credential.](/assets/diagrams/auth-flow.svg "Your API key stays on your backend. Only the short-lived token reaches the browser.")

<div class="gb-cards">
<a class="gb-cards-item" href="/get-started/authentication-and-api-keys/how-authentication-works"><span class="gb-cards-title"><strong>How authentication works</strong></span><span class="gb-cards-text">The credentials Fastn uses, where each one lives, how a call names a customer, and the difference between Test and Live keys.</span></a>
<a class="gb-cards-item" href="/get-started/authentication-and-api-keys/set-up-authentication"><span class="gb-cards-title"><strong>Set up authentication</strong></span><span class="gb-cards-text">Create an API key, choose an environment, make your first authenticated request, and switch to a Live key.</span></a>
</div>

### Related

* [API keys](/embed/api-keys): every option in the **Create an API key** dialog, and how to rotate and revoke keys.
* [Environments and GitHub](/build/lifecycle/environments): the stages your workflows deploy to.
* [Verify caller identity](/embed/api-keys/identity-verification): sign each call, so it can't claim to be another customer.
* [Generate embed tokens](/embed/embedding/generating-embed-tokens): get, refresh and use the token that opens the widget.
* [HTTP API authentication](/reference/api#authentication): the headers each endpoint reads.
