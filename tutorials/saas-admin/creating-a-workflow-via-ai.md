---
description: "Describe a workflow in plain words and the Fastn agent sets up the connectors, auth, field mapping and tests, then writes the code."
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

# Create a workflow with the Fastn agent

The **Fastn agent** is Fastn's own builder. You describe the workflow, what data to sync and between which apps, and it sets up the connectors, handles authentication, maps the fields, writes test cases, and then produces the workflow code and a diagram of it.

### Before you start

* The **Owner**, **Admin**, **Maintainer** or **Developer** role. An Operator can use the assistant but can't build.
* A paid plan (Scale or Enterprise), unless Fastn has turned building on for your organization. On Launch you can still ask the agent questions, and you can build from your own AI tool through the [Fastn MCP server](../../build/mcp-gateway/README.md). See [Build with fastn agent](../../build/agent/README.md).
* The [Quickstart: your first integration](../../getting-started/quickstart.md), so you know what workflows and triggers are.

### Where to start

There are two ways in, and both open the same screen:

* **Integrations → Create integration → Build with fastn agent** (`/agent`).
* The **What should your customers be able to do?** prompt on **Home**. Type your request there and send it.

The screen is headed **Build an integration**. On the left, the **Sessions** rail keeps every earlier build with its full conversation; **New session** starts a fresh one. Under **Start from an example** there are four example cards you can click to start from.

### Describe what you need

Type a plain-language description of the workflow you want into the message box (*Write a message…*). The more specific you are about three things, the better the result:

**What data** - Name the apps and records involved. "HubSpot contacts," "Shopify orders above $100," "yesterday's Stripe payouts."

**What to do with it** - Describe the action. "Sync to Cin7 customers," "send a Slack notification to #orders," "generate a summary report."

**When it should run** - Describe the timing. "On every new order," "daily at 6 AM," "when a contact is updated."

**Attach a file** lets you add an API spec, a sample payload, or a field-mapping spreadsheet. A real payload is the fastest way to accurate mappings.

#### Example prompts

**Data sync:**

> "Sync HubSpot contacts to Cin7 customers. Match by email. Create new Cin7 customers for any HubSpot contacts that don't exist yet."

**Notification:**

> "When a new Shopify order comes in, send a summary to the #orders Slack channel with the customer name, order total, and line items."

**Scheduled report:**

> "Every day at 6 AM, pull yesterday's Stripe payouts and send a summary to Slack with the total amount and number of transactions."

### Choose how much it asks first

The chip under the message box sets the approval mode:

* **Auto** creates, updates, and deletes without asking.
* **Manual** asks before creating, updating, or deleting anything, with a card for each call that you **Accept**, **Always allow**, or **Reject**.

You can switch at any time. See [Approval mode](../../build/agent/approval-mode.md).

### What the agent does

After you send your description, the agent works through the build in the chat. The **Build progress** section of the right-hand rail tracks it as a step count across up to four phases: **Use cases**, **Connectors**, **Workflows**, and **Widget**. Only phases the agent has written steps into are shown.

#### 1. Asks what you meant

Where your brief is ambiguous, the agent asks rather than guesses, with selectable answer cards. Every question also offers **Other…** for a free-form answer.

#### 2. Sets up connectors

The agent works out which apps are involved, reuses connectors that already exist and creates the ones that don't, asking you for anything it needs.

For example, if you ask for a HubSpot sync but haven't connected HubSpot yet, the agent tells you it needs to set up that connector first.

#### 3. Handles authentication inline

When a connector needs credentials, the auth form appears right inside the chat, so you don't have to leave the conversation.

For **API key auth**, you see a tabbed form with fields for the key and any required configuration. For **OAuth** (for example, HubSpot or Shopify), you see a form with fields for Client ID, Client Secret, and pre-filled OAuth scopes, plus a link to the provider's portal to get your credentials.

#### 4. Maps fields between apps

