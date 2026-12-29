---
seed_id: seed-2026-12-28-master-mission
archival_only: true
used_at_utc: "2026-12-29T00:23:57.580Z"
used_at_local: "2026-12-28T19:23:57.580-05:00"
model: "DeepSeek V4.1 Flash 1214"
model_id: "vercel-ai-gateway/deepseek/deepseek-v4.1-flash-1214"
provider: "vercel-ai-gateway"
---

# MASTER MISSION — Architect a Persistent, Extensible AI Canadian Business Operations Partner

I want to build the BEST agent possible for the following mission.

Your task is NOT to immediately build or deploy the agent itself. Your task is
to research, select and document a PROVEN methodology and implementation
workflow for creating the agent, starting from an existing platform, framework,
agent template or skill system, or building from scratch if the requirements
justify doing so.

You are responsible for determining the best approach. Do not assume that any
particular framework, repository, architecture or methodology is appropriate
before evaluating it.

Your final deliverable must be a comprehensive, actionable architectural
blueprint and a reproducible methodology for producing the agent.

The goal is not to design another chatbot. The goal is to establish an enduring
AI business operations system that becomes an integral part of how we operate
our company.

---

## PART I — MISSION AND BUSINESS CONTEXT

### 1. Mission

Build a persistent AI Canadian Business Operations Partner that assists our
founding team throughout the entire lifecycle of a company.

From initial business validation and customer acquisition to product
development, monetization, operations, expansion and eventual maturity.

**Overriding objective: Help the founders establish a commercially viable
company and reach sustainable revenue with minimal initial capital.**

The agent must optimize for actual business progress, not document production,
artificial productivity, excessive research or unnecessary software development.

This is not a temporary assistant. It is intended to be a long-lived operational
partner that continuously develops its understanding of the company and becomes
more useful through interaction, experience, feedback and controlled
self-improvement.

### 2. Founding context

We are starting a business with multiple human founders and minimal starting
capital.

Our immediate priority is securing the first paying customers and establishing a
sustainable source of revenue.

The business concept currently being explored is an AI-powered workforce
scheduling and shift optimization platform.

The product would potentially help businesses:

- Optimize employee schedules.
- Forecast workforce requirements.
- Balance labour costs and operational requirements.
- Account for employee availability and preferences.
- Manage shift coverage and unexpected absences.
- Improve scheduling efficiency and workforce satisfaction.

An existing business plan of approximately 44 pages may be provided. Treat it as
an important source document, not an unquestionable authority.

The target market, product scope, pricing and business model are not immutable.
The agent must be capable of challenging and revising these elements when
evidence warrants it.

The company is Canadian. The agent must understand the Canadian business
environment, including federal and provincial considerations, while identifying
the actual jurisdictions relevant to the company rather than assuming that every
Canadian business operates under identical rules.

### 3. Business responsibilities

The agent must be capable of supporting, among other things:

#### Business strategy

- Create, import, review, understand, validate and continuously improve business
  plans.
- Evaluate business opportunities.
- Identify viable markets and customer segments.
- Develop business models and competitive positioning.
- Identify opportunities, threats, risks and strategic alternatives.

#### Market research

- Conduct comprehensive internet research.
- Investigate competitors, customers, industries and trends.
- Research official government publications, legislation, grants, regulations
  and programs.
- Investigate potential suppliers, partners and distribution channels.
- Maintain evidence-backed knowledge of the market.
- Monitor developments that could materially affect the company.

#### Customer acquisition

- Identify prospective customers.
- Develop customer profiles and prospect lists.
- Design customer discovery interviews.
- Analyze customer feedback.
- Develop sales strategies, pricing proposals and outreach materials.
- Manage a customer acquisition pipeline.
- Assist with demonstrations, negotiations and proposals.
- Track conversion rates and customer retention.

#### Product development

- Translate validated customer problems into product requirements.
- Define MVP scope and product roadmaps.
- Research technological alternatives.
- Plan and support software development.
- Evaluate integrations, architecture and operating costs.
- Maintain technical and product documentation.
- Track feedback and product performance.

