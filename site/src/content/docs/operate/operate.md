---
title: Logs
description: 'Watch what happens once integrations are live: the Events, Executions and Sync reports tabs, and how to debug in the right order.'
gitbook: operate/README.md
---

Build tells you what should happen. Operate tells you what did.

![Operate, Logs, Events tab with no events yet: tabs Events, Executions, Sync reports and a locked Monitoring, All time and All environments filters with Refresh and Auto refresh, and chips All, Webhook, Scheduled and Manual](/assets/screens/logs-events-empty.webp "The Logs tab strip on the Launch plan.")

**Operate → Logs** (`/activity`) has three tabs, **Events**, **Executions** and **Sync reports**, each answering a different question. Owners and admins also see a fourth tab, **Monitoring**, shown locked on plans that do not include it. **Traces** is not on the tab strip: open it directly at `/activity/traces`.

| Page                            | Route                     | Answers                                                          |
| ------------------------------- | ------------------------- | ------------------------------------------------------------------ |
| [Events](/operate/operate/events)             | `/activity/events`        | What arrived, from where, and was it delivered?                   |
| [Executions](/operate/operate/executions)     | `/activity/executions`    | Which runs happened, and how did each end?                        |
| [Sync reports](/operate/operate/sync-reports) | `/activity/sync-reports`  | What actually changed, record by record?                          |
| [Traces](/operate/operate/traces) (by URL only) | `/activity/traces`      | Which calls did a run make to each app?                           |

[Alerts](/operate/health/alerts) live under **Operate → Health → Alerts** (`/health?tab=alerts`), and the old `/activity/alerts` address redirects there.

Also under Operate: **[Health](/operate/health)**, what needs attention across every customer; **[Customers](/operate/customers)**, who is using your embedded integrations; and **[Connections](/operate/connections)**, every signed-in account.

And [Troubleshooting](/operate/troubleshooting), which is a page of this documentation rather than a screen in the product: something is wrong, where do I look?

### How to debug in the right order

When a customer says "it stopped working", check these in order:

1. **Events**: did the event arrive at all? If not, the problem is upstream or in the trigger.
2. **Executions**: did a run start, and how did it end? Failed, Timed out and Canceled each point somewhere different.
3. **Traces** (by URL, `/activity/traces`): which external call failed or hung?
4. **Sync reports**: if the run succeeded but the data is wrong, this shows what it actually wrote.
5. **Connections**: if calls are being rejected, open the connection itself. Search for the customer or filter by status.

:::tip
The step most teams skip is the first one: setting an [alert](/operate/health/alerts), so you reach step one before your customer does.
:::

[Troubleshooting](/operate/troubleshooting) walks the same path organized by symptom.
