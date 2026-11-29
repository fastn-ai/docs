---
description: "Refiner runs in-product customer surveys. Identify users, manage contacts and segments, and read survey reporting."
hidden: true
---

# Refiner

<img src="../../.gitbook/assets/connectors/lg/refiner.png" alt="Refiner logo">

| | |
| --- | --- |
| **Category** | [Marketing](README.md) |
| **Website** | [refiner.io](https://refiner.io) |
| **Authentication** | Access token |
| **Slug** | `refiner` |
| **On fastn.ai** | [Embed Refiner in your product](https://fastn.ai/integrations/refiner) |

## Setup

Your customers enter their access token for Refiner when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Refiner from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Refiner**.
2. Select **Connect** on the Refiner card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Refiner's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Add User to Segment</td><td><code>addUserToSegment</code></td><td>Adds a user, identified by user ID or email, to a manual list segment, creating the user if they do not exist. Data-driven segments are rejected with a 400.</td></tr><tr><td>Archive Form</td><td><code>archiveForm</code></td><td>Archives an existing survey. Archived surveys stop running and appear only when listing archived surveys.</td></tr><tr><td>Delete Contact</td><td><code>deleteContact</code></td><td>Deletes a contact and all of their survey responses, identified by your user ID or email address. Refiner's delete endpoint does not accept the contact UUID, although its docs list it. To keep responses for compliance, overwrite the user's traits with Identify User instead.</td></tr><tr><td>Duplicate Form</td><td><code>duplicateForm</code></td><td>Duplicates an existing survey into a new draft with the given name, and returns the new survey's UUID.</td></tr><tr><td>Get Account Info</td><td><code>getAccountInfo</code></td><td>Returns the Refiner account's subscription plan with monthly usage and limits for tracked users, events, page views and survey responses, plus every environment with its usage.</td></tr><tr><td>Get Contact</td><td><code>getContact</code></td><td>Retrieves everything Refiner has on record for one contact, identified by your user ID, email address or Refiner contact UUID, including traits, survey answers, segments and the associated account. Provide at least one identifier; user ID is preferred because several contacts can share an email.</td></tr><tr><td>Get Form Change History</td><td><code>getFormHistory</code></td><td>Retrieves the change log of a survey as a paginated list of versions, each with a snapshot of the survey's configuration, channels and questions at that point in time.</td></tr><tr><td>Get Reporting</td><td><code>getReporting</code></td><td>Returns an aggregated report like Refiner's reporting dashboards: NPS, CSAT, ratings average, answer distribution, or response and view counts. Optionally narrow it to one survey, tag, segment or question identifier, a date range (default the last seven days), and one survey answer, contact trait or account trait each.</td></tr><tr><td>Identify User</td><td><code>identifyUser</code></td><td>Creates or updates a Refiner contact identified by your user ID or email address, and sets user traits on it. Any additional top-level field you pass is stored as a trait: strings up to 255 characters, integers, booleans, and dates for keys ending in _at. Pass an account object to group the user under an account.</td></tr><tr><td>List Contacts</td><td><code>listContacts</code></td><td>Retrieves contacts with their traits, segments and account, with optional search by email, user ID or name, filtering by survey or segment, ordering, and page or cursor pagination.</td></tr></tbody></table>

<details>

<summary>View 9 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>List Forms</td><td><code>listForms</code></td><td>Retrieves surveys ordered by name, optionally limited to published, draft or archived surveys, and optionally including each survey's full configuration or metadata such as channels, publish date, response and view counts, folder and link survey URL.</td></tr><tr><td>List Responses</td><td><code>listResponses</code></td><td>Retrieves survey responses and, optionally, partial responses and survey views, newest first, with the answers, survey and contact. Filter by survey, segment, tag, date range, completion status, contact search, and one survey answer, contact trait or account trait each. Supports page or cursor pagination.</td></tr><tr><td>List Segments</td><td><code>listSegments</code></td><td>Retrieves all user segments ordered by name, showing whether each is a manual list segment (users can be added through the API) or a data-driven segment.</td></tr><tr><td>Publish Form</td><td><code>publishForm</code></td><td>Publishes an existing survey, or unpublishes it when Published is 0. Publishing makes the survey live to its targeted audience.</td></tr><tr><td>Remove User from Segment</td><td><code>removeUserFromSegment</code></td><td>Removes a user, identified by user ID or email, from a manual list segment.</td></tr><tr><td>Store Response</td><td><code>storeResponse</code></td><td>Stores a survey response for a user, for importing historical survey data or collecting answers in your own UI. The survey must exist but can be empty and unpublished. Identify the user by user ID, email or contact UUID. Any additional top-level field is stored as an answer keyed by its question identifier, for example nps: 9.</td></tr><tr><td>Tag Response</td><td><code>tagResponse</code></td><td>Adds up to 20 tags to an existing survey response.</td></tr><tr><td>Track Event</td><td><code>trackEvent</code></td><td>Tracks a named event for a user identified by user ID or email address, creating the user if they do not exist. Tracked events can trigger in-product surveys and build segments. Event tracking is available on Refiner's Growth and Enterprise plans.</td></tr><tr><td>Verify Authentication</td><td><code>verifyAuthentication</code></td><td>Confirms the API key is valid and returns the UUID and name of the Refiner environment the key belongs to.</td></tr></tbody></table>

</details>

## Events

Start a workflow when one of these happens, with an [app event trigger](../../build/triggers/README.md).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Survey Completed</td><td><code>Completed Survey</code></td><td>Fires when a user completes a Refiner survey. The response object carries the answers. Refiner has no webhook registration API, so each customer sets this up once per environment in the Refiner dashboard: go to Integrations &gt; Webhooks, click Create Webhook, give it a name, paste the Fastn webhook URL as the target URL, choose the trigger event 'Survey Interaction', and save. Refiner sends the interaction type in the triggered_event field, so one webhook delivers Saw Survey, Completed Survey and Dismissed Survey. The optional secret token is not verified by Fastn.</td></tr><tr><td>Survey Dismissed</td><td><code>Dismissed Survey</code></td><td>Fires when a user dismisses a Refiner survey without completing it. Refiner has no webhook registration API, so each customer sets this up once per environment in the Refiner dashboard: go to Integrations &gt; Webhooks, click Create Webhook, give it a name, paste the Fastn webhook URL as the target URL, choose the trigger event 'Survey Interaction', and save. Refiner sends the interaction type in the triggered_event field, so one webhook delivers Saw Survey, Completed Survey and Dismissed Survey. The optional secret token is not verified by Fastn.</td></tr><tr><td>Survey Seen</td><td><code>Saw Survey</code></td><td>Fires when a Refiner survey is shown to a user. Refiner has no webhook registration API, so each customer sets this up once per environment in the Refiner dashboard: go to Integrations &gt; Webhooks, click Create Webhook, give it a name, paste the Fastn webhook URL as the target URL, choose the trigger event 'Survey Interaction', and save. Refiner sends the interaction type in the triggered_event field, so one webhook delivers Saw Survey, Completed Survey and Dismissed Survey. The optional secret token is not verified by Fastn.</td></tr></tbody></table>