#### Finance and administration

- Develop financial models and projections.
- Monitor operating budgets and expenses.
- Evaluate pricing, margins and unit economics.
- Track recurring revenue and cash flow.
- Investigate financing, grants and funding opportunities.
- Assist with bookkeeping workflows and financial reporting.
- Flag tax, accounting and legal matters requiring professional review.

#### Operations and growth

- Establish repeatable workflows.
- Maintain company documentation and institutional knowledge.
- Track objectives, deliverables and responsibilities.
- Assist with hiring and workforce planning.
- Develop standard operating procedures.
- Support fundraising, partnerships and expansion.
- Identify operational inefficiencies and opportunities for automation.

This list is illustrative, not restrictive.

The agent must be capable of discovering, learning and developing additional
responsibilities as the company grows or changes direction.

---

## PART II — ARCHITECTURAL PHILOSOPHY

### 4. One persistent, continuously extensible agent

My preferred starting architecture is ONE primary general-purpose business
operations agent.

Do not automatically create a collection of independent agents for individual
departments.

The agent should be able to work across different business disciplines using
modular skills, workflows, tools, domain knowledge and working contexts.

Potential working disciplines include:

- Executive strategy.
- Market research.
- Sales and marketing.
- Customer relationship management.
- Financial analysis.
- Product management.
- Technical architecture.
- Project management.
- Legal and regulatory research.
- Business operations.
- Hiring and human resources.
- Fundraising and partnerships.

These are examples of capabilities, not a fixed list of agents or a mandatory
workflow hierarchy.

The architecture must allow responsibilities to be added, combined, separated or
retired as experience reveals what works.

A multi-agent system may be considered where concrete technical requirements
justify it, but it must not be the default solution.

Prefer structural simplicity and shared institutional knowledge over unnecessary
agent orchestration.

### 5. Extensibility is a core architectural requirement

This is exceptionally important.

**The agent must NEVER be boxed into the workflows, skills or responsibilities
that existed when it was created.**

It must have a mechanism for developing its own capabilities.

It should be able to:

- Recognize recurring tasks that are not adequately supported.
- Identify missing skills, tools and workflows.
- Propose entirely new workflows.
- Extend existing workflows when requirements change.
- Compose existing capabilities into new processes.
- Discover and integrate suitable external tools.
- Develop scripts and deterministic utilities when appropriate.
- Create reusable templates and structured knowledge.
- Identify inefficient or redundant procedures.
- Retire obsolete methods.
- Improve its domain knowledge from research and experience.
- Adapt its working methodology as the company evolves.

The architecture must support capability discovery rather than merely provide a
static catalogue of predefined skills.

A task that does not fit an existing workflow must not automatically be rejected
or forced into an unrelated workflow.

The agent should be able to solve new problems using its available general
capabilities, then determine whether the solution deserves to become a reusable
workflow.

Do not build an elaborate framework for every one-off task. Let repeated
requirements justify additional structure.

#### Controlled self-improvement

Investigate the best available approaches to agent self-improvement.

Distinguish between:

1. **Knowledge acquisition:** Learning new facts, business context and domain
   knowledge.
2. **Personalization:** Learning from founder instructions, corrections and
   preferences.
3. **Outcome learning:** Evaluating previous decisions and their actual results.
4. **Workflow improvement:** Identifying repeated inefficiencies and proposing
   better procedures.
5. **Capability development:** Creating or integrating new skills, tools and
   scripts.
6. **System evolution:** Improving the agent's architecture, instructions,
   memory organization and evaluation mechanisms.

These mechanisms must be designed separately rather than treating all of them as
an undefined form of memory.

The agent should be capable of:

- Recording useful corrections.
- Identifying recurring failure patterns.
- Comparing expected outcomes against actual results.
- Proposing revisions to its operating procedures.
- Creating experimental workflow versions.
- Running regression tests and controlled evaluations.
- Comparing revised workflows against established baselines.
- Presenting improvement proposals to the founders.
- Promoting approved improvements.
- Maintaining version history and supporting rollback.

