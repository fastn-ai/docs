---
title: Widget builder
description: What the widget is, and how the widget builder sets its integrations, layout, style and features.
gitbook: embed/widget-builder/README.md
---

**Embed → Widget** · [Open in Fastn](https://app.fastn.dev/widgets)

The **widget** is a ready-made integrations page that you embed in your product, styled to match your brand. Your customers use it to browse the integrations you offer, sign in to their own apps and turn integrations on, without leaving your product or creating a Fastn account. For example, a project management tool can put the widget on its Settings page, so each customer connects their own Slack workspace and turns on an integration that posts new tasks to a Slack channel.

You set up the widget in the **widget builder**: which integrations it offers, how it looks and what customers can do in it. Your developers then put it in your product using the **Embed** tab, which has its [own page](/embed/embedding).

![Stage 2, Publish: the product owner adds integrations to the widget catalog and chooses what customers may change](/assets/lifecycle/fastn-lifecycle-2-publish.svg "Where this fits: stage 2 of the integration lifecycle")

:::note
**Do this from your AI tool.** Fastn recommends connecting your preferred AI agent, such as Claude, Cursor or VS Code, to the [Fastn MCP server](/build/building-from-your-ai-agent/mcp-gateway) and using its tools to create and update your widget. For example, ask it: *"Add the HubSpot contact sync integration to my widget."* To connect your AI agent, see [Connect your AI tool](/build/building-from-your-ai-agent/mcp-gateway#open-the-connect-dialog), or the setup guide for [Claude](/build/building-from-your-ai-agent/mcp-gateway/claude), [Claude Code](/build/building-from-your-ai-agent/mcp-gateway/claude-code), [Cursor](/build/building-from-your-ai-agent/mcp-gateway/cursor), [VS Code](/build/building-from-your-ai-agent/mcp-gateway/vscode) or [any other MCP client](/build/building-from-your-ai-agent/mcp-gateway#how-your-ai-tool-connects).
:::

### The builder

Opening **Embed → Widget** takes you straight into the builder. There is no list of widgets.

![The Widget builder: Layout, Style, Features and Embed tabs on the left with Integrations (3) listing Linear + Confluence and Akeneo PIM, Custom pages (0), and Save and publish; on the right a Live preview at Tablet size with language English, Default widget and View as admin, showing the Integrations widget with Connect buttons](/assets/screens/widget-builder.webp "The builder on the left, a live preview of what your customer sees on the right.")

The left panel has four tabs:

* **Layout:** the header text and which sections show. See [Layout](/embed/widget-builder/layout).
* **Style:** colors, fonts and shapes, to match your brand. See [Style](/embed/widget-builder/style).
* **Features:** optional things your customers can do in the widget, and who can do what. See [Features](/embed/widget-builder/features).
* **Embed:** the code your developers use to put the widget in your product. See [Embed the widget](/embed/embedding).

Below the tabs is the list of [integrations](#integrations) the widget offers. The right panel is the [live preview](#live-preview), which updates as you make changes.

### Integrations

The **INTEGRATIONS** panel lists what the widget offers, with a count. This list is what your customers browse. Everything else in the builder changes how the widget looks and behaves, not what it offers.

Each row shows:

* **Logos and name:** the apps the integration uses. An integration that moves data between two apps shows both logos and a direction marker, such as `Dynamics 365 F&O → BigCommerce B2B  outbound →`.
* **Status dot:** **draft** or **active**.
* **Pencil:** opens **Edit Integration**, where most of an integration's setup lives. See [Edit integration](/embed/widget-builder/edit-integration).
* **Trash:** deletes the integration from every customer's widget at once. See [Delete an integration](/embed/widget-builder/edit-integration#delete-an-integration).

#### Add integrations

**Add** opens the **Add Integrations** dialog, with two tabs:

* **Apps:** **Select connectors**, to add individual apps from your catalog.
* **Unified:** add a [unified API](/build/integrations/unified-apis) category instead of one connector at a time.

On the **Apps** tab, **Scope:** offers **Organization level** (the default, captioned "Shared connections") or **User level** ("Per-customer connections"). The choice is saved on each integration you create, where it sets the integration's sync direction and the context given to AI agents. It does not share or separate connections. Which customer's connections an integration uses comes from the token the widget runs with. See [Embed the widget](/embed/embedding).

### Live preview

The right panel shows what your customers see. The toolbar reads **Live preview** · *what your customer sees*, and has these controls:

* **Mobile / Tablet / Desktop:** switches the preview width. **Tablet** is selected by default.
* **Customer selector:** reads **View as admin** until you pick a customer. Pick one to show the widget with that customer's real connections instead of a mock-up. The assistant launcher stays disabled until you pick a customer.
* **Preview:** opens the widget full page in a new tab (`/widgets/hub`), for the customer you picked. It needs a Fastn login, so it is for you and your team, not a link to send to a customer.

In the preview, each integration shows its app icons and name, its connection status, and one action: **Connect** if the customer has not set it up yet, or **Manage** once they have. When the apps list is the only tab, the tab bar is hidden. At the bottom, the **Powered by fastn** footer shows unless you turned it off on the [Tokens](/embed/widget-builder/style#tokens) sub-tab.

### Save, discard and reset

The badge in the builder header reads **Live** when everything is saved, and **Unsaved changes** while you have edits pending. The footer at the bottom of the builder has three buttons:

* **Save and publish:** publishes your changes to the live widget.
* **Discard changes:** shown only while you have unsaved edits. It puts the builder back to the configuration that is published now. Nothing your customers see changes.
* **Reset:** replaces the whole widget with the defaults. It is not undo. **Widget actions** ⋯ → **Reset to defaults** in the builder header does the same thing.

:::caution
**Reset replaces your widget with the defaults for every customer, immediately.** **Reset** and **Reset to defaults** both open the **Reset widget to defaults?** dialog. After you type `RESET`, they throw away the whole configuration (sections, integrations, templates and theme) and publish the defaults to every customer using the widget. It cannot be undone. To drop edits you have not saved, use **Discard changes** instead.
:::

### In this section

* [Build your widget](/embed/widget-builder/building-your-widget): set up the widget step by step.
* [Edit integration](/embed/widget-builder/edit-integration): every setting in the **Edit Integration** dialog.
* [Layout](/embed/widget-builder/layout): the header text and the sections customers see.
* [Style](/embed/widget-builder/style): theme, colors, type, shape and design tokens.
* [Features](/embed/widget-builder/features): optional features and customer access rules.
