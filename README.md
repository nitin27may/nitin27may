<img src="assets/banner.svg" width="100%" alt="Nitin Singh, Solutions Architect. Enterprise AI agent systems, designed and shipped. Keyless, zero trust, observable from the first commit. 15+ years building enterprise systems, 280+ GitHub stars, a 34-chapter agent framework course, 90+ articles.">

I design the system and write the code, from API contracts through to deployment on AKS: enterprise systems across insurance, fintech, and SaaS, and now multi-agent and RAG systems built keyless and zero trust from the first commit. Most of my production work is on Azure, and I am open to work on any cloud and any AI stack.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/principles-dark.svg">
  <img src="assets/principles-light.svg" width="100%" alt="How I work. Keyless: managed and workload identity, no secrets to leak or rotate. Zero trust: every call authenticated, user identity carried to agents and tools. Observable: traces, logs, and token and cost tracking from the first deployment. Governed AI: evals, guardrails, and human approval on actions that matter.">
</picture>

## Selected work

**[e-commerce-agents](https://github.com/nitin27may/e-commerce-agents)** is a complete multi-agent application, not a sample that stops at "the agent replied": a storefront, an orchestrator, and five specialist agents talking A2A, with human approvals, evals, and tracing. It ships in Python and .NET behind the same frontend, with a 34-chapter course that builds up to it. [Documentation](https://nitinksingh.com/e-commerce-agents/) · [Demo](https://nitinksingh.com/e-commerce-agents/getting-started/demo-guide.html)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg">
  <img src="assets/architecture-light.svg" width="100%" alt="Architecture of e-commerce-agents: a user reaches a Next.js storefront, which calls an orchestrator with a JWT. The orchestrator calls five specialist agents over A2A, backed by PostgreSQL with pgvector. Risky actions route to human approval, and traces and cost go to OpenTelemetry. The signed-in user's identity is carried on every hop.">
</picture>

<a href="https://github.com/nitin27may/ms-graph-mcp"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-ms-graph-mcp-dark.svg"><img src="assets/card-ms-graph-mcp-light.svg" width="49.5%" alt="ms-graph-mcp: MCP server giving AI agents 85 Microsoft Graph tools. Delegated OAuth, so the agent acts as the signed-in user. Python, MCP, Entra ID."></picture></a> <a href="https://github.com/nitin27may/mcp-generator"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-mcp-generator-dark.svg"><img src="assets/card-mcp-generator-light.svg" width="49.5%" alt="mcp-generator: turns an OpenAPI or Swagger spec into a governed, portable MCP tool surface. TypeScript, MCP."></picture></a>
<a href="https://github.com/nitin27may/clean-architecture-docker-dotnet-angular"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-clean-architecture-dark.svg"><img src="assets/card-clean-architecture-light.svg" width="49.5%" alt="clean-architecture-docker-dotnet-angular: full-stack Clean Architecture reference with role-based access control and activity logging. .NET 11, Angular 22, PostgreSQL. 60+ stars."></picture></a> <a href="https://github.com/nitin27may/mean-docker"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-mean-docker-dark.svg"><img src="assets/card-mean-docker-light.svg" width="49.5%" alt="mean-docker: containerized MEAN stack reference with JWT auth and a CI-verified quick start. Angular 22, Node 26, MongoDB 9. 100+ stars."></picture></a>

Docs and longer write-ups for every project are at [nitinksingh.com/projects](https://nitinksingh.com/projects/).

## Stack

**AI and agents** · Microsoft Agent Framework, LangGraph, MCP, A2A, Azure OpenAI, Anthropic Claude<br>
**Identity and security** · Entra ID, Managed Identity, Workload Identity Federation, OBO, Key Vault<br>
**Cloud and delivery** · Azure (AKS, Service Bus, API Management), Kubernetes, Helm, GitHub Actions<br>
**Backend and frontend** · C# / .NET, Python, TypeScript, Angular, Next.js<br>
**Data and observability** · Azure SQL, Cosmos DB, PostgreSQL, OpenTelemetry, Application Insights

## Writing

- [The Keyless Cookbook: Managed Identity for Every Azure Service Your Agent Touches](https://nitinksingh.com/posts/azure-keyless-managed-identity-cookbook/)
- [Choosing the Right Agent Identity: Managed Identity, Entra Agent ID, OBO, or Service Principal](https://nitinksingh.com/posts/choosing-the-right-agent-identity/)
- [Microsoft Agent Framework v1, in Python and .NET](https://nitinksingh.com/posts/maf-v1-21-putting-it-all-together/): a 28-part series

More at [nitinksingh.com](https://nitinksingh.com). Working on agent orchestration, keyless identity, or an architecture worth thinking through? [I'm glad to talk](https://nitinksingh.com/work/).

<a href="https://nitinksingh.com"><img src="assets/website.svg" width="16" height="16" alt="Website"></a> <a href="https://nitinksingh.com">nitinksingh.com</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/nitin27may"><img src="assets/linkedin.svg" width="16" height="16" alt="LinkedIn"></a> <a href="https://www.linkedin.com/in/nitin27may">nitin27may</a> &nbsp;·&nbsp; <a href="https://x.com/nitin27may"><img src="assets/x.svg" width="16" height="16" alt="X"></a> <a href="https://x.com/nitin27may">@nitin27may</a> &nbsp;·&nbsp; <a href="mailto:nitin.singh21@hotmail.com"><img src="assets/email.svg" width="16" height="16" alt="Email"></a> <a href="mailto:nitin.singh21@hotmail.com">nitin.singh21@hotmail.com</a>
