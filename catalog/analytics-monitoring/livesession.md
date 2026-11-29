---
description: "LiveSession records user sessions for product analytics. List websites and sessions, and manage alerts and webhooks."
hidden: true
---

# LiveSession

<img src="../../.gitbook/assets/connectors/lg/livesession.png" alt="LiveSession logo">

| | |
| --- | --- |
| **Category** | [Analytics and monitoring](README.md) |
| **Website** | [livesession.io](https://livesession.io) |
| **Authentication** | Access token |
| **Slug** | `livesession` |
| **On fastn.ai** | [Embed LiveSession in your product](https://fastn.ai/integrations/livesession) |

## Setup

Your customers enter their access token for LiveSession when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect LiveSession from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **LiveSession**.
2. Select **Connect** on the LiveSession card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use LiveSession's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Alert</td><td><code>createAlert</code></td><td>Creates an alert rule that fires on the chosen session events and notifies either a Slack channel or a webhook endpoint. Supply Slack Channel ID when the provider is slack, or Webhook ID when it is webhooks. Requires the alerts:write scope.</td></tr><tr><td>Create Webhook</td><td><code>createWebhook</code></td><td>Registers a webhook endpoint for a website and returns its identifier. Registering the endpoint alone does not deliver anything: wire the returned Webhook ID to an alert with Create Alert to choose which session events are pushed to it. Requires the webhooks:write scope.</td></tr><tr><td>Delete Alert</td><td><code>deleteAlert</code></td><td>Permanently deletes an alert rule so it stops firing. Requires the alerts:write scope.</td></tr><tr><td>Delete Webhook</td><td><code>deleteWebhook</code></td><td>Permanently removes a webhook endpoint so LiveSession stops delivering to it. Requires the webhooks:write scope.</td></tr><tr><td>Get Sessions</td><td><code>getSessions</code></td><td>Lists recorded sessions with their visitor, device, geolocation, engagement and page-view detail, paginated. Filter by identified email, visitor identifier or a date window. Requires the users.sessions:read scope.</td></tr><tr><td>List Alerts</td><td><code>listAlerts</code></td><td>Lists every alert rule on the account, with the events that trigger it and where it sends notifications. Requires the alerts:read scope.</td></tr><tr><td>List Webhooks</td><td><code>listWebhooks</code></td><td>Lists the webhook endpoints registered on the account, with the website each belongs to and whether it is enabled. Requires the webhooks:read scope.</td></tr><tr><td>List Websites</td><td><code>listWebsites</code></td><td>Lists the websites tracked by the LiveSession account, with each site's identifier and hostname. Requires the websites:read scope.</td></tr><tr><td>Update Alert</td><td><code>updateAlert</code></td><td>Updates an existing alert rule. Only the fields you supply are sent, so omitted fields keep their current values. Requires the alerts:write scope.</td></tr><tr><td>Update Webhook</td><td><code>updateWebhook</code></td><td>Updates a registered webhook endpoint's URL, website or payload version. The API requires the version both as a query parameter and in the request body; the connector sends it in both places from the single Version input. Requires the webhooks:write scope.</td></tr></tbody></table>

## Events

Start a workflow when one of these happens, with an [app event trigger](../../build/triggers/README.md).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Custom Event</td><td><code>Custom</code></td><td>Fires when a custom event your site tracks through the LiveSession browser SDK is captured, carrying the event name, value and occurrence count. Registering the endpoint alone delivers nothing: an alert must route this event kind to it, which the subscription code does from the Website ID and Event Kind inputs. Verify the base64 LiveSession-Signature header downstream.</td></tr><tr><td>Error Click</td><td><code>ErrorClick</code></td><td>Fires when a click produces a visible error during a session, carrying the error message shown. Registering the endpoint alone delivers nothing: an alert must route this event kind to it, which the subscription code does from the Website ID and Event Kind inputs. Verify the base64 LiveSession-Signature header downstream.</td></tr><tr><td>JavaScript Error</td><td><code>JSError</code></td><td>Fires when a JavaScript error is captured during a session. Delivery is two-step in LiveSession: a webhook endpoint is registered against one website, then an alert routes an event kind to that endpoint. The subscription code does both, so supply the Website ID and Event Kind inputs when subscribing. Signature verification is not configured here because LiveSession signs with a base64-encoded HMAC-SHA256 in the LiveSession-Signature header, which the Fastn engine cannot express; verify it downstream with the endpoint's secret.</td></tr><tr><td>Network Error</td><td><code>NetError</code></td><td>Fires when a failed network request is captured during a session, carrying the method, URL and HTTP status that failed. Registering the endpoint alone delivers nothing: an alert must route this event kind to it, which the subscription code does from the Website ID and Event Kind inputs. Verify the base64 LiveSession-Signature header downstream.</td></tr><tr><td>Rage Click</td><td><code>RageClick</code></td><td>Fires when a visitor clicks repeatedly in frustration on the same element. Registering the endpoint alone delivers nothing: an alert must route this event kind to it, which the subscription code does from the Website ID and Event Kind inputs. Verify the base64 LiveSession-Signature header downstream.</td></tr></tbody></table>
