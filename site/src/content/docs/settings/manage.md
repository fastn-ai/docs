---
title: Settings
description: 'Organization settings in Fastn: people, roles, environments, secrets, configs, database, billing and the audit log, by role.'
gitbook: manage/README.md
---

**Settings** at the bottom of the left rail.

**Its menu is role-scoped, so you might not see every page below.** An Owner or Admin sees People, General, Billing, Roles and Audit log, plus everything a Developer sees: Environments, Secrets, Configs, Database, Workflow tags and Trash.

The table follows the Settings menu order: People, General, Billing, Roles, Audit log, Environments, Secrets, Configs, Database, Workflow tags, Trash.

| Page                                    | Covers                                                        |
| --------------------------------------- | --------------------------------------------------------------- |
| [People](/settings/manage/people)                     | Who is in the organization, invitations, statuses.             |
| [General](/settings/manage/general)                   | Organization name, timezone, joining by email domain.          |
| [Billing and limits](/settings/manage/billing)        | Plan, credits and limits.                                      |
| [Roles](/settings/manage/roles)                       | What each role can do, and how to narrow one.                  |
| [Audit log](/settings/manage/audit-log)               | Every action taken in the organization.                        |
| [Environments and GitHub](/build/lifecycle/environments) | Deployment stages and review gates.                         |
| [Secrets](/settings/manage/secrets)                   | Encrypted values read at runtime.                              |
| [Configs](/settings/manage/configs)                   | Per-environment values read at runtime.                        |
| [Database](/settings/manage/database)                 | Which Postgres your workflows read and write through.          |
| [Workflow tags](/settings/manage/workflow-tags)       | The labels and categories workflows are filtered and grouped by. |
| [Trash](/settings/manage/trash)                       | Deleted connectors, actions and workflows.                     |

Some pages that used to be here have moved into the sidebar: **API keys** and **MCP server** are under **Embed** ([API keys](/embed/api-keys)), **Connect your product** is under **Build** ([Connect your product](/build/saas-connectors)), and **Customers** is under **Operate** ([Customers](/operate/customers)). Their old Settings addresses redirect.

Your own account is separate from the organization:

<div class="gb-card">

[Your profile](/settings/manage/profile)

</div>

### Who can reach what

The Settings menu itself changes by role, so the first answer to "why can't I see that page" is usually the role you are signed in as.

| Page                     | Who reaches it                                                        |
| ------------------------ | ----------------------------------------------------------------------- |
| People, General, Billing, Roles, Audit log | Owner and Admin. Absent from a Developer's menu. The audit log is also enforced by role at the API layer on `/v1/audit-log`. |
| Environments, Secrets, Configs, Database, Trash | Owner, Admin and Developer.                    |
| Workflow tags            | Developer or above.                                                    |
| API keys, MCP server     | Not in Settings: both are under **Embed**. See [API keys](/embed/api-keys) and [Fastn MCP server](/build/building-from-your-ai-agent/mcp-gateway). |
| Everything else          | Per the permission matrix in [Roles](/settings/manage/roles).                        |
