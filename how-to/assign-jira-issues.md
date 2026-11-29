---
description: Ask your AI tool to assign Jira issues in plain language, through the Fastn MCP server.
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

# Assign Jira issues from your AI tool

## Overview

This guide shows how to assign a Jira issue by asking your AI tool, for example *Assign PROJ-42 to Maya*. Your AI tool reaches Jira through the [Fastn MCP server](../build/mcp-gateway/README.md), using your own Jira account, with no integration code.

The examples use Claude. Cursor, VS Code and every other AI tool the Fastn MCP server supports work the same way.

## Before you start

* You have a Fastn account with the **Developer** role or above.
* Your AI tool is connected to Fastn. See [Fastn MCP server](../build/mcp-gateway/README.md#how-your-ai-tool-connects), or the guide for [Claude](../build/mcp-gateway/claude.md).
* You have a Jira Cloud account that can assign issues in the project.

## Connect Jira

1. In a new chat, ask your AI tool to connect Jira:

   ```
   Using Fastn, connect my Jira account.
   ```

   Approve the tool call. The AI tool gives you a link; open it, sign in to Atlassian and approve access for your Jira site.

   **You should see:** the Jira connection under **Operate → Connections** in Fastn, with the status `Active`.

## Assign an issue

1. Ask for the assignment by issue key and person:

   ```
   Using Fastn, assign PROJ-42 to Maya Patel in Jira.
   ```

   Jira assigns issues by account ID, not by name. The AI tool uses Jira's **Find Users Assignable To Issues** action to find the person's account ID, then **Assign Issue**. Approve each tool call.

   **You should see:** the AI tool confirm the change, and Maya Patel as the assignee on PROJ-42 in Jira.

{% hint style="info" %}
If two people match the name, the AI tool should ask which one you mean. Use a full name or an email address to avoid assigning the wrong person.
{% endhint %}

## Troubleshooting

* **Jira refuses the assignment.** Your Jira account needs the **Assign issues** permission in that project, and the person needs **Assignable user**. Ask your Jira admin.
* **The AI tool does not use Fastn.** Start the message with *Using Fastn*, and check that Fastn is connected in your AI tool.

## What's next

* [Connect Cursor to Notion](notion-from-cursor.md)
* [Create a Google Doc and share it in Slack](google-doc-to-slack.md)
* [Fastn Connect](../build/fastn-connect.md): give your own AI agent your customers' apps, the same way.