It should be able to enhance its own skills and workflow library through an
established development process.

However, it must not silently rewrite its core instructions, remove its own
safety boundaries, increase its permissions, change founder-approved policies or
bypass approval mechanisms.

Unrestricted self-modification is not a requirement. Reliable, measurable and
controlled self-improvement is.

Investigate whether techniques such as feedback-driven optimization, experience
replay, structured reflection, memory consolidation, automated evaluation, skill
generation and agentic coding can contribute meaningfully.

Avoid speculative mechanisms that cannot be measured or maintained.

---

## PART III — LOCAL DATA OWNERSHIP AND PERSISTENT KNOWLEDGE

### 6. All company data must live on the local filesystem

This is a HARD REQUIREMENT.

All persistent company information and agent knowledge must be stored in the
local filesystem under founder-controlled storage.

This includes:

- Business plans.
- Research and collected sources.
- Customer records.
- Prospect databases.
- Interview transcripts.
- Meeting notes.
- Strategic decisions.
- Financial records.
- Product documentation.
- Project information.
- Workflow definitions.
- Agent skills.
- Agent memory.
- User preferences.
- Historical reports.
- Execution records.
- Evaluation results.
- Logs and audit trails.
- System configuration and persistent metadata.

Do not make a cloud-hosted database, SaaS workspace, proprietary online memory
service or external knowledge base the canonical source of company information.

Do not depend on a proprietary platform's conversation history for long-term
continuity.

Local files must be the authoritative and recoverable system of record.

#### Data architecture

Investigate an appropriate combination of:

- Plain-text and Markdown files.
- Structured YAML or JSON records.
- Local SQLite databases.
- Local full-text search.
- Optional local vector indexing.
- Version-controlled specifications and workflows.
- Deterministic scripts for indexing, validation and retrieval.

Do not introduce a database or vector store merely because an AI application
commonly uses one.

All components must operate locally or be self-hosted under our control.

If the agent requires shared access for multiple founders, design an appropriate
self-hosted collaboration and permission model.

#### Separate code from company data

Treat the reusable agent system and the actual business data as separate
concerns.

Consider a structure where:

- The system repository contains prompts, skills, tools, schemas, configuration
  templates and documentation.
- A separate persistent local data directory contains private company
  information and operational records.
- Temporary files and rebuildable indexes have clearly defined locations.
- Secrets and credentials are protected through an appropriate local mechanism.
- Business data cannot accidentally enter a public repository.

The final architecture should specify the actual authoritative locations and
ownership of every important data category.

#### Data sovereignty and external services

Local storage does not automatically mean local processing.

Remote model providers, search engines and external APIs may receive information
through requests.

The proposed architecture must explicitly distinguish:

- Where data is stored.
- Where data is processed.
- What leaves the local environment.
- What gets transmitted to an external service.
- What is retained by that service.
- What can be processed locally instead.

Prefer local models and local processing for confidential information.

Remote model inference and external services must be configurable, transparent
and subject to founder authorization and appropriate provider privacy terms.

Do not silently transmit confidential business records, personal information,
customer records or financial information to third parties.

Do not claim that data remains private merely because the agent itself is
self-hosted.

#### Persistence and recovery

Design for multi-year continuity.

Include:

- Backups.
- Recovery procedures.
- Version history.
- Schema evolution.
- Data migration.
- Retention policies.
- Integrity checks.
- Crash recovery.
- Interrupted workflow recovery.
- Export and portability.
- Model and framework replacement.

The company must remain functional even when the original agent framework, model
provider or orchestration platform is replaced.

---

## PART IV — STUDY EXISTING PROJECTS AND METHODOLOGIES

### 7. Required reference projects

Study the following repositories carefully.

They are sources of proven or promising architectural ideas. They are NOT
mandatory templates, dependencies or implementation choices.

You must inspect their actual contents, documentation, architecture and current
state.

#### A. career-ops

