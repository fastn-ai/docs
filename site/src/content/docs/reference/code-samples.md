---
title: Code samples
description: Every runnable code sample in these docs, grouped by task, with its language.
gitbook: reference/code-samples.md
---

Find a sample by what you want to do. Each link opens the page that holds the code and explains it.

## Runnable examples

Complete projects you can clone and run, in [fastn-ai/docs/examples](https://github.com/fastn-ai/docs/tree/main/examples):

| Example | What it does | Language |
| --- | --- | --- |
| [embed-node](https://github.com/fastn-ai/docs/tree/main/examples/embed-node) | A web page with the widget, and the backend route that mints its embed token | Node.js (Express) |
| [token-server-python](https://github.com/fastn-ai/docs/tree/main/examples/token-server-python) | A backend route that mints an embed token with signed identity headers | Python (Flask) |
| [crm-contacts-node](https://github.com/fastn-ai/docs/tree/main/examples/crm-contacts-node) | Finds or creates a contact in a customer's CRM, then adds a note | Node.js, `@fastn-ai/sdk` |
| [webhook-event-node](https://github.com/fastn-ai/docs/tree/main/examples/webhook-event-node) | Sends your product's event to a webhook trigger, signed for one customer | Node.js |

## Embed the widget

| Task | Languages | Sample |
| --- | --- | --- |
| Mint an embed token from your backend | curl, Node.js | [Embedding quickstart](/embed/embedding/embedding-quickstart) |
| Mint a token with signed identity headers | curl, Node.js | [Generating embed tokens](/embed/embedding/generating-embed-tokens) |
| Compute the identity hash | Node.js | [Verify caller identity](/embed/api-keys/identity-verification) |
| Render the widget in an iframe | HTML | [Iframe](/embed/embedding/iframe) |
| Render the widget with the SDK, including React | HTML, JavaScript, React | [SDK](/embed/embedding/sdk) |
| Register a customer and create a connection for them | curl, JavaScript | [Integration flow](/embed/embedding/integration-flow) |
| Refresh a token | HTTP | [Tokens](/embed/embedding/token-api) |
| Create a customer MCP URL | curl | [Customer MCP URL](/embed/embedding/customer-mcp-url) |
| Handle widget callbacks | JSON payloads | [Widget callbacks](/reference/api/widget-callbacks) |

## Call Fastn from your backend

| Task | Languages | Sample |
| --- | --- | --- |
| Read and write a customer's CRM records | TypeScript, curl | [Read and write a customer's CRM records](/how-to-guides/how-to/crm-records) |
| Run a workflow for one customer and read the result | curl | [Run an integration for one customer](/how-to-guides/how-to/run-for-a-customer) |
| Send your product's events to a webhook trigger | Node.js | [Start an integration from your product's events](/how-to-guides/how-to/events-from-your-product) |
| Build an integration end to end with the SDK | TypeScript | [SDK: end to end](/reference/sdk/end-to-end) |
| Manage customers | TypeScript | [SDK: customers](/reference/sdk/customers) |
| Connect apps for a customer | TypeScript | [SDK: connecting apps](/reference/sdk/connecting-apps) |
| Calendar and CRM records | TypeScript | [SDK: calendar and CRM](/reference/sdk/calendar-and-crm) |
| Any unified entity | TypeScript | [SDK: unified records](/reference/sdk/unified-records) |
| Call an app's own action directly | TypeScript | [SDK: direct app actions](/reference/sdk/app-actions) |
| Subscribe to events | TypeScript | [SDK: events](/reference/sdk/events) |
| Handle errors and retries | TypeScript | [SDK: errors, retries and options](/reference/sdk/errors-and-options) |
| Any other platform operation | TypeScript | [SDK: any other operation](/reference/sdk/any-operation) |

## Write workflows

| Task | Languages | Sample |
| --- | --- | --- |
| Read input, call connectors, use state, secrets, and configs | JavaScript | [Workflow runtime API](/reference/workflow-runtime) |
| Write a workflow in code | JavaScript | [Write a workflow in code](/build/integrations/workflows/configuring-a-workflow-in-code) |
| Idempotent syncs, change detection, large volumes, backfills | JavaScript | [Common patterns](/build/patterns) |

## Connect an AI tool

| Task | Languages | Sample |
| --- | --- | --- |
| Add the Fastn MCP server to Claude Code | CLI, JSON | [Claude Code](/build/building-from-your-ai-agent/mcp-gateway/claude-code) |
| List and run your workspace's tools by name, for one customer | TypeScript | [SDK: workspace tools](/reference/sdk/workspace-tools) |
