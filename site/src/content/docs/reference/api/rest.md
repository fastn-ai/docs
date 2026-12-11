---
title: REST API reference
description: Every REST endpoint you can call, generated from Fastn's OpenAPI spec.
gitbook: reference/rest/README.md
---

This reference lists the REST endpoints you can call with an API key. It is generated from the platform's OpenAPI spec (release `v1.15.1`). To run workflows and mint embed tokens, start with the shorter [HTTP API](/reference/api) guide.

* [Workflows](/reference/api/rest/workflows): Create, publish, run and inspect workflows.
* [Installations and configs](/reference/api/rest/installations): Each customer's setup of a widget, its triggers and its configuration values.
* [Widgets and embedding](/reference/api/rest/widgets): Widgets, embed tokens, share links and setup links.
* [Triggers and events](/reference/api/rest/triggers): Webhook, schedule and app event triggers, received events and the dead-letter queue.
* [Event subscriptions](/reference/api/rest/event-subscriptions): Endpoints of yours that Fastn delivers events to.
* [Connectors](/reference/api/rest/connectors): Connectors, actions, auth methods, webhook configs and mock stubs.
* [Connections](/reference/api/rest/connections): Connected accounts and how they are created.
* [Sync jobs](/reference/api/rest/sync): Jobs that sync records with a connected app, and their runs.
* [Unified API](/reference/api/rest/unified): Unified records, the catalog, and your own unified entities.
* [Alerts and observability](/reference/api/rest/observability): Alert rules, traces and the audit log.
* [Environments and secrets](/reference/api/rest/environments): Environments, their config values, and secrets.
* [Organization and access](/reference/api/rest/organization): Customers, people, roles, teams and API keys.

## Base URL

```
https://api.fastn.dev
```

Paths here start with `/v1`. The same routes also answer under `/api/v1`, which older examples use.

## Authentication

Send an API key as a bearer token. Keys are created under [API keys and MCP](/embed/api-keys).

```bash
curl https://api.fastn.dev/v1/installations \
  -H "Authorization: Bearer fsk_live_<your-key>"
```

A key can only do what its permissions allow, and a call can be limited further by your role, your plan or the customer it acts for. Some routes are meant for a person signed in to the dashboard or for an embed session, so they may refuse an API key with `401` or `403`.

To act for one of your customers, send `x-org-id` with Fastn's id for that customer or your own id for it. A key that requires identity verification also needs `x-user-id` and `x-identity-hmac`. See [Authentication and API keys](/get-started/authentication-and-api-keys).

## Responses and errors

Most routes wrap their result as `{ "data": ... }` and report a failure as `{ "error": "..." }` with an HTTP status code, often with a `code` you can match on. See [Errors and failure states](/reference/errors). Rate limits are on the [HTTP API](/reference/api#rate-limits) page.

## Operation names

Each endpoint lists its operation name. Where the endpoint is also a Fastn MCP tool, the tool has the same name, so `listInstallations` here is `fastnPlatform__listInstallations` from your AI tool.

## Download the spec

The spec for everything on these pages, in OpenAPI 3.1 JSON, is at [openapi.json](https://raw.githubusercontent.com/fastn-ai/docs/main/reference/rest/openapi.json). Import it into Postman or a client generator.
