---
description: "Connect Intercom to Fastn, build a workflow by describing it, and use Intercom from Claude, ChatGPT or Cursor."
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

# Set up Intercom

Connect your Intercom workspace to Fastn, then build a workflow with it or use it from your AI tool.

### Before you start

* **Who this is for:** an Owner, Admin, Developer or Operator can connect Intercom. Connecting an AI tool needs the Developer role or above.
* **An Intercom account** that can approve access to your workspace.
* **For the Fastn agent:** a Scale or Enterprise plan. On the Launch plan, build from your own AI tool instead, as shown [below](#use-intercom-from-claude-chatgpt-or-cursor).

These steps connect your own Intercom workspace. Your customers connect theirs through the [widget](../../embed/README.md) in your product.

### Connect Intercom

1. Go to **Build → Integrations → Connectors** · [Open in Fastn](https://app.fastn.dev/integrations), search for **Intercom**, and select **Connect** on its card.

   **You should see:** a dialog titled **Connect Intercom**.
2. Under **Auth Method**, choose **OAuth 2.0**. The dialog starts on **Bearer Token**, which is for pasting an Intercom access token instead.

   **You should see:** the **Default** auth provider, which is Fastn's own Intercom app. You do not need to create one.
3. Select **Authorize**, sign in to Intercom in the window that opens, and approve access.

   **You should see:** **Connected** on the Intercom card.
4. Open **Operate → Connections** · [Open in Fastn](https://app.fastn.dev/connections).

   **You should see:** your Intercom connection with the status `Active`.

To have customers sign in through an Intercom app with your own name on it, follow the setup guide on the [Intercom catalog page](../../catalog/it-service/intercom.md).

### Build a workflow by describing it

1. Go to **Integrations → Create integration → Build with fastn agent**.

   **You should see:** a screen headed **Build an integration**.
2. Describe what you want in plain words. Name the apps, what starts the workflow, and what should move. For example:

   > Every hour, find Intercom conversations created since the last run. Add a row for each one to my Google Sheet with the conversation ID, the date and whether it is open.

   **You should see:** questions from the agent if anything is unclear, then a plan to review. If Google Sheets is not connected yet, the agent asks you to connect it in the chat.
3. Read the plan and correct anything that is wrong, then let the agent build and test the workflow.

   **You should see:** the workflow in the [workflow editor](../workflows/README.md), with its results on the **Test cases** tab.
4. Publish it when you are happy with the tests. See [Test and release](../workflows/lifecycle.md).

More on writing a good request: [Build with fastn agent](../agent/README.md#write-a-good-first-message).

### Use Intercom from Claude, ChatGPT or Cursor

Your AI tool can look things up in Intercom, make changes there, and build workflows for you. It connects through the [Fastn MCP server](../mcp-gateway/README.md), and you sign in with your Fastn account, so there is no API key to copy.

1. Add this address to your AI tool, following the guide for [Claude](../mcp-gateway/claude.md), [ChatGPT](../mcp-gateway/chatgpt.md) or [Cursor](../mcp-gateway/cursor.md):

   ```
   https://mcp.fastn.dev/fastn-workspace
   ```

   **You should see:** Fastn listed as connected in your AI tool.
2. Start a new chat and ask for what you need. For example:
   * "Using Fastn, find the Intercom contact with the email ana@example.com."
   * "Using Fastn, add a note to that contact saying the invoice was resent."
   * "Using Fastn, build a workflow that adds new Intercom conversations to a Google Sheet every hour."

   **You should see:** your AI tool ask before it runs a Fastn tool. Read each request before you approve it, because it can change real data in Intercom.

Your AI tool can do what your Fastn role allows and nothing more.

### What you can do with Intercom

| In Intercom | What Fastn can do |
| --- | --- |
| Contacts | Find, create, update, archive, merge and delete contacts. Add notes and tags. |
| Companies | List, create, update and delete companies. Attach contacts to them. |
| Conversations | Search and list conversations, add or remove tags, and turn a conversation into a ticket. |
| Tickets | Create, read and update tickets. List, create and update ticket types. |
| Help center | Search, create, update and delete articles and collections. |
| Workspace | List admins, teams, tags and segments. Read and update custom data attributes. |

For every action and its slug, see the [Intercom catalog page](../../catalog/it-service/intercom.md#actions).

### What's next

* [Connect an app](connect-an-app.md): the connect dialog in detail, for any app.
* [Build from your AI tool](../building-from-your-ai-agent.md): what your AI tool does after you ask for an integration.
* [Test a workflow](../workflows/testing.md): check a workflow before you publish it.
