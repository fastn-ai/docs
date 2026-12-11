---
title: La Growth Machine
description: La Growth Machine runs multichannel outreach on LinkedIn and email. Manage leads, audiences and campaigns, and read campaign statistics.
hidden: true
gitbook: catalog/crm-sales/la-growth-machine.md
---

![La Growth Machine logo](/assets/connectors/lg/la-growth-machine.png)

| | |
| --- | --- |
| **Category** | [CRM and sales](/connectors/catalog/crm-sales) |
| **Website** | [lagrowthmachine.com](https://lagrowthmachine.com) |
| **Authentication** | API key |
| **Slug** | `laGrowthMachine` |

## Setup

Your customers enter their API key for La Growth Machine when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect La Growth Machine from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **La Growth Machine**.
2. Select **Connect** on the La Growth Machine card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use La Growth Machine's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Audience From LinkedIn Search</td><td><code>createAudienceFromLinkedInSearch</code></td><td>Creates an audience and imports leads into it from a LinkedIn search, Sales Navigator search or LinkedIn post URL, using one of the workspace's connected LinkedIn identities. La Growth Machine has no audience delete endpoint, so audiences created this way must be removed in the web app.</td></tr><tr><td>Create Inbox Webhook</td><td><code>createInboxWebhook</code></td><td>Registers a webhook that posts LinkedIn and email inbox events to a public URL, optionally limited to specific campaigns.</td></tr><tr><td>Create Or Update Lead</td><td><code>createOrUpdateLead</code></td><td>Creates a lead in an audience, or updates the matching lead when one already exists. Supply the audience plus at least one identifier: a work or personal email, a LinkedIn URL, a Twitter handle, or a first and last name with a company name or company URL. La Growth Machine has no lead delete endpoint, so leads added this way must be removed in the web app.</td></tr><tr><td>Delete Inbox Webhook</td><td><code>deleteInboxWebhook</code></td><td>Removes a registered inbox webhook so it stops receiving LinkedIn and email inbox events.</td></tr><tr><td>Edit Conversation Note</td><td><code>editConversationNote</code></td><td>Adds to or replaces the internal note attached to an inbox conversation. Identify the conversation directly by its identifier, or indirectly through the lead.</td></tr><tr><td>Get Audience Details</td><td><code>getAudienceDetails</code></td><td>Retrieves a single audience with its name, lead count and the campaigns that target it.</td></tr><tr><td>Get Campaign</td><td><code>getCampaign</code></td><td>Retrieves a single campaign with its full configuration, including the sequence steps and the audience it targets.</td></tr><tr><td>Get Campaign Statistics</td><td><code>getCampaignStatistics</code></td><td>Returns aggregate engagement statistics for a campaign, including message, reply and conversion counts broken down by channel.</td></tr><tr><td>Get Credit Balance</td><td><code>getCreditBalance</code></td><td>Returns the workspace's remaining enrichment credit balance and the feature permissions granted by its plan.</td></tr><tr><td>Get Current Account</td><td><code>getCurrentAccount</code></td><td>Returns the La Growth Machine account the API key belongs to, with its member identifier and email address.</td></tr></tbody></table>

<details>

<summary>View 20 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Import RB2B Website Visitor</td><td><code>importRb2bWebsiteVisitor</code></td><td>Pushes an identified website visitor from RB2B into a La Growth Machine audience, creating the audience when the name is new. This is RB2B's native receiver, so the body uses RB2B's own webhook field names rather than La Growth Machine's lead fields. RB2B requires First Name and LinkedIn URL for a visitor to be pushed. A visitor that already exists in the workspace is returned with status 'ignored' and is not duplicated. La Growth Machine has no audience or lead delete endpoint, so records added this way must be removed in the web app.</td></tr><tr><td>Import Vector Website Visitor</td><td><code>importVectorWebsiteVisitor</code></td><td>Pushes an identified website visitor from Vector into a La Growth Machine audience, creating the audience when the name is new. This is Vector's native receiver: the visitor is nested inside a contact object using Vector's snake_case field names, which differ from RB2B's and Warmly's. A visitor that already exists in the workspace is returned with status 'ignored' and is not duplicated. La Growth Machine has no audience or lead delete endpoint, so records added this way must be removed in the web app.</td></tr><tr><td>Import Warmly Website Visitor</td><td><code>importWarmlyWebsiteVisitor</code></td><td>Pushes an identified website visitor from Warmly into a La Growth Machine audience, creating the audience when the name is new. This is Warmly's native receiver, so the body uses the visitor payload's own field names rather than La Growth Machine's lead fields. First Name and LinkedIn URL identify the visitor. A visitor that already exists in the workspace is returned with status 'ignored' and is not duplicated. La Growth Machine has no audience or lead delete endpoint, so records added this way must be removed in the web app.</td></tr><tr><td>List Audience Leads</td><td><code>listAudienceLeads</code></td><td>Lists the leads that belong to an audience, paged with skip and limit.</td></tr><tr><td>List Audiences</td><td><code>listAudiences</code></td><td>Lists every audience in the workspace. Audiences are the lead lists that campaigns run against.</td></tr><tr><td>List Campaign Lead Statistics</td><td><code>listCampaignLeadStatistics</code></td><td>Returns per-lead progress and engagement statistics for a campaign, paged with cursor identifiers so large campaigns can be walked a page at a time.</td></tr><tr><td>List Campaign Messages</td><td><code>listCampaignMessages</code></td><td>Returns the message templates configured on each step of a campaign sequence.</td></tr><tr><td>List Campaigns</td><td><code>listCampaigns</code></td><td>Lists the outreach campaigns in the workspace, paged with skip and limit. La Growth Machine returns at most 25 campaigns per call.</td></tr><tr><td>List Conversation Messages</td><td><code>listConversationMessages</code></td><td>Returns the messages exchanged in one inbox conversation, a page at a time.</td></tr><tr><td>List Identities</td><td><code>listIdentities</code></td><td>Lists the sending identities connected to the workspace. Identity identifiers are required when importing a LinkedIn audience or sending LinkedIn and email messages.</td></tr><tr><td>List Inbox Webhooks</td><td><code>listInboxWebhooks</code></td><td>Lists the inbox webhooks registered on the workspace, each of which pushes LinkedIn and email inbox events to an external URL.</td></tr><tr><td>List Lead Activity Logs</td><td><code>listLeadActivityLogs</code></td><td>Returns the activity history of a lead, covering messages sent, enrichments run and status changes.</td></tr><tr><td>List Lead Conversations</td><td><code>listLeadConversations</code></td><td>Returns every inbox conversation held with a lead across LinkedIn and email.</td></tr><tr><td>List Members</td><td><code>listMembers</code></td><td>Lists the members of the La Growth Machine workspace. Member identifiers are required when sending LinkedIn messages from the inbox.</td></tr><tr><td>List Workspaces</td><td><code>listWorkspaces</code></td><td>Lists the La Growth Machine workspaces the API key can reach, with each workspace's plan and identity count and a flag marking the current one.</td></tr><tr><td>Remove Lead From Audience</td><td><code>removeLeadFromAudience</code></td><td>Removes a lead from one audience or from every audience it belongs to. Identify the lead with at least one of its identifiers.</td></tr><tr><td>Search Lead</td><td><code>searchLead</code></td><td>Finds a single lead in the workspace by email address, LinkedIn URL, lead identifier, name or company.</td></tr><tr><td>Send Email Reply</td><td><code>sendEmailReply</code></td><td>Replies to an existing email thread with a lead from a connected email identity. New threads cannot be started, so either reply in the most recent thread or name the message being replied to.</td></tr><tr><td>Send LinkedIn Message</td><td><code>sendLinkedInMessage</code></td><td>Sends a LinkedIn text or voice message to a lead from one of the workspace's connected LinkedIn identities. La Growth Machine sends it into the existing LinkedIn conversation with that lead and Identify the lead by lead identifier or LinkedIn URL, and supply either message text or a voice recording URL.</td></tr><tr><td>Update Lead Status</td><td><code>updateLeadStatus</code></td><td>Sets the status of a lead inside one or more campaigns, for example marking it converted or not interested. Identify the lead with at least one of its identifiers.</td></tr></tbody></table>

</details>

## Events

Start a workflow when one of these happens, with an [app event trigger](/build/integrations/triggers).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Inbox Event</td><td><code>inboxEvent</code></td><td>Fires when a LinkedIn or email inbox message is sent to, or received from, a lead in a La Growth Machine campaign. La Growth Machine registers a single INBOX_EVENT webhook that carries every inbox event; the campaigns input restricts which campaigns it covers.</td></tr></tbody></table>
