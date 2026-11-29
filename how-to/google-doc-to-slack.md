---
description: >-
  In this guide, you'll create a Google Doc with some content and automatically
  share it to a Slack channel. We'll use Fastn to connect the two apps and make
  the workflow run in just a few steps.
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

# Create a Google Doc and share it to Slack

In this guide, you create a Google Doc with some content and share it to a Slack channel, by asking your AI tool in plain language. Your AI tool reaches both apps through the [Fastn MCP server](../build/mcp-gateway/README.md), using your own accounts.

**Before you start:** you need a Fastn account with the **Developer** role or above, and an AI tool such as Claude or Cursor connected to Fastn. See [Fastn MCP server](../build/mcp-gateway/README.md#how-your-ai-tool-connects).

### Google Docs

* In your AI tool, ask:

  ```
  Using Fastn, connect my Google Docs account.
  ```

* Approve the tool call, open the link it gives you, and authenticate your Google account. Google Docs then appears as `Active` under **Operate → Connections** in Fastn.

### Slack

* Similarly, connect Slack:

  ```
  Using Fastn, connect my Slack account.
  ```

* Approve the tool call, open the link, and sign in to your Slack workspace. You will now see both apps under **Operate → Connections**.

### Creating a Google Doc and sending it to Slack

* In your AI tool, enter a prompt describing the action you want to perform. For example:

  > _Using Fastn, create a Google Doc titled "MCP Server"_

  The AI tool uses Google Docs' **Create Document** action, and **Append Text** if you ask it to add content.

* Next, you can give a command to add content to the document or send it to a Slack channel right away:

  > _Send the doc to Slack channel \*channel\_name\*_

  The AI tool uses Slack's **List Conversations** action to find the channel, then **Post Message** to send the link.

* For every command, your AI tool asks you to confirm before it runs a Fastn tool. Approve it.

Once successful, you will see a success message in your AI tool, and the document's link is posted to the Slack channel.

{% hint style="warning" %}
Messages are posted with your Slack account, and everyone in the channel sees them. Check the channel name in the tool call before you approve it.
{% endhint %}

> This setup allows you to automate and streamline document creation and sharing it across different apps using natural language, making workflows faster and more efficient.

### Troubleshooting

* **Slack refuses the post.** The channel may be private, or Fastn's Slack app is not a member of it. Add the app to the channel in Slack, or pick a channel you can post in.
* **The AI tool does not use Fastn.** Start the message with *Using Fastn*, and check that Fastn is connected in your AI tool.

### What's next

* [Connect Fastn to Cursor and access data from Notion](notion-from-cursor.md)
* [Connect Fastn for task assignment in Jira](assign-jira-issues.md)
* [About Unified Context Layer (Fastn Connect)](../build/fastn-connect.md)
