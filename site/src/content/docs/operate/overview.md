---
title: Operate
description: 'Keep every customer''s integrations working: what needs attention, who is connected, and every run, in one place.'
gitbook: operate/overview.md
---

![Stage 5, Run and monitor: support and ops check Health while Fastn retries and maintains](/assets/lifecycle/fastn-lifecycle-5-monitor.svg "Where Operate fits in the integration lifecycle")

## What does it do?

Operate shows how every customer's integrations are doing once they are live. **Health** lists what needs a person today, with the action that fixes it. **Customers** and **Connections** show who is connected to what. **Logs** holds every event and run, down to the individual call. Fastn retries, renews tokens and handles rate limits on its own, and its maintainer agent proposes fixes when a vendor changes an API.

## Who is it for?

| Role | What they use Operate for |
| --- | --- |
| **Support and customer success** | See which customers have failing runs or expired connections |
| **On-call engineer** | Find the failed run, read why it failed, and replay it |
| **Integration engineer** | Accept the fix when a vendor changes an API |
| **Account owner** | Track totals and trends across every customer |

## How do I use it?

<div class="gb-tabs">

<div class="gb-tab" data-title="Dashboard">

Start each day on **Operate → Health**. If **Needs attention** is empty, everything is working. Otherwise each row carries its fix: review a proposed update, ask a customer to reconnect, or open the failed runs.

[Health](/operate/health) · [Alerts](/operate/health/alerts) · [Logs](/operate/operate)

</div>

<div class="gb-tab" data-title="Your AI tool">

With Fastn connected to your AI tool, ask about runs and failures in plain words.

[Connect your AI tool](/build/building-from-your-ai-agent/mcp-gateway)

</div>

</div>

## Example prompts

| Job | Prompt |
| --- | --- |
| Morning check | *Which workflows failed today, and why?* |
| One customer | *Show Acme's connections and their last sync.* |
| Debug a run | *Find the failed runs of the order sync this week and summarize the errors.* |
| Stay ahead | *Which customer connections have expired?* |

## Where things are

| Screen | Use it to |
| --- | --- |
| [Health](/operate/health) | See what needs attention, totals and trends, pending vendor fixes and alerts |
| [Customers](/operate/customers) | Find a customer and everything they have connected |
| [Connections](/operate/connections) | Check each signed-in account and its status |
| [Logs](/operate/operate) | Read every event, execution and sync report |
| [Troubleshooting](/operate/troubleshooting) | Match a symptom to its cause and fix |

## Questions?

* Your customers see their own health in the widget: [View sync status and history](/for-your-customers/end-user/viewing-sync-status-and-history).
* Error meanings: [Errors and failure states](/reference/errors).

## Works with

* [Build](/build/build): change a workflow when a failure needs a fix.
* [Embed](/embed/embed): what your customers see and can fix themselves.