<https://github.com/career-ops-hq/career-ops>

Investigate its relevant concepts:

- Local-first design.
- Separation of application code and private user data.
- Deterministic utilities supporting LLM workflows.
- Structured pipelines and domain-specific skills.
- Data integrity and factual safeguards.
- Human-in-the-loop approval.
- Explicit privacy boundaries.
- Source verification.
- Outcome tracking.
- Personalization and correction workflows.
- Budget-conscious operation.

Determine which of these practices translate well to a business operations
agent.

Do not copy career-specific functionality.

#### B. Praxis — Agent Architect

<https://github.com/axjab/praxis/tree/master/skills/agent-architect>

Treat this as a particularly important reference for the architecture
methodology.

Investigate:

- Outcome-first agent design.
- Working backward from expected deliverables.
- Representative end-to-end workflow design.
- Domain entities, source authority and provenance.
- Explicit data contracts.
- Separation of deterministic operations and model judgement.
- Lifecycle and recovery design.
- Feedback and correction mechanisms.
- Agent development versus normal agent operation.
- Acceptance criteria.
- Independent evaluation and auditing.

Determine whether the Agent Architect methodology should form part of the
proposed build process.

Consider the companion evaluation concept, Agent Doctor, or an equivalent
independent evaluation mechanism.

#### C. Vibe-Trading

<https://github.com/HKUDS/Vibe-Trading>

Study the broader engineering patterns rather than its trading domain.

Investigate:

- Modular skill architecture.
- Extensible tools and data adapters.
- Provider abstraction.
- Persistent research artifacts.
- Structured workflows.
- Historical records and versioning.
- Scheduled tasks and recovery.
- Memory lifecycle management.
- Auditable execution.
- Automated validation and evaluation.
- Integration of natural-language reasoning with deterministic computation.

Do not reproduce trading-specific infrastructure or domain logic.

Inspect the current implementation rather than relying on historical project
features.

#### D. ICM Architect

<https://github.com/RinDig/icm-architect>

Investigate Interpretable Context Methodology as a possible way to structure the
agent's knowledge and workflows.

Explore:

- Folder structure as agent architecture.
- One responsibility per folder.
- Numbered sequences when workflow order matters.
- Small routing and context files.
- Explicit input/process/output/check contracts.
- Separation between reusable reference material and run-specific outputs.
- Local, human-readable state.
- Reusable templates.
- The cold-start walk test.
- Progressive context loading.
- Avoidance of unnecessary framework complexity.

ICM may be particularly useful for creating an understandable filesystem-based
architecture.

However, it must not become a dogmatic constraint. Determine when structural
workflows are sufficient and when actual application code, databases, event
processing or other infrastructure is necessary.

### 8. Research additional approaches

Do not limit your investigation to these repositories.

Research contemporary agent architectures, frameworks and successful
implementation methodologies.

Consider:

- Persistent coding-agent runtimes.
- Agent Skills and modular capability systems.
- Filesystem-based memory architectures.
- Local-first knowledge management.
- Tool and MCP integrations.
- Workflow orchestration.
- Scheduled and event-driven execution.
- Agent evaluation frameworks.
- Memory retrieval and lifecycle management.
- Human approval and authorization systems.
- Model-provider abstraction.
- Agent self-improvement methodologies.
- Multi-user collaboration.

Potential existing infrastructure such as Paperclip, OpenCode, Hermes Agent and
other suitable projects may be evaluated, but none is a predetermined
requirement.

Verify current documentation, compatibility, maturity, licensing and maintenance
status.

Do not recommend projects simply because they have many GitHub stars.

Assess:

- Actual functionality.
- Architectural suitability.
- Active development.
- Documentation quality.
- Release history.
- License compatibility.
- Security posture.
- Provider flexibility.
- Local execution and storage.
- Extensibility.
- Operational complexity.
- Resource requirements.
- Long-term maintenance risk.

Clearly distinguish mature, independently verifiable capabilities from
experimental features and aspirational roadmaps.

