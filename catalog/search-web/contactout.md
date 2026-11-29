---
description: "ContactOut finds emails and phone numbers for professionals. Enrich people and companies and run bulk contact lookups."
hidden: true
---

# ContactOut

<img src="../../.gitbook/assets/connectors/lg/contactout.png" alt="ContactOut logo">

| | |
| --- | --- |
| **Category** | [Search and web](README.md) |
| **Website** | [contactout.com](https://contactout.com) |
| **Authentication** | API key |
| **Slug** | `contactout` |
| **On fastn.ai** | [Embed ContactOut in your product](https://fastn.ai/integrations/contactout) |

## Setup

Your customers enter their API key for ContactOut when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect ContactOut from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **ContactOut**.
2. Select **Connect** on the ContactOut card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use ContactOut's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Add Campaign Recipients</td><td><code>addCampaignRecipients</code></td><td>Adds between 1 and 100 recipients to an outreach campaign. Each recipient must carry at least one contact identifier, an email address or a phone number, and may also carry a first name, last name and company. Recipients become eligible to receive campaign messages once the campaign is started.</td></tr><tr><td>Check Personal Email Availability</td><td><code>checkPersonalEmailAvailability</code></td><td>Reports whether ContactOut holds a personal email address for a LinkedIn member profile, without revealing it or consuming email credits.</td></tr><tr><td>Check Phone Availability</td><td><code>checkPhoneAvailability</code></td><td>Reports whether ContactOut holds a phone number for a LinkedIn member profile, without revealing it or consuming phone credits.</td></tr><tr><td>Check Work Email Availability</td><td><code>checkWorkEmailAvailability</code></td><td>Reports whether ContactOut holds a work email address for a LinkedIn member profile and how well it is verified, without revealing it or consuming email credits.</td></tr><tr><td>Count People</td><td><code>countPeople</code></td><td>Returns how many profiles match a set of people-search criteria, together with estimates of how many have a personal email, work email or phone number. Consumes no credits and is available to paid plans only.</td></tr><tr><td>Create Bulk Contact Info Job</td><td><code>createBulkContactInfoJob</code></td><td>Queues an asynchronous contact-info lookup for up to 1000 LinkedIn member profiles and returns a job identifier. Results are retrieved with Get Bulk Contact Info Job or delivered to the supplied callback URL.</td></tr><tr><td>Create Bulk Email Verification Job</td><td><code>createBulkEmailVerificationJob</code></td><td>Queues deliverability verification for up to 100 email addresses and returns a job identifier. Results are retrieved with Get Bulk Email Verification Job or delivered to the supplied callback URL.</td></tr><tr><td>Enrich Companies By Domain</td><td><code>enrichCompaniesByDomain</code></td><td>Returns company firmographics for up to 30 website domains, including size, industry, revenue, headquarters, technologies and LinkedIn page.</td></tr><tr><td>Enrich Person</td><td><code>enrichPerson</code></td><td>Finds and enriches a person from any combination of identifying details such as name, email address, phone number, LinkedIn URL, employer, education or location. Supply as many identifiers as you have to improve the match rate.</td></tr><tr><td>Enrich Profile By Email</td><td><code>enrichProfileByEmail</code></td><td>Returns the ContactOut profile that matches a single email address. Match rates are highest for personal email addresses; for work addresses belonging to a former employer ContactOut also checks previous employment history.</td></tr></tbody></table>

<details>

<summary>View 17 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Enrich Profile By LinkedIn URL</td><td><code>enrichProfileByLinkedInUrl</code></td><td>Returns the full ContactOut profile for a LinkedIn member URL, including work and personal email addresses, phone numbers, employment history, education, skills and company details. Set Profile Only to true to retrieve profile data without contact information at a lower credit cost.</td></tr><tr><td>Find LinkedIn Profile By Email</td><td><code>findLinkedInProfileByEmail</code></td><td>Returns the LinkedIn member profile URL associated with an email address.</td></tr><tr><td>Get API Usage Stats</td><td><code>getApiUsageStats</code></td><td>Returns ContactOut API usage and remaining quota for a billing month, covering email, phone and search credits.</td></tr><tr><td>Get Bulk Contact Info</td><td><code>getBulkContactInfo</code></td><td>Returns contact details for up to 100 LinkedIn member profiles in a single synchronous request. Use Create Bulk Contact Info Job for larger batches.</td></tr><tr><td>Get Bulk Contact Info Job</td><td><code>getBulkContactInfoJob</code></td><td>Returns the status and, once complete, the results of an asynchronous bulk contact-info job created with Create Bulk Contact Info Job.</td></tr><tr><td>Get Bulk Email Verification Job</td><td><code>getBulkEmailVerificationJob</code></td><td>Returns the status and, once complete, the per-address verdicts of a bulk email verification job created with Create Bulk Email Verification Job.</td></tr><tr><td>Get Campaign</td><td><code>getCampaign</code></td><td>Returns a single outreach campaign by its identifier, optionally including performance statistics such as sends, opens, clicks and replies.</td></tr><tr><td>Get Contact Info By LinkedIn URL</td><td><code>getContactInfoByLinkedInUrl</code></td><td>Returns only the contact details held for a LinkedIn member profile: email addresses, work and personal email verification status and, optionally, phone numbers. Use Enrich Profile By LinkedIn URL when you also need biographical data.</td></tr><tr><td>Get Hashed Email Identifiers</td><td><code>getHashedEmailIdentifiers</code></td><td>Returns privacy-preserving hashed email identifiers for a batch of LinkedIn member profiles, for use in advertising audience matching. At least five unique profiles are required.</td></tr><tr><td>List Campaigns</td><td><code>listCampaigns</code></td><td>Returns a paginated list of the outreach campaigns in the connected ContactOut account, with each campaign's identifier, name and status.</td></tr><tr><td>List Decision Makers</td><td><code>listDecisionMakers</code></td><td>Returns the key decision makers at a company, identified by its LinkedIn company URL, website domain or name. Set Reveal Info to true to include email addresses and phone numbers, which consumes credits.</td></tr><tr><td>Remove Campaign Recipients</td><td><code>removeCampaignRecipients</code></td><td>Removes up to 100 recipients from an outreach campaign. Each recipient object must contain the email address identifying the recipient to remove.</td></tr><tr><td>Search Companies</td><td><code>searchCompanies</code></td><td>Searches the ContactOut company database by LinkedIn page, name, domain, employee count, location, industry, technology stack, revenue and founding year.</td></tr><tr><td>Search People</td><td><code>searchPeople</code></td><td>Searches the ContactOut people database by job title, seniority, function, company, industry, location, skills, education, experience and more, returning up to 25 matching profiles per page. Set Reveal Contact Info to true to include email addresses and phone numbers, which consumes credits.</td></tr><tr><td>Start Campaign</td><td><code>startCampaign</code></td><td>Starts an outreach campaign so that its scheduled messages begin sending to its recipients.</td></tr><tr><td>Stop Campaign</td><td><code>stopCampaign</code></td><td>Stops a running outreach campaign so that no further messages are sent to its recipients.</td></tr><tr><td>Verify Email</td><td><code>verifyEmail</code></td><td>Verifies the deliverability of a single email address and returns its status, such as valid, invalid or accept_all.</td></tr></tbody></table>

</details>

## Events

Start a workflow when one of these happens, with an [app event trigger](../../build/triggers/README.md).

<table><thead><tr><th width="240">Event</th><th width="260">Id</th><th>When it fires</th></tr></thead><tbody><tr><td>Bulk Contact Info Job Completed</td><td><code>bulk_contact_info_job_completed</code></td><td>Fires when an asynchronous bulk contact-info job finishes and ContactOut posts its results. ContactOut has no webhook registration API: you register this trigger per job. Setup: copy this trigger's URL, then run the Create Bulk Contact Info Job action with that URL in its Callback URL input. ContactOut posts the finished results to it once the job completes. Because the callback URL is supplied per job, each trigger receives only the jobs it was passed to. ContactOut sends no event-type field and no signature on this delivery.</td></tr><tr><td>Bulk Email Verification Job Completed</td><td><code>bulk_email_verification_job_completed</code></td><td>Fires when an asynchronous bulk email verification job finishes and ContactOut posts its results. ContactOut has no webhook registration API: you register this trigger per job. Setup: copy this trigger's URL, then run the Create Bulk Email Verification Job action with that URL in its Callback URL input. Because the callback URL is supplied per job, each trigger receives only the jobs it was passed to. ContactOut sends no event-type field and no signature on this delivery.</td></tr></tbody></table>
