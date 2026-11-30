---
description: Build and test your first integration from your AI tool. About five minutes, no code.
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

# Quickstart: build your first integration

### Overview

In this quickstart, your AI tool builds an integration that posts each new HubSpot contact to a Slack channel. Then you test it without touching real data. It takes about five minutes and needs no code.

You will:

1. [Connect your AI tool to Fastn](#step-1-connect-your-ai-tool-to-fastn).
2. [Describe the integration](#step-2-describe-the-integration).
3. [Connect HubSpot and Slack](#step-3-connect-hubspot-and-slack).
4. [Answer the agent's questions](#step-4-answer-the-agents-questions).
5. [Find the workflow the agent built](#step-5-find-the-workflow-the-agent-built).
6. [Run a test without touching real data](#step-6-run-a-test-without-touching-real-data).

This quickstart is for anyone on your team who builds integrations. It helps to know what [connectors and workflows](concepts.md) are, but you don't need to.

### Before you start

* **A Fastn account.** Sign up at [app.fastn.dev](https://app.fastn.dev/?signup=1). The free Launch plan is enough.
* **Set up Fastn finished, at least step 2.** Until you've picked your integrations in [Set up Fastn](onboarding/README.md), the agent starts with those setup questions instead of building.
* **An AI tool that supports MCP,** such as Claude, Cursor or VS Code.
* **A HubSpot account and a Slack workspace** you can sign in to.

### Step 1: Connect your AI tool to Fastn

Your AI tool builds the integration through the Fastn MCP server, a connection that gives it Fastn's tools.

1. In the Fastn dashboard, click **Connect your AI tool** in the top bar.
2. Choose your AI tool and follow the steps shown for it.
3. Sign in with your Fastn account when your AI tool asks. No API key is needed.
4. In Claude, open a new chat, click **+** → **Connectors**, and switch **fastn** on. This is the connector you just added, for `https://mcp.fastn.dev/fastn-workspace`. For other AI tools, see their page under [Fastn MCP server](../build/mcp-gateway/README.md).

   {% hint style="warning" %}
   Claude only uses Fastn in a chat where **fastn** is switched on. Without it, Claude has none of Fastn's tools and can't build the integration.
   {% endhint %}

<figure><img src="../.gitbook/assets/screens/connect-your-ai-tool.webp" alt="The Connect your AI tool dialog: Claude recommended with Add to Claude, tiles for other AI tools, the MCP server URL https://mcp.fastn.dev/fastn-workspace with Copy, and OAuth 2.0 sign-in with no API key"><figcaption>The <strong>Connect your AI tool</strong> dialog.</figcaption></figure>

**You should see:** Fastn's tools listed in your AI tool. In Claude, **fastn** is switched on under **+** → **Connectors**.

### Step 2: Describe the integration

Open a new chat in your AI tool and send this message:

> Using Fastn, when a new contact is created in HubSpot, post their name and email in our #sales Slack channel.

**You should see:** the agent finds HubSpot and Slack in Fastn, and gives you a link to connect them. In Claude, the link may open as a panel in the chat.

### Step 3: Connect HubSpot and Slack

The agent builds and tests on sandbox connections, so it never touches your live accounts while it works. You connect both apps on one page.

1. Open the link, or use the panel.

   **You should see:** a preview of a widget with HubSpot and Slack. The agent created it for this integration, as a draft your customers can't see.

2. For each app, click **Connect**. Keep **Environment** set to **Sandbox**, sign in to the app, and approve access.

   Sandbox connections are free up to your plan's allowance, and are deleted after 7 days.

Never paste passwords or API keys into the chat.

**You should see:** the agent confirms that both apps are connected.

### Step 4: Answer the agent's questions

The agent asks only what it can't work out itself, in one set of questions, with its recommended answer already selected.

1. When it asks whether the integration is for **yourself**, on your own accounts, or for **your customers**, on their accounts, choose yourself. This quickstart posts to your own Slack channel.

   Either way, the agent builds the integration into the widget from step 3. Your answer decides whose accounts the integration uses:

   | Answer | Whose accounts it uses | When to choose it |
   | --- | --- | --- |
   | For yourself | The accounts you connected in step 3 | An automation for your own team, like this one |
   | For your customers | Each customer connects their own accounts in the widget | An integration you offer in your product. See [Embedding quickstart](../tutorials/developer/embedding-quickstart.md). |

2. Answer any other questions, or keep the recommended answers.
3. If the agent asks you to approve the field mappings or the test cases, review them and approve.

**You should see:** the agent writes the workflow, runs its test cases, and says when it's done.

### Step 5: Find the workflow the agent built

Open **Build → Integrations → Workflows** ([Open in Fastn](https://app.fastn.dev/integrations?tab=workflows)) and click the new workflow.

<figure><img src="../.gitbook/assets/screens/workflow-code-and-test-cases.png" alt="A workflow open in the editor: its JavaScript code in the middle, and the Test cases tab on the right listing 9 test cases, all passing, grouped as happy-path, edge-cases, failure, idempotency, ambiguity-review and trigger-fire"><figcaption>The workflow's code, with its test cases on the <strong>Test cases</strong> tab.</figcaption></figure>

**You should see:** the workflow's code, with its test cases listed.

### Step 6: Run a test without touching real data

A **Fully Mock** run uses stored sample responses instead of calling HubSpot and Slack, so nothing is written to either app.

1. Click the **Test** tab.
2. Click **Use contract** to fill in a sample input.
3. In the list next to the run button, select **Fully Mock**.
4. Click **Run Fully Mock**.

<figure><img src="../.gitbook/assets/screens/workflow-test-fully-mock.png" alt="The Test tab with Use contract, the mode set to Fully Mock and the Run Fully Mock button. Below, a sample ctx.input, then the run summary (1 step, 1 OK, 0 errors) and the Output tab marked FULLY MOCK and OK"><figcaption>A <strong>Fully Mock</strong> run: the sample input at the top, the result below.</figcaption></figure>

**You should see:** the run's output, with each step and its result.

You've built and tested your first integration. Along the way, the agent also published the workflow, added the trigger that starts it when a contact is created, and attached both to the widget from step 3. Its last message tells you how to open that widget.

The field mappings you approved in step 4 are saved with the widget, not written into the workflow's code. To change them later, such as which Slack channel it posts to, open the widget under **Embed → Widget**, or ask the agent.

Nothing goes live for your customers until you deploy it.

### Next steps

* [Test and release](../build/workflows/lifecycle.md): deploy the workflow to Live.
* [Triggers](../build/triggers/README.md): how the trigger the agent added starts each run.
* [Embedding quickstart](../tutorials/developer/embedding-quickstart.md): offer the integration to your customers inside your product.
