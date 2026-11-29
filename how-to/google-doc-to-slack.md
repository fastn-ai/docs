---
description: Ask your AI tool to create a Google Doc and post its link in a Slack channel, through the Fastn MCP server.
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

# Create a Google Doc and share it in Slack

## Overview

This guide shows how to ask your AI tool, in plain language, to create a Google Doc and post its link in a Slack channel. Your AI tool reaches both apps through the [Fastn MCP server](../build/mcp-gateway/README.md), using your own accounts, with no integration code.

The examples use Claude. Cursor, VS Code and every other AI tool the Fastn MCP server supports work the same way.

## Before you start

* You have a Fastn account with the **Developer** role or above.
* Your AI tool is connected to Fastn. See [Fastn MCP server](../build/mcp-gateway/README.md#how-your-ai-tool-connects), or the guide for [Claude](../build/mcp-gateway/claude.md).
* You can sign in to Google and to your Slack workspace.

## Connect Google Docs and Slack

1. In a new chat, ask your AI tool to connect both apps:

   ```
   Using Fastn, connect my Google Docs and Slack accounts.
   ```

   Approve the tool calls. For each app, the AI tool gives you a link; open it, sign in and approve access.

   **You should see:** both connections listed under **Operate → Connections** in Fastn, with the status `Active`.

## Create the doc and share it

1. Ask for the document:

   ```
   Using Fastn, create a Google Doc titled "Launch plan" with a short outline: goals, timeline, owners.
   ```

   The AI tool uses Google Docs' **Create Document** action, then **Append Text** to add the outline. Approve each tool call.

   **You should see:** the new doc's link in the chat, and the doc in your Google Drive.
2. Ask it to share the doc in Slack:

   ```
   Using Fastn, post the link to that doc in the #product channel in Slack.
   ```

   The AI tool uses Slack's **List Conversations** action to find the channel, then **Post Message** to send the link.

   **You should see:** the message with the doc's link in the Slack channel.

You can also ask for both in one message: *Using Fastn, create a Google Doc titled "Launch plan" and post its link in #product.*

{% hint style="warning" %}
Messages are posted with your Slack account, and everyone in the channel sees them. Check the channel name in the tool call before you approve it.
{% endhint %}

## Troubleshooting

* **Slack refuses the post.** The channel may be private, or Fastn's Slack app is not a member of it. Add the app to the channel in Slack, or pick a channel you can post in.
* **The AI tool does not use Fastn.** Start the message with *Using Fastn*, and check that Fastn is connected in your AI tool.

## What's next

* [Connect Cursor to Notion](notion-from-cursor.md)
* [Assign Jira issues from your AI tool](assign-jira-issues.md)
* [Fastn Connect](../build/fastn-connect.md): give your own AI agent your customers' apps, the same way.
