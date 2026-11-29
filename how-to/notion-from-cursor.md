---
description: >-
  In this guide, you'll learn how to connect Fastn (UCL) to Cursor and use its
  AI assistant to retrieve a summary from Notion for a specific meeting; all
  without writing any integration code.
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

# Connect Fastn to Cursor and access data from Notion

In this guide, you connect Cursor to Fastn and use Cursor's AI assistant to fetch a meeting summary from Notion. Cursor reaches Notion through the [Fastn MCP server](../build/mcp-gateway/README.md), using your own Notion account. No integration code needed.

**Before you start:** you need a Fastn account with the **Developer** role or above, Cursor installed and signed in, and access to the Notion workspace that holds your meeting notes.

### Connect Cursor to Fastn

* Download and install the latest version of [Cursor](https://cursor.com) on your desktop, and sign in.
* In Fastn, click **Connect your AI tool** in the top bar, pick **Cursor**, and click **Add to Cursor**.
* Cursor opens **Install MCP server?** with the server URL `https://mcp.fastn.dev/fastn-workspace` filled in. Click **Install**, then **Authenticate**, and sign in to Fastn in your browser.
* You should now see Fastn listed as **Connected** in Cursor under **Customize** → **MCPs**.

To add Fastn to Cursor by hand instead, see [Cursor](../build/mcp-gateway/cursor.md#add-it-by-hand).

### Connect your Notion account to Fastn

* In Cursor, click **Toggle AI Pane** to open the assistant, and ask:

  ```
  Using Fastn, connect my Notion account.
  ```

* Approve the tool call. The assistant gives you a link: open it, sign in to Notion, and approve access. Notion asks which pages to share, so include the pages or database that hold your meeting notes.
* Your Notion account now appears as `Active` under **Operate → Connections** in Fastn.

### Use Cursor to fetch a meeting summary from Notion

* In the assistant, give a command like:

  ```
  Using Fastn, fetch the summary from Notion for the meeting titled "Meeting Name"
  ```

* The assistant uses Notion's **Search** action to find the page, then **Get Block Children** to read its content. If your meetings live in a database, it uses **Query Data Source**. Approve each tool call when Cursor asks.
* The meeting summary appears directly in your AI pane, ready for review or further processing.

{% hint style="warning" %}
The assistant can also change Notion, for example add blocks to a page. Review each tool call before you approve it.
{% endhint %}

### Troubleshooting

* **The assistant cannot find the page.** Notion only shows Fastn the pages you shared when you connected. Connect again and share the page or database.
* **The assistant does not use Fastn.** Start the message with *Using Fastn*, and check that Fastn is **Connected** in Cursor.

You can follow the same steps in Claude, VS Code, or any other AI tool the [Fastn MCP server](../build/mcp-gateway/README.md#how-your-ai-tool-connects) supports.

### What's next

* [Create a Google Doc and share it to Slack](google-doc-to-slack.md)
* [Connect Fastn for task assignment in Jira](assign-jira-issues.md)
* [About Unified Context Layer (Fastn Connect)](../build/fastn-connect.md)
