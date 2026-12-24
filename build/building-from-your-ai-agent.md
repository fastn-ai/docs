---
description: What your AI tool does after you ask it for an integration, where the result lands in Fastn, and how to test it.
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

# Build from your AI tool

Once Fastn is connected to your AI tool through the [Fastn MCP server](mcp-gateway/README.md), you can ask for an integration in the chat. Whichever AI tool you use, it follows Fastn's integration-builder playbook, which Fastn serves to your AI tool and can update over time. A typical run follows these steps, with something for you to approve along the way. The exact steps come from the playbook, so they can differ from this table as Fastn updates it.

<figure><img src="../.gitbook/assets/screens/mcp-server.webp" alt="Embed, MCP server: Claude recommended with Add to Claude, tiles for eleven other AI tools, the MCP server URL https://mcp.fastn.dev/fastn-workspace with Copy, and the note that sign-in is OAuth 2.0 with dynamic client registration and needs no API key"><figcaption><strong>Embed → MCP server</strong>, also opened from <strong>Connect your AI tool</strong> in the top bar.</figcaption></figure>

| Step | What your AI tool does | What you do |
| --- | --- | --- |
| 1. Understand | Checks who you are and what's already in your workspace | Approve the read-only Fastn calls |
| 2. Plan | Picks the connectors and recommends a plan | Answer its business questions; the recommendation is pre-selected |
| 3. Map (only when data moves between apps) | Proposes field mappings and filters | Approve them on the review page it links to |
| 4. Test cases | Writes acceptance tests for the whole integration | Approve them on the review page; this is the go-ahead to build |
| 5. Build | Builds, tests, and publishes each workflow, sets its trigger, and can set up a widget | Confirm how often it runs, and any test that writes more than a couple of live records |
| 6. Verify | Runs the approved tests and checks real runs | Read its report: what's running, what passed, what's left |

If an account isn't connected yet, your AI tool stops and sends a connect link. Enter credentials there, never in the chat.

This is the same idea as the in-app [Fastn agent](agent/README.md), run from the AI tool you already use, and it uses no Fastn AI credits.

### Where the result lands in Fastn

| What | Where |
| --- | --- |
| The workflows | **Build → Integrations → Workflows** |
| Tests and their results | Open the workflow → **Test cases** |
| Every run | Open the workflow → **Executions** |
| What your customers see | **Embed → Widget** (style, embed, publish) |

### Test it

Test from your AI tool or from your widget, not from the workflow editor.

* **From your AI tool:** ask in the same chat, for example *"Run all the test cases for the invoice integration and tell me what passed."* It runs every approved test case and reports back.
* **From the widget:** connect a test account in your widget and let the integration run, the way your customers use it.

Each run then shows under the workflow's **Executions**.

### Let your product's AI agent manage integrations

The Fastn MCP server is for you and your team. If your product has its own AI agent, you can also let it set up and manage integrations for your customers, through the widget MCP server. Your customers then ask your agent to connect an app, turn on an integration or check a run, instead of opening the widget.

**Before you start**, you need:

* The **Developer** role or above in Fastn to choose the tools, and **Owner**, **Admin**, **Maintainer**, **Developer** or **Embed** to create the API key your agent uses.
* At least one integration in your widget.

1. Choose the tools your agent gets.

   Go to **Embed → MCP server → Your customers' widget**, turn on the tools your agent needs under **Agent tools**, and click **Save**. See [Widget MCP server](widget-mcp-server.md#turn-on-tools-for-your-agent).

   **You should see:** each group shows how many of its tools are on, for example **2 of 2**.

2. Connect your agent.

   Create an API key and send it, with the customer's id, on every request to `https://mcp.fastn.dev/fastn-workspace/widget`. See [Connect your AI agent to the widget MCP server](../how-to/connect-your-agent.md).

   **You should see:** your agent lists its tools, and they act on that one customer only.
