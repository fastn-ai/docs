---
description: "Use cases for products that work with their customers' NetSuite, Sage Intacct or SAP."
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

# ERP integrations for SaaS: NetSuite, Sage Intacct and SAP

If your product touches money, orders or stock, the books live in your customer's ERP. Every company sets up NetSuite, Sage Intacct or SAP with its own accounts, entities and approval rules, so each customer connects and configures their own.

**SaaS products that need this:** field service management, AP automation, subscription billing, FP&A, sales tax and VAT, inventory control, warehouse management and multichannel retail.

## Data into your product: actuals feed the plan

An FP&A app helps finance teams plan and forecast. Its customer closes the books in NetSuite, with its own chart of accounts and departments.

* **Starts when:** Every night, on a schedule.
* **Fastn does:** Reads the day's actuals from NetSuite and loads them into the app, mapped to the customer's plan.
* **Result:** The finance team compares plan to actuals every morning, without exporting a trial balance.

## Data out of your product: a finished job becomes an invoice

A plumbing company runs its jobs in a field service app and does its books in NetSuite.

* **Starts when:** The technician marks the job complete.
* **Fastn does:** Creates the invoice in NetSuite for the right customer and location, and writes the invoice number back onto the job.
* **Result:** The office sees "invoiced" on each job, and nobody retypes jobs into NetSuite.

## Two-way sync: customers and payments stay matched with NetSuite

A software company bills its customers through a subscription billing app. Its accountants run NetSuite.

* **Starts when:** Either side changes. A customer upgrades in the app, or a payment is recorded in NetSuite.
* **Fastn does:** Records the new invoice in NetSuite, and brings the payment back to the subscription, matching by customer ID.
* **Result:** Billing and the books always match, so month-end isn't a reconciliation project.

## AI agents: the AP app's agent posts bills

An AP automation app has its own AI agent. Its customer closes the books in Sage Intacct, across three entities.

* **Starts when:** A finance lead asks the app's agent: "Which approved bills over $10,000 aren't in Sage Intacct yet? Post them to the right entity."
* **Fastn does:** Lets the agent check Sage Intacct and create the missing bills, as that lead, with their permissions.
* **Result:** Large bills are posted before the payment run, without the lead opening Sage Intacct.

## At a glance

| Pattern | SaaS product | Starts when | Customer's ERP |
| --- | --- | --- | --- |
| Data in | FP&A | Nightly schedule | NetSuite |
| Data out | Field service management | Job completed | NetSuite |
| Two-way sync | Subscription billing | Either side changes | NetSuite |
| AI agents | AP automation | A finance lead asks the app's AI agent | Sage Intacct |

## See also

* [Connect your product](../connect-your-product.md): the four patterns, and how to set up your connector.
