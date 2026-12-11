---
title: SDK
description: 'Call the Fastn platform from your backend with the Fastn SDK: install, set up the client, and learn the ids.'
gitbook: reference/sdk/README.md
---

The Fastn SDK is the Fastn platform API as a library for your backend. It is for Node.js and TypeScript: `@fastn-ai/sdk` (version 0.5.1). A Python SDK, `fastn-ai` (also 0.5.1), offers the same client as `fastn.platform.FastnClient`, with `fastn.customer(ref)` for one customer; this section shows the Node.js SDK. You call normal typed methods (`customer.calendar.book(…)`, `customer.crm.contacts.find(…)`), you get plain objects back, and failures come back as typed errors. The SDK also picks the app the customer connected, and handles customer ids, retries, and event signatures for you.

Use it from your **backend**. It needs your Fastn API key, which must never reach a browser.

:::note
This is not the widget SDK. `@fastn-ai/sdk` runs on your server and calls the Fastn API. The browser package that shows the connect widget inside your app is `@fastn-ai/embed`: see [Embedding the widget: SDK](/embed/embedding/sdk).
:::

---

## Install

```bash
npm install @fastn-ai/sdk
```

| Item     | Value                                                                       |
| -------- | --------------------------------------------------------------------------- |
| Runtime  | Node.js 20 or newer. The SDK uses the built-in `fetch`.                     |
| Modules  | ESM and CommonJS. TypeScript types are included.                            |
| API key  | Create one on [Embed → API keys](/embed/api-keys). Keep it in your secret store. |

---

## Create the client

Create one client when your app starts, and reuse it. It caches the lookups it makes.

```typescript
import { FastnClient } from "@fastn-ai/sdk";

const fastn = new FastnClient({ apiKey: process.env.FASTN_API_KEY! });

// One object per customer, named by YOUR id for that customer
const customer = fastn.customer("acme_customer_42");
```

