---
description: Ask your AI tool to match the widget to your brand, then review the change and save it.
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

# Style your widget with your AI tool

## Overview

This guide explains how to restyle your widget by asking an AI tool, such as Claude or Cursor.

You describe the look you want, and your AI tool opens the change as a draft in **Widget Studio**. Your customers see nothing new until you save it.

## Before you start

Before you style your widget, ensure:

* Your AI tool is [connected to the Fastn MCP server](../build/mcp-gateway/README.md#open-the-connect-dialog).
* You have the **Owner** or **Admin** role, to save the change. A **Developer** can open and try a draft, but not save it.
* Your widget has at least one integration, so you can see the style on a real card. See [Build your widget](../tutorials/saas-admin/building-your-widget.md).

## Restyle the widget

This example changes a widget from the default style to a green brand.

<figure><img src="../.gitbook/assets/screens/widget-style-before.png" alt="The widget before the change: a purple header titled Integrations, and Slack Messages and HubSpot cards with purple, slightly rounded Connect buttons"><figcaption>The widget before the change.</figcaption></figure>

1. Describe the style you want in your AI tool:

   ```
   Using Fastn, restyle my widget. Use #0F766E as the brand color with white text,
   rounder cards and pill-shaped buttons. Change the title to "Connect your tools"
   and the subtitle to "Link the apps your team already uses".
   Open it in Widget Studio so I can review it.
   ```

   **You should see:** **Widget Studio** in the chat, or a link to it. The link works for 20 minutes.

2. Review the draft. To adjust it, use the **Layout**, **Style** and **Features** tabs, or ask your AI tool for another change.

   **You should see:** the new style in the preview, and the message *Showing the assistant's proposed changes. Nothing is live until you save.*

   <figure><img src="../.gitbook/assets/screens/widget-studio-restyle.png" alt="Widget Studio with the Accent settings open: accent #0F766E with white text, and contrast checks of 5.5:1 and 5.2:1 that both pass. The preview shows a green header titled Connect your tools and green pill-shaped Connect buttons. Discard changes and Save are below the settings."><figcaption>The draft in Widget Studio. The <strong>Accent</strong> settings check that the text is easy to read.</figcaption></figure>

3. Click **Save**. To keep your current style instead, click **Discard changes**.

   {% hint style="warning" %}
   Saving changes the widget for all your customers, immediately.
   {% endhint %}

   **You should see:** the new style in **Embed → Widget** ([Open in Fastn](https://app.fastn.dev/widgets)).

## More things to ask for

* *"Match my widget to the colors, font and corners on example.com."*
* *"Make my widget dark, to fit a dark product."*
* *"Add our logo to the widget header: https://example.com/logo.png."*
* *"Hide the search bar in my widget."*

## Build your own layout

For a design that the style settings can't make, such as your own layout, an extra tab or animation, ask your AI tool for a custom page:

```
Using Fastn, build a custom page for my widget with two tabs: Integrations and Alerts.
Open it in Widget Studio so I can review it.
```

Review the page in **Widget Studio**. To make it the widget your customers see, tick **Use as my widget** and click **Publish**.

## See also

* [Style](../embed/widget-builder/style.md): every style setting, and how to change it by hand.
* [Layout](../embed/widget-builder/layout.md): the header text and sections.
* [Embed the widget](../embed/embedding/README.md): add the widget to your product.
