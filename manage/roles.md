---
description: "What each built-in Fastn role can do, who can change Live, the permission matrix, and how to narrow a role with a custom role."
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: false
  pagination:
    visible: true
---

# Roles

**Settings → Roles**

> What each role can do. A custom role narrows a built-in one. Assign either to a person on the People screen, or a role to a customer tier under Billing.

### The built-in roles

| Role           | What it can do                                                                                                                                       |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Owner**      | Everything an Admin can do, plus managing admins and transferring ownership. Each organization has one owner.                                        |
| **Admin**      | Everything in the organization and its customers: people, settings, billing and API keys. Ships to Live and approves changes.                       |
| **Maintainer** | Builds and tests like a Developer, and also ships to Live and approves someone else's change into Live.                                             |
| **Developer**  | Builds and tests connectors, workflows, widgets and agents, and deploys to test environments. Can't ship to Live.                                    |
| **Operator**   | Investigates and fixes: reads what it runs, runs workflows, pauses, resumes and retries triggers, and reconnects connections. Doesn't build or deploy. |
| **Viewer**     | Read only: connectors, connections, workflows, agents, widgets and events. Not executions, users, settings or secrets.                              |
| **Billing**    | Plans, usage and invoices only. No integrations.                                                                                                     |
| **Auditor**    | Read only: the audit log, who has access, and your integrations and their runs. Not secret values or billing.                                       |
| **Embed**      | Wires Fastn into your product and builds nothing. See [The Embed role](#the-embed-role).                                                             |
| **End User**   | Uses the embed widget: connects apps, and turns on and runs integrations.                                                                          |

Selecting a role on the left shows its permission matrix and how many permissions it holds. Built-in roles carry a **Built in** badge.

**Billing**, **Auditor** and **Embed** are given to people in your organization only. A customer tier can't use them, and joining by email domain never gives them.

### Platform Admin

**Platform Admin** is held by Fastn, not something you assign to someone in your own organization. It does not appear on this screen.

### Who can change Live

Live is your organization's default environment. Changing it needs the **deploy prod** permission on Workflows, which only **Maintainer**, **Admin** and **Owner** hold. That covers:

* Deploying, rolling back or undeploying a workflow in Live, and deleting or restoring a workflow deployed there.
* Deploying or rolling back a widget in Live.
* Changing Live config values and secrets, and secrets shared by every environment, which Live reads.
* Creating, changing or deleting a trigger bound to Live. Pausing, resuming, renaming, running it by hand and replaying failed deliveries don't count as changing Live.
* Promoting a connector or action to live, and editing a live connector.
* Creating a [Live API key](api-keys.md#who-can-make-a-live-key).
* Turning **Requires review** on or off for an environment, and changing the environment guardrails. See [Environments](environments.md#guardrails).

A **Developer** builds and tests, then asks for the change to go to Live. When the environment requires review, someone else approves it.

### Approving a change into Live

Approving needs the **approve** permission, held by **Maintainer**, **Admin** and **Owner**. Nobody approves their own change: a second person does.

### The Embed role

**Embed** is for the person who wires Fastn into your product. It builds nothing: no connectors, workflows, widgets or secrets, no deploys, and no people, billing or settings.

An Embed member can:

* Add customers, and pick from your own organization's customers wherever it needs one.
* Mint widget tokens and make share links for one of your customers. It can't mint a token for your own organization.
* Create **Embed backend** API keys for your server. This is also the key your [AI agent](../how-to/connect-your-agent.md) connects with.

Its API keys have limits:

* **Test keys only.** A Maintainer, Admin or Owner makes Live keys.
* A key must name its permissions, and can hold only what the Embed role holds, even if an Admin edits it later.
* An Embed member sees, changes, rotates and revokes only the keys it made.

An Embed member lands on **API keys**, and its menu shows only **API keys** and **Widget**. The widget's live preview stays off for this role.

### Roles here are not API-key permissions

The roles on this screen govern **people**. API keys carry their own permission presets (**Admin**, **Maintainer**, **Developer**, **Operator**, **Viewer** (the default), **End User**, **Embed backend** and **Custom**), chosen on the key creation dialog. The names overlap, but they are two separate permission models set in two different places: giving a person the Developer role does nothing to a key, and the reverse is also true. See [API keys](api-keys.md).

### The permission matrix

| Resource         | Permissions                                                      |
| ---------------- | ---------------------------------------------------------------- |
| **Connectors**   | create, read, update, delete, write                              |
| **Connections**  | create, read, update, delete, share, decrypt                     |
| **Workflows**    | create, read, update, delete, execute, deploy test, deploy prod  |
| **Users**        | create, read, update, invite, remove                             |
| **Settings**     | read, update, manage                                             |
| **Events**       | create, read, update, delete, replay                             |
| **Secrets**      | read, write, delete                                              |
| **Executions**   | create, read                                                     |
| **Widgets**      | create, read, update, delete                                     |
| **Customers**    | create                                                           |
| **Unified API**  | read, execute, customize                                         |
| **Approvals**    | approve                                                          |
| **AI assistant** | use                                                              |
| **Audit log**    | read                                                             |
| **Billing**      | read, manage                                                     |

### Limits no permission can lift

* **Read the audit log**: only **Owner**, **Admin** and **Auditor**, and only while they hold **read** on Audit log. A custom role or a per-person limit can take it away, but ticking it gives it to no other role.
* **Manage the Unified API catalog**: Platform Admin only. Admin and Owner can read and run the catalog, but not change it.

### Custom roles

**Custom role**, or **Duplicate** on a built-in role, creates a role that *narrows* its parent. You pick the built-in role it is **Based on**, then take permissions away. You can't add permissions the parent doesn't have.

Assign a custom role to a person on [People](people.md), or to a customer tier under [Billing](billing.md). A customer tier is how you control what the people at your customer can do in the embed.

### The permissions worth weighing

`decrypt` on Connections and `read` on Secrets are the two most sensitive permissions in the matrix. Viewer and Auditor hold neither. Operator holds every Connections permission, `decrypt` included, but no Secrets permission.
