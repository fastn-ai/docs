---
title: Descript
description: Descript is an AI audio and video editor. Import media into projects, run AI edits, export transcripts and track job status.
hidden: true
gitbook: catalog/ai-ml/descript.md
---

![Descript logo](/assets/connectors/lg/descript.png)

| | |
| --- | --- |
| **Category** | [AI and ML](/connectors/catalog/ai-ml) |
| **Website** | [descriptapi.com](https://descriptapi.com) |
| **Authentication** | Access token |
| **Slug** | `descript` |

## Setup

Your customers enter their access token for Descript when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Descript from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Descript**.
2. Select **Connect** on the Descript card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Descript's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Cancel Job</td><td><code>cancelJob</code></td><td>Cancel a running job by id. Only jobs still in progress can be cancelled; an unknown or foreign job id.. in drive....</td></tr><tr><td>Check API Status</td><td><code>getStatus</code></td><td>Check Descript API availability and validate the personal API token. Returns the drive_id and drive_name of the drive the token is bound to, plus api_version. Takes no input and performs no heavy work, so it is the cheapest way to confirm a connection is alive and to discover which drive every other action will operate on. Note: the Descript API exposes no usage, credit or quota endpoint - this returns drive identity only.</td></tr><tr><td>Create Edit in Descript Import URL</td><td><code>createEditInDescriptImportUrl</code></td><td>Create an Edit in Descript import URL from your own backend by posting a minimal project schema. partner_drive_id is the drive UUID associated with the auth token (the drive_id returned by Check API Status). project_schema requires schema_version and files[], each file needing a uri and optionally a name and start_offset.seconds. The response carries a URL you send the user to, which opens Descript and imports those files as a new project - a new project is created per import, the source_id is not used to deduplicate.</td></tr><tr><td>Export Transcript</td><td><code>exportTranscript</code></td><td>Export the transcript of a project composition. format selects txt, markdown, html, rtf, docx or srt and the response body is the raw transcript file - text for every format except docx, which is binary. Options control speaker labels (off, changes, every_paragraph), inclusion of markers, and timecode insertion by frequency, on paragraphs, on speakers or on markers. Synchronous: it If composition_id is omitted the first composition in the project is used.</td></tr><tr><td>Get Job</td><td><code>getJob</code></td><td>Retrieve the status of any job by id. Poll this after Import Project Media, Run Agent Edit or Publish Project: job_state becomes stopped when the job finishes, and result.status is success or failure. The response shape varies by job_type - imports carry result.media_status per file and result.created_compositions, agent jobs carry result.agent_response, result.project_changed and the metering fields result.ai_credits_used and result.media_seconds_used, and publish jobs carry the published URL. These metering fields are the only place the API reports consumption; there is no usage or quota endpoint.</td></tr><tr><td>Get Project</td><td><code>getProject</code></td><td>Get a detailed summary of one project: id, name, drive_id, the map of media files keyed by display path with type and duration, the list of compositions with id, name, duration and dimensions, and any existing publishes. Use the composition ids returned here as the composition_id input of Publish Project and Export Transcript. A project id from another drive</td></tr><tr><td>Get Published Project</td><td><code>getPublishedProject</code></td><td>Retrieve metadata for a published Descript project by its URL slug - the trailing segment of a share.descript.com or web.descript.com published link. Returns title, duration, publisher details, privacy settings and subtitle tracks. An unknown slug...</td></tr><tr><td>Import Project Media</td><td><code>importProjectMedia</code></td><td>Import media into a new or existing project and optionally create compositions. Omit project_id to create a new project named by project_name; supply project_id to add media to an existing one, where filenames must not collide. add_media is a map of display filename to either {url, language}, {content_type, file_size} for a direct upload (the response returns a signed upload_url to PUT bytes to), or {tracks:[{media, offset}]} for a multitrack sequence. add_compositions builds timelines from that media. METERED: import triggers transcription, consumes media minutes, and There is no API route to delete a project - every import leaves a project removable only from the Descript web app.</td></tr><tr><td>List Agent Models</td><td><code>listAgentModels</code></td><td>List the agent models currently available to Underlord, and the aliases that resolve to them. Each entry carries an id and a relative cost band (low, medium, high). Any value from availableModels[].id or aliases[].id may be passed as the model input of the Run Agent Edit action; cost bands matter because agent edits are billed in AI credits.</td></tr><tr><td>List Jobs</td><td><code>listJobs</code></td><td>List recent asynchronous jobs in the drive, optionally filtered by project_id and by type (import/project_media or agent). By default only jobs created in the last 7 days are returned; created_after and created_before widen or narrow that window up to a maximum lookback of 30 days. Results are cursor paginated via pagination.next_cursor.</td></tr></tbody></table>

<details>

<summary>View 4 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>List Projects</td><td><code>listProjects</code></td><td>List the projects in the drive the API token is bound to. Supports filtering by name substring, folder_path, created_by, and created/updated time windows, plus sorting and cursor pagination. Returns data[] of project summaries and pagination.next_cursor - pass that value back as cursor for the next page.</td></tr><tr><td>Publish Project</td><td><code>publishProject</code></td><td>Publish a project composition: renders it as video or audio and creates a shareable link plus a downloadable export file. If composition_id is omitted, the first composition that has content is used, skipping the empty placeholder that leads projects created by an agent or import job.share_url and result.download_url, or pass callback_url. access_level must be one the drive permits - a drive whose settings forbid a levelg. Access level "drive" is not permitted by this drive's publish settings. Allowed levels: public, unlisted, private. METERED: rendering consumes export allowance. The published link has no API delete route - it can only be unpublished from the Descript web app.</td></tr><tr><td>Run Agent Edit</td><td><code>agentEditJob</code></td><td>Run an Underlord background agent over a project using a natural-language prompt, for example "Add studio sound and captions". Supply exactly one of project_id (edit an existing project) or project_name (create a new one); add composition_id to target a specific composition. model accepts any id from List Agent Models.agent_response, or pass callback_url. METERED: agent edits consume AI credits and return 402 payment_required with the required and available credit counts when the drive has too few, or 403 when the drive admin has disabled agent usage. Credits consumed are reported as result.ai_credits_used on Get Job; there is no usage or quota endpoint to check beforehand.</td></tr><tr><td>Search Drive</td><td><code>searchDrive</code></td><td>Search the drive tied to the personal API token. Matches project names, folder names, layout pack names, media file names, composition text and transcripts across projects, the drive media library and Brand Studio. Returns up to 100 results ranked by relevance, newest or oldest.</td></tr></tbody></table>

</details>

## Events

Start a workflow when one of these happens, with an [app event trigger](/build/integrations/triggers).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Agent edit job finished</td><td><code>agent</code></td><td>Fires once when a Underlord edit stops. To receive it, pass the webhook URL as the callback_url input of the Run Agent Edit action; Descript has no webhook registration API. Carries result.agent_response, result.project_changed, result.resolved_model, result.conversation_id and the metered ai_credits_used. A cancelled job delivers job_state cancelled with result.error_message Agent edit was cancelled and ai_credits_used 0.</td></tr><tr><td>Media import job finished</td><td><code>import/project_media</code></td><td>Fires once when a job stops. To receive it, pass the webhook URL as the callback_url input of the Import Project Media action; Descript has no webhook registration API. job_state is stopped or cancelled and result.status is success or failure. Carries result.media_status per imported file, result.media_seconds_used (the metered transcription minutes) and result.created_compositions.</td></tr><tr><td>Publish job finished</td><td><code>publish</code></td><td>Fires once when a render stops. To receive it, pass the webhook URL as the callback_url input of the Publish Project action; Descript has no webhook registration API. Carries result.share_url, result.composition_id, result.media_type and a time-limited result.download_url with result.download_url_expires_at.</td></tr></tbody></table>
