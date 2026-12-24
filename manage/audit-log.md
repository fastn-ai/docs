---
description: "A filterable record of every action taken in your Fastn organization, who can read it, and what to look for in it."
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

# Audit log

**Settings → Audit log**

A complete, filterable record of everything anyone (or anything) did. The header carries the total, which stops counting at 10,000: past that it reads **10,000+ events**.

### The table

| Column       | Notes                                                                                   |
| ------------ | ----------------------------------------------------------------------------------------- |
| **Who**      | A person, or an API key in the form `apikey:8`.                                          |
| **Action**   | The action name: `auth.login`, `workflow.execute`, `connection.update`.                 |
| **Resource** | The object acted on, with its type underneath.                                           |
| **Customer** | The customer scope, or **Organization-wide**.                                            |
| **Result**   | **Success**, **Failed**, or **Not recorded** when the entry carries no outcome.          |
| **When**     | Timestamp.                                                                               |

### Filters

**Search by person, action or resource** needs at least 3 letters or digits in a row before it searches. Then narrow by **All people**, **All actions**, **All types**, and a date range.

**Export** downloads a CSV of every row the current filters match, up to 5,000 rows. Its columns are Time, Person, Email, Action, Resource type, Resource, Customer and Outcome. Filter first if you need a specific slice of a large log.

### Action families

Actions are namespaced, which is what makes filtering practical: `auth.login`, `workflow.execute` and `workflow.execute.completed` are all confirmed, and the pattern is `<resource>.<verb>`, sometimes with a terminal state appended.

Beyond those, the surest way to see what your organization actually emits is the **All actions** dropdown on this page. It lists the real vocabulary. Expect namespaces along these lines, but confirm there before you build a filter or an alert on one:

| Prefix                          | Likely covers                                                            |
| ------------------------------- | -------------------------------------------------------------------------- |
| `auth.*`                        | Logins. `auth.login` confirmed.                                           |
| `workflow.*`                    | Workflow lifecycle and runs. `workflow.execute` and `workflow.execute.completed` confirmed. |
| `api_key.*`                     | Key creation, rotation and revocation.                                    |
| `connection.*`                  | Connection lifecycle. `connection.update` confirmed.                      |
| `connector.*`                   | Connector creation, publishing and deletion.                              |
| `secret.*`, `config.*`          | Secret and config changes, who and when, not values.                     |
| `user.*`, `membership.*`        | Access changes.                                                           |
| `environment.*`                 | Environment changes.                                                      |

### Who can read it

Restricted to Owners, Admins and Auditors who hold **read** on Audit log. The role check is enforced at the API layer (`/v1/audit-log`), so no other role can be given it; a custom role or a per-person limit can take it away. See [Roles](roles.md).

### What to look for

| Question                                | Where to start                                                          |
| --------------------------------------- | ------------------------------------------------------------------------ |
| Who changed this workflow?              | Filter to the workflow as the resource, then pick its update action.     |
| Why did a connection start failing?     | Filter to that customer, then to the connection actions.                 |
| Who created that API key?               | Filter to the key-creation action in **All actions**.                    |
| What did this key do?                   | Filter by the key. It appears under **All people** as `apikey:<n>`.     |
| Did anyone touch production last night? | The deploy action plus the date range.                                   |

{% hint style="info" %}
Filter before you scroll, and export when you need to analyze. At this volume, scrolling is not a search strategy.
{% endhint %}
