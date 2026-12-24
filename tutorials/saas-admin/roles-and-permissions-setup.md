---
description: >-
  Assign built-in roles, create custom roles, and manage team access.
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

# Set up roles and permissions

Give each person on your team the access they need: assign a built-in role, or create a custom role that narrows one.

### Before you start

* The **Owner** or **Admin** role. **Settings → Roles** and **Settings → People** need one of them.

### The built-in roles

View them under **Settings → Roles** (Owners and Admins):

| Role           | Description                                                                                     |
| -------------- | ----------------------------------------------------------------------------------------------- |
| **Owner**      | Can manage admins and transfer ownership. One per organization.                                 |
| **Admin**      | Full access within the organization and its customers.                                          |
| **Maintainer** | Builds and tests, ships to Live, and approves someone else's change into Live.                  |
| **Developer**  | Builds and tests connectors, workflows and widgets. Can't ship to Live.                         |
| **Operator**   | Investigates and fixes: runs workflows, retries triggers, reconnects connections. Doesn't build. |
| **Viewer**     | Read only on connectors, connections, workflows, agents, widgets and events.                    |
| **Billing**    | Plans, usage and invoices only.                                                                 |
| **Auditor**    | Read only: the audit log, who has access, and your integrations and their runs.                 |
| **Embed**      | Wires Fastn into your product: adds customers and makes Embed backend keys. Builds nothing.     |
| **End User**   | Uses the embed widget and creates connections.                                                  |

Each built-in role carries a **Built in** badge. Selecting one shows its permission matrix.

### Pick a role

* **Ships to Live?** Only **Maintainer**, **Admin** and **Owner** can change Live: deploy to it, make Live API keys, change the environment guardrails, and approve someone else's change. Give builders **Developer**, and the people who review and ship **Maintainer**.
* **Only wires the embed into your product?** Give them **Embed**. They can add customers, mint widget tokens and share links for them, and make Test **Embed backend** keys, but can't build anything.
* **Investigates failed runs?** **Operator** reads, runs, retries and reconnects, but doesn't build or deploy.
* **Only needs invoices, or an access review?** **Billing** or **Auditor**.

**Billing**, **Auditor** and **Embed** are for people in your organization only; a customer tier can't use them.

For every permission, and exactly what each role can and can't do, see [Roles](../../manage/roles.md).

### Assign roles

1. Go to **Settings → People**.
2. Find the team member in the table.
3. Click **Change role** on their row.
4. Pick the new role.

**You should see:** the new role in the person's **Role** column. The People table shows **Person**, **Role**, **Status**, **Added**, and **Access** (time-limited access, if any).

Filter by role with the chips above the table, or by status with the dropdown. To change several people at once, tick their rows and use **Change role…** in the bar that appears.

**Change role** is disabled on Owner rows (an owner's role moves through **Transfer ownership**) and on your own row.

### Create custom roles

If the built-in roles don't fit your needs, create a custom role:

1. Go to **Settings → Roles**.
2. Click **Custom role**.
3. Pick the built-in role it is **Based on**, enter a **Role Name**, and untick the permissions it should not have.
4. Click **Create Role**.

Alternatively, duplicate an existing role and modify it:

1. Click a role (for example, Developer).
2. Click **Duplicate**.
3. Adjust the permissions as needed.
4. Click **Create Role**.

A custom role can only narrow its base role: ticking a permission the base role does not hold grants nothing. Assign a custom role to a person on the People screen, or to a customer tier under Settings → Billing.

### Review the audit trail

Actions across the organization are logged:

1. Go to **Settings → Audit log** (Owners, Admins and Auditors).
2. Filter by **All people**, **All actions**, **All types**, and a date range.

The columns are **Who**, **Action**, **Resource**, **Customer**, **Result**, and **When**. Actions include `auth.login`, `workflow.execute`, `connection.update`, and others. Results are **Success**, **Failed**, or **Not recorded**.

### What you've learned

* The built-in roles, and which one to pick
* How to assign roles to team members
* How to create custom roles or duplicate existing ones
* Audit log for tracking actions

### Next steps

* Invite people and set up the rest of your organization: [Set up your organization](setting-up-your-organization.md).
* Every permission in detail: [Roles](../../manage/roles.md).
