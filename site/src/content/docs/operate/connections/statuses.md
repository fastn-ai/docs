---
title: Statuses
description: What Active, Inactive, Expired and Failed mean, and what to do about each.
gitbook: build/connections/statuses.md
---

**Operate → Connections** · [Open in Fastn](https://app.fastn.dev/connections)

A connection's status tells you whether it still works. When a connection stops working, the workflows that use it can't reach the app for that account, so the status is the first thing to check when a sync stops.

Every connection has one status. It shows in the **Status** column on the [Connections](/operate/connections) page, on the connector's **Connections** tab, and as a badge on the [connection's detail page](/operate/connections/inside-a-connection), where a one-line explanation sits next to it.

| Status | Meaning | What to do |
| --- | --- | --- |
| **Active** | The connection works. On the detail page, one that has never been used reads *Authorized, but nothing has called it yet.* | Nothing. |
| **Inactive** | *Stored but idle. Nothing is calling it at the moment.* | **Reconnect** it, or **Disconnect** it if it is no longer needed. |
| **Expired** | *Authorized, but the credential has expired. Reconnecting usually clears it.* | **Reconnect**. For a customer's connection, the customer signs in again through your widget. |
| **Failed** | *Not working. The credential was rejected, so calls are failing.* | Same as Expired: sign in again. |

To repair or remove a connection, see [Reconnect](/operate/connections/inside-a-connection#reconnect) and [Disconnect](/operate/connections/inside-a-connection#disconnect).

### Find connections by status

The status chips at the top of the [Connections](/operate/connections) page list only the connections in one state. The **Needs action** chip lists every connection that needs someone to act:

* connections that are not active;
* active connections that can no longer renew their token.

:::note
A workflow that runs through an Expired or Failed connection cannot reach the app. Set an [alert](/operate/health/alerts) so you hear about a broken connection before your customer does.
:::
