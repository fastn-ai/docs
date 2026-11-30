---
description: Review a fix the maintainer agent drafted for an app's API change, choose which changes to keep, and publish it.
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

# Pending updates

## Overview

This guide explains how to review and publish a fix in **Pending updates**.

When an app changes something your workflows use, the [maintainer agent](../operate/maintainer-agent.md) drafts a fix and files it here. Nothing is applied until someone on your team publishes it.

## Before you start

Before you review an update, ensure:

* You can open **Operate → Health → Pending updates** (`/health?tab=updates`).
* You know what the check labels mean. See [How a change was checked](../operate/maintainer-agent.md#how-a-change-was-checked).

## Review an update

1. **Open Pending updates.** Go to **Operate → Health → Pending updates**.

   **You should see:** one row per update, and a line at the top with the count. It reads *One is already failing* (or *N are already failing*) if any workflow is already broken, or *Waiting on you* if none is yet.

   <figure><img src="../.gitbook/assets/screens/health-pending-updates.webp" alt="Health, Pending updates with nothing waiting: the note that an app's change lands here with any patch the maintainer agent proposes, and nothing is applied until you accept it"><figcaption>With nothing to review, the page reads <em>Nothing waiting</em>.</figcaption></figure>

2. **Pick the most urgent row.** Each row shows the app, what the change does to you, and a status:

   | Status | Meaning |
   | --- | --- |
   | `Already failing` | A workflow fails on every run. Start here. |
   | `Breaks today` | The app's deadline is today. |
   | `Breaks in N days` | The app announced a date. Within 30 days, the pill is highlighted. |
   | `No date given` | The app didn't announce when the change takes effect. |
   | `Nothing of yours` | None of your workflows uses what changed. |
   | `Fixed` | The fix is published. |
   | `Not going ahead` | The fix was turned down or replaced by a newer one. Nothing changed. |

3. **Expand the row.** Click it.

   **You should see:** which of your workflows are affected, what the app published about the change (behind a disclosure), and each change in the fix with its before and after, its checks, and why it's needed. See [What you see for each change](../operate/maintainer-agent.md#what-you-see-for-each-change).

   If no fix is drafted yet, click **Write the fix**, or handle the change by hand.

4. **Choose which changes to keep.** Click **Skip this** on a change you don't want. Click **Include this** to bring it back.

5. **Publish.** Click **Publish as a new version**. If you skipped changes, the button shows how many you're keeping, for example *(2 of 3)*. If a change failed its checks, the button is **Publish anyway…**, and Fastn asks why you're publishing it (at least 10 characters).

   Not happy with the fix? Click **Write it again** to have the agent draft a new one.

   **You should see:** the row's status changes to `Fixed`. For a workflow fix, the message reads *Patched and published as a new version*. Nothing runs on it yet.

6. **Deploy a workflow fix.** In the block below the message, choose where to deploy the new version. The previous version is kept, so you can roll back from the workflow.

To leave an update for later, click **Not this one**, then **Leave it**. It stays in the list, and any workflow that's already failing keeps failing.

## Tell the organizations that use your connector

If your organization owns a connector that others use, open its fixed update and click **Notify affected organizations**. Fastn creates a review for each organization whose workflows use the connector, and tells you how many needed no change.

## See also

* [Maintainer agent](../operate/maintainer-agent.md): how fixes are found, drafted and checked.
* [Connectors](connectors/README.md): hold specific customers on an older connector version while you migrate.
* [Test and release](workflows/lifecycle.md): deploy and roll back versions.
