---
description: "Use cases for products that work with their customers' Salesforce, HubSpot or Dynamics 365."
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

# CRM integrations for SaaS: Salesforce, HubSpot and Dynamics

If your product works next to a sales team, your customers expect it to use and update their CRM. Every company runs Salesforce, HubSpot or Dynamics 365 its own way, so each customer connects and configures their own.

**SaaS products that need this:** AI SDRs, AI voice assistants, CPQ, contract management, conversation intelligence, sales engagement, sales compensation, customer success, partner management, market intelligence and media monitoring.

## Data into your product: closed deals feed commissions

A sales compensation app pays reps on what they close. Its customer tracks deals in Salesforce, with its own stages and its own definition of "closed".

* **Starts when:** A deal is marked closed won in Salesforce.
* **Fastn does:** Reads the deal, its amount and its owner, and creates the commission record in the app.
* **Result:** Reps see their commission the same day, and nobody exports a Salesforce report at month-end.

## Data out of your product: a signed quote closes the deal

Priya's sales team sends quotes from a CPQ app. Her company runs deals in Salesforce.

* **Starts when:** The customer signs the quote in the app.
* **Fastn does:** Marks the Salesforce opportunity as won, with the signed amount and close date, then writes the opportunity link and account owner back onto the quote.
* **Result:** Reps stop updating Salesforce by hand, and sales leaders forecast from real numbers.

## Two-way sync: accounts stay matched with HubSpot

A customer success app tracks account health. Its customer keeps every company and contact in HubSpot.

* **Starts when:** Either side changes. A CSM updates a health score in the app, or a rep changes the account owner in HubSpot.
* **Fastn does:** Copies the change to the other side, matching records by company domain and contact email.
* **Result:** Sales sees health scores in HubSpot, customer success sees the right owner in the app, and nobody keeps two lists.

## AI agents: the app's assistant updates the deal

A conversation intelligence app has its own AI assistant. Its customer runs deals in Dynamics 365.

* **Starts when:** A rep asks the app's assistant: "Summarize my last three calls with Acme and update the next step on the deal."
* **Fastn does:** Lets the assistant find the deal in Dynamics and update it, as that rep, with their permissions.
* **Result:** The CRM is up to date in one sentence, without the rep leaving the app.

## At a glance

| Pattern | SaaS product | Starts when | Customer's CRM |
| --- | --- | --- | --- |
| Data in | Sales compensation | Deal closed won | Salesforce |
| Data out | CPQ | Quote signed | Salesforce |
| Two-way sync | Customer success | Either side changes | HubSpot |
| AI agents | Conversation intelligence | A rep asks the app's AI assistant | Dynamics 365 |

## See also

* [Connect your product](../connect-your-product.md): the four patterns, and how to set up your connector.
