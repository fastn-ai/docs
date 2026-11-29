---
description: "Curated is a newsletter publishing platform. Manage draft issues, collected links and email subscribers."
hidden: true
---

# Curated

<img src="../../.gitbook/assets/connectors/lg/curated.png" alt="Curated logo">

| | |
| --- | --- |
| **Category** | [Marketing](README.md) |
| **Website** | [curated.co](https://curated.co) |
| **Authentication** | API key |
| **Slug** | `curated` |
| **On fastn.ai** | [Embed Curated in your product](https://fastn.ai/integrations/curated) |

## Setup

Your customers enter their API key for Curated when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Curated from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Curated**.
2. Select **Connect** on the Curated card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Curated's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Collected Link</td><td><code>createLink</code></td><td>Collects a link into the publication's collected items, ready to be added to a future issue. Only the destination URL is required; a title, description, category code and an image URL to upload can be supplied. Returns the created link with its id. Curated collects links only, not free text items.</td></tr><tr><td>Create Draft Issue</td><td><code>createDraftIssue</code></td><td>Creates a new empty draft issue in the publication using its default issue settings, and returns the draft with its database id. The Curated API cannot publish or schedule an issue: a draft must be reviewed and sent from the Curated web app. Collected links can be moved into the returned draft with Update Collected Link.</td></tr><tr><td>Delete Collected Link</td><td><code>deleteLink</code></td><td>Permanently removes a collected link from the publication by its id. Returns success true when the link was deleted. A link that belongs to a published issue cannot be removed this way.</td></tr><tr><td>Delete Draft Issue</td><td><code>deleteDraftIssue</code></td><td>Permanently deletes a draft issue by its database id. Only unpublished drafts can be deleted; the id must come from List Issues or Create Draft Issue, not the public issue number. Published issues cannot be removed through the API.</td></tr><tr><td>Delete Email Subscriber</td><td><code>deleteEmailSubscriber</code></td><td>Removes an email subscriber from the publication's list by subscriber id. This deletes the subscriber record outright rather than moving the address to the unsubscribe list; use Unsubscribe Email Address for an opt-out. Undocumented endpoint, verified live against the Curated API v3.</td></tr><tr><td>Get Collected Link</td><td><code>getLink</code></td><td>Retrieves one collected link by id, returning its destination URL, title, description, image URL and the id of the draft issue it belongs to (null while it is still in collected items).</td></tr><tr><td>Get Email Subscriber</td><td><code>getEmailSubscriber</code></td><td>Retrieves a single email subscriber of the publication by subscriber id, returning the id and email address. Only confirmed subscribers are visible here: an address still pending double opt-in</td></tr><tr><td>Get Issue</td><td><code>getIssue</code></td><td>Retrieves one issue with its full contents: every category and the text and link items inside it, including item descriptions rendered to HTML, short URLs and embedded links. Accepts the issue number for published issues; a draft issue must be fetched by its database id. Set stats to true for open and click rates on a published issue.</td></tr><tr><td>Get Publication Settings</td><td><code>getPublication</code></td><td>Retrieves the settings of a single Curated publication: display name, subdomain key, sending schedule (type, day and hour), sender name and email, inquiry email and UTM tracking defaults. Undocumented endpoint, verified live against the Curated API v3.</td></tr><tr><td>List Categories</td><td><code>listCategories</code></td><td>Lists the categories configured for a publication. Each category returns its code, display name, whether it is a sponsored category and, for sponsored categories, the number of sponsored links allowed per issue. The category code is what Create Collected Link and Update Collected Link expect.</td></tr></tbody></table>

<details>

<summary>View 9 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>List Collected Links</td><td><code>listLinks</code></td><td>Lists the collected links of a publication that are not yet attached to an issue. Returns each link's id, destination URL, title, description and image URL. Links moved into a draft issue no longer appear here.</td></tr><tr><td>List Email Subscribers</td><td><code>listEmailSubscribers</code></td><td>Lists the confirmed email subscribers of a publication, with paging. Returns the page number, total pages, total results and an array of subscribers with their id and email address. Addresses still pending double opt-in are not included, so a list can read empty just after Subscribe Email Address succeeded.</td></tr><tr><td>List Email Unsubscribers</td><td><code>listEmailUnsubscribers</code></td><td>Lists the addresses that have unsubscribed from the publication, with paging. Returns the page number, total pages, total results and an array of unsubscribed addresses. Use it to keep an external list in step with Curated's opt-outs.</td></tr><tr><td>List Issues</td><td><code>listIssues</code></td><td>Lists the issues of a publication, newest first, with paging. Each issue summary carries its id, issue number, title, summary, public URL and publish/update timestamps. Filter to published or draft issues with state, and set stats to true to include open and click rates.</td></tr><tr><td>List Publications</td><td><code>listPublications</code></td><td>Lists every Curated publication owned by the authenticated account. Returns an array of publications, each with its numeric id, display name and Curated subdomain key. Use this first: the publication id is required by every other action in this connector.</td></tr><tr><td>Patch Collected Link</td><td><code>patchLink</code></td><td>Partially updates a collected link using HTTP PATCH, which Curated accepts as an alias of the documented PUT update route. Send only the fields to change: url, title, description, category, or issue_id to move the link into or out of a draft issue.</td></tr><tr><td>Subscribe Email Address</td><td><code>subscribeEmail</code></td><td>Subscribes an email address to the publication's list and returns the created subscriber record with its id. The address receives the publication's welcome email exactly as if it had signed up on the site, so use this only where the person has clearly consented. By default the publication's double opt-in setting is respected, so the address stays pending until it confirms; set sync to true for an address that has already opted in elsewhere. A rejected address comes back with success false, error_message and errors instead.</td></tr><tr><td>Unsubscribe Email Address</td><td><code>unsubscribeEmail</code></td><td>Opts an email address out of the publication so it no longer receives issues, and returns the affected subscriber record with its id. There is no route to lift an unsubscribe, but Delete Email Subscriber removes the underlying record by that id. A rejected request comes back with success false, error_message and errors instead.</td></tr><tr><td>Update Collected Link</td><td><code>updateLink</code></td><td>Updates a collected link's URL, title, description or category, and can move it into a draft issue by setting issue_id to that draft's id. Send issue_id as an empty string to move the link back to collected items. A link that already belongs to a published issue cannot be updated. Returns the updated link.</td></tr></tbody></table>

</details>

