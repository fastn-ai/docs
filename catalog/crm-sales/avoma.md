---
description: "Avoma records and analyzes sales meetings. Read meetings, transcripts and calls, and manage meeting types, outcomes and smart categories."
hidden: true
---

# Avoma

<img src="../../.gitbook/assets/connectors/lg/avoma.png" alt="Avoma logo">

| | |
| --- | --- |
| **Category** | [CRM and sales](README.md) |
| **Website** | [avoma.com](https://avoma.com) |
| **Authentication** | Access token |
| **Slug** | `avoma` |
| **On fastn.ai** | [Embed Avoma in your product](https://fastn.ai/integrations/avoma) |

## Setup

Your customers enter their access token for Avoma when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Avoma from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Avoma**.
2. Select **Connect** on the Avoma card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Avoma's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Clear Webhook Signing Secret</td><td><code>clearWebhookSigningSecret</code></td><td>Clear/delete the webhook signing secret.</td></tr><tr><td>Create Call</td><td><code>createCall</code></td><td>Create an external call record in Avoma from a dialer/telephony system.</td></tr><tr><td>Create Meeting Outcome</td><td><code>createMeetingOutcome</code></td><td>Create a meeting outcome.</td></tr><tr><td>Create Meeting Type</td><td><code>createMeetingType</code></td><td>Create a meeting type (purpose).</td></tr><tr><td>Create Smart Category</td><td><code>createSmartCategory</code></td><td>Create a smart category with settings, prompts and keywords.</td></tr><tr><td>Create Template</td><td><code>createTemplate</code></td><td>Create a note template from categories and meeting types.</td></tr><tr><td>Create Webhook</td><td><code>createWebhook</code></td><td>Register a webhook subscription for an event type. Event types: AINOTE, new_conversation.</td></tr><tr><td>Delete Meeting Outcome</td><td><code>deleteMeetingOutcome</code></td><td>Delete a meeting outcome by UUID.</td></tr><tr><td>Delete Meeting Type</td><td><code>deleteMeetingType</code></td><td>Delete a meeting type by UUID.</td></tr><tr><td>Delete Webhook</td><td><code>deleteWebhook</code></td><td>Delete a webhook subscription by UUID.</td></tr></tbody></table>

<details>

<summary>View 44 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Drop Meeting Bot</td><td><code>dropMeetingBot</code></td><td>Drop the Avoma recording bot from an ongoing meeting.</td></tr><tr><td>Get Call</td><td><code>getCall</code></td><td>Retrieve a single call by its external_id.</td></tr><tr><td>Get Custom Category</td><td><code>getCustomCategory</code></td><td>Retrieve a single custom category by UUID.</td></tr><tr><td>Get Engagement Summary</td><td><code>getEngagementSummary</code></td><td>Get overall engagement summary for all users within a date range.</td></tr><tr><td>Get Meeting</td><td><code>getMeeting</code></td><td>Retrieve a single meeting by UUID.</td></tr><tr><td>Get Meeting Insights</td><td><code>getMeetingInsights</code></td><td>Get AI-generated notes and keyword insights for a meeting.</td></tr><tr><td>Get Meeting Outcome</td><td><code>getMeetingOutcome</code></td><td>Retrieve a single meeting outcome by UUID.</td></tr><tr><td>Get Meeting Sentiments</td><td><code>getMeetingSentiments</code></td><td>Get sentiment analysis (positive/negative/neutral tone) for a meeting.</td></tr><tr><td>Get Meeting Type</td><td><code>getMeetingType</code></td><td>Retrieve a single meeting type by UUID.</td></tr><tr><td>Get Recording</td><td><code>getRecording</code></td><td>Retrieve a single recording by UUID.</td></tr><tr><td>Get Revenue Intel Timeline</td><td><code>getRevenueTimeline</code></td><td>Get aggregated timeline engagement metrics for a CRM entity.</td></tr><tr><td>Get Revenue Intel Timeline Details</td><td><code>getRevenueTimelineDetails</code></td><td>Get detailed engagement records (meetings/calls/emails) for a CRM entity with pagination.</td></tr><tr><td>Get Scorecard</td><td><code>getScorecard</code></td><td>Retrieve a single scorecard by UUID.</td></tr><tr><td>Get Smart Category</td><td><code>getSmartCategory</code></td><td>Retrieve a single smart category by UUID.</td></tr><tr><td>Get Template</td><td><code>getTemplate</code></td><td>Retrieve a single note template by UUID.</td></tr><tr><td>Get Transcription</td><td><code>getTranscription</code></td><td>Retrieve a single transcription by UUID.</td></tr><tr><td>Get User</td><td><code>getUser</code></td><td>Retrieve a single user by UUID.</td></tr><tr><td>Get User Engagement Metrics</td><td><code>getUserEngagement</code></td><td>Get engagement metrics for a specific user within a date range.</td></tr><tr><td>Get User Engagement Summary</td><td><code>getUserEngagementSummary</code></td><td>Get engagement summary for a specific user's participants within a date range.</td></tr><tr><td>Get Webhook Signing Secret</td><td><code>getWebhookSigningSecret</code></td><td>Get the current webhook signing secret used to verify payloads.</td></tr><tr><td>List Calls</td><td><code>listCalls</code></td><td>List calls in the organization within a date range. Returns paginated results.</td></tr><tr><td>List Custom Categories</td><td><code>listCustomCategories</code></td><td>List custom (smart) categories used to extract AI notes.</td></tr><tr><td>List Engagement Metrics</td><td><code>listEngagement</code></td><td>List engagement metrics for all users within a date range.</td></tr><tr><td>List Meeting Outcomes</td><td><code>listMeetingOutcomes</code></td><td>List meeting outcomes.</td></tr><tr><td>List Meeting Segments</td><td><code>listMeetingSegments</code></td><td>List AI-generated smart chapters/segments for a meeting.</td></tr><tr><td>List Meeting Types</td><td><code>listMeetingTypes</code></td><td>List meeting types (purposes).</td></tr><tr><td>List Meetings</td><td><code>listMeetings</code></td><td>List meetings in the organization within a date range (paginated).</td></tr><tr><td>List Notes</td><td><code>listNotes</code></td><td>List AI-generated meeting notes within a date range (paginated).</td></tr><tr><td>List Recordings</td><td><code>listRecordings</code></td><td>List recordings for a meeting.</td></tr><tr><td>List Scorecard Evaluations</td><td><code>listScorecardEvaluations</code></td><td>List scorecard evaluations (call scoring results).</td></tr><tr><td>List Scorecards</td><td><code>listScorecards</code></td><td>List scorecard definitions used for call scoring.</td></tr><tr><td>List Smart Categories</td><td><code>listSmartCategories</code></td><td>List smart categories (AI note extraction categories).</td></tr><tr><td>List Snippets</td><td><code>listSnippets</code></td><td>List meeting snippets (soundbites), optionally filtered.</td></tr><tr><td>List Templates</td><td><code>listTemplates</code></td><td>List note templates.</td></tr><tr><td>List Transcriptions</td><td><code>listTranscriptions</code></td><td>List meeting transcriptions within a date range (paginated).</td></tr><tr><td>List Users</td><td><code>listUsers</code></td><td>List users in the organization.</td></tr><tr><td>List Webhooks</td><td><code>listWebhooks</code></td><td>List registered webhook subscriptions.</td></tr><tr><td>Rotate Webhook Signing Secret</td><td><code>rotateWebhookSigningSecret</code></td><td>Rotate (regenerate) the webhook signing secret.</td></tr><tr><td>Set Webhook Signing Secret</td><td><code>setWebhookSigningSecret</code></td><td>Set/update the webhook signing secret.</td></tr><tr><td>Update Call</td><td><code>updateCall</code></td><td>Partially update a call by external_id. Only provided fields are updated.</td></tr><tr><td>Update Meeting Outcome</td><td><code>updateMeetingOutcome</code></td><td>Partially update a meeting outcome.</td></tr><tr><td>Update Meeting Type</td><td><code>updateMeetingType</code></td><td>Partially update a meeting type.</td></tr><tr><td>Update Smart Category</td><td><code>updateSmartCategory</code></td><td>Partially update a smart category's settings, prompts, or keywords.</td></tr><tr><td>Update Template</td><td><code>updateTemplate</code></td><td>Replace a note template (full update).</td></tr></tbody></table>

</details>

