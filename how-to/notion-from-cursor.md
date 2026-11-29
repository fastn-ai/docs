---
description: Connect Cursor to Fastn, connect your Notion account, and ask Cursor's agent to find and summarize your Notion meeting notes.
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

# Connect Cursor to Notion

## Overview

This guide shows how to connect Cursor to Notion and ask Cursor's agent for data that lives in Notion, such as the summary of a meeting, with no integration code. Cursor reaches Notion through the [Fastn MCP server](../build/mcp-gateway/README.md), using your own Notion account.

The same steps work in Claude, VS Code and every other AI tool the Fastn MCP server supports.

## Before you start

* You have a Fastn account with the **Developer** role or above.
* You have Cursor, signed in.
* You can sign in to the Notion workspace that holds your meeting notes.

## Connect Cursor and Notion

1. Add Fastn to Cursor. Follow [Cursor](../build/mcp-gateway/cursor.md): in Fastn, click **Connect your AI tool**, pick **Cursor**, click **Add to Cursor**, then authenticate.

   **You should see:** Fastn under **Connected** in Cursor's **Customize** → **MCPs**.
2. In a new chat with Cursor's agent, ask it to connect Notion:

   ```
   Using Fastn, connect my Notion account.
   ```

   Approve the tool call. The agent gives you a link; open it, sign in to Notion and approve access. Notion asks which pages to share: include the pages or database that hold your meeting notes.

   **You should see:** the agent confirm that Notion is connected. In Fastn, the connection is listed under **Operate → Connections** with the status `Active`.

## Ask for your meeting notes

1. Ask the agent for the meeting by name:

   ```
   Using Fastn, find the Notion page for the meeting "Weekly product sync" and summarize it.
   ```

   The agent uses Notion's **Search** action to find the page, then **Get Block Children** to read its content. Approve each tool call when Cursor asks.

   **You should see:** the meeting summary in the chat.
2. To work from a database of meetings instead, name the database:

   ```
   Using Fastn, list last week's meetings in my "Meeting notes" database in Notion.
   ```

   The agent uses **Query Data Source** to read the database's rows.

   **You should see:** a list of meeting pages, which you can ask the agent to open or summarize.

{% hint style="warning" %}
The agent can also change Notion, for example add blocks to a page. Review each tool call before you approve it.
{% endhint %}

## Troubleshooting

* **The agent cannot find the page.** Notion only shows Fastn the pages you shared when you connected. Connect again and share the page or database.
* **The agent does not use Fastn.** Start the message with *Using Fastn*, and check that Fastn is under **Connected** in Cursor.

## What's next

* [Create a Google Doc and share it in Slack](google-doc-to-slack.md)
* [Assign Jira issues from your AI tool](assign-jira-issues.md)
* [Fastn Connect](../build/fastn-connect.md): give your own AI agent your customers' apps, the same way.
