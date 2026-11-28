---
description: Run a workflow from your backend for a named customer, and read the result.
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

# Run an integration for one customer

## Overview

This guide explains how to run a workflow from your backend for one customer, and read its result.

Use it when your product needs an integration to run now for a specific customer, for example to sync their orders, and needs the result. One workflow serves all your customers. The `x-org-id` header says which customer a call is for, and Fastn uses that customer's connections and settings for the run.

<figure><img src="../.gitbook/assets/diagrams/run-for-a-customer.svg" alt="Running an integration for one customer: your backend calls Fastn with x-org-id, Fastn loads that customer's setup, calls their apps, and returns the result or an execution id."><figcaption><p>Fastn uses the named customer's own connections and settings for the run.</p></figcaption></figure>

## Before you start

Before you run a workflow for a customer, ensure:

* The workflow is published. Until a version is published, every call returns `WORKFLOW_NOT_PUBLISHED`. See [Test and release](../build/workflows/lifecycle.md).
* You have the workflow id, shown on the workflow's **API** tab, in the form `wf_b5880b29eb25`.
* You have an API key. See [Authentication](../tutorials/developer/authentication-and-api-keys.md).
* The customer has connected the apps the workflow uses.

## Run the workflow and read the result

1. Call the workflow's `execute` endpoint. Send the input in `input`, and name the customer in `x-org-id`.

   The `input` object arrives in the workflow as `ctx.input`. To get the right fields, copy the ready curl from the workflow's **API** tab. This example uses a Test key, so it also sends `X-fastn-Test-Mode: true`:

   ```bash
   curl -X POST https://api.fastn.dev/api/v1/workflows/WORKFLOW_ID/execute \
     -H "Authorization: Bearer fsk_test_<your-key>" \
     -H "X-fastn-Test-Mode: true" \
     -H "x-fastn-env: test" \
     -H "x-org-id: acme_customer_42" \
     -H "Content-Type: application/json" \
     -d '{"input": {"since": "2026-11-01"}}'
   ```

   **You should see:** a `200` or `202` response, depending on the workflow's execution tier.

2. Read the result from the response.

   | Tier | Response | Result |
   | --- | --- | --- |
   | **Instant** | `200`, within 25 seconds | The workflow's return value is the response body. The execution id is in the `X-Execution-Id` header. |
   | **Standard** or **Long** | `202 Accepted` | The run continues in the background. The execution id is at `data.executionId`. |

3. If the response was `202`, get the run with its execution id until it finishes.

   ```bash
   curl https://api.fastn.dev/api/v1/workflows/WORKFLOW_ID/executions/EXECUTION_ID \
     -H "Authorization: Bearer fsk_test_<your-key>" \
     -H "X-fastn-Test-Mode: true"
   ```

   **You should see:** the run in **Operate → Logs → Executions**, with its input, its output, and the time each step took.

{% hint style="warning" %}
If the call fails, check the error code:

* `404 IDENTITY_ORG_NOT_FOUND`: `x-org-id` doesn't name one of your customers.
* `403` with *Test API keys require X-fastn-Test-Mode: true header*: you used a Test key without the `X-fastn-Test-Mode` header.
* `401 IDENTITY_HEADERS_REQUIRED`: the key enforces identity verification. Send `x-user-id` and `x-identity-hmac` too.
{% endhint %}

## See also

* [HTTP API](../reference/api.md): the full `execute` reference and every scoping header.
* [Start an integration from your product's events](events-from-your-product.md): run a workflow when something happens in your product.
* [Executions](../operate/executions.md): find and inspect runs.