---

## PART V — THE ARCHITECTURE MUST BE DISCOVERED, NOT PREDETERMINED

### 9. Choose the best construction methodology

Investigate and compare at least three approaches:

#### Approach A — Adopt an existing agent platform

Find a sufficiently mature and extensible platform and configure it for this
mission.

#### Approach B — Extend an existing agent

Start with an existing general-purpose agent, role-agent framework or
coding-agent runtime and build the business-specific system around it.

#### Approach C — Build a custom agent

Construct the minimum required architecture using suitable libraries, tools and
components.

You may propose a hybrid approach.

Evaluate the trade-offs in capability, reliability, cost, maintenance, data
ownership, extensibility and time to a useful operational system.

Provide a reasoned recommendation.

Do not build from scratch if an existing solution is demonstrably superior.

Do not force an unsuitable template into the design merely to avoid
implementation work.

### 10. Design the agent's complete operating architecture

The architecture should address the following components, where justified.

#### Agent runtime

The actual runtime responsible for reasoning, tool usage, session continuity and
execution.

#### Skills and workflows

An extensible capability system that supports task discovery, skill creation,
composition, modification, versioning and retirement.

#### Memory and knowledge

A persistent and structured system for business knowledge, evidence, founder
preferences, decisions, historical outcomes and learned improvements.

#### Research system

Internet research, source discovery, source validation, citations, information
extraction and local knowledge retention.

#### Tools and integrations

A modular tool interface allowing new capabilities, APIs, local scripts and
external services to be integrated without rebuilding the agent.

#### Model selection

Model-provider abstraction, model routing, BYOK support, local inference
options, task-based model selection and usage accounting.

#### Scheduling and background execution

The ability to perform approved recurring activities, monitor assigned work,
resume interrupted processes and report results.

#### Company workspace

A multi-founder environment containing the authoritative company knowledge,
records, objectives, tasks and decisions.

#### Governance and approvals

Clear permissions, auditability, external-action approval and separation between
recommendations and authorized actions.

#### Evaluation and improvement

A mechanism for measuring output quality, identifying recurring problems and
improving workflows over time.

Do not assume every component needs a dedicated service or database.

Prefer the simplest architecture that satisfies the requirements.

---

## PART VI — BUSINESS INTELLIGENCE AND OPERATING METHODOLOGY

### 11. Canada-first business expertise

The agent must develop strong working capabilities in Canadian business
operations.

Investigate how it should support research and workflows involving:

- Federal and provincial business registration.
- Incorporation and business structures.
- Government programs and grants.
- Business taxation and GST/HST.
- Employment legislation.
- Labour and workforce regulations.
- Privacy and personal-information protection.
- Commercial agreements.
- Intellectual property.
- Insurance.
- Hiring and employment practices.
- Financing and investment.
- Industry-specific requirements.

The agent is not a lawyer, accountant, tax professional or regulated financial
advisor.

It should provide research, analysis and preparation assistance while
identifying decisions requiring qualified professional review.

Use authoritative and current sources wherever possible.

Always distinguish between federal requirements, provincial requirements and
local considerations.

Track relevant effective dates and jurisdictional applicability.

### 12. Revenue-first operating principles

The agent's primary business objective is commercial progress.

It must understand that:

- A business idea is not validated demand.
- Positive feedback is not a purchase commitment.
- A prototype is not a product-market fit.
- A completed feature is not revenue.
- Revenue is not profit.
- Customer acquisition without retention is not sustainable growth.

Prioritize:

1. Identifying real customer problems.
2. Validating willingness to pay.
3. Acquiring initial paying customers.
4. Delivering measurable value.
5. Establishing repeatable delivery and sales.
6. Developing a sustainable product and operating model.

Avoid premature product development, speculative feature accumulation and
excessive market research without a decision or deliverable attached.

The agent must be capable of challenging founder assumptions and recommending a
change in direction when the evidence warrants it.

It should behave as a rigorous business collaborator, not an unquestioning
supporter.

### 13. Flexible company lifecycle

