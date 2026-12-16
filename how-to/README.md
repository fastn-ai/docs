---
description: Step-by-step recipes for the most common tasks, each with working code.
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

# How-to guides

Each guide solves one task from start to finish, with code you can copy. They assume you have done the [Quickstart](../getting-started/quickstart.md) and have an API key (see [Authentication](../tutorials/developer/authentication-and-api-keys.md)).

| Guide | What you end up with |
| --- | --- |
| [Read and write a customer's CRM records](crm-records.md) | Your backend finds, creates, and updates contacts in whichever CRM a customer connected, with the same code for HubSpot, Salesforce, and others |
| [Run an integration for one customer](run-for-a-customer.md) | Your backend runs a workflow for a named customer and reads the result |
| [Start an integration from your product's events](events-from-your-product.md) | An event in your product, such as a new order, starts a workflow for that customer |
| [Connect your AI agent to the widget MCP server](connect-your-agent.md) | Your product's AI agent sets up and manages integrations for each customer |
| [Connect Fastn to Cursor and access data from Notion](notion-from-cursor.md) | Cursor's agent finds and summarizes your Notion meeting notes |
| [Create a Google Doc and share it to Slack](google-doc-to-slack.md) | Your AI tool creates a doc and posts its link in a Slack channel |
| [Connect Fastn for task assignment in Jira](assign-jira-issues.md) | Your AI tool assigns Jira issues from a plain-language request |
| [Style your widget with your AI tool](style-your-widget.md) | Your widget matches your brand, from a plain-language request |

More task guides:

* [Let a customer use their integrations from Claude](../embed/embedding/customer-mcp-url.md)
* [Create a connection with credentials you already hold](../embed/embedding/integration-flow.md#create-a-connection-for-a-customer)
* [Get alerted when a run fails](../operate/alerts.md)
* [Code samples](../reference/code-samples.md): every sample in these docs, by task and language