| Option      | Required | Meaning |
| ----------- | -------- | ------- |
| `apiKey`    | Yes      | Your Fastn API key. The SDK sends it on every call. |
| `baseUrl`   | No       | The API address. Default `https://api.fastn.dev`. |
| `timeoutMs` | No       | Time limit per request, in milliseconds. Default 60000. |
| `retries`   | No       | How many times a safe call is retried (see [Errors, retries, and options](/reference/sdk/errors-and-options)). Default 2. |
| `defaults`  | No       | [Request options](/reference/sdk/errors-and-options#request-options) applied to every call, for example `{ customer: { ref: "acme_customer_42" } }` to tie a whole client to one customer. |
| `onRequest` | No       | A function called after every HTTP attempt, for your logs. It gets the operation, method, URL, status, duration, attempt number, and request id. It never gets the API key. |
| `tools`     | No       | Only for the optional [workspace tools](/reference/sdk/workspace-tools) route. |
| `fetch`, `userAgent` | No | Your own `fetch` implementation, and a custom user agent. |

### Check the key

```typescript
const me = await fastn.me();
console.log(me.role, me.org?.id);
```

`fastn.me()` answers who the key is: `actor` (`api_key`), `role`, `org` (`id`, `name`, `type`, `externalRef`), `parentOrg`, `environment`, `permissions`, and `apiKey` (`mode`, `environment`). The answer is cached for the life of the client.

---

## Your customers and their ids

You are the SaaS company using Fastn; each business you serve is a **customer**. Each customer gets its own connections, records and events. See [Customers and isolation](/embed/embedding/understanding-tenancy) for the model.

You name each customer with **your own id**, for example the id it has in your database, and use it everywhere: `fastn.customer("acme_customer_42")`. Responses name the customer by your id too, in `orgId`.

:::caution
To act for your customers, use a key that is not pinned to a single customer.
:::

### Every id you see

| Id | Example | What it is | Who makes it |
| -- | ------- | ---------- | ------------ |
| Your customer id | `acme_customer_42` | Your own id for a customer. Use it everywhere. The API calls it `orgId`; customer answers also show it as `externalRef`, and events as `tenantRef`: all the same value. | You |
| Fastn's own id for the customer | `7c9e6679-…` (a UUID) | Comes back as `id` in customer answers. You never need it: wherever the API takes a customer, your customer id (`acme_customer_42`) works. | Fastn |
| `widgetId` | `wgt_…` | A widget: which apps a setup link or the embedded widget offers. | You, in the dashboard |
| `setupId` | `stp_…` | One setup link. | Fastn |
| `installationId` | `inst_…` | The finished setup made from a setup link or the widget. | Fastn |
| `connectionId` | `ucl:…:default` | One connected account, for example one Google Calendar of one customer. | Fastn, when the customer connects |
| `connectorId` | a UUID | One app (connector) in the catalog. | Fastn |
| Connector slug | `hubspot`, `googleCalendar` | The app's short name. Used as `provider` and `connector` in calls. | Fastn |
| Action slug | `getContact` | One action of an app. | Fastn |
| Record id | `51234567890` | A record (contact, meeting, deal) in the app itself. | The app |
| Subscription id | `esub_…` | One event subscription (your webhook). | Fastn |
| Delivery id | `evd_…` | One delivery of one event to your webhook. | Fastn |
| Event id | `evt_…` | One event. It stays the same across retries. | Fastn |
| Webhook secret | `whsec_…` | Signs the events Fastn sends you. Shown once. | Fastn |
| `idempotencyKey` | `booking_123` | Your key that makes a write safe to retry. | You |
| `correlationId` | `req_abc` | Your id for a request, to trace what Fastn did for it. | You |
| `requestId` | from the error | The id Fastn gave one failed request. Quote it when you ask for help. | Fastn |

---

## What you get back

The generated methods (`fastn.<area>.<operation>()`) return answers exactly as the REST API sends them. The convenience methods reshape them for you:

* `fastn.webhooks.*` unwraps `data` and returns the subscription (or list) itself.
* `customer.connect(app)` returns `{ setupId, url, status, expiresAt, widgetId }`.
* `customer.links.get()` and `.cancel()`, `customer.callLog()`, and `customer.watch()` return the item itself, without the `data` wrapper.
* `customer.find()` returns the customer row, or `undefined` when there is none.

Raw answers from the generated methods look like this:

| Kind of call | Answer |
| ------------ | ------ |
| Customers, links, connections, events | `{ data: { … } }` for one item, `{ data: [ … ] }` for a list. Some lists add `pagination` or `meta`. |
| One unified record (create, get, update) | `{ id, provider, data: { …fields } }`. `id` is the record's id in the app. |
| A list of unified records (list, search) | `{ records: [ { id, provider, data } ], nextCursor, hasMore, provider }` |
| A failure | A thrown `FastnApiError` or `FastnNetworkError`. See [Errors, retries, and options](/reference/sdk/errors-and-options). |

Fields of unified records and their list options use `snake_case` (`start_time`, `page_size`). Everything else uses `camelCase` (`widgetId`, `connectionId`, `idempotencyKey`).

---

## The pages in this section

| Page | Covers |
| ---- | ------ |
| [Build an integration, end to end](/reference/sdk/end-to-end) | One complete integration in the order you build it: set up once, onboard a customer, the calls during a conversation, events, retries, and errors. |
| [Customers](/reference/sdk/customers) | Register, find, read, list, change, and remove customers. |
| [Connecting apps](/reference/sdk/connecting-apps) | Widgets, setup links, redirect addresses, embed tokens, and the connections a customer made. |
| [Unified records](/reference/sdk/unified-records) | One set of methods for every app: create, get, list, search, update, and delete records, and how to find the fields. |
| [Calendar and CRM](/reference/sdk/calendar-and-crm) | The typed methods: free slots, book, find, and cancel meetings; contacts, notes, tasks, and deals. |
| [Direct app actions](/reference/sdk/app-actions) | Run an app's own action when the unified API does not cover what you need. |
| [Events](/reference/sdk/events) | Register your webhook, receive signed events, and watch a customer's app for changes. |
| [Errors, retries, and options](/reference/sdk/errors-and-options) | Retry keys, tracing, time limits, and the errors to handle. |
| [Workspace tools](/reference/sdk/workspace-tools) | The optional route: run your workspace's MCP tools by name, or generate typed methods for them. |
| [Any other operation](/reference/sdk/any-operation) | Every other API operation, by name. |

The SDK has one method for every operation your key can call, under an area such as `fastn.orgs`, `fastn.embed`, `fastn.connections`, `fastn.unified`, `fastn.events`, or `fastn.connectors`. Each method has the same name as the operation. For the plain HTTP calls, see [HTTP API](/reference/api).
