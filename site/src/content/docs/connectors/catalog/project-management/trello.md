---
title: Trello
description: Trello is a board-based project management tool. Create boards, cards and checklists, add comments, labels, members and attachments to cards.
hidden: true
gitbook: catalog/project-management/trello.md
---

![Trello logo](/assets/connectors/lg/trello.png)

| | |
| --- | --- |
| **Category** | [Project management](/connectors/catalog/project-management) |
| **Website** | [trello.com](https://trello.com) |
| **Authentication** | API key and token, OAuth 2.0 |
| **Slug** | `trello` |
| **On fastn.ai** | [Embed Trello in your product](https://fastn.ai/integrations/trello) |

## Setup

Your customers sign in to Trello through Fastn's own OAuth app, so nothing needs setting up first. To show your own app on the consent screen instead, add your OAuth app on the connector's **Auth** tab under **Manage providers**.

## Connect in Fastn

Your customers connect Trello from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Trello**.
2. Select **Connect** on the Trello card.

   ![The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button](/assets/connector-guides/fastn/connect-search.png "Search for the connector, then select Connect on its card. ServiceNow is shown here.")

3. Trello offers more than one sign-in method. Choose one in **Auth Method**, then:

   * For a key or credential method, fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

     ![The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons](/assets/connector-guides/fastn/connect-credentials.png "A connect form that asks for credentials. Each connector asks for its own fields.")

   * For OAuth 2.0, keep the **Default** auth provider, or choose your own OAuth app if you added one. Pick the **Scopes** you need, select **Authorize**, then sign in to Trello and approve access in the window that opens.

     ![The Connect Salesforce dialog for OAuth 2.0 with the Default auth provider, an optional account name, the Scopes selector and an Authorize button](/assets/connector-guides/fastn/connect-oauth.png "A connect form for OAuth 2.0. Salesforce is shown here.")

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Trello's actions.

For more detail, see [Connect an app](/build/integrations/connectors/connect-an-app).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Add Attachment To Card</td><td><code>addAttachmentToCard</code></td><td>Attach a URL or file reference to a card.</td></tr><tr><td>Add Comment To Card</td><td><code>addCommentToCard</code></td><td>Add a comment to a card.</td></tr><tr><td>Add Label To Card</td><td><code>addLabelToCard</code></td><td>Add an existing label to a card.</td></tr><tr><td>Add Member To Card</td><td><code>addMemberToCard</code></td><td>Assign a member to a card.</td></tr><tr><td>Add Sticker To Card</td><td><code>addStickerToCard</code></td><td>Add a sticker to a card.</td></tr><tr><td>Archive Or Unarchive List</td><td><code>archiveList</code></td><td>Archive (close) or unarchive a list by setting its closed state.</td></tr><tr><td>Create Board</td><td><code>createBoard</code></td><td>Create a new board.</td></tr><tr><td>Create Card</td><td><code>createCard</code></td><td>Create a new card on a list.</td></tr><tr><td>Create Check Item</td><td><code>createCheckItem</code></td><td>Create a check item in a checklist.</td></tr><tr><td>Create Checklist On Card</td><td><code>createChecklistOnCard</code></td><td>Create a new checklist on a card.</td></tr></tbody></table>

<details>

<summary>View 58 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Label</td><td><code>createLabel</code></td><td>Create a new label on a board.</td></tr><tr><td>Create List</td><td><code>createList</code></td><td>Create a new list on a board.</td></tr><tr><td>Create Organization</td><td><code>createOrganization</code></td><td>Create a new organization (workspace).</td></tr><tr><td>Create Webhook</td><td><code>createWebhook</code></td><td>Register a webhook that fires when the specified model (board, list, card, member, organization) changes.</td></tr><tr><td>Delete Board</td><td><code>deleteBoard</code></td><td>Delete a board permanently.</td></tr><tr><td>Delete Card</td><td><code>deleteCard</code></td><td>Delete a card permanently.</td></tr><tr><td>Delete Card Attachment</td><td><code>deleteCardAttachment</code></td><td>Delete an attachment from a card.</td></tr><tr><td>Delete Card Comment</td><td><code>deleteCardComment</code></td><td>Delete a comment from a card.</td></tr><tr><td>Delete Check Item</td><td><code>deleteCheckItem</code></td><td>Delete a check item from a checklist.</td></tr><tr><td>Delete Checklist</td><td><code>deleteChecklist</code></td><td>Delete a checklist permanently.</td></tr><tr><td>Delete Label</td><td><code>deleteLabel</code></td><td>Delete a label permanently.</td></tr><tr><td>Delete Organization</td><td><code>deleteOrganization</code></td><td>Delete an organization (workspace) permanently.</td></tr><tr><td>Delete Sticker From Card</td><td><code>deleteStickerFromCard</code></td><td>Remove a sticker from a card.</td></tr><tr><td>Delete Webhook</td><td><code>deleteWebhook</code></td><td>Delete a webhook by ID.</td></tr><tr><td>Get Action</td><td><code>getActionById</code></td><td>Retrieve a single action (activity log entry) by ID.</td></tr><tr><td>Get Board</td><td><code>getBoard</code></td><td>Retrieve a single board by ID.</td></tr><tr><td>Get Card</td><td><code>getCard</code></td><td>Retrieve a single card by ID.</td></tr><tr><td>Get Card Attachment</td><td><code>getCardAttachment</code></td><td>Retrieve a single attachment on a card.</td></tr><tr><td>Get Check Item On Card</td><td><code>getCheckItemOnCard</code></td><td>Retrieve a check item on a card.</td></tr><tr><td>Get Checklist</td><td><code>getChecklist</code></td><td>Retrieve a single checklist by ID.</td></tr><tr><td>Get Label</td><td><code>getLabel</code></td><td>Retrieve a single label by ID.</td></tr><tr><td>Get List</td><td><code>getList</code></td><td>Retrieve a single list by ID.</td></tr><tr><td>Get Member</td><td><code>getMember</code></td><td>Retrieve a member by ID or username (use 'me' for the authenticated user).</td></tr><tr><td>Get Organization</td><td><code>getOrganization</code></td><td>Retrieve an organization (workspace) by ID or name.</td></tr><tr><td>Get Webhook</td><td><code>getWebhook</code></td><td>Retrieve a single webhook by ID.</td></tr><tr><td>List Board Actions</td><td><code>getBoardActions</code></td><td>List the actions (activity feed) on a board.</td></tr><tr><td>List Board Cards</td><td><code>getBoardCards</code></td><td>List the cards on a board.</td></tr><tr><td>List Board Labels</td><td><code>getBoardLabels</code></td><td>List the labels on a board.</td></tr><tr><td>List Board Lists</td><td><code>getBoardLists</code></td><td>List the lists on a board.</td></tr><tr><td>List Board Members</td><td><code>getBoardMembers</code></td><td>List the members of a board.</td></tr><tr><td>List Boards For Member</td><td><code>listBoards</code></td><td>List all boards belonging to a member (use 'me' for the authenticated user).</td></tr><tr><td>List Card Attachments</td><td><code>getCardAttachments</code></td><td>List the attachments on a card.</td></tr><tr><td>List Card Checklists</td><td><code>getCardChecklists</code></td><td>List the checklists on a card.</td></tr><tr><td>List Card Comments</td><td><code>getCardComments</code></td><td>List the comment actions on a card.</td></tr><tr><td>List Card Members</td><td><code>getCardMembers</code></td><td>List the members assigned to a card.</td></tr><tr><td>List Card Stickers</td><td><code>getCardStickers</code></td><td>List the stickers on a card.</td></tr><tr><td>List Cards In List</td><td><code>getListCards</code></td><td>List the cards in a list.</td></tr><tr><td>List Checklist Check Items</td><td><code>getChecklistCheckItems</code></td><td>List the check items in a checklist.</td></tr><tr><td>List Member Cards</td><td><code>getMemberCards</code></td><td>List the cards assigned to a member.</td></tr><tr><td>List Member Organizations</td><td><code>getMemberOrganizations</code></td><td>List the organizations a member belongs to.</td></tr><tr><td>List Organization Boards</td><td><code>getOrganizationBoards</code></td><td>List the boards belonging to an organization.</td></tr><tr><td>List Organization Members</td><td><code>getOrganizationMembers</code></td><td>List the members of an organization.</td></tr><tr><td>List Token Webhooks</td><td><code>listWebhooks</code></td><td>List all webhooks created with the current API token. Works only with the API Key + Token sign-in: Trello's endpoint needs the token in the URL path (/1/tokens/{token}/webhooks), and an OAuth 2.0 connection has no such token, so this action cannot run on OAuth connections.</td></tr><tr><td>Move All Cards In List</td><td><code>moveAllCardsInList</code></td><td>Move all cards in a list to another list/board.</td></tr><tr><td>Remove Label From Card</td><td><code>removeLabelFromCard</code></td><td>Remove a label from a card.</td></tr><tr><td>Remove Member From Card</td><td><code>removeMemberFromCard</code></td><td>Remove a member from a card.</td></tr><tr><td>Search</td><td><code>search</code></td><td>Search Trello for cards, boards, organizations, and members matching a query.</td></tr><tr><td>Search Members</td><td><code>searchMembers</code></td><td>Search for Trello members by name or username.</td></tr><tr><td>Update Board</td><td><code>updateBoard</code></td><td>Update an existing board.</td></tr><tr><td>Update Card</td><td><code>updateCard</code></td><td>Update an existing card. Partial update: only the fields provided are changed (name is optional).</td></tr><tr><td>Update Card Comment</td><td><code>updateCardComment</code></td><td>Update the text of an existing comment on a card.</td></tr><tr><td>Update Check Item On Card</td><td><code>updateCheckItemOnCard</code></td><td>Update a check item on a card (name, state, position).</td></tr><tr><td>Update Checklist</td><td><code>updateChecklist</code></td><td>Update an existing checklist (name/position).</td></tr><tr><td>Update Label</td><td><code>updateLabel</code></td><td>Update an existing label.</td></tr><tr><td>Update List</td><td><code>updateList</code></td><td>Update an existing list.</td></tr><tr><td>Update Member</td><td><code>updateMember</code></td><td>Update the authenticated member's profile fields.</td></tr><tr><td>Update Organization</td><td><code>updateOrganization</code></td><td>Update an existing organization (workspace).</td></tr><tr><td>Update Webhook</td><td><code>updateWebhook</code></td><td>Update an existing webhook (callback URL, model, active state).</td></tr></tbody></table>

</details>

## Events

Start a workflow when one of these happens, with an [app event trigger](/build/integrations/triggers).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Attachment Added To Card</td><td><code>addAttachmentToCard</code></td><td>An attachment was added to a card.</td></tr><tr><td>Attachment Removed From Card</td><td><code>deleteAttachmentFromCard</code></td><td>An attachment was removed from a card.</td></tr><tr><td>Board Created</td><td><code>createBoard</code></td><td>A board was created.</td></tr><tr><td>Board Updated</td><td><code>updateBoard</code></td><td>A board was updated.</td></tr><tr><td>Card Created</td><td><code>createCard</code></td><td>A card was created on the watched model.</td></tr><tr><td>Card Deleted</td><td><code>deleteCard</code></td><td>A card was deleted.</td></tr><tr><td>Card Updated</td><td><code>updateCard</code></td><td>A card was updated (moved, renamed, due date, etc).</td></tr><tr><td>Check Item State Updated</td><td><code>updateCheckItemStateOnCard</code></td><td>A check item was marked complete/incomplete.</td></tr><tr><td>Checklist Added To Card</td><td><code>addChecklistToCard</code></td><td>A checklist was added to a card.</td></tr><tr><td>Comment Added To Card</td><td><code>commentCard</code></td><td>A comment was added to a card.</td></tr></tbody></table>

<details>

<summary>View 8 more events</summary>

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Label Added To Card</td><td><code>addLabelToCard</code></td><td>A label was added to a card.</td></tr><tr><td>Label Removed From Card</td><td><code>removeLabelFromCard</code></td><td>A label was removed from a card.</td></tr><tr><td>List Created</td><td><code>createList</code></td><td>A list was created on the watched board.</td></tr><tr><td>List Updated</td><td><code>updateList</code></td><td>A list was updated (renamed, archived, moved).</td></tr><tr><td>Member Added To Board</td><td><code>addMemberToBoard</code></td><td>A member was added to a board.</td></tr><tr><td>Member Added To Card</td><td><code>addMemberToCard</code></td><td>A member was added to a card.</td></tr><tr><td>Member Removed From Board</td><td><code>removeMemberFromBoard</code></td><td>A member was removed from a board.</td></tr><tr><td>Member Removed From Card</td><td><code>removeMemberFromCard</code></td><td>A member was removed from a card.</td></tr></tbody></table>

</details>
