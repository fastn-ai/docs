---
description: "Use cases for products that work with their customers' ServiceNow, Jira or Zendesk."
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

# Service integrations for SaaS: ServiceNow, Jira and Zendesk

If your product finds problems or helps customers, the work usually lands in your customer's service desk. Every company runs ServiceNow, Jira or Zendesk with its own teams, queues and rules, so each customer connects and configures their own.

**SaaS products that need this:** AI customer support agents, AI coding assistants, application monitoring (APM), security scanning (SAST), product management and digital employee experience.

## Data into your product: customer requests reach the roadmap

A product management app helps teams decide what to build. Its customer collects feature requests in Zendesk and Jira.

* **Starts when:** A support agent tags a Zendesk ticket as a feature request, or a Jira issue is labeled for the roadmap.
* **Fastn does:** Reads the request and the customer behind it, and adds it to the matching idea in the app.
* **Result:** Product managers see real demand, with customer names, without asking support for a spreadsheet.

## Data out of your product: an alert opens a ServiceNow incident

At 2am, a customer's checkout server goes down. A monitoring app catches it. The customer's IT team runs all incidents through ServiceNow.

* **Starts when:** The app raises the alert.
* **Fastn does:** Opens an incident in ServiceNow, assigns it to the right team, and writes the incident number and engineer back onto the alert.
* **Result:** On-call engineers see who's on it, and nobody copies alert details by hand.

## Two-way sync: tickets stay matched with Zendesk

An AI support agent answers a retailer's customers in chat. When it hands off to a human, the retailer's team works in Zendesk.

* **Starts when:** Either side changes. The AI agent adds to the conversation, or a human agent replies or solves the ticket in Zendesk.
* **Fastn does:** Keeps the conversation and the ticket matched both ways, by ticket ID.
* **Result:** The customer never repeats their story, and the AI agent can follow up with "your issue is solved".

## AI agents: the scanner's agent opens the fixes

A security scanning app has its own AI agent. Its customer's engineers plan their work in Jira.

* **Starts when:** An engineer asks the app's agent: "Open a Jira issue for each critical finding in the payments service."
* **Fastn does:** Lets the agent create the issues in the customer's Jira, for the team that owns the code, with that engineer's permissions.
* **Result:** Findings become tracked work in seconds, without anyone copying them into Jira.

## At a glance

| Pattern | SaaS product | Starts when | Customer's service desk |
| --- | --- | --- | --- |
| Data in | Product management | Request tagged | Zendesk, Jira |
| Data out | Monitoring | Alert raised | ServiceNow |
| Two-way sync | AI support agent | Either side changes | Zendesk |
| AI agents | Security scanning | An engineer asks the app's AI agent | Jira |

## See also

* [Connect your product](../connect-your-product.md): the four patterns, and how to set up your connector.
