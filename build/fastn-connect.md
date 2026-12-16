---
description: "Fastn Connect, formerly the Unified Context Layer (UCL), handles routing, context and multitenancy so your AI agents reach apps securely."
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

# About Unified Context Layer (Fastn Connect)

## What is it?

Unified Context Layer (UCL) is a secure, scalable integration layer that connects AI agents to real-world tools and data, so they can go beyond suggestions and take action. In Fastn, UCL is called **Fastn Connect**: Fastn's MCP gateway, at `https://mcp.fastn.dev/<your-org>`.

Think of it as a universal remote control for AI agents, letting them interact with real-world tools and services while maintaining security and proper access controls. UCL brings the Model Context Protocol (MCP) to life with a fully managed server that handles authentication, routing, multitenancy, and context management out of the box.

### Why do SaaS companies need UCL?

SaaS platforms serve many customers, and each customer often uses a different mix of tools, CRMs, ticketing apps, and messaging apps. To make AI agents truly effective inside a SaaS product, they need to connect to each customer's unique stack securely and in real time.

UCL handles this complexity out of the box. It enables you to support integrations for every customer while managing authentication, routing, and user isolation. So, whether one customer uses **Salesforce** and **Slack** and another uses **HubSpot** and **Microsoft Teams**, their AI agents can still act within the right context and without requiring any code changes.

### Why do enterprise companies need UCL?

Enterprises need more than just secure integrations. They need permission-aware agents that act with the right access for each team. For example, marketing might need access to content tools, while IT needs infrastructure access, each with the right boundaries.

With UCL, every call an agent makes is checked against your policies, runs with the right account, and is logged, so each agent stays within the access it was given.

**Imagine this:** you are building a task reminder feature for your SaaS product. Your customers use different tools to receive notifications:

* **Customer A** prefers **Slack**.
* **Customer B** relies on **Microsoft Teams**.
* **Customer C** wants reminders via **Gmail**.

**The challenge with MCP:** using Model Context Protocol (MCP) alone, you can standardize how agents describe actions, but you're still responsible for building the infrastructure to execute them. Each customer, tool, or environment requires a separate setup:

* Custom logic for routing
* Manual integration for each tool
* Repeated work for every user

This quickly becomes brittle, time-consuming, and hard to scale in production.

**How UCL solves this:** the Unified Context Layer (UCL) accepts MCP-formatted commands and connects with everyday apps like Slack, Notion, Jira, and more. Each customer can have multiple users, each with access to different tools based on the enabled actions (for example, sending a message or assigning a task).

UCL does the heavy lifting:

* Detects the user and user context.
* Routes the command to the correct tool, like Slack, Teams, or Notion.
* Manages authentication, retries, and logging in the background.

You don't need to write separate logic for each user or app. UCL ensures the right action happens in the right context.

**Result:**

* Reduced development and maintenance effort
* Scalable, multi-user support out of the box
* More reliable and flexible integrations

A user interacts with an AI assistant to trigger an intent (for example, sending a task reminder). The assistant securely connects to UCL to retrieve the user-specific context. UCL processes the request, selects the right tool based on that customer's connected apps, and executes the action (like sending a message via Slack, Teams, or Gmail). Finally, the result is sent back to the assistant, which delivers the response to the user.

## How UCL works

1. **Understands AI commands.** Accepts MCP-formatted commands from AI agents or user interfaces.
2. **Detects context.** Identifies the correct user and customer context for each command.
3. **Connects to apps.** Uses that customer's connected apps to reach the right tool.
4. **Executes securely.** Performs the action with built-in routing, authentication, and user-based access.

### Why this approach works

UCL enables routing without the need for hardcoded logic or manual segmentation. You benefit from:

* Simplified integration logic
* Centralized context and configuration
* Consistent data isolation and security
* Faster scalability across varied customer environments

This allows your team to deliver secure, tailored experiences to every customer, without reinventing your workflow for each use case.

## How does UCL complement MCP?

