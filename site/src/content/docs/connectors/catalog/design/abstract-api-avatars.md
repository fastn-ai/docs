---
title: AbstractAPI Avatars
description: AbstractAPI Avatars creates initials avatars. Generate a PNG or SVG avatar image from a person's name.
hidden: true
gitbook: catalog/design/abstract-api-avatars.md
---

![AbstractAPI Avatars logo](/assets/connectors/lg/abstract-api-avatars.png)

| | |
| --- | --- |
| **Category** | [Design](/connectors/catalog/design) |
| **Website** | [abstractapi.com](https://abstractapi.com) |
| **Authentication** | API key |
| **Slug** | `abstractApiAvatars` |

## Setup

Your customers enter their API key for AbstractAPI Avatars when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect AbstractAPI Avatars from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **AbstractAPI Avatars**.
2. Select **Connect** on the AbstractAPI Avatars card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use AbstractAPI Avatars's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Generate Avatar</td><td><code>generateAvatar</code></td><td>Generates an initials avatar image for a person's name and returns the image file (PNG by default, or SVG). Size, colors, font size, number of letters, rounding, case, italics, and bold are all configurable.</td></tr></tbody></table>
