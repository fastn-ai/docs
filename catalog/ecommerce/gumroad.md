---
description: "Gumroad is a platform for creators to sell digital products. Manage products, variants, offer codes, custom fields and licenses."
hidden: true
---

# Gumroad

<img src="../../.gitbook/assets/connectors/lg/gumroad.png" alt="Gumroad logo">

| | |
| --- | --- |
| **Category** | [E-commerce](README.md) |
| **Website** | [gumroad.com](https://gumroad.com) |
| **Authentication** | Access token |
| **Slug** | `gumroad` |
| **On fastn.ai** | [Embed Gumroad in your product](https://fastn.ai/integrations/gumroad) |

## Setup

Your customers enter their access token for Gumroad when they connect. Nothing else needs setting up.

## Connect in Fastn

Your customers connect Gumroad from your widget. To connect an account yourself:

1. Go to **Build → Integrations → Connectors** and search for **Gumroad**.
2. Select **Connect** on the Gumroad card.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-search.png" alt="The Connectors page in Fastn with ServiceNow typed in the search box and the ServiceNow card showing a Connect button"><figcaption><p>Search for the connector, then select Connect on its card. ServiceNow is shown here.</p></figcaption></figure>

3. Fill in the fields the form asks for, using the values from [Setup](#setup) above. Then select **Connect**.

   <figure><img src="../../.gitbook/assets/connector-guides/fastn/connect-credentials.png" alt="The Connect ServiceNow dialog with an optional account name and the Instance, Username and Password fields, and Cancel and Connect buttons"><figcaption><p>A connect form that asks for credentials. Each connector asks for its own fields.</p></figcaption></figure>

4. Check that the connection appears under **Operate → Connections** with the status `Active`. Your workflows can now use Gumroad's actions.

For more detail, see [Connect an app](../../build/connectors/connect-an-app.md).

## Actions

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Create Custom Field</td><td><code>createCustomField</code></td><td>Create a custom field on a product, collected from the buyer at checkout. The required flag is only honoured when sent as form-urlencoded, which this action does.</td></tr><tr><td>Create Offer Code</td><td><code>createOfferCode</code></td><td>Create an offer code (discount code) for a product. The discount is a fixed amount in cents by default; set offer_type to percent for a percentage discount. A universal offer code applies to every product on the account.</td></tr><tr><td>Create Product</td><td><code>createProduct</code></td><td>Create a new Gumroad product. The product is published immediately unless draft is set to true or published is set to false. Price is in the smallest currency unit (cents). Requires the edit_products or account scope.</td></tr><tr><td>Create Resource Subscription</td><td><code>createResourceSubscription</code></td><td>Register a webhook that Gumroad will POST to when the given event occurs (sale, refund, dispute, cancellation, subscription lifecycle, etc.).</td></tr><tr><td>Create Variant</td><td><code>createVariant</code></td><td>Create a variant (option) within a variant category.</td></tr><tr><td>Create Variant Category</td><td><code>createVariantCategory</code></td><td>Create a variant category on a product. Add at least one variant afterwards to keep the product valid.</td></tr><tr><td>Decrement License Uses Count</td><td><code>decrementLicenseUses</code></td><td>Decrement the uses count of a license key for a product.</td></tr><tr><td>Delete Custom Field</td><td><code>deleteCustomField</code></td><td>Delete a custom field from a product, identified by its name.</td></tr><tr><td>Delete Offer Code</td><td><code>deleteOfferCode</code></td><td>Delete an offer code from a product.</td></tr><tr><td>Delete Product</td><td><code>deleteProduct</code></td><td>Permanently delete a product from the Gumroad account.</td></tr></tbody></table>

<details>

<summary>View 34 more actions</summary>

<table><thead><tr><th width="240">Action</th><th width="260">Slug</th><th>What it does</th></tr></thead><tbody><tr><td>Delete Resource Subscription</td><td><code>deleteResourceSubscription</code></td><td>Delete a webhook resource subscription by its ID.</td></tr><tr><td>Delete Variant</td><td><code>deleteVariant</code></td><td>Delete a variant from a variant category.</td></tr><tr><td>Delete Variant Category</td><td><code>deleteVariantCategory</code></td><td>Delete a variant category from a product.</td></tr><tr><td>Disable License</td><td><code>disableLicense</code></td><td>Disable a license key for a product.</td></tr><tr><td>Disable Product</td><td><code>disableProduct</code></td><td>Unpublish a product so it is no longer available for sale.</td></tr><tr><td>Enable License</td><td><code>enableLicense</code></td><td>Enable a previously disabled license key for a product.</td></tr><tr><td>Enable Product</td><td><code>enableProduct</code></td><td>Publish a product for sale. Requires a payment method connected to the account.</td></tr><tr><td>Get Earnings</td><td><code>getEarnings</code></td><td>Retrieve the seller's earnings overview.</td></tr><tr><td>Get Offer Code</td><td><code>getOfferCode</code></td><td>Retrieve a single offer code for a product.</td></tr><tr><td>Get Product</td><td><code>getProduct</code></td><td>Retrieve a single product by its Gumroad product ID.</td></tr><tr><td>Get Sale</td><td><code>getSale</code></td><td>Retrieve a single sale by its ID.</td></tr><tr><td>Get Sales Summary</td><td><code>getSalesSummary</code></td><td>Retrieve an aggregate summary of the seller's sales.</td></tr><tr><td>Get Subscriber</td><td><code>getSubscriber</code></td><td>Retrieve a single subscriber by its ID.</td></tr><tr><td>Get User</td><td><code>getUser</code></td><td>Retrieve the authenticated Gumroad user's profile information.</td></tr><tr><td>Get Variant</td><td><code>getVariant</code></td><td>Retrieve a single variant within a variant category.</td></tr><tr><td>Get Variant Category</td><td><code>getVariantCategory</code></td><td>Retrieve a single variant category of a product.</td></tr><tr><td>List Custom Fields</td><td><code>listCustomFields</code></td><td>List all custom fields configured on a product.</td></tr><tr><td>List Offer Codes</td><td><code>listOfferCodes</code></td><td>List all offer codes (discount codes) for a product.</td></tr><tr><td>List Payouts</td><td><code>listPayouts</code></td><td>List the seller's payouts.</td></tr><tr><td>List Product Reviews</td><td><code>listProductReviews</code></td><td>List customer reviews for a product.</td></tr><tr><td>List Products</td><td><code>listProducts</code></td><td>List all products for the authenticated Gumroad account.</td></tr><tr><td>List Resource Subscriptions</td><td><code>listResourceSubscriptions</code></td><td>List all webhook resource subscriptions of a given type for the account.</td></tr><tr><td>List Sales</td><td><code>listSales</code></td><td>List successful sales for the account, optionally filtered by date, product, or buyer email.</td></tr><tr><td>List Subscribers</td><td><code>listSubscribers</code></td><td>List subscribers for a subscription or membership product, optionally filtered by email.</td></tr><tr><td>List Variant Categories</td><td><code>listVariantCategories</code></td><td>List all variant categories for a product.</td></tr><tr><td>List Variants</td><td><code>listVariants</code></td><td>List all variants within a variant category.</td></tr><tr><td>Mark Sale As Shipped</td><td><code>markSaleAsShipped</code></td><td>Mark a physical-product sale as shipped, optionally recording a tracking URL. Returns the updated sale.</td></tr><tr><td>Refund Sale</td><td><code>refundSale</code></td><td>Refund a sale in full, or partially when an amount in cents is supplied. Returns the updated sale.</td></tr><tr><td>Update Custom Field</td><td><code>updateCustomField</code></td><td>Update a product custom field, identified by its current name. Only the required flag and the variant scope can be changed; the field name and type are fixed at creation, so delete and recreate the field to change either.</td></tr><tr><td>Update Offer Code</td><td><code>updateOfferCode</code></td><td>Update an existing offer code on a product. Gumroad allows changing the code text, its usage limit and its minimum order total; the discount amount cannot be changed after creation.</td></tr><tr><td>Update Product</td><td><code>updateProduct</code></td><td>Update an existing Gumroad product. Only the fields you send are changed, except tags, cover_ids and files, which fully replace the existing collection. Price is not allowed for tiered memberships; use the variant actions for tier pricing.</td></tr><tr><td>Update Variant</td><td><code>updateVariant</code></td><td>Update a variant's name, price difference, or maximum purchase count.</td></tr><tr><td>Update Variant Category</td><td><code>updateVariantCategory</code></td><td>Update the title of a variant category.</td></tr><tr><td>Verify License</td><td><code>verifyLicense</code></td><td>Verify a license key for a product and optionally increment its uses count.</td></tr></tbody></table>

</details>

