---
description: "Placid creates images, PDFs and videos from templates. Generate files, and manage templates, collections and fonts."
hidden: true
---

# Placid

<img src="../../.gitbook/assets/connectors/lg/placid.png" alt="Placid logo">

| | |
| --- | --- |
| **Category** | [Design](README.md) |
| **Website** | [placid.app](https://placid.app) |
| **Authentication** | API token |
| **Slug** | `placid` |
| **On fastn.ai** | [Embed Placid in your product](https://fastn.ai/integrations/placid) |

## Setup

Your customers enter their API token for Placid when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Placid from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Placid**.
2. Select **Connect** on the Placid card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Placid's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Collection</td><td><code>createCollection</code></td><td>Creates a template collection to group Placid templates together - for example one collection per customer of your product. Returns the created collection with its id.</td></tr><tr><td>Create Image</td><td><code>createImage</code></td><td>Renders an image from a Placid template, filling its dynamic layers with your data. The render is queued and returns a polling URL; use Retrieve Image or a success webhook to collect the finished file. Placid charges 1 credit per image for canvases up to 4000 px - switch the project to test mode in the Placid app for free watermarked previews.</td></tr><tr><td>Create PDF</td><td><code>createPdf</code></td><td>Renders a PDF from one or more Placid templates, each template supplying one page and filled with your data. Listing several pages produces a single merged PDF. The render is queued and returns a polling URL. Placid charges 2 credits per PDF page for canvases up to 4000 px - switch the project to test mode in the Placid app for free watermarked previews.</td></tr><tr><td>Create Template</td><td><code>createTemplate</code></td><td>Creates a new Placid template, either blank at the canvas size you give or duplicated from an existing template. The new template has no layers until it is designed in the Placid editor. Returns the created template with its UUID.</td></tr><tr><td>Create Video</td><td><code>createVideo</code></td><td>Renders a video from one or more Placid templates used as clips, each filled with your data and optionally given its own audio track. The render is queued and returns a polling URL. Placid charges 10 credits per 10 seconds of output - switch the project to test mode in the Placid app for free watermarked previews.</td></tr><tr><td>Delete Collection</td><td><code>deleteCollection</code></td><td>Deletes a Placid template collection. The templates inside it are not deleted, only the grouping.</td></tr><tr><td>Delete Font</td><td><code>deleteFont</code></td><td>Permanently deletes a custom font from the Placid project. If any template still references the font, Placid refuses with HTTP 409 and lists the blocking templates; set Force to delete anyway, in which case those templates fall back to the default font on their next render.</td></tr><tr><td>Delete Image</td><td><code>deleteImage</code></td><td>Permanently deletes a generated Placid image. Placid answers HTTP 204 with an empty body on success and HTTP 404 when no image has that id. Once deleted the image cannot be retrieved again.</td></tr><tr><td>Delete PDF</td><td><code>deletePdf</code></td><td>Permanently deletes a generated Placid PDF. Once deleted the file cannot be retrieved again.</td></tr><tr><td>Delete Template</td><td><code>deleteTemplate</code></td><td>Permanently deletes a Placid template. Placid answers HTTP 200 on success. Creatives already generated from the template are not affected.</td></tr></tbody></table>

<details>

<summary>View 13 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Delete Video</td><td><code>deleteVideo</code></td><td>Permanently deletes a generated Placid video. Once deleted the file cannot be retrieved again.</td></tr><tr><td>Get Collection</td><td><code>getCollection</code></td><td>Retrieves a single Placid template collection by its id, including the list of template UUIDs it holds.</td></tr><tr><td>Get Font</td><td><code>getFont</code></td><td>Retrieves a single custom font by its uuid. Placid answers HTTP 404 with "Font not found" when the project has no font with that uuid.</td></tr><tr><td>Get Template</td><td><code>getTemplate</code></td><td>Retrieves a single Placid template by its UUID, including its canvas size, tags, collections and the dynamic layers you fill when generating a creative.</td></tr><tr><td>List Collections</td><td><code>listCollections</code></td><td>Lists the template collections in the Placid project. By default every collection is returned; set Per Page to switch on cursor pagination.</td></tr><tr><td>List Fonts</td><td><code>listFonts</code></td><td>Lists the custom fonts available to the Placid project, 20 per page with cursor pagination. Each font's uuid is the font code you set as fontFamily on a text layer.</td></tr><tr><td>List Templates</td><td><code>listTemplates</code></td><td>Lists the templates in the Placid project the API token belongs to, 20 per page with cursor pagination. Each template carries its UUID, title, tags, thumbnail and the dynamic layers you fill when generating a creative. Optionally filter by collection, title or tag and choose the sort order.</td></tr><tr><td>Retrieve Image</td><td><code>getImage</code></td><td>Retrieves a generated Placid image by its id. Poll this while the status is queued; once it turns finished the image URL is populated.</td></tr><tr><td>Retrieve PDF</td><td><code>getPdf</code></td><td>Retrieves a generated Placid PDF by its id. Poll this while the status is queued; once it turns finished the PDF URL is populated.</td></tr><tr><td>Retrieve Video</td><td><code>getVideo</code></td><td>Retrieves a generated Placid video by its id. Poll this while the status is queued; once it turns finished the video URL is populated.</td></tr><tr><td>Update Collection</td><td><code>updateCollection</code></td><td>Updates a Placid template collection. Template UUIDs replaces the whole membership list, while Add Template UUIDs and Remove Template UUIDs adjust it incrementally. Only the fields you supply change.</td></tr><tr><td>Update Font</td><td><code>updateFont</code></td><td>Renames a custom font in the Placid project. The font file itself cannot be replaced - upload a new font instead.</td></tr><tr><td>Update Template</td><td><code>updateTemplate</code></td><td>Updates a Placid template's title, tags or custom reference data. Only the fields you supply change. The template's design is edited in the Placid editor, not through this endpoint.</td></tr></tbody></table>

</details>

## Events

Start a workflow when one of these happens, with an [app event trigger](../../build/triggers/README.md).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Image Render Completed</td><td><code>image</code></td><td>Fires when Placid finishes rendering an image. Placid has no webhook-registration API - the callback is set per render: copy this trigger's URL and pass it as the Success Webhook URL input on the Create Image action (the webhook_success field). Placid then POSTs the finished image object to it. Check status in the payload: it is finished on success and error when the render failed. Placid does not sign these deliveries, so there is no signature to verify - compare the passthrough value you sent if you need to authenticate the callback.</td></tr><tr><td>PDF Render Completed</td><td><code>pdf</code></td><td>Fires when Placid finishes rendering a PDF. Placid has no webhook-registration API - the callback is set per render: copy this trigger's URL and pass it as the Success Webhook URL input on the Create PDF action (the webhook_success field). Placid then POSTs the finished PDF object to it. Check status in the payload: it is finished on success and error when the render failed. Placid does not sign these deliveries, so there is no signature to verify - compare the passthrough value you sent if you need to authenticate the callback.</td></tr><tr><td>Video Render Completed</td><td><code>video</code></td><td>Fires when Placid finishes rendering a video. Placid has no webhook-registration API - the callback is set per render: copy this trigger's URL and pass it as the Success Webhook URL input on the Create Video action (the webhook_success field). Placid then POSTs the finished video object to it. Check status in the payload: it is finished on success and error when the render failed. Placid does not sign these deliveries, so there is no signature to verify - compare the passthrough value you sent if you need to authenticate the callback.</td></tr></tbody></table>