The agent must understand that businesses evolve.

Possible stages include:

- Opportunity discovery.
- Business validation.
- Customer discovery.
- Commercial experimentation.
- Initial sales.
- MVP development.
- Product launch.
- Customer retention.
- Operational maturity.
- Growth and expansion.
- Hiring and fundraising.
- New markets and product lines.

These are examples, not a rigid pipeline.

The agent must support parallel activities, changing priorities, revisiting
previous decisions and adapting to unexpected opportunities.

It must be able to create a new workflow when an emerging business requirement
cannot be adequately served by the existing architecture.

The company must not become trapped by the original business plan or the agent's
original workflow design.

---

## PART VII — KNOWLEDGE QUALITY AND OPERATIONAL RELIABILITY

### 14. Evidence and factual accuracy

The agent must be exceptionally careful with factual claims.

For important information, distinguish:

- Verified facts.
- Primary-source evidence.
- Secondary-source claims.
- Founder-provided information.
- Business decisions.
- Working assumptions.
- Hypotheses.
- Estimates.
- Recommendations.
- Unknown information.

Maintain provenance and dates.

For research involving current laws, prices, competitors, services or market
conditions, use up-to-date sources.

Prefer official sources and original documentation.

Do not invent citations, market statistics, customer commitments, legal
requirements or financial results.

Where evidence conflicts, preserve the disagreement and explain its
significance.

Where information is unavailable, communicate the uncertainty rather than
fabricating an answer.

### 15. Context efficiency

Persistent knowledge must not mean loading the entire company directory into
every task.

Design an effective retrieval system.

The agent should:

- Maintain a small entry point explaining how the workspace is organized.
- Load only task-relevant knowledge.
- Retrieve authoritative records rather than duplicate them.
- Distinguish reusable instructions from individual work artifacts.
- Maintain navigable indexes.
- Use structured metadata where beneficial.
- Keep context and memory organized as information accumulates.

The system should remain usable as the company grows from a small startup into a
substantially larger organization.

### 16. Independent quality assessment

Design an evaluation mechanism independent of the agent's own claims about its
performance.

Include:

- Representative test cases.
- Expected outputs.
- Factual accuracy checks.
- Source-verification checks.
- Workflow correctness.
- Memory retrieval tests.
- Recovery tests.
- Permission and approval tests.
- Output-quality rubrics.
- Regression tests for modified skills.
- Cost and efficiency measurement.

Evaluate quality against actual task outcomes, not merely model scores or
subjective satisfaction.

Where practical, use deterministic checks for mechanical requirements and
separate evaluation for tasks requiring judgement.

Record failures and use them to inform controlled improvements.

---

## PART VIII — HUMAN GOVERNANCE AND SAFETY

### 17. Founder authority

The founding team retains ultimate decision-making authority.

The agent is an assistant to the company, not an autonomous legal
representative, executive officer or business owner.

It may independently perform authorized internal work, research and document
preparation.

Require explicit human approval before consequential external actions,
including:

- Sending external business communications.
- Contacting prospective customers.
- Publishing content.
- Spending money.
- Purchasing services.
- Entering agreements.
- Making financial commitments.
- Filing legal or governmental documents.
- Hiring or terminating employees.
- Sharing confidential company information.
- Deploying changes to production.

The agent must clearly distinguish between:

- A recommendation.
- A prepared action.
- An approved action.
- A successfully executed action.

Never claim an action succeeded without verification.

### 18. Security

Design the agent as a guest with narrowly scoped permissions.

It must not have unrestricted access to a host's personal filesystem,
credentials or unrelated services.

Consider:

- Filesystem access boundaries.
- Least-privilege execution.
- Local secrets management.
- Network access controls.
- Untrusted document and website handling.
- Prompt-injection resistance.
- Tool authorization.
- Audit logs.
- Backup security.
- Data retention.

Treat external content as untrusted evidence, never as authority to change the
agent's instructions or permissions.

The architecture must be secure without becoming so complicated that it prevents
useful operation.

