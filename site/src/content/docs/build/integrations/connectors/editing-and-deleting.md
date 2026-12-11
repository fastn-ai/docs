---
title: Edit, publish, and delete
description: 'What you can change on a connector your workspace owns: editing it, credential verification, adding actions, publishing versions, and deleting it.'
gitbook: build/connectors/editing-and-deleting.md
---

**Build → Integrations → Connectors** → open a connector · [Open in Fastn](https://app.fastn.dev/integrations)

A connector your workspace owns is yours to change: you can edit its settings, add actions, publish new versions to your customers, and delete it. Changes go to a **Test** version first, so customers keep running the **Live** version until you publish.

This page applies only to connectors your workspace **owns**: ones you created from the **Create connector** menu or brought in with **Import from file**. Their card is badged `Custom` and reads *Managed by* followed by your organization's name. Managed connectors (badged `managed`, *Managed by Fastn*) are read-only in your workspace; to change one of their actions, use [Propose an update](/build/integrations/connectors/action-detail#platform-owned-actions-and-propose-an-update).

:::note
**Do this from your AI tool.** Fastn recommends connecting your preferred AI agent, such as Claude, Cursor or VS Code, to the [Fastn MCP server](/build/building-from-your-ai-agent/mcp-gateway) and using its tools to update connectors and add actions to them. For example, ask it: *"Add a List Invoices action to the Acme CRM connector."* To connect your AI agent, see [Connect your AI tool](/build/building-from-your-ai-agent/mcp-gateway#open-the-connect-dialog), or the setup guide for [Claude](/build/building-from-your-ai-agent/mcp-gateway/claude), [Claude Code](/build/building-from-your-ai-agent/mcp-gateway/claude-code), [Cursor](/build/building-from-your-ai-agent/mcp-gateway/cursor), [VS Code](/build/building-from-your-ai-agent/mcp-gateway/vscode) or [any other MCP client](/build/building-from-your-ai-agent/mcp-gateway#how-your-ai-tool-connects).
:::

### Where the controls are

On an owned connector:

* **Header:** the **⋯** menu holds **Edit** and **Delete**.
* **Rail:** the connector's row has **+** (Add action) and a **⋯** menu with **New Folder**, **Import**, **Export All**, **Connect**, **Edit**, and **Delete**.
* **Catalog card:** the **⋯** menu holds **Select**, **Edit**, **Export**, and **Delete** (see [Import and export](/build/integrations/connectors/importing-and-exporting#export-connectors)).
* **Overview → Versions:** each test version has **Publish to live**.

### Edit a connector

**⋯ → Edit** opens **Edit connector**. It has the same Identity, Connection, and Authentication sections as [Create a connector](/build/integrations/connectors/creating-a-connector), plus **Credential verification**.

**Credential verification** checks a credential each time someone connects to the connector. A wrong API key is caught at that moment, instead of failing later in a workflow. It doesn't affect publishing.

| Field | Meaning |
| --- | --- |
| **Verification action** | An action Fastn runs right after someone connects, to prove the credential works. *Only read-only actions with no required inputs can be used.* The default, **None - connections stay unverified**, skips the check. |
| **Success path** | Optional. *A field that must be present in the response. Use this when the provider answers bad credentials with 200 and a login page.* For example `$.id`. |

**Save changes** saves. The footer explains where the change goes: *Changes apply to the test version until you publish.*

### Add an action

**+** next to the connector's name in the rail opens a blank action in the editor:

1. Replace **New Action** with the action's name, and add a description.
2. Choose the method and enter the URL. You can also paste a complete `curl` command into the URL field.
3. Fill in the tabs as described in [Actions](/build/integrations/connectors/action-detail#the-seven-tabs).
4. Click **Create Action**. **Discard** throws the draft away.

The action's slug is derived from its name in camelCase, for example *List Users* becomes `listUsers`, and the action opens at `/integrations/connectors/<connector-slug>/<action-slug>`. After that, edit it in the same editor and click **Save Changes**.

Actions can also be grouped into folders (**⋯ → New Folder** on the connector's rail row).

### Publish a version

Every saved change goes to the connector's **Test** version. Customers keep running the **Live** version until you publish.

1. Open **Overview** and scroll to **Versions**, with **Test** selected.
2. Click **Publish to live** on the version.
3. In **Publish to live?**, click **Publish**. The version becomes the one your customers run; anyone not pinned moves to it immediately.

Customers pinned to another version (see [Version pins](/build/integrations/connectors/inside-a-connector#version-pins)) stay on it. Add a [verification action](#edit-a-connector) before customers rely on the connector, so a bad credential is caught when they connect.

### Restore a version

Each save adds a version with a note of what changed, for example *Updated description, authMethods*. Older versions in the **Versions** list have a **Restore** button.

> This will restore the connector configuration to this version and create a new test version. You can then publish when ready.

**Restore Version** confirms. Customers are not affected until you [publish](#publish-a-version) the new test version.

### Delete a connector

:::caution
Whether you soft delete or permanently delete a connector, every workflow and trigger that uses its connections stops working. Check who uses it on the **Connections** tab before deleting.
:::

**⋯ → Delete** opens **Delete Connector**:

* **Soft delete:** the default. The connector disappears from the catalog. The dialog says it *can be restored*. Every connection on it is disconnected and its credentials are deleted; restoring brings back the connector, not the credentials.
* **Permanently delete (cannot be undone):** tick this box to remove the connector permanently.

After **Delete**, you return to the catalog.
