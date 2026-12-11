---
title: Fillout
description: Fillout is an online form and survey builder. List forms, read form details, and create, read and delete submissions and webhooks.
hidden: true
gitbook: catalog/productivity/fillout.md
---

![Fillout logo](/assets/connectors/lg/fillout.png)

| | |
| --- | --- |
| **Category** | [Productivity](/connectors/catalog/productivity) |
| **Website** | [fillout.com](https://fillout.com) |
| **Authentication** | API key |
| **Slug** | `fillout` |
| **On fastn.ai** | [Embed Fillout Forms in your product](https://fastn.ai/integrations/fillout-forms) |

## Setup

Your customers enter their API key for Fillout when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Fillout from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Fillout**.
2. Select **Connect** on the Fillout card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Fillout's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Form Submissions</td><td><code>createFormSubmissions</code></td><td>Creates up to ten submissions on a Fillout form in a single call, for backfilling responses collected elsewhere. Each submission lists its answers by question ID and may carry URL parameters, scheduling bookings, payments and a verified login email.</td></tr><tr><td>Create Webhook</td><td><code>createWebhook</code></td><td>Registers a webhook that posts every new submission of a Fillout form to the given endpoint. Returns the numeric webhook ID needed to remove it again.</td></tr><tr><td>Delete Form Submission</td><td><code>deleteFormSubmission</code></td><td>Permanently deletes a single submission from a Fillout form, including all of its answers.</td></tr><tr><td>Delete Webhook</td><td><code>deleteWebhook</code></td><td>Removes a Fillout submission webhook so the endpoint stops receiving new responses. Identify it with the webhook ID returned when it was created. The call is idempotent: an unknown webhook ID also</td></tr><tr><td>Get Form Metadata</td><td><code>getFormMetadata</code></td><td>Returns a Fillout form's structure: every question with its type, the calculated fields, URL parameters, scheduling and payment fields, and the quiz configuration when quiz mode is on.</td></tr><tr><td>Get Form Submission</td><td><code>getFormSubmission</code></td><td>Returns a single Fillout form submission with every answer, calculation, URL parameter, scheduling booking and payment recorded against it.</td></tr><tr><td>List Form Submissions</td><td><code>listFormSubmissions</code></td><td>Returns submissions for a Fillout form with every answer, calculation, URL parameter, scheduling and payment value, optionally filtered by completion status, date range or a free-text search.</td></tr><tr><td>List Forms</td><td><code>listForms</code></td><td>Returns every form in the connected Fillout workspace with its name and public form ID. Use the returned formId with the form metadata, submission and webhook actions.</td></tr></tbody></table>