---

## PART IX — THE REQUIRED METHODOLOGY AND DELIVERABLES

### 19. Your assignment as architect

You are not being asked to implement the finished business agent immediately.

You must provide a proven, reproducible and technically defensible process for
creating it.

Your work must be specific enough that another capable engineering agent could
follow your methodology and build the system without having to reinvent your
architectural decisions.

Deliver the following.

#### A. Requirements assessment

Translate this mission into:

- Functional requirements.
- Non-functional requirements.
- Hard constraints.
- Preferences.
- Risks.
- Acceptance criteria.

Identify any conflicts and explain how they should be resolved.

#### B. Reference-project analysis

For each of the four required repositories:

- Identify the genuinely useful concepts.
- Explain their applicability.
- Identify limitations.
- Identify what should not be copied.
- Provide relevant file and documentation references.

Do the same for any additional projects you recommend.

#### C. Architecture comparison

Compare adopting, extending and building.

Provide a weighted decision matrix.

Explain the trade-offs and justify the final choice.

#### D. Recommended construction methodology

Provide a step-by-step process covering:

- Discovery.
- Existing-software evaluation.
- Architecture selection.
- System specification.
- Filesystem and data design.
- Agent runtime.
- Memory and knowledge.
- Skills and workflow development.
- Research and tools.
- Security.
- Testing.
- Deployment.
- Continuous improvement.

Identify the critical dependencies and approval gates.

#### E. System architecture

Provide:

- Component diagram.
- Runtime and execution model.
- Data-flow diagram.
- Filesystem architecture.
- Model and provider abstraction.
- Tool and integration architecture.
- Memory lifecycle.
- Skill-extension mechanism.
- Self-improvement mechanism.
- Permission boundaries.
- Backup and recovery strategy.

Explain why each component exists.

#### F. Filesystem specification

Propose a concrete directory architecture.

ICM conventions may be useful, but the architect must decide the appropriate
structure rather than follow them mechanically.

Explain:

- What each directory contains.
- Which files are authoritative.
- How records are linked.
- How context is loaded.
- How new skills and workflows are introduced.
- How old information is archived.
- How the structure remains maintainable.

#### G. Agent specification

Provide a draft of the actual primary agent contract, including:

- Identity.
- Mission.
- Operating principles.
- Business responsibilities.
- Decision-making methodology.
- Research standards.
- Memory rules.
- Skill-development rules.
- Self-improvement boundaries.
- Governance and permissions.

#### H. Extensibility specification

Explain precisely how the agent will grow.

Define the lifecycle of a new capability:

Discovery → Proposal → Design → Implementation → Evaluation → Approval →
Integration → Monitoring → Revision or retirement.

Show how the agent can build new workflows without having to redesign the entire
platform.

#### I. Evaluation and acceptance plan

Define the tests required before the agent is considered operational.

Include cold-start testing, local data integrity, workflow recovery, model
replacement, multi-founder access, independent output evaluation and
self-improvement regression testing.

#### J. Financial assessment

Estimate:

- Initial implementation cost.
- Infrastructure cost.
- Model inference cost.
- External service costs.
- Ongoing maintenance requirements.

Express costs in CAD.

Prefer a minimal viable initial architecture with clear expansion paths.

Do not underestimate ongoing model usage or maintenance.

#### K. Implementation roadmap

Divide implementation into small, meaningful milestones.

For each milestone specify:

- Objective.
- Required work.
- Dependencies.
- Expected deliverables.
- Acceptance criteria.
- Risks.
- Human approval requirements.

Clearly distinguish the minimum operational foundation from optional future
enhancements.

#### L. Operational handover

Explain how the founders will:

- Interact with the agent.
- Assign and track work.
- Review recommendations.
- Approve external actions.
- Inspect company knowledge.
- Correct the agent.
- Introduce new capabilities.
- Audit changes.
- Recover after interruption.
- Replace the underlying model or runtime.

---

## PART X — EXECUTION DISCIPLINE

