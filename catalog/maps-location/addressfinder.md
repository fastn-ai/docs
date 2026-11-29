---
description: "Addressfinder verifies addresses in Australia and New Zealand. Search addresses, get address and location details, and reverse geocode."
hidden: true
---

# Addressfinder

<img src="../../.gitbook/assets/connectors/lg/addressfinder.png" alt="Addressfinder logo">

| | |
| --- | --- |
| **Category** | [Maps and location](README.md) |
| **Website** | [addressfinder.com](https://addressfinder.com) |
| **Authentication** | OAuth 2.0 |
| **Slug** | `addressfinder` |
| **On fastn.ai** | [Embed Addressfinder in your product](https://fastn.ai/integrations/addressfinder) |

## Setup

Your customers sign in to Addressfinder through Fastn's own OAuth app, so nothing needs setting up first. To show your own app on the consent screen instead, add your OAuth app on the connector's **Auth** tab under **Manage providers**.

## Connect in Fastn

Your customers connect Addressfinder from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Addressfinder**.
2. Select **Connect** on the Addressfinder card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Keep the **Default** auth provider, or choose your own OAuth app if you added one. Pick the **Scopes** you need, select **Authorize**, then sign in to Addressfinder and approve access in the window that opens.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-oauth.png" alt="The Connect Salesforce dialog for OAuth 2.0 with the Default auth provider, an optional account name, the Scopes selector and an Authorize button"><figcaption><p>A connect form for OAuth 2.0. Salesforce is shown here.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Addressfinder's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Get Australian Address Metadata</td><td><code>getAustralianAddressMetadata</code></td><td>Loads the full metadata for a single Australian address selected from Search Australian Addresses, including parsed address components, postcode, GPS coordinates, G-NAF and Australia Post identifiers, local government area and census statistical areas. Supply exactly one of Address ID, G-NAF ID or DPID to identify the address.</td></tr><tr><td>Get Australian Location Metadata</td><td><code>getAustralianLocationMetadata</code></td><td>Loads the full metadata for an Australian location selected from Search Australian Locations, including the location type, state, postcode, street details and GPS coordinates.</td></tr><tr><td>Get International Address Metadata</td><td><code>getInternationalAddressMetadata</code></td><td>Loads the full metadata for an international address selected from Search International Addresses, including formatted address lines, city, state, postcode, country, parsed street and unit components and optional GPS coordinates. The country code must match the one used for the original search.</td></tr><tr><td>Get New Zealand Address Metadata</td><td><code>getNewZealandAddressMetadata</code></td><td>Loads the full metadata for a single New Zealand address selected from Search New Zealand Addresses or Reverse Geocode New Zealand Address, including parsed address components, postal lines, GPS coordinates, LINZ and NZ Post identifiers and Statistics New Zealand geographic areas. Supply either the Address PXID or the NZ Post DPID.</td></tr><tr><td>Get New Zealand Location Metadata</td><td><code>getNewZealandLocationMetadata</code></td><td>Loads the metadata for a New Zealand location selected from Search New Zealand Locations, including the canonical location name, geographic coordinates, city and region. Fields not applicable to the location type, such as street or suburb for a region, are omitted.</td></tr><tr><td>Get New Zealand Point Of Interest Metadata</td><td><code>getNewZealandPointOfInterestMetadata</code></td><td>Loads the full metadata for a New Zealand point of interest selected from Search New Zealand Points Of Interest, including its name, geographic coordinates, linked street address, postal lines, territorial authority and LINZ identifiers.</td></tr><tr><td>Reverse Geocode New Zealand Address</td><td><code>reverseGeocodeNewZealandAddress</code></td><td>Takes a WGS84 longitude and latitude and returns the nearest matching New Zealand addresses ordered by distance. Use the returned pxid with Get New Zealand Address Metadata to load the full address record.</td></tr><tr><td>Search Australian Addresses</td><td><code>searchAustralianAddresses</code></td><td>Searches the Australian Addressfinder database for addresses closely matching a partial address string and returns a ranked list of completions. Use the returned id with Get Australian Address Metadata to load the full address record. Results can be sourced from the Geoscape G-NAF physical address dataset, the Australia Post PAF postal dataset, or both.</td></tr><tr><td>Search Australian Locations</td><td><code>searchAustralianLocations</code></td><td>Searches Australian locations - streets, localities (suburbs) and states - matching a partial query string, returning a ranked list of completions. Use the returned id with Get Australian Location Metadata to load the full location record.</td></tr><tr><td>Search International Addresses</td><td><code>searchInternationalAddresses</code></td><td>Searches addresses in a supported international country for matches to a partial address string and returns a ranked list of completions. Use the returned id with Get International Address Metadata to load the full address record.</td></tr></tbody></table>

<details>

<summary>View 7 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Search New Zealand Addresses</td><td><code>searchNewZealandAddresses</code></td><td>Searches the New Zealand Addressfinder database for addresses closely matching a partial address string and returns a ranked list of completions. Use the returned pxid with Get New Zealand Address Metadata to load the full address record. Results can be filtered by NZ Post delivery status, PO Box or rural addresses, region and match strictness.</td></tr><tr><td>Search New Zealand Locations</td><td><code>searchNewZealandLocations</code></td><td>Searches New Zealand locations - streets, suburbs, cities and regions - matching a partial query string, returning a ranked list of completions. Use the returned pxid with Get New Zealand Location Metadata to load the full location record. The street, suburb, city and region filters are applied additively, so exclude the location types you do not want.</td></tr><tr><td>Search New Zealand Points Of Interest</td><td><code>searchNewZealandPointsOfInterest</code></td><td>Searches New Zealand points of interest - named businesses, buildings and landmarks - matching a partial name or address, returning a ranked list of completions. Use the returned id with Get New Zealand Point Of Interest Metadata to load the full record.</td></tr><tr><td>Verify Australian Address</td><td><code>verifyAustralianAddress</code></td><td>Verifies a free-text Australian address that may contain spelling mistakes or other errors against the Geoscape G-NAF and Australia Post PAF databases, returning the corrected, fully parsed address record and whether a match was found. At least one of the G-NAF or PAF dataset flags must be supplied, otherwise the API returns error code 1000.</td></tr><tr><td>Verify Email Address</td><td><code>verifyEmailAddress</code></td><td>Verifies an email address by validating its syntax, checking that the domain is configured to receive mail, confirming the mailbox exists, and identifying the email service provider. Returns a verified state plus deliverability, disposable, role-account, public-provider and catch-all indicators. Requires the email scope on your Addressfinder credentials.</td></tr><tr><td>Verify New Zealand Address</td><td><code>verifyNewZealandAddress</code></td><td>Verifies a free-text New Zealand address that may contain spelling mistakes or other errors against the Addressfinder database, returning the corrected, fully parsed address record, whether a match was found, and any part of the input that could not be matched.</td></tr><tr><td>Verify Phone Number</td><td><code>verifyPhoneNumber</code></td><td>Verifies a phone number by checking its syntax and number range and then performing a live network check for connection status. Returns the line type and status plus the number formatted in national and international notation. Requires the phone scope on your Addressfinder credentials.</td></tr></tbody></table>

</details>

