---
description: >-
  In this guide, you'll learn how to use your AI assistant with Fastn (UCL) to
  assign Jira tasks with natural language; no integration code needed.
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

# Connect Fastn for task assignment in Jira

In this guide, you assign Jira tasks by asking your AI assistant in plain language. Your AI tool reaches Jira through the [Fastn MCP server](../build/mcp-gateway/README.md), using your own Jira account.

**Before you start:** you need a Fastn account with the **Developer** role or above, an AI tool such as Claude or Cursor connected to Fastn (see [Fastn MCP server](../build/mcp-gateway/README.md#how-your-ai-tool-connects)), and a Jira Cloud account that can assign issues in the project.

### Connect your Jira account to Fastn

For this use case, you connect the Jira app, which includes the **Assign Issue** action.

* In your AI assistant, ask:

  ```
  Using Fastn, connect my Jira account.
  ```

* Approve the tool call, open the link it gives you, and authenticate your Jira account. Jira then appears as `Active` under **Operate → Connections** in Fastn.

> ⚠️ You may need to be a Jira project admin or have the right permissions to link your account successfully.

### Use your AI assistant to perform actions

* In the AI assistant, enter a prompt describing the action you want to perform. For example:

  > _Using Fastn, assign "Task Name" to "User's name" in Jira_

* Jira assigns issues by account ID, so the assistant first uses Jira's **Find Users Assignable To Issues** action to find the person, then **Assign Issue**. Approve each tool call.
* Once successful, the task ownership is updated in your Jira workspace.

{% hint style="info" %}
If two people match the name, the assistant should ask which one you mean. Use a full name or an email address to avoid assigning the wrong person.
{% endhint %}

> This setup allows you to automate and streamline task management in Jira using natural language, making workflows faster and more efficient.

### Troubleshooting

* **Jira refuses the assignment.** Your Jira account needs the **Assign issues** permission in that project, and the person needs **Assignable user**. Ask your Jira admin.
* **The assistant does not use Fastn.** Start the message with *Using Fastn*, and check that Fastn is connected in your AI tool.

### What's next

* [Connect Fastn to Cursor and access data from Notion](notion-from-cursor.md)
* [Create a Google Doc and share it to Slack](google-doc-to-slack.md)
* [About Unified Context Layer (Fastn Connect)](../build/fastn-connect.md)
