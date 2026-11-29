---
description: "Recruitee is a recruitment and applicant tracking platform. Manage candidates, job offers, notes, departments, talent pools and attachments."
hidden: true
---

# Recruitee

<img src="../../.gitbook/assets/connectors/lg/recruitee.png" alt="Recruitee logo">

| | |
| --- | --- |
| **Category** | [Productivity](README.md) |
| **Website** | [recruitee.com](https://recruitee.com) |
| **Authentication** | Company ID and API token |
| **Slug** | `recruitee` |
| **On fastn.ai** | [Embed Recruitee in your product](https://fastn.ai/integrations/recruitee) |

## Setup

Your customers enter their company id and api token for Recruitee when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Recruitee from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Recruitee**.
2. Select **Connect** on the Recruitee card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Recruitee's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Attachment</td><td><code>createAttachment</code></td><td>Attaches a file, referenced by an external URL, to a candidate profile or an offer's file tab.</td></tr><tr><td>Create Candidate</td><td><code>createCandidate</code></td><td>Creates a new candidate in the company's talent database, with optional contact details, social links, tags, and source information.</td></tr><tr><td>Create Candidate Note</td><td><code>createCandidateNote</code></td><td>Adds a note to a candidate's profile.</td></tr><tr><td>Create Department</td><td><code>createDepartment</code></td><td>Creates a new department for grouping job offers and talent pools.</td></tr><tr><td>Create Offer</td><td><code>createOffer</code></td><td>Creates a new job offer (posting), starting in draft status until published.</td></tr><tr><td>Create Offer Note</td><td><code>createOfferNote</code></td><td>Adds a note to a job offer.</td></tr><tr><td>Create Talent Pool</td><td><code>createTalentPool</code></td><td>Creates a new talent pool for grouping candidates outside of a specific job offer.</td></tr><tr><td>Delete Candidate</td><td><code>deleteCandidate</code></td><td>Permanently deletes a candidate from the company's talent database.</td></tr><tr><td>Delete Department</td><td><code>deleteDepartment</code></td><td>Deletes a department.</td></tr><tr><td>Delete Note</td><td><code>deleteNote</code></td><td>Deletes a note from a candidate, offer, talent pool, or requisition.</td></tr></tbody></table>

<details>

<summary>View 32 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Delete Offer</td><td><code>deleteOffer</code></td><td>Permanently deletes a job offer (posting).</td></tr><tr><td>Delete Talent Pool</td><td><code>deleteTalentPool</code></td><td>Deletes a talent pool.</td></tr><tr><td>Get Candidate</td><td><code>getCandidate</code></td><td>Retrieves a single candidate by ID, including contact details, tags, custom fields, and job placements.</td></tr><tr><td>Get Offer</td><td><code>getOffer</code></td><td>Retrieves a single job offer by ID or slug, including its pipeline, department, and status.</td></tr><tr><td>Get Talent Pool</td><td><code>getTalentPool</code></td><td>Retrieves a single talent pool by ID or slug.</td></tr><tr><td>List Admins</td><td><code>listAdmins</code></td><td>Lists the admin users (recruiting team members) who have access to this company's Recruitee account.</td></tr><tr><td>List Candidate Notes</td><td><code>listCandidateNotes</code></td><td>Lists the notes recorded on a candidate's profile.</td></tr><tr><td>List Candidate Sources</td><td><code>listCandidateSources</code></td><td>Lists the sourcing channels recorded on candidates in this company (e.g. job boards, referrals, manual entry).</td></tr><tr><td>List Candidate Tags</td><td><code>listCandidateTags</code></td><td>Lists the tags currently in use on candidates in this company. Tags are assigned by including a tags array on Create Candidate or Update Candidate.</td></tr><tr><td>List Candidate Tasks</td><td><code>listCandidateTasks</code></td><td>Lists the tasks assigned against a candidate's profile.</td></tr><tr><td>List Candidates</td><td><code>listCandidates</code></td><td>Returns a collection of the company's candidates, hitting the database directly. Supports pagination and filtering by qualification, disqualification, offer, and creation date. For search-oriented lookups, prefer Search Candidates for better performance.</td></tr><tr><td>List Company Memberships</td><td><code>listMemberships</code></td><td>Lists the memberships that map admins (users) to this company, including their role and active status.</td></tr><tr><td>List Departments</td><td><code>listDepartments</code></td><td>Returns a collection of the company's departments, used for grouping job offers and talent pools.</td></tr><tr><td>List Disqualify Reasons</td><td><code>listDisqualifyReasons</code></td><td>Lists the company's disqualification reasons (dispositions), used when rejecting a candidate.</td></tr><tr><td>List Email Templates</td><td><code>listEmailTemplates</code></td><td>Lists the company's saved email templates used for candidate communication.</td></tr><tr><td>List Locations</td><td><code>listLocations</code></td><td>Returns a collection of the company's office locations, used for placing job offers.</td></tr><tr><td>List Offer Notes</td><td><code>listOfferNotes</code></td><td>Lists the notes recorded on a job offer.</td></tr><tr><td>List Offer Tags</td><td><code>listOfferTags</code></td><td>Lists the tags currently in use on job offers in this company. Tags are assigned by including a tags array on Create Offer or Update Offer.</td></tr><tr><td>List Offers</td><td><code>listOffers</code></td><td>Returns a collection of the company's job offers (postings), with optional filters by status, department, and view scope.</td></tr><tr><td>List Pipeline Templates</td><td><code>listPipelineTemplates</code></td><td>Lists the hiring pipeline templates available in this company. Each offer references a pipeline template, whose stages are returned embedded in Get Offer and Create Offer responses.</td></tr><tr><td>List Requisitions</td><td><code>listRequisitions</code></td><td>Lists the company's headcount requisitions, used for approval workflows before opening a job offer. Requires the requisitions feature to be enabled on the company's plan.</td></tr><tr><td>List Roles</td><td><code>listRoles</code></td><td>Lists the permission roles available in this company, including their abilities.</td></tr><tr><td>List Talent Pools</td><td><code>listTalentPools</code></td><td>Lists the company's talent pools, used to group candidates outside of a specific job offer.</td></tr><tr><td>List Tasks</td><td><code>listTasks</code></td><td>Lists the company-wide tasks assigned to admins across candidates.</td></tr><tr><td>Search Candidates</td><td><code>searchCandidates</code></td><td>Performs an optimized search across candidates using the account's search index, recommended over List Candidates for large datasets. Filtering is driven by filters_json, an array of filter objects serialized to a JSON string; Recruitee's own API reference does not publish the exact filter-object shape, so treat it as an opaque, vendor-defined payload (malformed JSON is rejected with a 500, confirming the parameter is real and parsed server-side).</td></tr><tr><td>Set Candidate Custom Field</td><td><code>setCandidateCustomField</code></td><td>Sets or updates the value of a custom profile field (e.g. a single-line text, boolean, address, or skill field) on a candidate.</td></tr><tr><td>Update Candidate</td><td><code>updateCandidate</code></td><td>Updates an existing candidate's contact details, tags, or other profile fields.</td></tr><tr><td>Update Candidate CV</td><td><code>updateCandidateCv</code></td><td>Replaces a candidate's CV using a link to a file hosted on an external website.</td></tr><tr><td>Update Department</td><td><code>updateDepartment</code></td><td>Renames an existing department.</td></tr><tr><td>Update Note</td><td><code>updateNote</code></td><td>Updates the text of an existing note on a candidate, offer, talent pool, or requisition.</td></tr><tr><td>Update Offer</td><td><code>updateOffer</code></td><td>Updates an existing job offer's title, description, department, requirements, or employment fields. Note: offer tags are not settable via this endpoint with this credential type (the API silently ignores a tags/offer_tags field on this resource); use List Offer Tags to read tags already applied through the Recruitee UI.</td></tr><tr><td>Update Talent Pool</td><td><code>updateTalentPool</code></td><td>Updates an existing talent pool's title, description, or department.</td></tr></tbody></table>

</details>

