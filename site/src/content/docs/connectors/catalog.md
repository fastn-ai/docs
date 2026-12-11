---
title: Connector catalog
description: 1,000+ ready-made connectors for the apps your customers use, by category.
gitbook: catalog/README.md
---

## What is a connector?

A **connector** is Fastn's ready-made link to one app's API, such as HubSpot, Slack or Stripe. It already knows how to talk to that app, so you don't have to write the integration code yourself. Each connector defines three things:

* **Authentication**: how a customer signs in to the app, for example OAuth 2.0 or an API key.
* **Actions**: what Fastn can do in the app, such as create a contact, send a message or list invoices. Your workflows call actions.
* **Events**: what the app can tell Fastn about, such as a new deal or a paid invoice. Events start your workflows through [triggers](/build/integrations/triggers).

A connector is the definition. When one of your customers signs in to the app through it, that creates a **connection**: their own authorized account. One connector serves all your customers, each with their own connection. See [Core concepts](/get-started/concepts).

## Popular connectors

| Connector | Category | About |
| --- | --- | --- |
| ![](/assets/connectors/sm/hubspot.png) [HubSpot](/connectors/catalog/crm-sales/hubspot) | [CRM and sales](/connectors/catalog/crm-sales) | HubSpot is a CRM platform. Create, update, search and batch-manage contacts, companies, deals, tickets, products and quotes. |
| ![](/assets/connectors/sm/salesforce.png) [Salesforce](/connectors/catalog/crm-sales/salesforce) | [CRM and sales](/connectors/catalog/crm-sales) | Salesforce is a CRM platform. Create, update and query accounts, contacts, leads, opportunities, cases and other records, including in bulk. |
| ![](/assets/connectors/sm/lead-connector.png) [GoHighLevel](/connectors/catalog/crm-sales/gohighlevel) | [CRM and sales](/connectors/catalog/crm-sales) | GoHighLevel is a CRM and marketing platform for agencies. Manage contacts, conversations, opportunities, calendars, campaigns and workflows. |
| ![](/assets/connectors/sm/keap.png) [Keap](/connectors/catalog/crm-sales/keap) | [CRM and sales](/connectors/catalog/crm-sales) | Keap is a CRM and marketing automation platform. Manage contacts, companies, tags, opportunities, orders, products and subscriptions. |
| ![](/assets/connectors/sm/close.png) [Close](/connectors/catalog/crm-sales/close) | [CRM and sales](/connectors/catalog/crm-sales) | Close is a sales CRM. Manage leads, contacts, opportunities, tasks and activities, log calls, and run bulk actions and sequences. |
| ![](/assets/connectors/sm/salesloft.png) [Salesloft](/connectors/catalog/crm-sales/salesloft) | [CRM and sales](/connectors/catalog/crm-sales) | Salesloft is a sales engagement platform. Manage people, accounts, cadences, tasks, calls, emails and bulk jobs. |
| ![](/assets/connectors/sm/shopify.png) [Shopify](/connectors/catalog/ecommerce/shopify) | [E-commerce](/connectors/catalog/ecommerce) | Shopify is an e-commerce platform for online stores. Manage orders, products, customers, inventory, returns and billing charges. |
| ![](/assets/connectors/sm/cin7core.png) [Cin7 Core](/connectors/catalog/ecommerce/cin7core) | [E-commerce](/connectors/catalog/ecommerce) | Cin7 Core manages inventory, sales, purchasing and production. Create purchases, sales, production orders and accounting records. |
| ![](/assets/connectors/sm/bigcommerce.png) [BigCommerce](/connectors/catalog/ecommerce/bigcommerce) | [E-commerce](/connectors/catalog/ecommerce) | BigCommerce is an online store platform. Manage products, categories, orders, customers, carts, checkouts and themes. |
| ![](/assets/connectors/sm/woocommerce.png) [WooCommerce](/connectors/catalog/ecommerce/woocommerce) | [E-commerce](/connectors/catalog/ecommerce) | WooCommerce is an online store plugin for WordPress. Manage products, orders, customers, coupons, reviews and shipping zones. |
| ![](/assets/connectors/sm/wix.png) [Wix](/connectors/catalog/ecommerce/wix) | [E-commerce](/connectors/catalog/ecommerce) | Wix is a website builder with online stores. Manage products, categories, carts, orders, contacts, members and bookings. |
| ![](/assets/connectors/sm/walmart-marketplace.png) [Walmart Marketplace](/connectors/catalog/ecommerce/walmart-marketplace) | [E-commerce](/connectors/catalog/ecommerce) | Walmart Marketplace lets sellers sell on Walmart.com in the US. Manage orders, items, prices, inventory, returns and repricing. |
| ![](/assets/connectors/sm/zendesk-support.png) [Zendesk Support](/connectors/catalog/it-service/zendesk-support) | [IT and service management](/connectors/catalog/it-service) | Zendesk Support is a customer service and ticketing platform. Manage tickets, tags, macros, users, organizations and automations. |
| ![](/assets/connectors/sm/servicenow.png) [ServiceNow](/connectors/catalog/it-service/servicenow) | [IT and service management](/connectors/catalog/it-service) | ServiceNow is an IT service management platform. Create and manage incidents, change requests, assets, events and business rules. |
| ![](/assets/connectors/sm/jira.png) [Jira](/connectors/catalog/project-management/jira) | [Project management](/connectors/catalog/project-management) | Jira is an issue and project tracking tool. Manage issues, comments, attachments, project roles, dashboards, fields and issue types. |
| ![](/assets/connectors/sm/intercom.png) [Intercom](/connectors/catalog/it-service/intercom) | [IT and service management](/connectors/catalog/it-service) | Intercom is a customer messaging and support platform. Manage contacts, companies, conversations, tickets and help center articles. |
| ![](/assets/connectors/sm/freshservice.png) [Freshservice](/connectors/catalog/it-service/freshservice) | [IT and service management](/connectors/catalog/it-service) | Freshservice is an IT service management platform. Manage tickets, changes, assets, service catalog items, projects and alerts. |