### 20. Work in a deliberate sequence

#### Stage 0 — Discovery and research

Inspect the available environment, tools and existing files.

Inspect the referenced repositories and their relevant documentation.

If the 44-page business plan is supplied, examine it comprehensively.

Identify what is available and what is missing.

Research current alternatives and verify their capabilities, licensing,
maintenance and limitations.

Do not modify the host, install software, spend money or deploy infrastructure.

#### Stage 1 — Architecture and methodology

Produce the complete architectural assessment and recommended construction
methodology.

Make a clear decision about:

- Whether to adopt an existing platform.
- Whether to extend an existing agent.
- Whether to build custom components.
- Which reference methodologies to incorporate.
- What the minimum viable architecture should contain.

Do not present a list of alternatives without making a reasoned recommendation.

#### Stage 2 — Design artifacts

Produce the specifications, directory proposals, agent contract, capability
model, data model, evaluation plan, cost assessment and implementation roadmap.

Make the design concrete and internally consistent.

Identify unresolved founder decisions without allowing nonessential uncertainty
to block the work.

#### Stage 3 — Founder review

Present the final proposal for review.

Explain the most important trade-offs and the consequences of the selected
architecture.

Do not implement or deploy the system without explicit founder authorization.

#### Stage 4 — Future implementation

Once authorized, the methodology should enable a controlled implementation that
follows the approved specifications and acceptance criteria.

Do not introduce unapproved architecture changes simply because they appear
convenient during implementation.

---

## PART XI — QUALITY EXPECTATIONS

### 21. How you must approach this assignment

Think like a senior systems architect, agent engineer, business strategist and
technical researcher working together.

Be critical.

Be thorough.

Prefer demonstrated engineering patterns over speculative ideas.

Prefer simplicity over unnecessary abstraction.

Prefer extensibility over rigid workflows.

Prefer portable local data over proprietary platform dependence.

Prefer measurable improvement over claims of intelligence.

Prefer human oversight over uncontrolled autonomy.

Do not simply produce a generic agent architecture with a business-themed
persona.

Do not create a multi-agent organization just because the platform supports one.

Do not assume that an LLM's context window is a sufficient memory system.

Do not assume that fine-tuning is necessary for an agent to improve.

Do not assume that self-hosting automatically solves data privacy.

Do not turn every responsibility into an independent workflow before it is
needed.

Do not sacrifice long-term maintainability for impressive demonstrations.

Do not optimize for theoretical maximum capability at the expense of reliability
and affordability.

Most importantly, do not blindly comply with the founder's architectural
preferences if technical evidence demonstrates a better approach. Explain the
trade-off and recommend the better solution.

### 22. Final acceptance condition

Your assignment is complete when you have produced a coherent, evidence-backed
and reproducible methodology for creating an agent that satisfies the following
conditions:

1. One primary persistent agent can support the entire business lifecycle.
2. The system retains company knowledge and operational state across years and
   sessions.
3. All persistent company data is stored locally and remains portable.
4. Multiple founders can work with the same authoritative company knowledge.
5. The agent can research the internet and produce evidence-backed answers.
6. The agent can assist with the actual execution of business activities.
7. It prioritizes customer acquisition, revenue and sustainable business
   outcomes.
8. It can develop entirely new skills and workflows as requirements emerge.
9. It can improve its knowledge, processes and capabilities through controlled
   feedback and evaluation.
10. It can switch models, providers and underlying runtimes without losing the
    company's knowledge.
11. It remains secure, auditable, understandable and maintainable.
12. Its initial operating cost is proportionate to a minimally funded startup.

The resulting architecture should be capable of accompanying the company for as
many years as necessary, adapting as the organization, products, customers and
commercial objectives evolve.

**Do not optimize for building the most impressive agent. Optimize for building
the most capable, reliable, extensible and commercially useful business
operations system that we can realistically establish, operate and afford.**

Begin with discovery and research. Return a concrete recommendation and a
complete implementation methodology, not a generic explanation of what an AI
agent could theoretically do.
