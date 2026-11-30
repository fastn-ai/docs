---
description: When an app's API changes, the maintainer agent spots it, drafts the fix, and waits for your team to approve each change.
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

# Maintainer agent

When an app's API changes, Fastn's maintainer agent spots it, drafts the fix, and shows you each change with a before and after, its checks, and why it's needed. Nothing goes live until someone on your team approves it, and you can accept or reject each change on its own.

## Why it matters

Apps change their APIs all the time. They retire endpoints, rename parameters, and change what a response contains. Without the maintainer agent, you usually find out when a customer's sync starts failing. With it, the change shows up in Fastn with a fix ready to review, often before anything breaks.

## How it works

<figure><img src="../.gitbook/assets/diagrams/maintainer-flow.svg" alt="How an API change gets fixed: an app changes its API, the maintainer agent proposes a patch, your team reviews it in Pending updates, and once accepted the fix applies to every customer."><figcaption><p>Nothing changes until someone on your team accepts the fix.</p></figcaption></figure>

1. **An app changes its API.** The maintainer agent watches the apps you connect to, and spots a change that affects something your workflows use.
2. **It works out what that means for you.** It finds the workflows that depend on what changed, and whether they're already failing or will break on a date the app announced.
3. **It drafts the fix.** The fix is one or more changes, to the connector, to your workflows' code, or both. The agent checks each change as far as it can, and records its reasoning.
4. **Your team reviews it.** The update waits in **Operate → Health → Pending updates**, where you review each change and choose which to keep.
5. **You publish it.** Publishing creates a new version. Nothing runs on it until you deploy it.

### Protecting your customers while you review

When an app announces a breaking change with a date in the future, Fastn holds your affected customers on the connector version that still works. They stay on it until the fix is applied. It never moves a customer forward, and it never overrides a version you set yourself.

## What you see for each change

Every change in a fix shows:

| Part | What it tells you |
| --- | --- |
| **Before and after** | The change itself, side by side: the connector's contract or your workflow's code as it is now, and as the fix would make it. |
| **Its checks** | How the change was tested, and whether it passed. See [How a change was checked](#how-a-change-was-checked). |
| **Why it's needed** | The agent's reasoning. **Open the session** shows every step the agent took to write the fix. |

The update itself also shows which of your workflows are affected, and what the app published about the change, kept behind a disclosure as evidence.

### How a change was checked

| Label | What it means |
| --- | --- |
| **Probed for real** | Confirmed against a live sandbox account. |
| **Ran against stubs** | Your workflow ran successfully against test responses built from the app's new contract. |
| **Seen on live traffic** | Confirmed from real calls to the app. |
| **Reasoned only** | Worked out from the app's docs and contract. Nothing was run against the app. |
| **Unverified** | Nothing was run to prove it works. |

A change that hasn't been tested shows a **Not tested yet** banner above it, and its publish button is the less prominent one.

## What you decide

Nothing is applied on its own. For each update, you choose:

* **Which changes to keep.** Click **Skip this** on a change you don't want, and **Include this** to bring it back. The rest of the fix goes ahead without it.
* **Whether to publish.** Publishing creates a new version of what changed. You then choose where to deploy it.
* **Whether to publish a change that failed its checks.** Click **Publish anyway**, and say what you know that the checks didn't. Fastn asks for at least 10 characters.
* **Whether to leave it for now.** The update stays in the list, nothing is thrown away, and you can come back to it. Any workflow that's already failing keeps failing.

If the agent hasn't drafted a fix yet, click **Write the fix** to start it, or handle the change by hand.

To review an update step by step, see [Pending updates](../build/connector-updates.md).

## Related

* [Pending updates](../build/connector-updates.md): review and publish a fix.
* [Health](health.md): where the maintainer agent's findings appear.
* [Connectors](../build/connectors/README.md): connector versions, and holding customers on an older one.
* [Test and release](../build/workflows/lifecycle.md): deploy a new version.
