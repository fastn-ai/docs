---
title: Webhook triggers
description: A webhook trigger gives you a URL. When another app posts to it, your workflows run with that payload the moment the event happens.
gitbook: build/triggers/webhooks.md
---

**Build → Integrations → Triggers** → **Webhooks** · [Open in Fastn](https://app.fastn.dev/integrations?tab=triggers)

A **webhook trigger** gives you a URL. When another app sends an HTTP POST to that URL, the trigger passes the payload to your workflows. Nothing is polled, so the workflow runs the moment the event happens. For example, your store can send each new order to the URL, and the trigger runs your order workflow for it.

This page covers creating and configuring a webhook trigger. To call one from your backend, see [Call a webhook trigger](/operate/operate/triggers/using-a-webhook-trigger). To have your AI tool create one for you, see [Build a trigger with AI](/build/integrations/triggers#build-a-trigger-with-ai).

:::note
**Do this from your AI tool.** Fastn recommends connecting your preferred AI agent, such as Claude, Cursor or VS Code, to the [Fastn MCP server](/build/building-from-your-ai-agent/mcp-gateway) and using its tools to create and test webhook triggers. For example, ask it: *"Create a webhook trigger that runs the sync-new-contacts workflow."* To connect your AI agent, see [Connect your AI tool](/build/building-from-your-ai-agent/mcp-gateway#open-the-connect-dialog), or the setup guide for [Claude](/build/building-from-your-ai-agent/mcp-gateway/claude), [Claude Code](/build/building-from-your-ai-agent/mcp-gateway/claude-code), [Cursor](/build/building-from-your-ai-agent/mcp-gateway/cursor), [VS Code](/build/building-from-your-ai-agent/mcp-gateway/vscode) or [any other MCP client](/build/building-from-your-ai-agent/mcp-gateway#how-your-ai-tool-connects).
:::

### The Webhooks list

The list has these columns: `Name`, `Type`, `Status`, `Auth`, `Routes`, `Created`, then the row actions.

* **`Auth`:** `API key` where callers must send a Fastn API key, or `None (public)` where anyone with the URL can fire the trigger. Scan this column to audit which webhooks are public.
* **Row actions:** Unlike the Schedulers and App events tables, this column has no `Actions` header. The row menu is still at the end of each row.

### Create a webhook trigger

<div class="gb-stepper">

<div class="gb-step">

#### Name it

From **Add trigger**, choose **Webhook**.

* **Name:** Required. Shown in the list and on every execution record.
* **Description:** Optional.

</div>

<div class="gb-step">

#### Add at least one route

Each route sends the payload to one workflow. Add more routes with **Add route** to send one inbound call to several workflows. See [Routes](/build/integrations/triggers#routes) for the **Workflow**, **Environment** and **Headers** fields.

On a webhook trigger, use a route's **Headers** for a key the workflow needs to call back to the sender.

</div>

<div class="gb-step">

#### Set delivery attempts

**Max attempts** sets how many times in total Fastn tries to deliver an event to the workflow, counting the first try. Once the attempts run out, the delivery is recorded as failed.

| Field                | Range / options                                      | Default          |
| -------------------- | ------------------------------------------------------ | ---------------- |
| **Max attempts**     | 1 to 10. `1` means try once and never retry.          | 3                |
| **Backoff strategy** | `Exponential (1s, 2s, 4s…)`, `Linear`, `Fixed`        | Exponential      |

Failed deliveries are listed on the trigger itself: select its row and look at **Failed deliveries (N)** in the detail panel, where you can **Replay** or **Delete** each one. See [Inspect a trigger](/build/integrations/triggers#inspect-a-trigger).

</div>

<div class="gb-step">

#### Set the advanced options, if you need them

:::caution
With **None (public)** authentication, anyone who has the URL can run your workflow. Use it only when the sender cannot set a header, and pair it with a deduplication key and a workflow that validates its own payload.
:::

| Field                 | Notes                                                                                                                                    |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| **Webhook ID**        | Optional. Becomes part of the public webhook URL. Leave it empty and one is generated.                                                   |
| **Authentication**    | **API Key (x-api-key)**, the default: callers must send a Fastn API key (`fsk_…`). See [Call a webhook trigger](/operate/operate/triggers/using-a-webhook-trigger) for the headers it accepts. **None (public)**: anyone with the URL can fire it. |
| **Execution mode**    | **Parallel**, the default: events that arrive together run at the same time. **Sequential**: one at a time, in arrival order.            |
| **Scope**             | **Default**, the default: each event runs the workflow once, with no installation. **Per installation** and **Per connector** run each customer instance of the webhook once per matching installation. See [Webhook instances and scope](/build/saas-connectors/webhook-instances). |
| **Deduplication key** | Optional. A field in the incoming payload that uniquely identifies each event, so a delivery the sender retries does not run the workflow twice. |

Sequential mode plus a deduplication key is the combination that makes a webhook-driven sync idempotent. Set both up before the first duplicate record, not after.

</div>

<div class="gb-step">

#### Create it, then hand out the URL

Select **Create trigger** (there is no Save button), and the trigger joins the **Webhooks** list. Its row menu offers:

* **Copy URL:** The URL to give the sender.
* **Copy as cURL:** A ready-made command, the fastest way to fire the trigger by hand while you debug. With API key authentication, the command sends an `x-api-key: <YOUR_API_KEY>` header for you to fill in.
* **Disable**, **Edit** and **Delete:** See [Manage triggers](/build/integrations/triggers#manage-triggers).

</div>

</div>

### What's next

* [Call a webhook trigger](/operate/operate/triggers/using-a-webhook-trigger): send a request to the trigger from your backend.
* [Webhook instances and scope](/build/saas-connectors/webhook-instances): give each customer its own URL for this webhook, and run it once per installation.
* [Events](/operate/operate/events): check that the events arrived.
