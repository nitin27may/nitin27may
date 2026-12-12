<img src="assets/banner.svg" width="100%" alt="Nitin Kumar Singh, Lead Solutions Architect. Enterprise AI agent systems, designed and shipped. Keyless, zero trust, observable from the first commit. 15+ years building enterprise systems, 280+ GitHub stars, a 34-chapter agent framework course, 90+ articles.">

I design the system and I write the code. I build the first working version, then take it through to production: API contracts, agents, identity, deployment on AKS. I have spent 15+ years on enterprise software in insurance, fintech and SaaS, and my work now is multi-agent and RAG systems that have to hold up in front of auditors and customers.

## Microsoft Certified

- <img src="https://learn.microsoft.com/en-us/media/learn/certification/badges/microsoft-certified-expert-badge.svg" width="20" height="20" alt=""> Agentic AI Business Solutions Architect (Expert, AB-100)
- <img src="https://learn.microsoft.com/en-us/media/learn/certification/badges/microsoft-certified-expert-badge.svg" width="20" height="20" alt=""> Multi-Agent AI Solutions (Expert, AI-500)
- <img src="https://learn.microsoft.com/en-us/media/learn/certification/badges/microsoft-certified-associate-badge.svg" width="20" height="20" alt=""> Azure AI Apps and Agents Developer (Associate, AI-103)

## How I work

- Managed and workload identity instead of stored secrets
- Every call authenticated, with the user's identity carried to agents and tools
- Traces, logs, and token and cost tracking from the first deployment
- Evals, guardrails, and human approval on actions that matter

## Selected work

**[e-commerce-agents](https://github.com/nitin27may/e-commerce-agents)** is a complete multi-agent application: a storefront, an orchestrator and five specialist agents talking over A2A, with human approvals, evals and tracing. I built it twice, in Python and in .NET, behind the same frontend, and wrote a 34-chapter course that builds up to it. [Documentation](https://nitinksingh.com/e-commerce-agents/) · [Demo](https://nitinksingh.com/e-commerce-agents/getting-started/demo-guide.html)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg">
  <img src="assets/architecture-light.svg" width="100%" alt="Architecture of e-commerce-agents: a user reaches a Next.js storefront, which calls an orchestrator with a JWT. The orchestrator calls five specialist agents over A2A, backed by PostgreSQL with pgvector. Risky actions route to human approval, and traces and cost go to OpenTelemetry. The signed-in user's identity is carried on every hop.">
</picture>

- **[ms-graph-mcp](https://github.com/nitin27may/ms-graph-mcp)**: an MCP server with 85 Microsoft Graph tools. It uses delegated OAuth, so the agent acts as the signed-in user.
- **[mcp-generator](https://github.com/nitin27may/mcp-generator)**: turns an OpenAPI or Swagger spec into MCP tools.
- **[ai-resources](https://github.com/nitin27may/ai-resources)**: a framework-free reference for AI engineering fundamentals.
- **[clean-architecture-docker-dotnet-angular](https://github.com/nitin27may/clean-architecture-docker-dotnet-angular)**: a full-stack .NET and Angular starter with role-based access control and activity logging.
- **[mean-docker](https://github.com/nitin27may/mean-docker)**: a containerized MEAN stack reference with JWT auth.

Docs for the projects are at [nitinksingh.com/projects](https://nitinksingh.com/projects/).

## Stack

**AI and agents** · Microsoft Agent Framework, LangGraph, MCP, A2A, Azure OpenAI, Microsoft Foundry, Anthropic Claude<br>
**Identity and security** · Entra ID, Managed Identity, Workload Identity Federation, OBO, Key Vault<br>
**Cloud and delivery** · Azure (AKS, Service Bus, API Management), Kubernetes, Helm, GitHub Actions<br>
**Backend and frontend** · C# / .NET, Python, TypeScript, Angular, Next.js<br>
**Data and observability** · Azure SQL, Cosmos DB, PostgreSQL, OpenTelemetry, Application Insights

Most of my production work is on Azure. The patterns carry to other clouds and AI stacks.

## Writing

- [The Keyless Cookbook: Managed Identity for Every Azure Service Your Agent Touches](https://nitinksingh.com/posts/azure-keyless-managed-identity-cookbook/)
- [Choosing the Right Agent Identity: Managed Identity, Entra Agent ID, OBO, or Service Principal](https://nitinksingh.com/posts/choosing-the-right-agent-identity/)
- [Microsoft Agent Framework v1, in Python and .NET](https://nitinksingh.com/posts/maf-v1-21-putting-it-all-together/): a 28-part series

Open to conversations about principal and lead architect roles in enterprise AI. [Get in touch](https://nitinksingh.com/work/).

<a href="https://nitinksingh.com"><img src="assets/website.svg" width="16" height="16" alt="Website"></a> <a href="https://nitinksingh.com">nitinksingh.com</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/nitin27may"><img src="assets/linkedin.svg" width="16" height="16" alt="LinkedIn"></a> <a href="https://www.linkedin.com/in/nitin27may">nitin27may</a> &nbsp;·&nbsp; <a href="https://x.com/nitin27may"><img src="assets/x.svg" width="16" height="16" alt="X"></a> <a href="https://x.com/nitin27may">@nitin27may</a> &nbsp;·&nbsp; <a href="mailto:nitin.singh21@hotmail.com"><img src="assets/email.svg" width="16" height="16" alt="Email"></a> <a href="mailto:nitin.singh21@hotmail.com">nitin.singh21@hotmail.com</a>
