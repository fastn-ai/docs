---
title: Inside a connector
description: 'The connector detail page: the connector rail, the header, and the Overview, Connections, and Version pins tabs.'
gitbook: build/connectors/inside-a-connector.md
---

**Build → Integrations → Connectors** → select a connector's name · [Open in Fastn](https://app.fastn.dev/integrations)

A connector's detail page shows everything about one connector in one place: its actions, how people sign in to it, who has connected, and which version customers run. Open it to test the connector, check its connections, or change a connector your workspace owns. Its address is `/integrations/connectors/<slug>`.

![The HubSpot connector page: the action rail on the left listing 300 actions, the header with v1.0 Test and a Connect button, tabs Overview, Auth, Connections, Version pins and Webhook config, tiles for 0 connections, 1 auth method (OAuth 2.0, set as default) and current version v1.0, and a Details table with slug hubspot and visibility Public](/assets/screens/connector-detail-overview.webp "A catalog connector's Overview tab.")

### The connector rail (left)

* **←** (Back to all connectors) returns to the catalog.
* **+** (Create a connector) opens the [Create a connector](/build/integrations/connectors/creating-a-connector) dialog.
* **Search connectors** filters the rail.
* Every connector is listed with its icon. The open connector is expanded: it shows its action count, a green dot if it is connected, and a chevron that collapses or expands its action list.
* Under it, **Select all** and one row per action, each with a checkbox and a method chip (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`). Click an action to open it in the [action editor](/build/integrations/connectors/action-detail). Tick actions to export them; see [Import and export](/build/integrations/connectors/importing-and-exporting).

### The header

| Element | Meaning |
| --- | --- |
| **Name** and icon | The connector. |
| `<owner> · <auth types>` | Who maintains it (*Fastn* for managed connectors, your organization's name for connectors you own) and all of its auth methods, comma separated, for example `Fastn · OAuth 2.0` or `Fastn · OAuth 2.0, API key`. |
| Version chip, for example `v1.0 · Test` | The connector's current version and whether that version is in **Test** or **Live**. |
| **Publish** | Shown on a connector your workspace owns while its version is in **Test**. Publishes the version to **Live**; see [Edit, publish, and delete](/build/integrations/connectors/editing-and-deleting#publish-a-version). |
| **Connect** or **Disconnect** | **Connect** opens the connect dialog. Once you are connected it changes to **Disconnect**, which removes your connection after a confirmation. |
| **⋯** (More actions) | On a managed connector you are connected to: **Disconnect**. On a connector your workspace owns: **Edit** and **Delete**; see [Edit, publish, and delete](/build/integrations/connectors/editing-and-deleting). |

Below the header are five tabs: **Overview**, **Auth**, **Connections**, **Version pins**, and **Webhook config**. **Auth** is covered in [Auth methods and providers](/build/integrations/connectors/auth-methods) and **Webhook config** in [Webhook config](/build/integrations/connectors/webhook-config).

### Overview

The connector's description, then three tiles:

| Tile | Shows |
| --- | --- |
| **Connection(s)** | How many connections use this connector (*Customers using this connector*). |
| **Auth method(s)** | How many auth methods it offers, and which is the default, for example *OAuth 2.0, set as default*. |
| **Current version** | The current version, and *In test, not published* or the live state. |

Then a **Details** table:

| Field | Meaning |
| --- | --- |
| **Slug** | *Used in the API path and in code.* |
| **Visibility** | **Private**: *Only your organization can see it.* **Public**: *Customers under your organization can use it when Catalog connectors is on.* A public connector is part of the shared catalog, so other organizations can see it too. **Catalog connectors** is a widget setting; see [Widget features](/embed/widget-builder/features). New connectors are always `Private`, and only a platform admin can make one `Public`. |
| **Auth methods** | *What your customers authorize with.* |
| **Created** | When the connector was added. |

#### Versions

Every saved change to a connector creates a version. The **Versions** section lists the five most recent, newest first, with a note such as *Initial version* or *Auto-versioned on update* and the date.

* **Test:** versions that are still being tested. Customers do not run them.
* **Live:** published versions, the ones customers run.

If a list is empty it reads *No test versions yet.* (or the live equivalent). On a connector your workspace owns, each test version also has a **Publish to live** button; see [Edit, publish, and delete](/build/integrations/connectors/editing-and-deleting#publish-a-version).

### Connections

> Every customer who has authorized this connector. Make one yourself to test the flow end to end.

| Column | Meaning |
| --- | --- |
| **Name** | The connection's name (`default` unless it was named), with its connection ID underneath. |
| **Status** | `Active`, or the connection's stored status as-is for anything else, for example `INACTIVE`. See [Statuses](/operate/connections/statuses). |
| **Default** | Marks the connection that is set as the default for this connector. |
| 🗑 | Disconnects that connection. |

**Connect** adds a connection. Before anyone has connected, the tab reads *Nobody has connected yet* with a **Connect &lt;connector&gt;** button.

This tab shows the same connections as the workspace-wide [Connections](/operate/connections) page, limited to one connector.

### Version pins

> Hold one customer on one version while everyone else moves on. A version set in code still wins over a pin.

A pin keeps one customer on an older version of an action while every other customer moves to the new one. Use it when a customer cannot take a change yet, for example because a field they depend on moved. Remove the pin when they are ready.

The second sentence matters: a pin is a fallback. If a workflow asks for a specific version in its code, that version is used, pin or not.

Pins work on actions that have an external version (`externalVersion`), which you create in the action editor with **New version → New external version** (see [Actions](/build/integrations/connectors/action-detail#versions)). Until a connector has such actions, the tab reads *No versioned actions yet* · *Add actions with an externalVersion to enable per-customer routing.*

**Compare two versions** shows what changed in an action's contract between two versions before you upgrade or deprecate:

| Field | What to enter |
| --- | --- |
| **Action** | The action to compare, picked from a searchable list (*Select an action*). |
| **From** / **To** | The two provider versions. |
| **From major** / **To major** | The internal major versions (`Default` or `major 1`, `major 2`, and so on). |

**Compare** shows the difference.
