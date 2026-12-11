---
title: Runway
description: Runway generates video and images with AI. Start text-to-image, image-to-video and video-to-video tasks, upscale images and check usage.
hidden: true
gitbook: catalog/ai-ml/runway.md
---

![Runway logo](/assets/connectors/lg/runway.png)

| | |
| --- | --- |
| **Category** | [AI and ML](/connectors/catalog/ai-ml) |
| **Website** | [runwayml.com](https://runwayml.com) |
| **Authentication** | Access token |
| **Slug** | `runway` |

## Setup

Your customers enter their access token for Runway when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Runway from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Runway**.
2. Select **Connect** on the Runway card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Runway's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Cancel or Delete Task</td><td><code>cancelOrDeleteTask</code></td><td>Cancels a task that is still running or deletes the record of a completed task by its id. Returns no content on success. This is a free operation that does not consume credits.</td></tr><tr><td>Create Character Performance Task</td><td><code>characterPerformance</code></td><td>Starts a new Act-Two task that drives a character image or video with the performance from a reference video. Returns a task id to poll with Get Task. Consumes organization credits when a valid job is submitted.</td></tr><tr><td>Create Image to Video Task</td><td><code>imageToVideo</code></td><td>Starts a new task that generates a video from a starting image (and optional text prompt) using a Runway video model. Returns a task id to poll with Get Task. Consumes organization credits when a valid job is submitted.</td></tr><tr><td>Create Image Upscale Task</td><td><code>imageUpscale</code></td><td>Starts a new task that upscales and enhances an input image using a Runway upscaling model. Returns a task id to poll with Get Task. Consumes organization credits when a valid job is submitted.</td></tr><tr><td>Create Text to Image Task</td><td><code>textToImage</code></td><td>Starts a new task that generates an image from a text prompt using a Runway image model. Returns a task id to poll with Get Task. Consumes organization credits when a valid job is submitted.</td></tr><tr><td>Create Text to Video Task</td><td><code>textToVideo</code></td><td>Starts a new task that generates a video directly from a text prompt using a Runway video model. Returns a task id to poll with Get Task. Consumes organization credits when a valid job is submitted.</td></tr><tr><td>Create Video to Video Task</td><td><code>videoToVideo</code></td><td>Starts a new task that restyles or transforms an input video into a new video using a Runway video-to-video model. Returns a task id to poll with Get Task. Consumes organization credits when a valid job is submitted.</td></tr><tr><td>Create Video Upscale Task</td><td><code>videoUpscale</code></td><td>Starts a new task that upscales and enhances an input video using a Runway video upscaling model. Returns a task id to poll with Get Task. Consumes organization credits when a valid job is submitted.</td></tr><tr><td>Get Organization</td><td><code>getOrganization</code></td><td>Retrieves information about the Runway organization tied to the API key, including its tier and remaining credit balance.</td></tr><tr><td>Get Organization Usage</td><td><code>getOrganizationUsage</code></td><td>Queries credit usage for the Runway organization over a date range, broken down by day and model. This is a free read that does not consume credits.</td></tr></tbody></table>

<details>

<summary>View 1 more action</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Get Task</td><td><code>getTask</code></td><td>Retrieves the status and result of a generation task by its id. Poll this until the task status is SUCCEEDED or FAILED. This is a free read that does not consume credits.</td></tr></tbody></table>

</details>
