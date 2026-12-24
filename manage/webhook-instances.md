---
description: Run one webhook once for each of a customer's installations, or only for the installations that use certain connectors.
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

# Webhook instances and scope

**Build → Integrations → Triggers** → **Webhooks** · [Open in Fastn](https://app.fastn.dev/integrations?tab=triggers)

By the end of this page, one webhook you built runs for each of your customers, with its own URL per customer, once for every installation the customer has, or only for the installations that use certain connectors.

* You build a webhook once, as a **template**, in **Build → Integrations → Triggers**.
* For each customer, you create an **instance** of it with one API call. The instance gets its own webhook URL.
* The instance **follows the template**: if you change the template's routes later, every instance changes too.
* The template's **Scope** decides how many times the workflow runs for each event that reaches an instance.

### The three scopes

| Scope | What happens on each event | Use it when |
| --- | --- | --- |
| **Default** | The workflow runs once, with no installation. | The workflow does not need a customer's connections or config. |
| **Per installation** | The workflow runs once for every active installation the customer has, whatever widget it belongs to. Each run gets that installation's connections and config. | A customer can have several installations and each one must be handled. |
| **Per connector** | Like **Per installation**, but only for the customer's installations that have one of the picked connectors connected, or a connector in one of the picked categories. | The event only matters to installations that use, for example, HubSpot or any CRM. |

If the customer has no matching installation, the event still runs once, without one. Nothing is skipped.

#### Per connector, by example

You pick the connector HubSpot. Your customer Acme has three installations:

* Installation A uses HubSpot and Slack.
* Installation B uses Salesforce.
* Installation C uses HubSpot.

An event sent to Acme's instance runs the workflow twice: once for A and once for C, each with that installation's own connections and config. B is skipped because it does not use HubSpot.

If you pick the category **CRM & Sales** instead, the event runs three times, for A, B and C, because Salesforce is a CRM too.

You can pick connectors, categories, or both. An installation matches when it uses any one of them. If none of Acme's installations match, the event runs once, without an installation.

### Before you start

* You need a role that can create triggers (owner, admin, maintainer or developer). A trigger bound to Live needs a maintainer, admin or owner.
* You need the workflow the webhook should run.
* You need an API key of your organization. See [API keys](api-keys.md).

### Set it up

{% stepper %}
{% step %}
#### Create the webhook template

Go to **Build → Integrations → Triggers**, select **Add trigger** and choose **Webhook**.

<figure><img src="../.gitbook/assets/webhook-instances-add-trigger.jpg" alt="The Triggers page with the Add a trigger dialog open, offering Webhook, Schedule and App event"><figcaption>The Add a trigger dialog</figcaption></figure>

Give it a name and pick the workflow it should run, one route per workflow. See [Webhook triggers](../build/triggers/webhooks.md) for every field.

<figure><img src="../.gitbook/assets/webhook-instances-name-route.jpg" alt="The New webhook trigger dialog with Name, Description and a route with Workflow and Environment fields"><figcaption>The New webhook trigger dialog</figcaption></figure>

**You should see:** the **New webhook trigger** dialog with your name and a workflow on the route.
{% endstep %}

{% step %}
#### Choose the scope

Scroll down and open **Advanced options**. **Scope** is under **Authentication** and **Execution mode**. It starts on **Default**.

<figure><img src="../.gitbook/assets/webhook-instances-scope-default.jpg" alt="Advanced options open in the New webhook trigger dialog, with Webhook ID, Authentication, Execution mode, Scope set to Default, and Deduplication key"><figcaption>Scope under Advanced options, set to Default</figcaption></figure>

Choose **Per installation** to run once for every installation the customer has.

<figure><img src="../.gitbook/assets/webhook-instances-scope-per-installation.jpg" alt="The Scope field set to Per installation, with its explanation under it"><figcaption>Scope set to Per installation</figcaption></figure>

Or choose **Per connector**, then pick from **Only these categories and connectors**. It is the same list as on the **Webhooks** tab of **Build → Connect your product**: the categories you have connectors in, each with a count, and individual connectors. Pick one or more. You cannot save until something is picked.

<figure><img src="../.gitbook/assets/webhook-instances-scope-per-connector.jpg" alt="The Scope field set to Per connector, with the Only these categories and connectors picker under it"><figcaption>Scope set to Per connector, with the categories and connectors picker</figcaption></figure>

Select **Create trigger**.

**You should see:** the webhook in the **Webhooks** list.
{% endstep %}

{% step %}
#### Copy the template ID

The webhook's ID is the template ID. Copy it from the triggers list, or take it from the end of the webhook's URL, after `/webhooks/`:

```
https://webhooks.fastn.dev/dev/triggers/your-org-id/webhooks/order-events
```

Here the template ID is `order-events`. Use it in place of `<TEMPLATE_ID>` in the steps below.
{% endstep %}

{% step %}
#### Create an instance for a customer

Call the API with an API key of your organization. Name the customer with the `x-org-id` header (the customer's organization ID, or your own reference for it) and, if you have it, the end user with `x-user-id`. If the key has identity verification on, also send `x-identity-hmac`. See [Verify caller identity](identity-verification.md).

```bash
curl -X POST "https://api.fastn.dev/v1/triggers/<TEMPLATE_ID>/instances" \
  -H "x-api-key: <YOUR_API_KEY>" \
  -H "x-org-id: <CUSTOMER_ORG_ID>" \
  -H "x-user-id: <USER_ID>" \
  -H "Content-Type: application/json" \
  -d '{"name": "Orders for Acme", "status": "ACTIVE"}'
```

Instances start `DISABLED` unless you send `"status": "ACTIVE"`.

**You should see:** a response with the instance `id` and its `triggerUrl`, the address the other system should call.

```json
{
  "id": "870c2618-...",
  "templateTriggerId": "<TEMPLATE_ID>",
  "type": "WEBHOOK",
  "status": "ACTIVE",
  "orgId": "<CUSTOMER_ORG_ID>",
  "userId": "<USER_ID>",
  "triggerUrl": "https://.../webhooks/870c2618-...",
  "headers": {},
  "payload": {},
  "routes": []
}
```

`orgId` is the customer, shown the same way on every endpoint: your own reference for it (what you send as `x-org-id`) when it has one, otherwise Fastn's ID. `userId` appears only when you send `x-user-id`.
{% endstep %}

{% step %}
#### Send an event

```bash
curl -X POST "<TRIGGER_URL>" \
  -H "x-api-key: <YOUR_API_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"orderId": "A-1001"}'
```

**You should see:** a `202`, which means the event was accepted. In **Operate → Logs → Executions**, or the workflow's executions, a **Per installation** or **Per connector** webhook shows one run per matching installation, each with its installation ID.
{% endstep %}
{% endstepper %}

### Add headers, payload or extra routes

An instance can add to what the template sends, without changing the template:

* `headers` and `payload` are added to every route.
* A `routes` entry with one of the template's workflows changes that route. Any other workflow adds a route that only this instance has.

```bash
curl -X PUT "https://api.fastn.dev/v1/triggers/<TEMPLATE_ID>/instances/<INSTANCE_ID>" \
  -H "x-api-key: <YOUR_API_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"headers": {"x-source": "acme"}, "payload": {"tier": 2}}'
```

Each of `headers`, `payload` and `routes` that you send replaces that whole set. Leave one out to keep it, or send `{}` or `[]` to clear it.

### Instance endpoints

| Method | Path | What it does |
| --- | --- | --- |
| `POST` | `/v1/triggers/<templateId>/instances` | Create an instance for a customer. |
| `GET` | `/v1/triggers/<templateId>/instances` | List the template's instances. |
| `PUT` | `/v1/triggers/<templateId>/instances/<id>` | Change the instance's name, status, headers, payload or routes. |
| `DELETE` | `/v1/triggers/<templateId>/instances/<id>` | Delete the instance. The template stays. |

### Good to know

* Instances are left out of the normal triggers list, like installation triggers. Use the `GET` endpoint to see them.
* Changing the template's **Scope** updates its existing instances right away.
* At most 10 installations run per event for each route, newest first. The rest are skipped and logged.
* Archived installations never run.
* Each customer needs only one instance. Two instances for the same customer means two webhook URLs, and each one runs for all the customer's installations.
* Deleting a template keeps its instances, with their last routes.
* `x-org-id`, `x-user-id` and `x-end-org-id` are set from the request and cannot be sent as header overrides.
* Edit the template itself as your own organization, without `x-org-id` or `x-end-org-id`. With them, the request runs as the customer, who cannot see your template, so it answers `404`.
* An instance's routes follow its template. Saving it unchanged through `PUT /v1/webhooks/<instance id>` is fine, but pointing a route at another workflow, or changing its environment, headers or payload, there is refused with `422 TEMPLATE_INSTANCE_LOCKED`. Use the instance endpoint above instead.

### What's next

* [Connect your product](saas-connectors.md#ways-to-connect-your-product): the other ways to connect your product to Fastn.
* [Webhook triggers](../build/triggers/webhooks.md): every field of the template.
* [Call a webhook trigger](../operate/triggers/using-a-webhook-trigger.md): the headers a call accepts.
* [Executions](../operate/executions.md): check the runs for each installation.
