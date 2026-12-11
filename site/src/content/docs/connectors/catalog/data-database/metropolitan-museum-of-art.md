---
title: Metropolitan Museum of Art
description: The Metropolitan Museum of Art shares open data on its collection. Search objects, list departments and get artwork details.
hidden: true
gitbook: catalog/data-database/metropolitan-museum-of-art.md
---

![Metropolitan Museum of Art logo](/assets/connectors/lg/metropolitan-museum-of-art.png)

| | |
| --- | --- |
| **Category** | [Data and databases](/connectors/catalog/data-database) |
| **Website** | [metmuseum.org](https://metmuseum.org) |
| **Authentication** | No sign-in needed |
| **Slug** | `metropolitanMuseumOfArt` |

## Setup

Metropolitan Museum of Art needs no sign-in, so there is nothing to set up. Add it and use its actions.

## Connect in Fastn

Your customers connect Metropolitan Museum of Art from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Metropolitan Museum of Art**.
2. Select **Connect** on the Metropolitan Museum of Art card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Metropolitan Museum of Art needs no credentials. Select **Connect** in the dialog that opens.

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Metropolitan Museum of Art's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Get Object</td><td><code>getObject</code></td><td>Returns the full open-access record of one object: title, artist, dates, medium, dimensions, department, culture, images, tags and links. Docs: https://metmuseum.github.io/</td></tr><tr><td>List Departments</td><td><code>listDepartments</code></td><td>Returns all curatorial departments with their ids and names. Docs: https://metmuseum.github.io/</td></tr><tr><td>List Object IDs</td><td><code>listObjectIds</code></td><td>Returns the ids of all objects in the collection, optionally only those updated after a date and/or in given departments. Without filters the list has ~500,000 ids. Docs: https://metmuseum.github.io/</td></tr><tr><td>Search Objects</td><td><code>searchObjects</code></td><td>Searches the collection (v1.1, paginated) and returns the total and matching object ids; filter by highlight, title/tags/artist field, department, on view, medium, location, images and date range. Docs: https://metmuseum.github.io/</td></tr></tbody></table>
