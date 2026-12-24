---
description: "Where fastn.db reads and writes: the Starter database, a Neon database in your own account, or your own Postgres."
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

# Database

**Settings → Database**

Workflows can persist data with `fastn.db`. This page decides where that data lands.

> Where fastn.db reads and writes for your workflows. Every plan starts on the Starter database. Connect your own when you need more room.

Every `fastn.db` call from this organization, and from its customers, goes to whichever database is selected here, unless a customer has an override (see [Customer overrides](#customer-overrides)). The top of the page names the database your workflows use now under **Your workflows use**. On the Starter database it also shows the storage used against your plan's limit.

### Who can change it

Owners and Admins change the database. Maintainers and Developers see it read-only: a **Read-only** banner (*An organization admin or owner can change this. Credentials are never shown.*) and a **Current connection** card badged **Starter database**, **Neon (in your account)** or **Your own Postgres**:

| Database                                | Rows shown                                                          |
| --------------------------------------- | -------------------------------------------------------------------- |
| **Starter database**                    | **Database** `fastn-managed`, and **Managed schema** `ws_<32 hex characters>`, your organization's schema name. |
| **Neon** or **Your own Postgres**       | **Host**, **Database**, **Schema in use**, **SSL mode** and **Last changed**. |

Username, password and CA chain are not rendered for these roles. That is deliberate, and it is enough: `fastn.db` connects for you, so a workflow never needs the credential. There is no table browser and no SQL console on this page: inspect data from a workflow.

### Where your data lives

| | **Starter database** | **Neon** | **Your own Postgres** |
| --- | --- | --- | --- |
| **Badge** | Free on every plan | Recommended for production | Full control |
| **Who pays** | Included | You, to Neon | You |
| **Size** | Set by your plan | Your Neon plan | No fastn limit |
| **Backups** | fastn | Neon | You |

**Starter database**: hosted by fastn. Nothing to set up. Made for getting started and testing. Your organization sits in its own schema, isolated from everyone else. The page warns you at 80% of your plan's storage limit, so you have time to move.

**Neon**: one click. fastn creates a database in your own Neon account and connects it. You upgrade it in Neon at any time. See [Connect Neon](#connect-neon).

**Your own Postgres**: workflows connect to a Postgres you already run, anywhere. You keep full control of the data and full responsibility for it. Allow fastn's runners in your firewall before you test. The password is encrypted and never shown again.

The Neon card appears only where fastn offers Neon. When it is not offered, the page shows the other two.

{% hint style="danger" %}
Switching changes where **new** reads and writes go. Rows are never copied between databases. If a workflow depends on data written before the switch, it does not find it. Migrate deliberately, or not at all.
{% endhint %}

### Connect Neon

Pick the **Neon** card and press **Connect Neon**. The dialog has three steps:

1. **Sign in to Neon.** **Sign in with Neon** opens Neon's sign-in in a small window, because Neon's pages cannot be shown inside the dialog. If your browser blocks the window, the tab goes to Neon and comes back to this page instead. The sign-in expires after 10 minutes. If you cancel in Neon, close its window or press **Stop waiting**.
2. **Create a database and a user just for fastn.** Choose your Neon organization, then create a new database or use an existing one, and choose a region (the one marked *fastest for fastn* is preselected). fastn adds its own user and schema and never touches your other tables. It then waits for the database to start and tests the connection.
3. **Switch workflows to Neon.** Setting up never moves your workflows. They keep using the Starter database until you press **Switch workflows to Neon** and confirm. From then on, every workflow in this organization reads and writes Neon. Rows already in the Starter database stay there. Runs already in progress may finish there, and new runs move within about a minute.

{% hint style="info" %}
Neon's free plan sleeps when idle and wakes on the next query. Use a paid plan for production.
{% endhint %}

Once set up, the Neon card shows the database, its status, your Neon organization, the region and when it was last checked. **Manage or upgrade** opens the project in Neon, and the card also has **Check status**, **Test connection** and **Disconnect**.

**Disconnect** switches your workflows back to the Starter database and removes fastn's access. Your database and its data stay in your Neon account. Tick **Also remove fastn's sign-in to your account** to remove the sign-in too.

While Neon is connected, the other cards are disabled: disconnect Neon first. If your own Postgres connection is saved, remove it under **Your own Postgres** before you connect Neon. To set up and switch, you must be an Owner or Admin of the organization itself: an admin of a parent organization cannot do it for a customer.

### Reasons to leave the Starter database

You need more room than your plan's storage, data residency requirements, a compliance regime that does not accept a processor's database, or an existing warehouse you want workflow data to land in directly.

Neon is the least work of the two: fastn sets it up and you pay Neon for what you use. Your own Postgres suits a database you already run.

### What the isolation actually is

**Each workspace gets its own Postgres schema, and each of your customers is a workspace of its own.** Your organization's schema is the `ws_<hash>` shown on the Starter database, isolated from every other organization, which is what the page means by *your organization sits in its own schema, isolated from everyone else*. Every customer gets a separate `ws_<hash>` schema of its own, so `fastn.db` calls made on behalf of one customer land in that customer's schema, not in yours and not in another customer's.

The same holds on Neon or your own Postgres: a customer that inherits your connection still gets its own derived schema on your server, never your schema or another customer's.

### Customer overrides

Shown to Owners and Admins only. The **Customer overrides** card lists every customer in this organization with where its data actually lands: the **Database**, the **Schema in use**, **SSL** and a **Source** badge (**fastn-managed**, **Organization default** or **Override**). Customers use your selected database automatically; the ones marked **fastn-managed** are still on Fastn's own database.

**Add override** points a single customer somewhere else. An override replaces the whole connection, not part of it. **Remove override** returns that customer to the organization default as runner pools recycle; rows already written to the override database stay there.

### Use it from a workflow

```javascript
await fastn.db.query(`
  CREATE TABLE IF NOT EXISTS sync_log (
    id SERIAL PRIMARY KEY,
    customer_id TEXT,
    source_id TEXT,
    synced_at TIMESTAMP DEFAULT NOW()
  )
`);

await fastn.db.query(
  `INSERT INTO sync_log (customer_id, source_id) VALUES ($1, $2)`,
  [customerId, record.id]
);
```

`fastn.db.query(sql, params)` runs one statement, with `$1`-style parameters. It refuses transaction control (`BEGIN`, `COMMIT`) and more than one statement per call, because each call uses its own pooled connection. To run several statements atomically, pass them to `fastn.db.transaction([{ sql, params }, ...])`. See [Workflow runtime API](../reference/workflow-runtime.md).
