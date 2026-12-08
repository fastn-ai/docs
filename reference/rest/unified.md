---
description: "REST endpoints for unified records, the unified catalog, and your own unified entities and fields, with common parameters."
---

# Unified API

A unified API gives one set of endpoints for every app of the same kind. For example, `GET /v1/unified/crm/contacts` reads contacts from HubSpot, Salesforce or any other CRM your customer connected, and returns them in one canonical shape. For what unified APIs are and when to use them, see [Unified APIs](../../build/unified-apis/README.md). To copy a working request from the dashboard, see [Set up and use a unified API](../../build/unified-apis/setup-and-usage.md).

Base URL, authentication and the error format are on the [REST API overview](README.md).

## Find categories, entities and endpoints in the dashboard

Each **category**, such as CRM, holds **entities**, such as Account or Contact. Each entity is mapped to one or more **providers**, the apps that serve it. To see them, go to **Build → Integrations → Unified APIs** ([Open in Fastn](https://app.fastn.dev/integrations?tab=unified)).

<figure><img src="../../.gitbook/assets/screens/unified-apis.webp" alt="The Unified APIs page: six categories, CRM, Documents, Knowledge Base, Messaging, Project Management and Scheduling, each with its providers and number of entities"><figcaption>Every unified API category, with its providers and entities.</figcaption></figure>

Open a category to see each entity's providers, whether you've connected them, and its endpoints. **Copy curl** copies a request you can run.

<figure><img src="../../.gitbook/assets/screens/unified-api-entity.png" alt="The Account entity of the CRM category, 0 of 12 connected. Providers lists Capsule CRM, Close, Copper, HubSpot, Salesforce, Zoho CRM and others, each with Connect. Below, Custom fields, then API with a provider filter and three endpoints, GET List, GET Get and POST Create, each with Copy curl and the providers that support it"><figcaption>One entity: its providers, custom fields and endpoints.</figcaption></figure>

## Endpoints

| Endpoint | What it does | Permission |
| --- | --- | --- |
| **Records** | | |
| [`GET /v1/unified/categories`](#list-categories-and-entities) | List categories and their entities | `unified.read` |
| [`GET /v1/unified/{category}/{entity}/providers`](#list-an-entitys-providers) | List an entity's providers and your connection to each | `unified.read` |
| [`GET /v1/unified/{category}/{entity}`](#list-records) | List records | `unified.read` |
| [`GET /v1/unified/{category}/{entity}/{id}`](#get-a-record) | Get one record | `unified.read` |
| [`POST /v1/unified/{category}/{entity}/search`](#search-records) | Search records by filters | `unified.read` |
| [`POST /v1/unified/{category}/{entity}`](#create-a-record) | Create a record | `unified.execute` |
| [`PATCH /v1/unified/{category}/{entity}/{id}`](#update-a-record) | Update a record | `unified.execute` |
| [`DELETE /v1/unified/{category}/{entity}/{id}`](#delete-a-record) | Delete a record | `unified.execute` |
| [`GET /v1/unified/calls`](#look-up-calls-by-correlation-id) | Look up calls you sent with a correlation id | `unified.read` |
| **Catalog** | | |
| [`GET /v1/unified-catalog/categories`](#list-catalog-categories) | List catalog categories with entity counts | `unified.read` |
| [`GET /v1/unified-catalog/entities`](#list-catalog-entities) | List catalog entities with mapping counts | `unified.read` |
| [`GET /v1/unified-catalog/entities/{id}`](#get-a-catalog-entity) | Get a catalog entity with its mappings | `unified.read` |
| **Your own entities and fields** | | |
| [`GET /v1/unified-custom`](#list-your-entities-and-extensions) | List your entities and extensions | `unified.read` |
| [`POST /v1/unified-custom/entities`](#create-an-entity) | Create an entity | `unified.customize` |
| [`PUT /v1/unified-custom/entities/{id}`](#update-an-entity) | Update an entity | `unified.customize` |
| [`DELETE /v1/unified-custom/entities/{id}`](#delete-an-entity) | Delete an entity and its mappings | `unified.customize` |
| [`POST /v1/unified-custom/entities/{id}/mappings`](#add-a-mapping) | Map a connector to your entity | `unified.customize` |
| [`PUT /v1/unified-custom/mappings/{id}`](#update-a-mapping) | Update a mapping | `unified.customize` |
| [`DELETE /v1/unified-custom/mappings/{id}`](#delete-a-mapping) | Delete a mapping | `unified.customize` |
| [`POST /v1/unified-custom/entities/{id}/test`](#test-an-entity) | Test an entity on your own connections | `unified.customize` |
| [`PUT /v1/unified-custom/extensions/{entityId}`](#add-fields-to-a-platform-entity) | Add fields to a platform entity | `unified.customize` |
| [`DELETE /v1/unified-custom/extensions/{entityId}`](#remove-your-fields-from-a-platform-entity) | Remove your fields from a platform entity | `unified.customize` |

`unified.customize` is held by the Owner, Admin and Developer roles. To set a customer's unified field values, see `updateInstallationUnifiedValues` on [Installations and configs](installations.md).

## Common parameters

The record endpoints share these parameters. Each endpoint below lists which ones it takes.

| Name | In | Description |
| --- | --- | --- |
| `category` | path | Category slug, for example `crm`. |
| `entity` | path | Entity slug within the category, for example `contacts`. |
| `id` | path | The provider's id for the record. |
| `provider` | query | Connector slug to send the call to. Leave it out to let Fastn choose. See [How Fastn picks a provider](#how-fastn-picks-a-provider). `400` when it's not a connector slug. |
| `connection_id` | query | Which connection to use when there are several on the same connector. Ids come from `GET /connections`. An id outside your scope is rejected. |
| `widget_id` | query | Widget whose unified config values apply to the call. Ignored when you can't see the widget. |
| `include_remote_data` | query | `true` adds the provider's raw record beside the canonical one. |
| `x-org-id` | header | The customer the call acts for: your id for the customer, or Fastn's. API keys only. When the key requires identity verification, also send `x-identity-hmac`. See [Authentication](README.md#authentication). |
| `x-installation-id` | header | Installation whose widget config values apply to the call. Leave it out when the call has no widget. |
| `Idempotency-Key` | header | Makes a retry safe. See [Idempotency](#idempotency). |
| `X-Fastn-Correlation-Id` | header | Your own id for the call, such as a job id. It's echoed back, and the call is recorded under it. See [Look up calls by correlation id](#look-up-calls-by-correlation-id). |

### How Fastn picks a provider

* **Reads that list records** (`GET /v1/unified/{category}/{entity}`) go to every provider the caller has connected, and return a map keyed by provider slug. Send `provider`, `connection_id` or a `cursor` to read from one.
* **Every other call** runs on one provider. When the caller has connected more than one, send `provider` or `connection_id`, or the call fails with `409 UNIFIED_MULTIPLE_PROVIDERS`.
* A `cursor` belongs to the provider that returned it. Sending it with a different `provider` is a `400`.

To see which providers the caller has connected, call [List an entity's providers](#list-an-entitys-providers).

### Idempotency

Send `Idempotency-Key` on a create, update or delete to make a retry safe. For 24 hours, the same key on the same route, for the same account and customer, returns the first result with `Idempotent-Replayed: true` instead of calling the provider again.

* A key that's still running returns `409 IDEMPOTENCY_IN_PROGRESS`.
* The same key with a different query string or body returns `422 IDEMPOTENCY_KEY_REUSED`.

## Errors

These errors can come from any record endpoint that calls a provider. Each endpoint below lists only its own extra cases.

| Status | Code | When |
| --- | --- | --- |
| `400` | `UNIFIED_VALIDATION_FAILED` | The body or filters don't match the entity: an unknown or read-only field, or no field at all. |
| `400` | `UNIFIED_PROVIDER_REJECTED` | The provider rejected the request with a 4xx not listed elsewhere in this table. |
| `401` | `UNIFIED_PROVIDER_AUTH_FAILED` | The provider returned 401 or 403, or said the token is revoked or invalid. |
| `404` | | Unknown entity, no connected provider, or no such connection. |
| `404` | `UNIFIED_PROVIDER_NOT_FOUND` | On a get, update or delete: the provider has no record with this id (it returned 404 or 410). |
| `404` | `UNIFIED_UNSUPPORTED_OPERATION` | The entity's mapping doesn't offer this operation, such as search, update or delete. |
| `409` | `UNIFIED_MULTIPLE_PROVIDERS` | More than one provider is connected, and the call didn't name one. Send `provider` or `connection_id`. |
| `409` | `UNIFIED_CONNECTION_EXPIRED` | The connection's sign-in expired. Ask the customer to sign in again, rather than trying another connection. |
| `424` | `UNIFIED_PROVIDER_FAILED` | The provider returned an error your input didn't cause: an error in a 200 body (such as a GraphQL `errors` array), a 405 or 415, a 404 on a list, search or create, or a 4xx while looking up an input. |
| `429` | `UNIFIED_PROVIDER_RATE_LIMITED` | The provider rate-limited the call. |
| `502` | `UNIFIED_PROVIDER_ERROR` | The provider failed (5xx, 408, 423, 425, a timeout, or no answer), or Fastn's connector platform refused the call. |

A provider error carries `providerStatus`, the provider's own status, and a shortened `providerError`. A refusal by Fastn, or a call that got no answer, carries neither.

## Records

### List categories and entities

```http
GET /v1/unified/categories
```

Lists the categories and entities the caller can use: the platform catalog plus the entities of your account and its parent accounts, with your extensions applied.

Operation: `listUnifiedCategories`

**Responses:** `200` Categories with their entities.

### List an entity's providers

```http
GET /v1/unified/{category}/{entity}/providers
```

Lists the connectors mapped to an entity and whether the caller can use each one.

Operation: `listUnifiedEntityProviders`

**Parameters:** `category`, `entity`, `x-org-id`.

**Responses:**

* `200`: Each provider with `connected` (credentials are stored), `verifyStatus`, and `healthy` (the provider accepted them). No connection id is returned.
* `404`: Unknown entity.

### List records

```http
GET /v1/unified/{category}/{entity}
```

Lists records in the canonical shape. Without `provider`, `connection_id` or `cursor`, it reads from every connected provider.

Operation: `listUnifiedRecords`

**Parameters:** `category`, `entity`, `provider`, `connection_id`, `widget_id`, `include_remote_data`, `x-org-id`, `x-installation-id`, and:

| Name | In | Description |
| --- | --- | --- |
| `cursor` | query | The cursor from the previous page. |
| `page_size` | query | Records per page, from 1 to 200. |

**Responses:**

* `200`: From one provider, `{ records, nextCursor, hasMore, provider }`. From several, a map keyed by provider slug. `hasMore` is `null` when the provider can't page. It's never `false` for a page that may have been cut short.
* `400`: The cursor is invalid, or doesn't match `provider`.

### Get a record

```http
GET /v1/unified/{category}/{entity}/{id}
```

Gets one record by the provider's id for it.

Operation: `getUnifiedRecord`

**Parameters:** `category`, `entity`, `id`, `provider`, `connection_id`, `widget_id`, `include_remote_data`, `x-org-id`, `x-installation-id`.

**Responses:** `200` The record.

### Search records

```http
POST /v1/unified/{category}/{entity}/search
```

Returns the first page of records that match the filters in the body. Only for entities whose mapping offers search. [List categories and entities](#list-categories-and-entities) lists the filters each one accepts, in `searchFilters`.

```json
{ "query": "jane@example.com", "time_min": "2026-10-16T00:00:00Z" }
```

Operation: `searchUnifiedRecords`

**Parameters:** `category`, `entity`, `provider`, `connection_id`, `x-org-id`, `x-installation-id`, `X-Fastn-Correlation-Id`, and `page_size` (query).

**Responses:**

* `200`: `{ records, hasMore, provider, warnings? }`
* `400`: An unknown filter, or none.

### Create a record

```http
POST /v1/unified/{category}/{entity}
```

Creates a record from a canonical body, a JSON object that Fastn maps to the provider's fields.

Operation: `createUnifiedRecord`

**Parameters:** `category`, `entity`, `provider`, `connection_id`, `widget_id`, `x-org-id`, `x-installation-id`, `Idempotency-Key`, `X-Fastn-Correlation-Id`.

**Responses:**

* `201`: The created record.
* `400`: The body isn't a JSON object, or doesn't match the entity.

### Update a record

```http
PATCH /v1/unified/{category}/{entity}/{id}
```

Changes only the fields in the body. Fields you don't send keep their values. Only for entities whose mapping offers update.

Operation: `updateUnifiedRecord`

**Parameters:** `category`, `entity`, `id`, `provider`, `connection_id`, `x-org-id`, `x-installation-id`, `Idempotency-Key`, `X-Fastn-Correlation-Id`.

**Responses:** `200` The updated record.

### Delete a record

```http
DELETE /v1/unified/{category}/{entity}/{id}
```

Only for entities whose mapping offers delete.

Operation: `deleteUnifiedRecord`

**Parameters:** `category`, `entity`, `id`, `provider`, `connection_id`, `x-org-id`, `x-installation-id`, `Idempotency-Key`, `X-Fastn-Correlation-Id`.

**Responses:** `200` `{ id, provider, deleted: true }`

### Look up calls by correlation id

```http
GET /v1/unified/calls?correlation_id=<your-id>
```

Shows what Fastn did for the calls you sent with `X-Fastn-Correlation-Id`. Fastn records get, create, search, update and delete calls that run on one provider. Each attempt is one row, including one that failed before reaching the provider, such as `409 UNIFIED_CONNECTION_EXPIRED`. Replays of an idempotent call aren't recorded. Rows are kept for 30 days.

Each row has the provider, the connector execution id, the status you got, the error code if it failed, and the duration. A call made for a customer only shows that customer's rows.

Operation: `listUnifiedCalls`

**Parameters:** `correlation_id` (query, required).

**Responses:**

* `200`: Up to 50 rows, newest first.
* `400`: `correlation_id` is missing.

## Catalog

The platform's own categories and entities, and the connectors mapped to each.

### List catalog categories

```http
GET /v1/unified-catalog/categories
```

Operation: `listUnifiedCatalogCategories`

**Responses:** `200` Categories, each with its number of entities.

### List catalog entities

```http
GET /v1/unified-catalog/entities
```

Operation: `listUnifiedCatalogEntities`

**Parameters:** `category` (query, optional): a category id or slug.

**Responses:** `200` Entities, each with its number of mappings.

### Get a catalog entity

```http
GET /v1/unified-catalog/entities/{id}
```

Operation: `getUnifiedCatalogEntity`

**Responses:**

* `200`: The entity with all its connector mappings.
* `404`: Not found.

## Your own entities and fields

You can add your own entity to a platform category, or add fields to a platform entity, such as a HubSpot property only your account uses. Both are visible only to your account and your customers. The dashboard lists custom fields on each entity, but you create them through this API.

### List your entities and extensions

```http
GET /v1/unified-custom
```

Returns the entities owned by your account and its parent accounts, with their mappings, and your extensions of platform entities. `editable` marks the ones your account owns.

Operation: `listUnifiedCustom`

**Responses:** `200` `{ data: { entities, extensions } }`

### Create an entity

```http
POST /v1/unified-custom/entities
```

Creates an entity owned by your account, in a platform category. To start from an existing entity, send its id in `fromEntityId`: its schema and enabled mappings are copied, with your extensions merged in.

Operation: `createUnifiedCustomEntity`

**Request body**

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `categoryId` | `string` | Yes | The platform category. |
| `slug` | `string` | Yes | The entity's slug in URLs. |
| `name` | `string` | Yes | |
| `description` | `string` | No | |
| `schema` | `object` | No | The canonical fields. |
| `fromEntityId` | `string` | No | An entity to copy. |

**Responses:**

* `201`: Created, with any copied mappings.
* `400`: Unknown `categoryId` or `fromEntityId`.
* `409`: The slug is already in use by a platform or parent-account entity, or your account reached its limit.

### Update an entity

```http
PUT /v1/unified-custom/entities/{id}
```

Operation: `updateUnifiedCustomEntity`

**Request body:** at least one of `name`, `description` or `schema`.

**Responses:**

* `200`: Updated.
* `400`: No field given.
* `404`: Not one of your account's entities.

### Delete an entity

```http
DELETE /v1/unified-custom/entities/{id}
```

Deletes the entity and its mappings.

Operation: `deleteUnifiedCustomEntity`

**Responses:**

* `200`: Deleted.
* `404`: Not one of your account's entities.
* `409`: A fork depends on it.

### Add a mapping

```http
POST /v1/unified-custom/entities/{id}/mappings
```

Maps a connector to one of your entities. The body is a [mapping](#mapping-body), with the connector's slug in `connectorSlug` (required).

Operation: `createUnifiedCustomMapping`

**Responses:**

* `201`: Created.
* `404`: Not one of your account's entities.
* `409`: The connector is already mapped.

### Update a mapping

```http
PUT /v1/unified-custom/mappings/{id}
```

The body is a [mapping](#mapping-body), without `connectorSlug`.

Operation: `updateUnifiedCustomMapping`

**Responses:**

* `200`: Updated.
* `404`: Not found.

### Delete a mapping

```http
DELETE /v1/unified-custom/mappings/{id}
```

Operation: `deleteUnifiedCustomMapping`

**Responses:**

* `200`: Deleted.
* `404`: Not found.

### Test an entity

```http
POST /v1/unified-custom/entities/{id}/test
```

Runs a list, get or create on your own connections. Works for your entities, your parent accounts' entities, and platform entities with your extensions.

Operation: `testUnifiedCustomEntity`

**Request body**

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `op` | `string` | Yes | `list`, `get` or `create`. |
| `provider` | `string` | No | Connector slug. |
| `connectionId` | `string` | No | Which connection to use. |
| `params` | `object` | No | Input for the operation. |

**Responses:**

* `200`: The result, with the provider's raw data.
* `404`: The entity isn't visible to you, or has no enabled mappings.

### Add fields to a platform entity

```http
PUT /v1/unified-custom/extensions/{entityId}
```

Creates or replaces your extension of a platform entity: extra canonical fields and, for each mapped connector, the field mappings and `staticInput` values to add.

Operation: `upsertUnifiedExtension`

**Request body**

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `schema` | `object` | No | The fields to add. |
| `connectorOverrides` | `object` | No | Per connector slug, the field mappings and `staticInput` values to add. |

**Responses:**

* `200`: The stored extension.
* `400`: It redefines a platform field, names a connector that isn't mapped, or maps to an unknown field.
* `404`: Not a platform entity.

### Remove your fields from a platform entity

```http
DELETE /v1/unified-custom/extensions/{entityId}
```

Operation: `deleteUnifiedExtension`

**Responses:**

* `200`: Deleted.
* `404`: You have no extension of this entity.

### Mapping body

[Add a mapping](#add-a-mapping) and [Update a mapping](#update-a-mapping) take this body. It's the same shape as a platform catalog mapping.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `connectorSlug` | `string` | Yes, on add only | The connector to map. |
| `enabled` | `boolean` | No | Default `true`. |
| `events` | `object` | No | The provider's webhook events that this mapping turns into unified events. |
| `operations` | `object` | No | One [operation](#operation) for each of `list`, `get`, `create`, `update`, `delete` and `search` that the connector supports. |
| `fieldMappings` | `object[]` | No | How each connector field maps to a canonical field. See [Field mapping](#field-mapping). |
| `enrichActions` | `object[]` | No | Connector actions that load field or record options. See [Enrich action](#enrich-action). |
| `conditions` | `object[]` | No | Each `{ field, operator, value, label? }`. All but `label` are required. |

#### Operation

Each key under `operations` takes the same object.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `actionSlug` | `string` | Yes | The connector action to run. |
| `staticInput` | `object` | No | Input sent on every call. |
| `paramMap` | `object` | No | The action's input names for `cursor`, `pageSize`, `page`, `offset` and `id`. |
| `recordsPath` | `string` | Yes, except on `delete` | Where the records are in the response. |
| `remoteIdPath` | `string` | Yes, except on `delete` | Where each record's id is. On `delete`, defaults to `"id"`. |
| `cursorPath` | `string` | No | Where the next page's cursor is. |
| `totalPath` | `string` | No | Where the total count is. |
| `resolveInput` | `object` | No | Inputs Fastn looks up with another action of the same connector when nothing else supplies them, such as Jira's `cloudId`. |
| `requiredInput` | `object[]` | No | Inputs the provider can't run without, each `{ path, when? }`. A missing one is a `400` that names the canonical field. With `when`, the input is required only when that path has a value. |
| `idFormat` | `string` | No | `lastSegment` takes the id from the last segment of a path or URL. |
| `viewOnlyInput` | `string[]` | No | Inputs that mappings can read but that are never sent to the provider, such as Jira's site URL for a link. |

#### Field mapping

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `connectorField` | `string` | Yes | The connector's field. |
| `connectorLabel` | `string` | Yes | Its display name. |
| `canonicalField` | `string` | Yes | The canonical field. |
| `canonicalLabel` | `string` | Yes | Its display name. |
| `type` | `string` | No | `string`, `enum`, `number`, `boolean` or `date`. |
| `direction` | `string` | No | `both`, `toCanonical` or `fromCanonical`. |
| `transform` | `string` | No | `uppercase`, `lowercase`, `trim`, `toNumber`, `toBoolean` or `toDate`. |
| `default` | any | No | The value when the field is empty. |
| `valueMappings` | `object[]` | No | Value pairs, each `{ sourceValue, targetValue }`. |
| `unmappedDefault` | any | No | The value when no value mapping matches. |
| `condition` | `object` | No | Where the value comes from, by `type`. See below. |

`condition` takes one of these shapes. All fields are required.

| `type` | Other fields | Value |
| --- | --- | --- |
| `fallback` | `fallbackSource` | This field, or `fallbackSource` when it's empty. |
| `conditional` | `when: { field, operator, value }`, `thenSource`, `elseSource` | `thenSource` when `when` matches, otherwise `elseSource`. |
| `combine` | `sources`, `separator` | The `sources` fields joined with `separator`. |
| `template` | `template` | A string built from a template. |
| `split` | `separator`, `index` | The part at `index` after splitting on `separator`. |

#### Enrich action

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | Yes | `enrich_source_fields`, `enrich_target_fields` or `enrich_source_records`. |
| `connector` | `string` | Yes | Connector slug. |
| `connectorId` | `string` | No | Connector id. |
| `action` | `string` | Yes | The action that loads the options. |
| `params` | `object` | No | Input for the action. |
| `labelKey` | `string` | Yes | The key of each option's label. |
| `valueKey` | `string` | Yes | The key of each option's value. |

## See also

* [Unified APIs](../../build/unified-apis/README.md) · [Inside a category](../../build/unified-apis/inside-a-category.md) · [Unified vs direct](../../build/unified-apis/unified-vs-direct.md)
* [Unified records in workflow code](../sdk/unified-records.md)
* [Errors and failure states](../errors.md)
