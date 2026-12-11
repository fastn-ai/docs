---
title: Mailboxlayer
description: Mailboxlayer validates email addresses. Check one email or a list for syntax, mail server and mailbox existence.
hidden: true
gitbook: catalog/search-web/mailboxlayer.md
---

![Mailboxlayer logo](/assets/connectors/lg/mailboxlayer.png)

| | |
| --- | --- |
| **Category** | [Search and web](/connectors/catalog/search-web) |
| **Website** | [mailboxlayer.com](https://mailboxlayer.com) |
| **Authentication** | API key |
| **Slug** | `mailboxlayer` |

## Setup

Your customers enter their API key for Mailboxlayer when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Mailboxlayer from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Mailboxlayer**.
2. Select **Connect** on the Mailboxlayer card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Mailboxlayer's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Bulk Validate Emails</td><td><code>bulkValidateEmails</code></td><td>Validates multiple email addresses in a single request, returning the same syntax, MX, SMTP, catch-all, role, disposable/free, and score checks as single validation for each address. Only available on Pro Plus and Enterprise Plus subscription plans.</td></tr><tr><td>Validate Email</td><td><code>validateEmail</code></td><td>Validates a single email address, checking syntax, MX records, SMTP mailbox existence, catch-all configuration, role-based and free/disposable provider status, and returning a numeric deliverability score.</td></tr></tbody></table>