UCL builds on MCP's basic protocol by providing a production-ready platform that handles the requirements of real products. While MCP offers the foundational protocol for AI-tool interactions, UCL delivers a fully managed solution with built-in multitenancy, security, and monitoring.

The key difference is that UCL removes the burden of infrastructure management and security implementation from developers, allowing them to focus on building AI features while UCL handles integration, authentication, and user isolation.

| Feature / aspect | **Model Context Protocol (MCP)** | **UCL (Fastn Connect)** |
| --- | --- | --- |
| **Definition** | The open protocol that standardizes how AI interacts with tools and data | Fully managed platform that implements MCP in a scalable, secure way |
| **Purpose** | Enable AI agents to securely access external apps | Make MCP practical for real-world SaaS products and teams |
| **Hosting** | Self-hosted / DIY | Fully hosted and maintained by Fastn |
| **Security model** | Protocol-level definitions (for example, tokens and scopes) | Each call checked against your policies, with per-customer isolation and logging |
| **Multitenancy** | Not provided out of the box | Built in, with per-customer isolation and routing |
| **Integration management** | Requires custom implementation | Centralized dashboard, logs, and configuration in Fastn |
| **Developer effort** | High; needs setup, infrastructure, and glue code | Low; ready to use with the Fastn MCP gateway and [SDK](../reference/sdk/README.md) |
| **Use case fit** | Good for experimentation or single-user setups | Ideal for SaaS teams needing scalable AI integrations for every customer |
| **Extensibility** | Open protocol; customizable | Supports [custom connectors](connectors/creating-a-connector.md) and full API access |
| **Standard compliance** | Protocol only | MCP-compliant implementation |

## Why is UCL the game-changer?

UCL extends the Model Context Protocol (MCP) into a production-ready platform that addresses the practical demands of SaaS integration at scale. It enables AI agents to operate securely, contextually, and reliably across many customers.

#### Embedding: integration within your product

UCL enables native integration with apps directly within your SaaS product. Your customers connect their apps in the [widget](../embed/README.md) inside your product, or from their own AI client with a [customer MCP URL](../embed/embedding/customer-mcp-url.md), while UCL handles the complexity in the background.

#### Multitenancy: native support for isolated customers

UCL is built for multitenancy. Each customer operates within an isolated environment, with separate credentials and data contexts. This removes the need for multiple deployment instances and keeps operation consistent and secure as your customer base grows. See [Customers and isolation](../tutorials/developer/understanding-tenancy.md).

#### Monitoring: centralized observability

UCL gives you visibility into integration activity across users. Every call is logged, so your team can track usage, find issues early, and keep integrations reliable, without additional infrastructure.

#### Security: built-in isolation and access control

Security is fundamental to UCL. Each customer's connections and credentials are kept apart and never shared, and every request is authenticated and checked against your policies, so actions taken through AI agents stay within what you allow.

## UCL and the Fastn MCP server

UCL is for AI agents that work in your customers' apps. To build integrations, or to let an agent manage them, use a different address:

| Address | What it is for | Who connects |
| --- | --- | --- |
| `https://mcp.fastn.dev/<your-org>` | **UCL (Fastn Connect)** (this page): AI agents use each customer's connected apps as tools | Your AI agents |
| `https://mcp.fastn.dev/fastn-workspace` | **Fastn MCP server**: build and manage integrations from a chat | Your team, from Claude, Cursor, or another AI tool. See [Fastn MCP server](mcp-gateway/README.md) |
| `https://mcp.fastn.dev/fastn-workspace/widget` | **Widget MCP server**: AI agents set up and manage a customer's integrations, as the customer would in the widget | Your AI agents. See [Connect your AI agent to the widget MCP server](../how-to/connect-your-agent.md) |

## How UCL works in real scenarios

* [Connect Fastn to Cursor and access data from Notion](../how-to/notion-from-cursor.md)
* [Create a Google Doc and share it to Slack](../how-to/google-doc-to-slack.md)
* [Connect Fastn for task assignment in Jira](../how-to/assign-jira-issues.md)
