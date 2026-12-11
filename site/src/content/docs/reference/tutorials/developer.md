---
title: Developer tutorials
description: 'Tutorials for developers embedding Fastn in their product: embed tokens, API keys, customer identifiers, connection scope, deployment, and MCP.'
hidden: true
gitbook: tutorials/developer/README.md
---

These tutorials are for developers embedding Fastn into their own product. Your customers use the embedded widget to connect their apps and configure integrations; your job is to render that widget inside your application and generate the tokens that scope it to each customer.

You don't run Fastn locally or build the integration infrastructure yourself. Fastn runs as a hosted platform. You embed its widget as an iframe, generate a short-lived token from your backend, and decide how connections are scoped to your customers.

### In this section

[**How embedding works**](/embed/embedding/how-embedding-works) - The embedding model: how the iframe, the token, and your backend fit together.

[**Embedding quickstart**](/embed/embedding/embedding-quickstart) - Generate a token, render the iframe, and see a working connection.

[**Generate embed tokens**](/embed/embedding/generating-embed-tokens) - The token endpoint, the server-side pattern, and token lifecycle.

[**Authentication**](/get-started/authentication-and-api-keys) - Test vs live keys and the headers each requires.

[**Find your org identifier**](/embed/api-keys/finding-your-org-identifier) - Locate the customer identifier your token request needs.

[**Customers and tenancy**](/embed/embedding/understanding-tenancy) - The two ways connections can be scoped, and how to choose.

[**Deployment checklist**](/build/lifecycle/deployment) - Environment variables and deploy-time considerations.

[**Fastn MCP server**](/build/building-from-your-ai-agent/mcp-gateway) - Connect your AI tool, such as Claude or Cursor, to build and manage integrations; Fastn Connect gives AI agents your customers' connected apps as tools.

[**Troubleshooting**](/operate/troubleshooting/troubleshooting) - Common errors and their causes.
