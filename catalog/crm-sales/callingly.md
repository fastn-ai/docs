---
description: "Callingly connects new leads with sales agents by phone. Manage agents, teams, clients, leads and calls."
hidden: true
---

# Callingly

<img src="../../.gitbook/assets/connectors/lg/callingly.png" alt="Callingly logo">

| | |
| --- | --- |
| **Category** | [CRM and sales](README.md) |
| **Website** | [callingly.com](https://callingly.com) |
| **Authentication** | Access token |
| **Slug** | `callingly` |
| **On fastn.ai** | [Embed Callingly in your product](https://fastn.ai/integrations/callingly) |

## Setup

Your customers enter their access token for Callingly when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Callingly from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Callingly**.
2. Select **Connect** on the Callingly card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Callingly's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Agent</td><td><code>createAgent</code></td><td>Creates a new agent (user) in Callingly who can receive routed lead calls. Returns the new agent's id.</td></tr><tr><td>Create Call</td><td><code>createCall</code></td><td>Submits a new lead to Callingly and places a real phone call: Callingly immediately rings the team's available agents and connects them to the lead, or schedules the call for a later time. Also creates the lead record.</td></tr><tr><td>Create Client</td><td><code>createClient</code></td><td>Agency partners: creates a new client account under your Callingly agency, with the client owner's name, company, email, phone number and login password. Callingly</td></tr><tr><td>Create Team</td><td><code>createTeam</code></td><td>Creates a new call routing team in Callingly with its call mode, recording, whisper message, language, and agent and lead retry settings. Callingly offers no API to delete a team.</td></tr><tr><td>Create Webhook</td><td><code>createWebhook</code></td><td>Subscribes a URL to a Callingly event (call completed, SMS, lead created or lead updated), with optional filters on call direction, call status, lead status, team, inbound number or a changed lead field.</td></tr><tr><td>Delete Agent</td><td><code>deleteAgent</code></td><td>Permanently deletes an agent (user) from the Callingly account.</td></tr><tr><td>Delete Client</td><td><code>deleteClient</code></td><td>Agency partners: deletes a client account managed under your Callingly agency.</td></tr><tr><td>Delete Lead</td><td><code>deleteLead</code></td><td>Deletes a lead from Callingly.</td></tr><tr><td>Delete Webhook</td><td><code>deleteWebhook</code></td><td>Deletes a Callingly webhook subscription so its target URL stops receiving events.</td></tr><tr><td>Get Agent</td><td><code>getAgent</code></td><td>Retrieves a single Callingly agent (user) by id, including contact details, timezone, do-not-disturb flag and availability.</td></tr></tbody></table>

<details>

<summary>View 22 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Get Agent Schedule</td><td><code>getAgentSchedule</code></td><td>Retrieves an agent's weekly availability schedule in Callingly, with the available time windows for each day of the week.</td></tr><tr><td>Get Call</td><td><code>getCall</code></td><td>Retrieves a single Callingly call by id, including status, lead outcome, duration, recording and waveform URLs, transcript, the agent, the lead and the team.</td></tr><tr><td>Get Lead</td><td><code>getLead</code></td><td>Retrieves a single Callingly lead by id, including contact details, status, result, team, tags, stage, scheduled call time and whether calling is stopped or the lead is blocked.</td></tr><tr><td>Get Team</td><td><code>getTeam</code></td><td>Retrieves a single Callingly team by id, including its call mode, recording setting, whisper text, language, retry schedule and agent availability.</td></tr><tr><td>Get Webhook</td><td><code>getWebhook</code></td><td>Retrieves a single Callingly webhook subscription by id.</td></tr><tr><td>List Agents</td><td><code>listAgents</code></td><td>Lists all agents (users) in the Callingly account with their contact details, extension, timezone, do-not-disturb flag and current availability.</td></tr><tr><td>List Calls</td><td><code>listCalls</code></td><td>Lists calls in the Callingly account, newest first, with optional date range and team filters and page-based pagination. Each call includes direction, status, lead outcome, duration, source and recording URL.</td></tr><tr><td>List Clients</td><td><code>listClients</code></td><td>Agency partners: lists the client accounts managed under your Callingly agency account, with each client's id, name, email and billed user and number counts.</td></tr><tr><td>List Leads</td><td><code>listLeads</code></td><td>Lists leads in the Callingly account with optional created-date range and phone number filters. Each lead includes contact details, status, result, team, tags, stage, recent calls, scheduled call time and lead owner.</td></tr><tr><td>List Team Agents</td><td><code>listTeamAgents</code></td><td>Lists the agents assigned to a Callingly team, with each agent's routing priority and daily call cap.</td></tr><tr><td>List Teams</td><td><code>listTeams</code></td><td>Lists all call routing teams in the Callingly account, returning each team's id, account id and name.</td></tr><tr><td>List Webhooks</td><td><code>listWebhooks</code></td><td>Lists all outbound webhook subscriptions in the Callingly account, with each webhook's event, target URL, filters and delivery health.</td></tr><tr><td>Remove Team Agent</td><td><code>removeTeamAgent</code></td><td>Removes a single agent from a Callingly team. The agent's user account is not deleted.</td></tr><tr><td>Send SMS</td><td><code>sendSms</code></td><td>Sends a real SMS text message from one of your Callingly numbers to a lead's phone number. Returns the lead, conversation and SMS ids.</td></tr><tr><td>Set Client Active Status</td><td><code>setClientActiveStatus</code></td><td>Agency partners: activates or deactivates a client account managed under your Callingly agency.</td></tr><tr><td>Update Agent</td><td><code>updateAgent</code></td><td>Updates a Callingly agent's name, phone number, extension, timezone or do-not-disturb status. Only the fields you pass are changed.</td></tr><tr><td>Update Agent Schedule</td><td><code>updateAgentSchedule</code></td><td>Replaces an agent's weekly availability schedule in Callingly. Pass every day with its availability and time windows; days you omit revert to Callingly's default of available all day.</td></tr><tr><td>Update Lead</td><td><code>updateLead</code></td><td>Updates a Callingly lead's contact details, source, company, status, result or stage, and can stop automatic calling or block the lead. Only the fields you pass are sent.</td></tr><tr><td>Update Team</td><td><code>updateTeam</code></td><td>Updates an existing Callingly team's name, call mode, recording, whisper message, language, and agent and lead retry settings. Only the fields you pass are sent.</td></tr><tr><td>Update Team Agent Settings</td><td><code>updateTeamAgentSettings</code></td><td>Updates an agent's routing priority and lead cap within a specific Callingly team.</td></tr><tr><td>Update Team Agents</td><td><code>updateTeamAgents</code></td><td>Replaces the set of agents assigned to a Callingly team. Agents not included in the list are removed from the team, so always pass the complete list of agent ids.</td></tr><tr><td>Update Webhook</td><td><code>updateWebhook</code></td><td>Partially updates a Callingly webhook subscription. Only the fields you pass are changed; when changing any event-specific filter (direction, call status, lead status, team, number, field or filter) also pass the webhook's event, because Callingly validates filters against the event in the same request.</td></tr></tbody></table>

</details>

## Events

Start a workflow when one of these happens, with an [app event trigger](../../build/triggers/README.md).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Call Completed</td><td><code>call_completed</code></td><td>Fires when a Callingly call finishes (inbound or outbound). Registered through with event call_completed; each registration targets one event, so routing is per subscription. Callingly does not document the delivered payload or sign deliveries.</td></tr><tr><td>Lead Created</td><td><code>lead_created</code></td><td>Fires when a new lead is created in Callingly. Registered with event lead_created; routing is per subscription.</td></tr><tr><td>Lead Updated</td><td><code>lead_updated</code></td><td>Fires when a Callingly lead changes. Registered with event lead_updated, optionally narrowed with Create Webhook's field (lead_owner, result, stage, status, tags) and filter. Routing is per subscription.</td></tr><tr><td>SMS Sent or Received</td><td><code>sms</code></td><td>Fires for Callingly SMS messages. This event value is accepted by the live Callingly webhooks API (verified by validation) but is not described in the public documentation. Routing is per subscription.</td></tr></tbody></table>
