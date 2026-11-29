---
description: "ClassMarker runs online tests and quizzes. Manage questions, categories and access codes, and read recent results."
hidden: true
---

# ClassMarker

<img src="../../.gitbook/assets/connectors/lg/class-marker.png" alt="ClassMarker logo">

| | |
| --- | --- |
| **Category** | [Productivity](README.md) |
| **Website** | [classmarker.com](https://classmarker.com) |
| **Authentication** | API key and secret |
| **Slug** | `classMarker` |
| **On fastn.ai** | [Embed ClassMarker in your product](https://fastn.ai/integrations/classmarker) |

## Setup

Your customers enter their API key and secret for ClassMarker when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect ClassMarker from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **ClassMarker**.
2. Select **Connect** on the ClassMarker card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use ClassMarker's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Add Access Codes</td><td><code>addAccessCodes</code></td><td>Add access codes to an access list, so unregistered users can be admitted to a restricted exam. The codes are sent as a JSON array; supply them pre-encoded, for example ["Code1", "Code2"]. Find the access list identifier in the ClassMarker web app under the exam's Access List settings.</td></tr><tr><td>Create Category</td><td><code>createCategory</code></td><td>Create a child category underneath an existing parent category. ClassMarker exposes no API to delete a category, so created categories persist until removed in the web app.</td></tr><tr><td>Create Parent Category</td><td><code>createParentCategory</code></td><td>Create a top-level parent category for organising question-bank questions. ClassMarker exposes no API to delete a category, so created categories persist until removed in the web app.</td></tr><tr><td>Create Question</td><td><code>createQuestion</code></td><td>Add a question to the account's question bank. Category and Randomise Answers are both required by the API even though the published documentation shows them as optional. The correct answer is designated inside the Answer Options object rather than by a top-level field: the API rejects correct_answer, correct_answers and answer as invalid properties. Essay questions are scored manually. ClassMarker exposes no API to delete a question, so created questions persist until archived or removed in the web app.</td></tr><tr><td>Delete Access Codes</td><td><code>deleteAccessCodes</code></td><td>Remove access codes from an access list, revoking admission for unregistered users holding those codes. The codes are sent as a JSON array; supply them pre-encoded, for example ["Code1", "Code2"].</td></tr><tr><td>Get Question</td><td><code>getQuestion</code></td><td>Retrieve a single question from the question bank by its identifier, including its answer options, correct answer and feedback. Obtain question identifiers from List Questions.</td></tr><tr><td>List Categories</td><td><code>listCategories</code></td><td>List every parent category and its child categories in the account. Category identifiers are needed when creating or updating question-bank questions.</td></tr><tr><td>List Groups Links And Exams</td><td><code>listGroupsLinksAndExams</code></td><td>List every group, public link and exam available to the account, with the identifiers needed by the recent-results actions. Returns status ok with data, or no_results when the account has no groups or links yet.</td></tr><tr><td>List Questions</td><td><code>listQuestions</code></td><td>List every question in the account's question bank, with its type, category, scoring, feedback and answer options.</td></tr><tr><td>List Recent Results For All Groups</td><td><code>listRecentResultsForAllGroups</code></td><td>Retrieve recent exam results across every group in the account. Use Finished After Timestamp to page forward through results by completion time; ClassMarker defaults to roughly the last fourteen days when it is omitted.</td></tr></tbody></table>

<details>

<summary>View 6 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>List Recent Results For All Links</td><td><code>listRecentResultsForAllLinks</code></td><td>Retrieve recent exam results across every public link in the account. Use Finished After Timestamp to page forward through results by completion time; ClassMarker defaults to roughly the last fourteen days when it is omitted.</td></tr><tr><td>List Recent Results For Group Exam</td><td><code>listRecentResultsForGroupExam</code></td><td>Retrieve recent results for one specific exam within one specific group. Obtain the group and exam identifiers from List Groups Links And Exams.</td></tr><tr><td>List Recent Results For Link Exam</td><td><code>listRecentResultsForLinkExam</code></td><td>Retrieve recent results for one specific exam behind one specific public link. Obtain the link and exam identifiers from List Groups Links And Exams.</td></tr><tr><td>Update Category</td><td><code>updateCategory</code></td><td>Rename a child category or move it under a different parent category. Obtain the category identifier from List Categories. Note that the published documentation gives the route as /v1/category/{category_id}.json, which does not exist; the working route is /v1/categories/category/{category_id}.json.</td></tr><tr><td>Update Parent Category</td><td><code>updateParentCategory</code></td><td>Rename an existing parent category. Obtain the parent category identifier from List Categories.</td></tr><tr><td>Update Question</td><td><code>updateQuestion</code></td><td>Update an existing question in the account's question bank, including its text, type, options, category, scoring and feedback. Obtain the question identifier from List Questions. The correct answer is designated inside the Answer Options object rather than by a top-level field: the API rejects correct_answer, correct_answers and answer as invalid properties.</td></tr></tbody></table>

</details>

## Events

Start a workflow when one of these happens, with an [app event trigger](../../build/triggers/README.md).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Exam Completed (Group)</td><td><code>single_user_test_results_group</code></td><td>Fires in real time when a user registered in a ClassMarker group finishes an exam, delivering the full result including score, pass/pass-mark, timings, certificate and any monitoring events. ClassMarker has NO webhook registration API, so the customer must register the Fastn trigger URL by hand: log in to ClassMarker, go to My Account &gt; Webhooks / API Keys, open the Webhooks tab, click 'New Webhook +', enter a name, paste the Fastn trigger URL into the endpoint field, tick the optional extras you need (Questions, responses and category results; Unique link ID for links; URL for viewing results), tick 'Verify on Save', then click 'Save Webhook Settings'. Finally assign the webhook to the group, either while assigning an exam or by editing an existing exam's settings. ClassMarker sends a probe with payload_status 'verify' on save and 'live' for real results.</td></tr><tr><td>Exam Completed (Link)</td><td><code>single_user_test_results_link</code></td><td>Fires in real time when someone finishes an exam taken through a ClassMarker public link, delivering the full result including score, pass/pass-mark, timings, certificate and any monitoring events. ClassMarker has NO webhook registration API, so the customer must register the Fastn trigger URL by hand: log in to ClassMarker, go to My Account &gt; Webhooks / API Keys, open the Webhooks tab, click 'New Webhook +', enter a name, paste the Fastn trigger URL into the endpoint field, tick the optional extras you need (Questions, responses and category results; Unique link ID for links; URL for viewing results), tick 'Verify on Save', then click 'Save Webhook Settings'. Finally assign the webhook to the link, either while assigning an exam or by editing an existing exam's settings. ClassMarker sends a probe with payload_status 'verify' on save and 'live' for real results.</td></tr></tbody></table>
