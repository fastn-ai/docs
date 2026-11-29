---
description: "NeverBounce verifies email addresses and cleans lists. Create and run verification jobs, download results and view account info."
hidden: true
---

# NeverBounce

<img src="../../.gitbook/assets/connectors/lg/never-bounce.png" alt="NeverBounce logo">

| | |
| --- | --- |
| **Category** | [Search and web](README.md) |
| **Website** | [neverbounce.com](https://neverbounce.com) |
| **Authentication** | API key |
| **Slug** | `neverBounce` |
| **On fastn.ai** | [Embed NeverBounce in your product](https://fastn.ai/integrations/neverbounce) |

## Setup

Your customers enter their API key for NeverBounce when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect NeverBounce from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **NeverBounce**.
2. Select **Connect** on the NeverBounce card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use NeverBounce's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Confirm Point Of Entry Token</td><td><code>confirmPoeToken</code></td><td>Confirms a verification performed by the NeverBounce Point-of-Entry widget on your own form. Pass back the email, transaction id, confirmation token and result the widget produced so NeverBounce can confirm the token is genuine and the result was not tampered with.</td></tr><tr><td>Create Job</td><td><code>createJob</code></td><td>Creates a bulk verification job from a supplied list of records or from a file at a remote URL and returns the new job id. Creating a job does not consume credits; credits are only charged when the job is started with Start Job or by setting Auto Start.</td></tr><tr><td>Delete Job</td><td><code>deleteJob</code></td><td>Permanently removes a bulk verification job and its results from the NeverBounce account. Credits already spent on the job are not refunded and the results can no longer be downloaded.</td></tr><tr><td>Download Job Results</td><td><code>downloadJobResults</code></td><td>Downloads the results of a completed bulk verification job as a CSV file, with optional segmentation to include or exclude each result code and optional appended columns such as host, domain, role account and email status. This endpoint does not consume credits.</td></tr><tr><td>Get Account Info</td><td><code>getAccountInfo</code></td><td>Retrieves the NeverBounce account's subscription type, the number of bulk jobs in each state and the remaining paid and free verification credits. Use it to check the credit balance before running verifications. This endpoint does not consume credits.</td></tr><tr><td>Get Job Results</td><td><code>getJobResults</code></td><td>Retrieves the per-record verification results of a bulk job as paginated JSON, returning each original record alongside its result code, flags and parsed address components. This endpoint does not consume credits.</td></tr><tr><td>Get Job Status</td><td><code>getJobStatus</code></td><td>Retrieves the current state of a bulk verification job, including its progress percentage, per-result-code totals, estimated bounce rate and any failure reason. This endpoint does not consume credits.</td></tr><tr><td>Parse Job</td><td><code>parseJob</code></td><td>Starts the indexing phase for a bulk verification job that was created without Auto Parse, and optionally begins verification as soon as indexing completes. Parsing does not consume credits.</td></tr><tr><td>Search Jobs</td><td><code>searchJobs</code></td><td>Lists the bulk verification jobs in the account, newest first, with optional filters on job id, filename and job status. Returns paging metadata alongside each job's record counts and progress. This endpoint does not consume credits.</td></tr><tr><td>Start Job</td><td><code>startJob</code></td><td>Begins verification of an indexed bulk job. A full run deducts one credit per billable record; setting Run Sample instead performs a free analysis that estimates the list's bounce rate without charging credits.</td></tr></tbody></table>

<details>

<summary>View 1 more action</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Verify Email</td><td><code>verifyEmail</code></td><td>Verifies a single email address in real time and returns its deliverability result (valid, invalid, disposable, catchall or unknown) together with any quality flags and a suggested spelling correction. Each verification consumes one NeverBounce credit.</td></tr></tbody></table>

</details>

## Events

Start a workflow when one of these happens, with an [app event trigger](../../build/triggers/README.md).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Job Deleted</td><td><code>job_deleted</code></td><td>A bulk job has been deleted and is no longer available for verification or download. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or in the Callback URL field of the list upload screen at app.neverbounce.com).</td></tr><tr><td>Job Failed</td><td><code>job_failed</code></td><td>A bulk job could not be run; the reason is in the Failure Reason field of Get Job Status. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or in the Callback URL field of the list upload screen at app.neverbounce.com).</td></tr><tr><td>Job Parsing Finished</td><td><code>job_parsing_finished</code></td><td>NeverBounce has finished indexing a bulk verification job; it is now ready to be started, or will start on its own if the job was created with Auto Start. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or in the Callback URL field of the list upload screen at app.neverbounce.com).</td></tr><tr><td>Job Parsing Started</td><td><code>job_parsing_started</code></td><td>NeverBounce has begun indexing a bulk verification job. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or paste it into the Callback URL field when uploading a list at app.neverbounce.com &gt; Upload List &gt; Advanced Options). NeverBounce has no webhook-registration API, so the URL is registered per job at job-creation time.</td></tr><tr><td>Job Review Completed</td><td><code>job_review_completed</code></td><td>A bulk job has been released from NeverBounce's manual review queue. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or in the Callback URL field of the list upload screen at app.neverbounce.com).</td></tr><tr><td>Job Run Finished</td><td><code>job_run_finished</code></td><td>A bulk job has finished verifying and its results can be fetched with Get Job Results or Download Job Results. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or in the Callback URL field of the list upload screen at app.neverbounce.com).</td></tr><tr><td>Job Run Started</td><td><code>job_run_started</code></td><td>NeverBounce has begun verifying the records in a bulk job. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or in the Callback URL field of the list upload screen at app.neverbounce.com).</td></tr><tr><td>Job Sample Finished</td><td><code>job_sample_finished</code></td><td>The free sample analysis has finished and the estimated bounce rate is available from Get Job Status. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or in the Callback URL field of the list upload screen at app.neverbounce.com).</td></tr><tr><td>Job Sample Started</td><td><code>job_sample_started</code></td><td>NeverBounce has begun the free sample analysis of a bulk job. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or in the Callback URL field of the list upload screen at app.neverbounce.com).</td></tr><tr><td>Job Stats Updated</td><td><code>job_stats_updated</code></td><td>A running job has updated its record counts, which are available from Get Job Status. NeverBounce sends this event frequently while a job runs. To receive this event, pass this trigger's URL as the Callback URL input on the Create Job action (or in the Callback URL field of the list upload screen at app.neverbounce.com).</td></tr></tbody></table>
