---
title: AbstractAPI Image Processing
description: AbstractAPI Image Processing compresses and resizes images. Optimize an image from a URL.
hidden: true
gitbook: catalog/design/abstract-api-image-processing.md
---

![AbstractAPI Image Processing logo](/assets/connectors/lg/abstract-api-image-processing.png)

| | |
| --- | --- |
| **Category** | [Design](/connectors/catalog/design) |
| **Website** | [abstractapi.com](https://abstractapi.com) |
| **Authentication** | API key |
| **Slug** | `abstractApiImageProcessing` |

## Setup

Your customers enter their API key for AbstractAPI Image Processing when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect AbstractAPI Image Processing from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **AbstractAPI Image Processing**.
2. Select **Connect** on the AbstractAPI Image Processing card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use AbstractAPI Image Processing's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Optimize Image From URL</td><td><code>optimizeImageFromUrl</code></td><td>Compresses an image hosted at a public URL (up to 32 MB) using lossless or lossy compression, and returns the original and final size and dimensions, the bytes saved, and a URL to download the optimized image. Quality and resize options are not exposed by this action.</td></tr></tbody></table>
