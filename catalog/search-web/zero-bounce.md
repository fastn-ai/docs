---
description: "ZeroBounce validates email addresses. Verify emails singly or in bulk, score lists, find email formats and check credits."
hidden: true
---

# ZeroBounce

<img src="../../.gitbook/assets/connectors/lg/zero-bounce.png" alt="ZeroBounce logo">

| | |
| --- | --- |
| **Category** | [Search and web](README.md) |
| **Website** | [zerobounce.net](https://zerobounce.net) |
| **Authentication** | API key |
| **Slug** | `zeroBounce` |
| **On fastn.ai** | [Embed ZeroBounce in your product](https://fastn.ai/integrations/zerobounce) |

## Setup

Your customers enter their API key for ZeroBounce when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect ZeroBounce from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **ZeroBounce**.
2. Select **Connect** on the ZeroBounce card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use ZeroBounce's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Delete Bulk Scoring File</td><td><code>deleteBulkScoringFile</code></td><td>Delete a previously submitted bulk A.I. scoring file and its results from ZeroBounce's servers, freeing up the file_id.</td></tr><tr><td>Delete Bulk Validation File</td><td><code>deleteBulkValidationFile</code></td><td>Delete a previously submitted bulk validation file and its results from ZeroBounce's servers, freeing up the file_id.</td></tr><tr><td>Find Email Format</td><td><code>findEmailFormat</code></td><td>Guess the most likely email address format for a person at a company, given a domain or company name and optionally their first, middle, and last name. Consumes 20 credits (or 1 subscription query) only when a format is confidently determined.</td></tr><tr><td>Get API Usage</td><td><code>getApiUsage</code></td><td>Return a breakdown of validation usage (status and sub-status counts) for your account over a date range. Free to call, does not consume credits.</td></tr><tr><td>Get Bulk Scoring File Status</td><td><code>getBulkScoringFileStatus</code></td><td>Check the processing status and completion percentage of a file previously submitted with Send File for Bulk A.I. Scoring.</td></tr><tr><td>Get Bulk Scoring Result File</td><td><code>getBulkScoringResultFile</code></td><td>Download the A.I. scoring results for a file once its status is Complete, as returned by Get Bulk Scoring File Status.</td></tr><tr><td>Get Bulk Validation File Status</td><td><code>getBulkValidationFileStatus</code></td><td>Check the processing status and completion percentage of a file previously submitted with Send File for Bulk Email Validation.</td></tr><tr><td>Get Bulk Validation Result File</td><td><code>getBulkValidationResultFile</code></td><td>Download the validation results for a file once its status is Complete, as returned by Get Bulk Validation File Status. Returns a CSV file, or a JSON error body if the file_id is unknown or not yet complete.</td></tr><tr><td>Get Credit Balance</td><td><code>getCreditBalance</code></td><td>Return the number of validation credits remaining in your ZeroBounce account. Free to call, does not consume credits.</td></tr><tr><td>Get Email Activity</td><td><code>getEmailActivity</code></td><td>Check whether an email address has shown recent inbox activity (opens, clicks, or logins), useful for flagging outdated contacts before a cold outreach campaign.</td></tr></tbody></table>

<details>

<summary>View 8 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Get List Evaluation Status</td><td><code>getListEvaluationStatus</code></td><td>Check the processing status and quality-risk percentages for a list submitted with Submit List for Evaluation.</td></tr><tr><td>Score Email</td><td><code>scoreEmail</code></td><td>Return an A.I.-generated quality score for a single email address, useful for ranking catch-all or unverifiable addresses that standard validation cannot definitively classify.</td></tr><tr><td>Send Evaluated File for Full Validation</td><td><code>sendEvaluatedFileForValidation</code></td><td>Promote a completed list-evaluation job to a full bulk email validation run, consuming 1 credit per email. The file_id must come from a Submit List for Evaluation job whose status is already complete.</td></tr><tr><td>Send File for Bulk A.I. Scoring</td><td><code>sendFileForScoring</code></td><td>Upload a CSV or TXT file of email addresses for asynchronous bulk A.I. quality scoring. Returns a file_id used with Get Bulk Scoring File Status, Get Bulk Scoring Result File, and Delete Bulk Scoring File.</td></tr><tr><td>Send File for Bulk Email Validation</td><td><code>sendFileForValidation</code></td><td>Upload a CSV or TXT file of email addresses for asynchronous bulk validation. Consumes 1 credit per email once processed. Returns a file_id used with Get Bulk Validation File Status, Get Bulk Validation Result File, and Delete Bulk Validation File.</td></tr><tr><td>Submit List for Evaluation</td><td><code>submitListForEvaluation</code></td><td>Upload a CSV or TXT file of at least 100 email addresses to estimate list quality (invalid, catch-all, spam trap, and risky percentages) before committing to a full paid validation. Returns a file_id used with Get List Evaluation Status and Send Evaluated File for Full Validation.</td></tr><tr><td>Validate Email</td><td><code>validateEmail</code></td><td>Validate a single email address in real time and return its deliverability status, sub-status, and enrichment details such as domain age, MX record, and free-email/catch-all flags. Consumes 1 credit per call.</td></tr><tr><td>Validate Email Batch</td><td><code>validateEmailBatch</code></td><td>Validate up to 100 email addresses in a single real-time call, each optionally paired with the IP address it signed up from. Consumes 1 credit per email in the batch. BLOCKED on this account: ZeroBounce's /v2/validatebatch endpoint This is an account/plan entitlement gate on the free tier, not a wiring defect - the api_key correctly resolves into the JSON body (required here since ZeroBounce's Cloudflare WAF 403s a query-param key on this specific POST route). Re-test once the account is upgraded to a plan with batch API access.</td></tr></tbody></table>

</details>