Once connectors are ready, the agent proposes field mappings between the source and target apps, under a **WE'VE SET THIS UP FOR YOU** banner.

Each mapping row shows a plain-language description of what it does (for example, "Contact email → Customer email"), the source field, the target field, and a **Change** button to modify it. Fixed values appear as colored badges.

Below the mappings are:

* **Record Matching Strategy** - how the workflow tracks records across apps (for example, "Track IDs via fastn.state")
* **+ Add Mapping** - add a field mapping the agent didn't include
* **Add filters** - narrow which records get synced
* A text box where you describe changes for the agent to make to the mappings

When everything looks right, click **Looks good, turn on** to approve the field mappings.

#### 5. Writes test cases

The agent writes test cases to validate the workflow before it goes live, in groups it names for your integration. Each test case has:

* A **Live** or **Mock** badge
* A description of the scenario being tested

{% hint style="info" %}
Mock tests use simulated data, whereas live tests call the real APIs.
{% endhint %}

To have the agent change them, type into **Feedback (optional)...** and click **Revise**. When they look right, click **Approve**.

#### 6. Builds the workflow and reports back

The agent builds and tests the workflow, binds its trigger, and summarizes what it built: the workflow, the trigger, the field mappings, and the test results.

### Iterate on the workflow

To change what the agent built, send a follow-up in the same session, such as:

* "Add error handling for when the Cin7 API is down"
* "Filter out contacts without email addresses"
* "Change the schedule to every hour instead of daily"
* "Add a Slack notification when the sync fails"
* "Only sync contacts created in the last 30 days"

The agent updates the workflow, field mappings, and test cases together. **Build progress** in the right-hand rail shows what is done and what is still pending, and the session stays in the **Sessions** rail so you can come back to it later.

### Review what the agent built

Once the agent finishes, the workflow appears under **Build → Integrations → Workflows**. Click it to open the workflow editor. If you change anything there, click **Save workflow**.

#### View the workflow diagram

The editor's **Diagram** tab has three sub-tabs: **Flow**, **Sequence**, and **Docs**.

The **Flow** sub-tab renders the whole workflow as a node graph. Every step the agent generated appears as a connected node, with decision points, API calls, data retrieval, and skip or error paths all mapped out.

Use it to check that the agent built the right logic: trace the flow from the trigger to completion and look for missing branches or wrong conditions.

The **Sequence** sub-tab shows the same logic as a step-by-step timeline, useful for understanding the order things happen in.

The **Docs** sub-tab shows auto-generated documentation describing what the workflow does.

{% hint style="info" %}
The people at your customer see the same flow diagram in the widget only if you turn on **Workflow Diagram** in the widget's features. It is off by default.
{% endhint %}

#### What else is in the editor

The editor also holds the workflow's configuration (its name, description, and execution settings) and the **Publish & Deploy** controls you use to go live. The agent sets these up for you, but you can adjust them. Generated scenarios sit on the **Test cases** tab, each badged **Live** or **Mock**.

### Tips for better results

1. **Be concrete in your prompts.**\
   "Sync HubSpot contacts to Cin7 customers, match by email" works better than "integrate HubSpot and Cin7."
2. **Name the specific fields if you care about them.**\
   "Include the customer name, order total, and line items in the Slack message" gives the agent enough to build the right field mapping.
3. **Iterate rather than rewrite.**\
   If the first result is 80% right, send a follow-up to fix the remaining 20%. The agent keeps context from the conversation.

### What you've learned

* How to open the Fastn agent from Create integration or the Home prompt
* How to describe a workflow in plain language so the agent can build it
* How the agent handles the full cycle: connector setup, inline auth, field mapping, and test cases
* How to view the workflow the agent built, end to end
* How to iterate on the generated workflow with follow-up prompts

### Next steps

* Publish and deploy the workflow: [Test and release](../../build/workflows/lifecycle.md).
* Offer it to your customers: [Build your widget](building-your-widget.md).
