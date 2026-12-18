<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><img src="assets/banner-light.svg" alt="Huynh Van Chi Khan, Full-Stack Developer" width="100%"></picture>
</p>

<p align="center">
  <a href="https://www.kwork.io.vn"><img src="https://img.shields.io/badge/Kworks-website-8b5cf6?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Kworks website"></a>
  <a href="https://tasks.kwork.io.vn"><img src="https://img.shields.io/badge/Ktask-live-fb923c?style=for-the-badge&logo=target&logoColor=white" alt="Ktask"></a>
  <a href="https://auth.kwork.io.vn"><img src="https://img.shields.io/badge/KAuth-live-22d3ee?style=for-the-badge&logo=auth0&logoColor=white" alt="KAuth"></a>
  <a href="https://linkedin.com/in/huynh-khan-09139826a"><img src="https://img.shields.io/badge/LinkedIn-connect-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:huynkhhan91@gmail.com"><img src="https://img.shields.io/badge/Email-say%20hello-ea4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

<p align="center"><b>Back-end first. Full-stack when it counts. Production or it didn't happen.</b></p>

<img src="assets/divider.svg" alt="" width="100%">

## 👋 About me

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/terminal-dark.svg"><img src="assets/terminal-light.svg" alt="Terminal showing a short profile of Huynh Van Chi Khan" width="100%"></picture>

I am a Full-Stack Developer in Ho Chi Minh City who likes the parts of a product that users never see but always feel: the tenant boundary that keeps data apart, the webhook that must not be processed twice, the sign-in flow that has to be both safe and painless. I build multi-tenant SaaS, REST APIs, authentication, billing and quotas, and data pipelines, then run them in production. I use AI coding tools every day to move fast, and I keep quality under control with tests and review.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/metrics-dark.svg"><img src="assets/metrics-light.svg" alt="Key numbers: 3 products live, 558 automated tests, 5 data source types, 6 products built" width="100%"></picture>

## ⚡ Right now

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/now-dark.svg"><img src="assets/now-light.svg" alt="Working on the Data Warehouse SaaS and CDP at Mebisoft, building KConnect, running Ktask, KAuth and Kworks in production" width="100%"></picture>

<img src="assets/divider.svg" alt="" width="100%">

## 🧭 How I work

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/workflow-dark.svg"><img src="assets/workflow-light.svg" alt="Workflow: understand, plan, build with AI, verify, ship" width="100%"></picture>

AI writes a lot of my first drafts. I stay responsible for the design, I read every line that ships, and tests decide whether it is done.

## 🛡️ What I care about in engineering

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/highlights-dark.svg"><img src="assets/highlights-light.svg" alt="Engineering highlights: tenant isolation, replay-safe billing, retry-safe AI writes, safe connectors, quota-aware AI, serious sign-in" width="100%"></picture>

## 🏗️ Inside a system I built

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg"><img src="assets/pipeline-light.svg" alt="Data Warehouse pipeline from sources through ingestion, Bronze, Silver, Gold to consumers" width="100%"></picture>

<img src="assets/divider.svg" alt="" width="100%">

## 🧰 Tech stack

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"><img src="assets/stack-light.svg" alt="Technology stack: languages, backend, frontend, data, auth and security, AI tools and AI in products, DevOps and cloud" width="100%"></picture>

<img src="assets/divider.svg" alt="" width="100%">

## 💼 Experience

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/experience-dark.svg"><img src="assets/experience-light.svg" alt="Timeline: Mebisoft (Oct 2025 to present), AWS First Cloud Journey (May to Aug 2025), HUTECH University (2021 to 2025)" width="100%"></picture>

<details>
<summary><b>More detail on my work at Mebisoft</b></summary>

<br>

**Data Warehouse SaaS** (NestJS, Next.js, PostgreSQL, Python, Docker)
- Turned the company Data Warehouse into a multi-tenant SaaS where each organization self-serves ingestion, scheduling, and reporting.
- Designed REST APIs with JWT and OpenID Connect sign-in, role- and plan-based authorization, validation, rate limiting, and security headers.
- Built a PostgreSQL-backed job queue, cron scheduler, workers, and a sandboxed Python runner for PostgreSQL, HTTP, CSV, Excel, and JSON sources.
- Added a Platform-admin catalog of plans and quotas with Polar checkout, plus MCP tools so AI clients can run jobs and read reports.
- Backed by 383 unit tests and 175 PostgreSQL integration tests.

**Customer Data Platform** (.NET 10, PostgreSQL, Next.js, Databricks)
- Unifies customer data from SQL Server, Google Sheets, Meta Ads, and tracking events into profiles and segments.
- Natural-language segment translation and AI-generated charts, under a server-enforced AI quota.
- Scoped, revocable MCP keys with masked personal data and retry-safe writes for AI agents.