## Browse by category

<div class="gb-cards">
<a class="gb-cards-item" href="/connectors/catalog/ai-ml"><span class="gb-cards-title"><strong>AI and ML</strong></span><span class="gb-cards-text">OpenAI, Anthropic (Claude), ChatBotKit</span></a>
<a class="gb-cards-item" href="/connectors/catalog/developer-tools"><span class="gb-cards-title"><strong>Developer tools</strong></span><span class="gb-cards-text">GitHub, GitLab, LaunchDarkly</span></a>
<a class="gb-cards-item" href="/connectors/catalog/search-web"><span class="gb-cards-title"><strong>Search and web</strong></span><span class="gb-cards-text">Apify, SearchApi, Explorium</span></a>
<a class="gb-cards-item" href="/connectors/catalog/data-database"><span class="gb-cards-title"><strong>Data and databases</strong></span><span class="gb-cards-text">Snowflake, Appwrite, Databricks</span></a>
<a class="gb-cards-item" href="/connectors/catalog/cloud-devops"><span class="gb-cards-title"><strong>Cloud and DevOps</strong></span><span class="gb-cards-text">AWS S3, Confluent Cloud, Terraform Cloud</span></a>
<a class="gb-cards-item" href="/connectors/catalog/crm-sales"><span class="gb-cards-title"><strong>CRM and sales</strong></span><span class="gb-cards-text">HubSpot, Salesforce, Pipeliner CRM (Coevera)</span></a>
<a class="gb-cards-item" href="/connectors/catalog/marketing"><span class="gb-cards-title"><strong>Marketing</strong></span><span class="gb-cards-text">Mailchimp, DataForSEO, Sequenzy</span></a>
<a class="gb-cards-item" href="/connectors/catalog/finance-payments"><span class="gb-cards-title"><strong>Finance and payments</strong></span><span class="gb-cards-text">Stripe, Xero, Odoo</span></a>
<a class="gb-cards-item" href="/connectors/catalog/ecommerce"><span class="gb-cards-title"><strong>E-commerce</strong></span><span class="gb-cards-text">Cin7 Core, Shopify, Walmart Marketplace</span></a>
<a class="gb-cards-item" href="/connectors/catalog/communication"><span class="gb-cards-title"><strong>Communication</strong></span><span class="gb-cards-text">Google Gmail, Slack, Microsoft Teams</span></a>
<a class="gb-cards-item" href="/connectors/catalog/social-media"><span class="gb-cards-title"><strong>Social media</strong></span><span class="gb-cards-text">ContentStudio, Pinterest, Mastodon</span></a>
<a class="gb-cards-item" href="/connectors/catalog/productivity"><span class="gb-cards-title"><strong>Productivity</strong></span><span class="gb-cards-text">Google Sheets, Google Calendar, Google Drive</span></a>
<a class="gb-cards-item" href="/connectors/catalog/project-management"><span class="gb-cards-title"><strong>Project management</strong></span><span class="gb-cards-text">Jira, Asana, Rentman</span></a>
<a class="gb-cards-item" href="/connectors/catalog/docs-knowledge"><span class="gb-cards-title"><strong>Docs and knowledge</strong></span><span class="gb-cards-text">Notion, Confluence, WordPress.com</span></a>
<a class="gb-cards-item" href="/connectors/catalog/analytics-monitoring"><span class="gb-cards-title"><strong>Analytics and monitoring</strong></span><span class="gb-cards-text">Datadog, Kibana, Dynatrace (API token)</span></a>
<a class="gb-cards-item" href="/connectors/catalog/security"><span class="gb-cards-title"><strong>Security</strong></span><span class="gb-cards-text">DNSFilter, Didit, NextDNS</span></a>
<a class="gb-cards-item" href="/connectors/catalog/it-service"><span class="gb-cards-title"><strong>IT and service management</strong></span><span class="gb-cards-text">Jira, Zendesk Support, Intercom</span></a>
<a class="gb-cards-item" href="/connectors/catalog/design"><span class="gb-cards-title"><strong>Design</strong></span><span class="gb-cards-text">Figma, Miro, Mural</span></a>
<a class="gb-cards-item" href="/connectors/catalog/maps-location"><span class="gb-cards-title"><strong>Maps and location</strong></span><span class="gb-cards-text">TomTom, AccuWeather, Felt</span></a>
<a class="gb-cards-item" href="/connectors/catalog/entertainment-media"><span class="gb-cards-title"><strong>Entertainment and media</strong></span><span class="gb-cards-text">Vimeo, College Football Data, Lichess</span></a>
<a class="gb-cards-item" href="/connectors/catalog/sample"><span class="gb-cards-title"><strong>Sample and novelty APIs</strong></span><span class="gb-cards-text">The Dog API, PokeAPI, The Cat API</span></a>
<a class="gb-cards-item" href="/connectors/catalog/other"><span class="gb-cards-title"><strong>Other</strong></span><span class="gb-cards-text">Bonusly, Digital Humani, WaniKani</span></a>
</div>

## Can't find one?

Missing a connector or an action? Create it yourself by following [Create a connector](/connectors/catalog/create-a-connector), or describe it to the Fastn agent or your AI tool and let it build the connector for you.
