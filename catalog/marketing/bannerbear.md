---
description: "Bannerbear generates images and videos from templates. Create images, animated GIFs, movies, screenshots and collections."
hidden: true
---

# Bannerbear

<img src="../../.gitbook/assets/connectors/lg/bannerbear.png" alt="Bannerbear logo">

| | |
| --- | --- |
| **Category** | [Marketing](README.md) |
| **Website** | [bannerbear.com](https://bannerbear.com) |
| **Authentication** | API key |
| **Slug** | `bannerbear` |
| **On fastn.ai** | [Embed Bannerbear in your product](https://fastn.ai/integrations/bannerbear) |

## Setup

Your customers enter their API key for Bannerbear when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Bannerbear from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Bannerbear**.
2. Select **Connect** on the Bannerbear card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Bannerbear's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Check Authorization</td><td><code>checkAuthorization</code></td><td>Verify the API key is valid and see which project it is scoped to. Free, read-only, no credits consumed.</td></tr><tr><td>Create Animated GIF</td><td><code>createAnimatedGif</code></td><td>Generate an animated GIF from a sequence of per-frame modifications on a template (max 30 frames). Consumes API credits.</td></tr><tr><td>Create Collection</td><td><code>createCollection</code></td><td>Render one image per template in a template set, in a single call. Consumes 1 API credit per template in the set.</td></tr><tr><td>Create Diagnosis</td><td><code>createDiagnosis</code></td><td>Run a diagnostic report on a previously generated image, e.g. to check whether any external image_url modifications failed to load. Free.</td></tr><tr><td>Create Image</td><td><code>createImage</code></td><td>Generate an image from a template. Consumes 1 API credit (3x if render_pdf is set). Returns immediately with status 'pending' unless the template is simple enough to render synchronously.</td></tr><tr><td>Create Movie</td><td><code>createMovie</code></td><td>Compose multiple video/image clips into a single movie with transitions and an optional soundtrack. Consumes API credits proportional to output length.</td></tr><tr><td>Create Project</td><td><code>createProject</code></td><td>Create a new project in the account. Per Bannerbear docs this requires a Master API Key (not a Project API Key) - with a Project key it is expected to return an auth/tier error, which still proves the route is real.</td></tr><tr><td>Create Screenshot</td><td><code>createScreenshot</code></td><td>Take a screenshot of a website URL. Consumes 1 API credit.</td></tr><tr><td>Create Session</td><td><code>createSession</code></td><td>Create a secure, embeddable template editor session URL (expires after 2 hours). Free - does not render anything.</td></tr><tr><td>Create Signed Base</td><td><code>createSignedBase</code></td><td>Create a signed-URL base for a template, enabling on-the-fly image generation via a signed GET URL (no API call needed to render). Free.</td></tr></tbody></table>

<details>

<summary>View 34 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Template</td><td><code>createTemplate</code></td><td>Create a new blank template of a given size. Free - defines a design canvas, does not render anything. Layers must then be added via the Bannerbear editor UI or a session URL.</td></tr><tr><td>Create Template Set</td><td><code>createTemplateSet</code></td><td>Group existing templates into a template set so a single Collection call can render all of them together. Free - references existing templates, does not render anything.</td></tr><tr><td>Create Video</td><td><code>createVideo</code></td><td>Render a video from a video template (Overlay, Transcribe or Multi Overlay build pack). Consumes API credits proportional to output length - can be significantly more expensive than an image.</td></tr><tr><td>Create Video Template</td><td><code>createVideoTemplate</code></td><td>Create a video template from an existing parent image template. Free - defines a render recipe, does not render anything itself.</td></tr><tr><td>Create Webhook</td><td><code>createWebhook</code></td><td>Register a project-level webhook that fires for a given event type across the whole project (distinct from the static per-project webhook signing key). Free.</td></tr><tr><td>Delete Template</td><td><code>deleteTemplate</code></td><td>Permanently delete a template. Free.</td></tr><tr><td>Delete Webhook</td><td><code>deleteWebhook</code></td><td>Unregister a project-level webhook. Free.</td></tr><tr><td>Duplicate Template</td><td><code>duplicateTemplate</code></td><td>Duplicate an existing template, including its layers. Free.</td></tr><tr><td>Get Account</td><td><code>getAccount</code></td><td>Retrieve account-level status: plan name, API usage and quota. Per Bannerbear docs this requires a Master API Key (not a Project API Key) - with a Project key it is expected to return an auth/tier error, which still proves the route is real.</td></tr><tr><td>Get Animated GIF</td><td><code>getAnimatedGif</code></td><td>Retrieve a single animated GIF by UID. Free, read-only.</td></tr><tr><td>Get Collection</td><td><code>getCollection</code></td><td>Retrieve a single collection by UID. Free, read-only.</td></tr><tr><td>Get Diagnosis</td><td><code>getDiagnosis</code></td><td>Retrieve a single diagnosis report by UID. Free, read-only.</td></tr><tr><td>Get Image</td><td><code>getImage</code></td><td>Retrieve a single image by UID, including its render status and final image_url once complete. Free, read-only.</td></tr><tr><td>Get Movie</td><td><code>getMovie</code></td><td>Retrieve a single movie by UID. Free, read-only.</td></tr><tr><td>Get PDF Join</td><td><code>getPdfJoin</code></td><td>Retrieve a single PDF join operation by UID. Free, read-only.</td></tr><tr><td>Get PDF Rasterize</td><td><code>getPdfRasterize</code></td><td>Retrieve a single PDF rasterize operation by UID. Free, read-only.</td></tr><tr><td>Get Project</td><td><code>getProject</code></td><td>Retrieve a single project by UID. Per Bannerbear docs this requires a Master API Key.</td></tr><tr><td>Get Screenshot</td><td><code>getScreenshot</code></td><td>Retrieve a single screenshot by UID. Free, read-only.</td></tr><tr><td>Get Session</td><td><code>getSession</code></td><td>Retrieve a single editor session by UID. Free, read-only.</td></tr><tr><td>Get Template</td><td><code>getTemplate</code></td><td>Retrieve a single template by UID. Free, read-only.</td></tr><tr><td>Get Template Set</td><td><code>getTemplateSet</code></td><td>Retrieve a single template set by UID. Free, read-only.</td></tr><tr><td>Get Video</td><td><code>getVideo</code></td><td>Retrieve a single video by UID, including render progress and final video_url once complete. Free, read-only.</td></tr><tr><td>Get Video Template</td><td><code>getVideoTemplate</code></td><td>Retrieve a single video template by UID. Free, read-only.</td></tr><tr><td>Get Webhook</td><td><code>getWebhook</code></td><td>Retrieve a single registered webhook by UID. Free, read-only.</td></tr><tr><td>Hydrate Project</td><td><code>hydrateProject</code></td><td>Copy templates from another project into this one. Per Bannerbear docs this requires a Master API Key.</td></tr><tr><td>Import Templates</td><td><code>importTemplates</code></td><td>Import one or more templates from Bannerbear's public template library into this project by Publication ID. Free.</td></tr><tr><td>Join PDFs</td><td><code>joinPdfs</code></td><td>Join multiple PDF files into a single PDF. Consumes API credits (shared with the image/video/screenshot quota).</td></tr><tr><td>List Animated GIFs</td><td><code>listAnimatedGifs</code></td><td>List all animated GIFs in the project. Free, read-only.</td></tr><tr><td>List Collections</td><td><code>listCollections</code></td><td>List all collections in the project. Free, read-only.</td></tr><tr><td>List Effects</td><td><code>listEffects</code></td><td>List all image effect names available for the 'effect' modification field. Free, read-only.</td></tr><tr><td>List Fonts</td><td><code>listFonts</code></td><td>List all fonts available for use in templates, grouped by category. Free, read-only.</td></tr><tr><td>List Images</td><td><code>listImages</code></td><td>List all generated images in the project. Free, read-only.</td></tr><tr><td>List Movies</td><td><code>listMovies</code></td><td>List all movies in the project. Free, read-only.</td></tr><tr><td>List Projects</td><td><code>listProjects</code></td><td>List all projects in the account. Per Bannerbear docs this requires a Master API Key.</td></tr></tbody></table>

</details>