**Earlier work**
- Azure Data Factory, Azure Container Apps, Databricks, and Delta Lake pipelines feeding Power BI.
- C#/.NET integrations with Microsoft Graph, Entra ID, Azure IoT Hub, Blob Storage, and SharePoint.

</details>

<img src="assets/divider.svg" alt="" width="100%">

## 🚀 Projects in production

I run a small product family called **[Kworks](https://www.kwork.io.vn)**: tools I wished existed, built end to end.

<a href="https://tasks.kwork.io.vn"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-ktask-dark.svg"><img src="assets/card-ktask-light.svg" alt="Ktask: project and delivery management, live at tasks.kwork.io.vn" width="100%"></picture></a>

<details>
<summary><b>Inside Ktask</b></summary>

<br>

- Multi-workspace backlog, Kanban boards, sprints, retrospectives, wiki, test cases and runs, KPI and OKR.
- Real-time notifications over Socket.IO and background jobs in BullMQ, with Zod contracts shared between the API and the React app.
- AI assists and agents (epic breakdown, sprint planning, delivery-risk analysis) that only propose changes: a person confirms, and plan quotas cap usage.
- GitLab and Jenkins integrations, webhooks, automation rules, and an MCP server for AI clients.
- Bilingual (English and Vietnamese) UI and VietQR billing through SePay.

</details>

<a href="https://auth.kwork.io.vn"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-kauth-dark.svg"><img src="assets/card-kauth-light.svg" alt="KAuth: single sign-on and identity provider, live at auth.kwork.io.vn" width="100%"></picture></a>

<details>
<summary><b>Inside KAuth</b></summary>

<br>

- An embedded OpenID Connect provider: OAuth 2.1 with PKCE, RS256-signed tokens, and a public JWKS.
- Password and Google sign-in, then passkeys, TOTP, or recovery codes as a second factor.
- Argon2id password hashing, `__Host-` cookies with CSRF protection, AES-256-GCM sealed secrets, and step-up checks for sensitive actions.
- Organizations, roles, app assignments, plans, wallet, and a full audit trail.
- Tested with unit, integration, end-to-end, and capacity suites; ships as one Docker image with a separate mail worker.

</details>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-kconnect-dark.svg"><img src="assets/card-kconnect-light.svg" alt="KConnect: multi-tenant customer care platform, in development" width="100%"></picture>

<details>
<summary><b>Inside KConnect</b></summary>

<br>

- One inbox for web chat, email, Facebook Messenger, and Zalo, where every message becomes a ticket with an owner and a deadline.
- Skill-based routing, business hours, SLA escalations, automation rules, CSAT surveys, and AI-assisted ticket classification behind guardrails.
- An embeddable Shadow DOM chat widget, a Next.js agent dashboard, and a NestJS API organized by domain modules.
- Tenant isolation covered by its own test suite, plus an OWASP ASVS level 2 security suite.

</details>

<img src="assets/divider.svg" alt="" width="100%">

## 📈 Contribution log

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg"><img src="assets/contributions-light.svg" alt="Contribution heatmap for the last year, refreshed daily" width="100%"></picture>

<p align="center">
  <img height="170" src="https://github-readme-streak-stats.herokuapp.com/?user=huynhkhandev-cloud&theme=tokyonight&hide_border=true&background=0d1117&ring=ff6a1a&fire=ff6a1a&currStreakLabel=ff6a1a" alt="Contribution streak">
</p>

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=huynhkhandev-cloud&bg_color=0d1117&color=f8fafc&line=ff6a1a&point=ffb547&area=true&area_color=ff6a1a&hide_border=true" alt="Contribution activity graph" width="100%">
</p>

<img src="assets/divider.svg" alt="" width="100%">

## 📊 GitHub stats

<p align="center">
  <img height="170" src="https://github-readme-stats.vercel.app/api?username=huynhkhandev-cloud&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0d1117" alt="GitHub stats">
  <img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=huynhkhandev-cloud&layout=compact&theme=tokyonight&hide_border=true&bg_color=0d1117" alt="Top languages">
</p>

## 📫 Contact

- Email: [huynkhhan91@gmail.com](mailto:huynkhhan91@gmail.com)
- LinkedIn: [huynh-khan-09139826a](https://linkedin.com/in/huynh-khan-09139826a)
- Products: [kwork.io.vn](https://www.kwork.io.vn)

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg"><img src="assets/footer-light.svg" alt="Let's build something solid" width="100%"></picture>
