---
description: "Use cases for products that work with their customers' Shopify, BigCommerce or Akeneo."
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

# Commerce integrations for SaaS: Shopify, BigCommerce and Akeneo

If your product helps merchants sell, ship or stock, your customers expect it to work with their store. Every merchant runs Shopify, BigCommerce or Akeneo with its own catalog, locations and policies, so each merchant connects and configures their own.

**SaaS products that need this:** shipping, inventory control, warehouse management, multichannel retail, returns management, loyalty management, product information management (PIM), drop shipping and product feeds.

## Data into your product: orders earn loyalty points

A loyalty app rewards repeat shoppers. Its customer sells on Shopify, with its own rules for which products earn points.

* **Starts when:** A shopper places an order on Shopify.
* **Fastn does:** Reads the order and the shopper, and adds the points to their account in the app.
* **Result:** Shoppers see their points right after checkout, and the merchant never uploads order files.

## Data out of your product: tracking numbers on Shopify orders

Maria buys running shoes from a store on Shopify. The store prints labels and ships with a shipping app.

* **Starts when:** The shipping app creates the label.
* **Fastn does:** Marks the Shopify order as fulfilled, with the carrier and tracking number, and writes the fulfillment status back onto the shipment.
* **Result:** Shopify sends Maria her tracking email right away, and she doesn't email the store asking where her shoes are.

## Two-way sync: stock stays matched with BigCommerce

A merchant counts stock in an inventory app and sells online on BigCommerce.

* **Starts when:** Either side changes. Stock is counted or received in the app, or an item sells on BigCommerce.
* **Fastn does:** Updates the stock level on the other side, matching products by SKU.
* **Result:** The merchant doesn't sell what they don't have, and the inventory app always knows what sold online.

## AI agents: the returns app's assistant clears refunds

A returns app has its own AI assistant. Its customer's store runs on Shopify.

* **Starts when:** A support lead asks the app's assistant: "Which approved returns from last week haven't been refunded yet? Refund them."
* **Fastn does:** Lets the assistant issue the refunds in the store's Shopify, as that lead, with their permissions.
* **Result:** A week of refunds is done in a minute, with every one logged on the return.

## At a glance

| Pattern | SaaS product | Starts when | Customer's store |
| --- | --- | --- | --- |
| Data in | Loyalty | Order placed | Shopify |
| Data out | Shipping | Label created | Shopify |
| Two-way sync | Inventory control | Either side changes | BigCommerce |
| AI agents | Returns management | A support lead asks the app's AI assistant | Shopify |

## See also

* [Connect your product](../connect-your-product.md): the four patterns, and how to set up your connector.
