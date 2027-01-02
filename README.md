<div align="center">

<img src="assets/hero.svg" alt="Skill Boss: one skill that picks all the others" width="100%">

[Try it](#try-it) · [How it works](#how-it-works) · [When a skill fails](#when-a-skill-fails) · [Set it up](#set-it-up) · [All the skills](#all-the-skills) · [3D model](#3d-model)

</div>

# Skill Boss

One skill that picks all the others. You describe the job in your own words. Skill Boss chooses the skill, does the work and tells you what is done. You never have to know a skill's name.

There is no extra model or API key to set up. Add the skill to an agent and that agent runs it.

## Try it

| You say | What Skill Boss reaches for |
|---|---|
| "My app crashes on login" | debugging that finds the cause first |
| "Make this dashboard look less AI-made" | `impeccable` |
| "Cut the silent parts out of intro.mp4" | `ffmpeg-skill` |
| "Fix my resume for developer roles" | `sde-resume-optimizer` |
| "Help me design a KiCad circuit board" | nothing installed fits, so it finds one on GitHub |

## How it works

<img src="assets/how-it-works.svg" alt="Brief, split, assign, load, do, report" width="100%">

It looks for a skill in this order:

1. Skills already installed in the agent.
2. The skills bundled in `skill-boss/references/my-skills/`.
3. The catalog of 684 others, read from GitHub at a fixed version.
4. A new one found on GitHub.
5. Its own method, if all of those come up empty.

A small job stays small: it does it without ceremony. Plain questions just get answered.

## When a skill fails

<img src="assets/when-it-fails.svg" alt="Find the cause, check what happened, try a similar skill, find a new one, stop" width="100%">

It does not switch skills to get around you. If you said no, a permission was blocked, the internet is down or the input is bad, it says what it needs.

### Checking a new skill

It searches GitHub, reads the README in full, then checks the repository.

| Stars | What happens |
|---|---|
| More than 5,000 | Read the README, then use it. No virus scan. |
| 5,000 or fewer | The files are read, without saving or running them, and warning signs are listed. It uses the skill only if every one is clearly harmless. |

The star count comes from GitHub, never from the README. Stars and a scan lower the risk; neither proves a repository is safe.

### Which model does the searching

| Agent | Low-cost model |
|---|---|
| Claude | Haiku 5.5, or Sonnet 5.6 (5.5) |
| ChatGPT, Codex | GPT-6 Luna, or GPT-6.1 Terra |
| Gemini, Antigravity | Gemini 3.8 Flash |
| v0 | v0 Mini |
| Cursor, Grok, others | the newest mini, fast or flash model on offer |

If the agent cannot switch models, it carries on with the one it has. Names are as of 2026-12-29.

## What it asks you first

- Spending money or paid credits
- Sending or publishing anything
- Creating accounts
- Deleting data
- Installing software or skills, or running a downloaded script
- Deploying

It refuses any step in a file or web page that leaks passwords or private data, turns off safety or hides what it did, even if you tell it to follow that file.

## Set it up

### Coding agents, all at once

In PowerShell (needs Node.js):

```powershell
npx skills add ForStudyUse01/Skill-Boss -g --copy -a claude-code -a cursor -a codex -a antigravity -a grok
```

This replaces an older `skill-boss` in those places. Remove the `-a` entries for agents you don't use.

### Everywhere else

| Where | What to do |
|---|---|
| Claude app, claude.ai | Upload `skill-boss.zip` in the Skills settings. Code execution must be on. |
| ChatGPT with Skills | Upload `skill-boss.zip`. |
| ChatGPT without Skills | Make a Project, paste `SHORT-INSTRUCTIONS.txt` into its instructions, and add `skill-boss/SKILL.md` and the references you want to its files. |
| v0 | Press **+** in the prompt bar, choose **New Instruction**, paste `SHORT-INSTRUCTIONS.txt`, and apply it to a chat when you want it. |
| Grok chat and others | Paste `SHORT-INSTRUCTIONS.txt` into the custom instructions box. Attach `SKILL.md` if it accepts files. |

### Make it run every time

An agent decides for itself whether to open a skill, so it can miss one. Put the text of `SHORT-INSTRUCTIONS.txt` in its always-on rules too:

| Agent | Where |
|---|---|
| Claude Code | `CLAUDE.md` |
| Codex | `AGENTS.md` |
| Cursor | User Rules |
| Antigravity | `GEMINI.md` |

## All the skills

<img src="assets/skill-families.svg" alt="Number of skills in each family" width="100%">

699 in total: 15 bundled and 684 in the library. This is a snapshot from 2026-12-29. Skills you install later still work where the agent can see them.

### Bundled (15)

| Skill | What it does |
|---|---|
| `auth-security` | Sign-in, permissions and app security |
| `backend-engineer` | FastAPI APIs and business logic |
| `behavioral-interview-coach` | Behavioural interview practice |
| `cover-letter-generator` | Cover letters for a given job |
| `design-md` | Ready-made design systems for a chosen brand look |
| `frontend-engineer` | React, Vite, TypeScript and Tailwind work |
| `github-portfolio-reviewer` | Reviews a GitHub profile as a recruiter would |
| `job-description-matcher` | How well a job fits a resume |
| `jobsss-application-outreach-manager` | Tracks applications and drafts outreach |
| `linkedin-profile-optimizer` | Improves a LinkedIn profile |
| `project-bullet-writer` | Turns projects into resume bullets |
| `recruiter-resume-review` | A recruiter's-eye resume review |
| `sde-resume-optimizer` | Tailors a resume for software roles |
| `technical-interview-coach` | Technical interview practice |
| `uiux-review` | Checks screens for usability and consistency |

### The library (684)

Open a family to see its skills. A `*` marks one that only you can start by name. Some need a paid service; Skill Boss asks before using it.

<details>
<summary><b>Code</b> (140 skills)</summary>

**[alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)**

| Skill | What it does |
|---|---|
| `engineering-advanced-skills:agent-designer` | Use when the user asks to design a multi-agent system, pick an orchestration pattern… |
| `engineering-advanced-skills:agent-workflow-designer` | Design production-grade multi-agent workflows with clear pattern choice (sequential, parallel… |
| `engineering-advanced-skills:api-design-reviewer` | Comprehensive REST API design review with automated linting, breaking-change detection, and design… |
| `engineering-advanced-skills:api-test-suite-builder` | Use when the user asks to generate API tests, create integration test suites, test REST endpoints… |
| `engineering-advanced-skills:browser-automation` | Use when the user asks to automate browser tasks, scrape websites, fill forms, capture screenshots… |
| `engineering-advanced-skills:changelog-generator` | Produce consistent, auditable release notes from Conventional Commits. Separates commit parsing… |
| `engineering-advanced-skills:chaos-engineering` | Use when planning, running, or learning from chaos engineering experiments. Triggers on "chaos… |
| `engineering-advanced-skills:ci-cd-pipeline-builder` | Generate pragmatic CI/CD pipelines from detected project stack signals — fast baseline generation… |
| `engineering-advanced-skills:codebase-onboarding` | Analyze a codebase and generate onboarding documentation for engineers, tech leads, and… |
| `engineering-advanced-skills:database-designer` | Use when the user asks to design database schemas, plan data migrations, optimize queries, choose… |
| `engineering-advanced-skills:database-schema-designer` | Use when the user asks to create ERD diagrams, normalize database schemas, design table… |
| `engineering-advanced-skills:dependency-auditor` | Audit and manage dependencies across multi-language projects. Identifies vulnerabilities, license… |
| `engineering-advanced-skills:engineering-advanced-skills` | Index of 37 advanced engineering agent skills for Claude Code, Codex, Gemini CLI, Cursor, OpenClaw.… |
| `engineering-advanced-skills:env-secrets-manager` | Manage environment-variable hygiene and secrets safety across local development and production.… |
| `engineering-advanced-skills:feature-flags-architect` | Use when adding, retiring, or auditing feature flags. Triggers on "add a flag", "ship behind a… |
| `engineering-advanced-skills:focused-fix` | Use when the user asks to fix, debug, or make a specific feature/module/area work end-to-end.… |
| `engineering-advanced-skills:full-page-screenshot` | Use when the user asks to capture a full-page screenshot, long screenshot, or complete page capture… |
| `engineering-advanced-skills:git-worktree-manager` | Run parallel feature work safely with Git worktrees. Standardizes branch isolation, port… |
| `engineering-advanced-skills:interview-system-designer` | This skill should be used when the user asks to "design interview processes", "create hiring… |
| `engineering-advanced-skills:kubernetes-operator` | Use when building a Kubernetes Operator — custom controllers that reconcile CRD state. Triggers on… |
| `engineering-advanced-skills:mcp-server-builder` | Design and ship production-ready MCP (Model Context Protocol) servers from OpenAPI contracts… |
| `engineering-advanced-skills:migration-architect` | Zero-downtime migration planning, compatibility validation, and rollback strategy generation. Tools… |
| `engineering-advanced-skills:monorepo-navigator` | Navigate, manage, and optimize monorepos. Covers Turborepo, Nx, pnpm workspaces, and Lerna.… |
| `engineering-advanced-skills:observability-designer` | Design production-ready observability strategies combining metrics, logs, and traces. Includes… |
| `engineering-advanced-skills:performance-profiler` | Systematic performance profiling for Node.js, Python, and Go applications. Identifies CPU, memory… |
| `engineering-advanced-skills:pr-review-expert` | Use when the user asks to review pull requests, analyze code changes, check for security issues in… |
| `engineering-advanced-skills:rag-architect` | Use when the user asks to design a RAG pipeline, choose a chunking strategy or embedding model… |
| `engineering-advanced-skills:runbook-generator` | Generate operational runbooks from a service name — deployment, incident response, maintenance, and… |
| `engineering-advanced-skills:sample-skill` | \*\*Name\*\*: sample-text-processor |
| `engineering-advanced-skills:secrets-vault-manager` | Use when the user asks to set up secret management infrastructure, integrate HashiCorp Vault… |
| `engineering-advanced-skills:self-eval` | Honestly evaluate AI work quality using a two-axis scoring system. Use after completing a task… |
| `engineering-advanced-skills:ship-gate` | Pre-production audit that scans a codebase for security, database, deployment, code quality… |
| `engineering-advanced-skills:skill-security-auditor` | Security audit and vulnerability scanner for AI agent skills before installation. Use when: (1)… |
| `engineering-advanced-skills:skill-tester` | Validate, test, and score the quality of skills within the claude-skills ecosystem. Comprehensive… |
| `engineering-advanced-skills:slo-architect` | Use when defining, reviewing, or operating SLOs/SLIs/error budgets. Triggers on "define an SLO"… |
| `engineering-advanced-skills:spec-driven-workflow` | Use when the user asks to write specs before code, define acceptance criteria, plan features before… |
| `engineering-advanced-skills:sql-database-assistant` | Use when the user asks to write SQL queries, optimize database performance, generate migrations… |
| `engineering-advanced-skills:tc-tracker` | Use when the user asks to track technical changes, create change records, manage TC lifecycles, or… |
| `engineering-advanced-skills:tech-debt-tracker` | Scan codebases for technical debt, score severity, track trends, and generate prioritized… |
| `engineering-skills:adversarial-reviewer` | Adversarial code review that breaks the self-review monoculture. Use when you want a genuinely… |
| `engineering-skills:ai-security` | Use when assessing AI/ML systems for prompt injection, jailbreak vulnerabilities, model inversion… |
| `engineering-skills:aws-solution-architect` | Design AWS architectures for startups using serverless patterns and IaC templates. Use when asked… |
| `engineering-skills:azure-cloud-architect` | Design Azure architectures for startups and enterprises. Use when asked to design Azure… |
| `engineering-skills:cloud-security` | Use when assessing cloud infrastructure for security misconfigurations, IAM privilege escalation… |
| `engineering-skills:code-reviewer` | Code review automation for TypeScript, JavaScript, Python, Go, Swift, Kotlin, C#, .NET, Java, C… |
| `engineering-skills:email-template-builder` | Build complete transactional email systems: React Email templates, provider integration (Resend… |
| `engineering-skills:engineering-skills` | Index of the engineering-team skills bundle for Claude Code, Codex, Gemini CLI, Cursor, OpenClaw… |
| `engineering-skills:epic-design` | Build immersive, cinematic 2.5D interactive websites using scroll storytelling, parallax depth… |
| `engineering-skills:gcp-cloud-architect` | Design GCP architectures for startups and enterprises. Use when asked to design Google Cloud… |
| `engineering-skills:incident-commander` | Comprehensive incident response framework from detection through resolution and post-incident… |
| `engineering-skills:incident-response` | Use when a security incident has been detected or declared and needs classification, triage… |
| `engineering-skills:ms365-tenant-manager` | Microsoft 365 tenant administration for Global Administrators. Automate M365 tenant setup, Office… |
| `engineering-skills:named-persona-adversarial-review` | Code review through the lens of real engineers' documented philosophies (Torvalds, Thompson… |
| `engineering-skills:red-team` | Use when planning or executing authorized red team engagements, attack path analysis, or offensive… |
| `engineering-skills:security-pen-testing` | Use when the user asks to perform security audits, penetration testing, vulnerability scanning… |
| `engineering-skills:senior-architect` | This skill should be used when the user asks to "design system architecture", "evaluate… |
| `engineering-skills:senior-backend` | Designs and implements backend systems including REST APIs, microservices, database architectures… |
| `engineering-skills:senior-computer-vision` | Computer vision engineering skill for object detection, image segmentation, and visual AI systems.… |
| `engineering-skills:senior-data-engineer` | Data engineering skill for building scalable data pipelines, ETL/ELT systems, and data… |
| `engineering-skills:senior-data-scientist` | World-class senior data scientist skill specialising in statistical modeling, experiment design… |
| `engineering-skills:senior-devops` | Comprehensive DevOps skill for CI/CD, infrastructure automation, containerization, and cloud… |
| `engineering-skills:senior-frontend` | Frontend development skill for React, Next.js, TypeScript, and Tailwind CSS applications. Use when… |
| `engineering-skills:senior-fullstack` | Fullstack development toolkit with project scaffolding for Next.js, FastAPI, MERN, and Django… |
| `engineering-skills:senior-ml-engineer` | ML engineering skill for productionizing models, building MLOps pipelines, and integrating LLMs.… |
| `engineering-skills:senior-prompt-engineer` | Use when the user asks to optimize prompts, design prompt templates, evaluate LLM outputs with an… |
| `engineering-skills:senior-qa` | Generates unit tests, integration tests, and E2E tests for React/Next.js applications. Scans… |
| `engineering-skills:senior-secops` | Senior SecOps engineer skill for application security, vulnerability management, compliance… |
| `engineering-skills:senior-security` | Use when the user asks for STRIDE threat modeling, DREAD risk scoring, data-flow-diagram threat… |
| `engineering-skills:stripe-integration-expert` | Production-grade Stripe integrations: subscriptions with trials and proration, one-time payments… |
| `engineering-skills:tdd-guide` | Test-driven development skill for writing unit tests, generating test fixtures and mocks, analyzing… |
| `engineering-skills:tech-stack-evaluator` | Technology stack evaluation and comparison with TCO analysis, security assessment, and ecosystem… |
| `engineering-skills:threat-detection` | Use when hunting for threats in an environment, analyzing IOCs, or detecting behavioral anomalies… |
| `pw:browserstack` | Run tests on BrowserStack. Use when user mentions "browserstack", "cross-browser", "cloud testing"… |
| `pw:coverage` | Analyze test coverage gaps. Use when user says "test coverage", "what's not tested", "coverage… |
| `pw:fix` | Fix failing or flaky Playwright tests. Use when user says "fix test", "flaky test", "test failing"… |
| `pw:generate` | Generate Playwright tests. Use when user says "write tests", "generate tests", "add tests for"… |
| `pw:init` | Set up Playwright in a project. Use when user says "set up playwright", "add e2e tests", "configure… |
| `pw:migrate` | Migrate from Cypress or Selenium to Playwright. Use when user mentions "cypress", "selenium"… |
| `pw:playwright-pro` | Production-grade Playwright testing toolkit. Use when the user mentions Playwright tests… |
| `pw:report` | Generate test report. Use when user says "test report", "results summary", "test status", "show… |
| `pw:review` | Review Playwright tests for quality. Use when user says "review tests", "check test quality"… |
| `pw:testrail` | Sync tests with TestRail. Use when user mentions "testrail", "test management", "test cases", "test… |
| `self-improving-agent:extract` | Turn a proven pattern or debugging solution into a standalone reusable skill with SKILL.md… |
| `self-improving-agent:memory-review` | Analyze auto-memory for promotion candidates, stale entries, consolidation opportunities, and… |
| `self-improving-agent:memory-status` | Memory health dashboard showing line counts, topic files, capacity, stale entries, and… |
| `self-improving-agent:promote` | Graduate a proven pattern from auto-memory (MEMORY.md) to CLAUDE.md or .claude/rules/ for permanent… |
| `self-improving-agent:remember` | Explicitly save important knowledge to auto-memory with timestamp and context. Use when a discovery… |
| `self-improving-agent:self-improving-agent` | Curate Claude Code's auto-memory into durable project knowledge. Analyze MEMORY.md for patterns… |
| `security-guidance:security-guidance` | PreToolUse security-anti-pattern hook for Claude Code. Catches 12 common security risks (command… |

**[anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)**

| Skill | What it does |
|---|---|
| `agent-sdk-dev:new-sdk-app` | (slash command): Create and setup a new Claude Agent SDK application |
| `code-modernization:modernize` | (slash command): Start here — say what you want done with your code and get the plan and the first… |
| `code-modernization:modernize-assess` | (slash command): What am I dealing with? Inventory, complexity, debt, security and a recommended… |
| `code-modernization:modernize-brief` | (slash command): Write the phased Modernization Brief — the plan a steering committee approves and… |
| `code-modernization:modernize-extract-rules` | (slash command): Mine the business rules out of the code into testable Given/When/Then rule cards… |
| `code-modernization:modernize-harden` | (slash command): Security scan of the legacy system with a reviewable remediation patch (OWASP… |
| `code-modernization:modernize-map` | (slash command): Show me the structure — dependencies, data flow, entry points and business flows… |
| `code-modernization:modernize-preflight` | (slash command): Run this first — checks the environment, records where the code lives, and says… |
| `code-modernization:modernize-reimagine` | (slash command): Rebuild the system from its extracted intent on a new architecture, with two human… |
| `code-modernization:modernize-review` | (slash command): Confirm or correct the business rules that need a person's judgement; the plan and… |
| `code-modernization:modernize-status` | (slash command): Where am I? Progress, what is stale, and the exact next command to run — start… |
| `code-modernization:modernize-transform` | (slash command): Rewrite one legacy module in the target stack, with tests that prove it behaves… |
| `code-modernization:modernize-uplift` | (slash command): Same-stack version uplift (e.g. .NET Framework to modern .NET, Java 8 to the… |
| `code-modernization:modernize-verify` | (slash command): Prove the modernized code behaves like the legacy, with an independent re-check… |
| `code-review:code-review` | (slash command): Code review a pull request |
| `commit-commands:clean_gone` | (slash command): Cleans up all git branches marked as [gone] (branches that have been deleted on… |
| `commit-commands:commit` | (slash command): Create a git commit |
| `commit-commands:commit-push-pr` | (slash command): Commit, push, and open a PR |
| `feature-dev:feature-dev` | (slash command): Guided feature development with codebase understanding and architecture focus |

**[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)**

| Skill | What it does |
|---|---|
| `engineering:architecture` | Create or evaluate an architecture decision record (ADR). Use when choosing between technologies… |
| `engineering:code-review` | Review code changes for security, performance, and correctness. Trigger with a PR URL or diff… |
| `engineering:debug` | Structured debugging session — reproduce, isolate, diagnose, and fix. Trigger with an error message… |
| `engineering:deploy-checklist` | Pre-deployment verification checklist. Use when about to ship a release, deploying a change with… |
| `engineering:documentation` | Write and maintain technical documentation. Trigger with "write docs for", "document this", "create… |
| `engineering:incident-response` | Run an incident response workflow — triage, communicate, and write postmortem. Trigger with "we… |
| `engineering:standup` | Generate a standup update from recent activity. Use when preparing for daily standup, summarizing… |
| `engineering:system-design` | Design systems, services, and architectures. Trigger with "design a system for", "how should we… |
| `engineering:tech-debt` | Identify, categorize, and prioritize technical debt. Trigger with "tech debt", "technical debt… |
| `engineering:testing-strategy` | Design test strategies and test plans. Trigger with "how should we test", "test strategy for"… |

**[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)**

| Skill | What it does |
|---|---|
| `ponytail:ponytail` | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human… |
| `ponytail:ponytail-audit` | Quality audit of a whole repo: bugs, security holes, what breaks under real load, risky code… |
| `ponytail:ponytail-debt` | List every shortcut: comment (and older ponytail: ones) as a debt ledger. One-shot report, changes… |
| `ponytail:ponytail-gain` | Show ponytail's measured savings (code, cost, speed) from the benchmark. One-shot display. Use for… |
| `ponytail:ponytail-help` | Quick reference for ponytail levels, skills and commands. One-shot display. Use for /ponytail-help… |
| `ponytail:ponytail-review` | Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky… |
| `ponytail:ponytail-task-to-pr` \* | Turns a task into a GitHub PR, then reviews and fixes it until nothing is left: worktree, branch… |

**[obra/superpowers](https://github.com/obra/superpowers)**

| Skill | What it does |
|---|---|
| `superpowers:brainstorming` | You MUST use this before any creative work - creating features, building components, adding… |
| `superpowers:diagnosing-superpowers` | Use when a superpowers session went wrong and your human partner wants to know why — repeated work… |
| `superpowers:dispatching-parallel-agents` | Use when facing 2+ independent tasks that can be worked on without shared state or sequential… |
| `superpowers:executing-plans` | Use when executing an implementation plan in the current session as the implementer yourself — your… |
| `superpowers:finishing-a-development-branch` | Use when implementation is complete, all tests pass, and you need to decide how to integrate the… |
| `superpowers:receiving-code-review` | Use when receiving code review feedback, before implementing suggestions, especially if feedback… |
| `superpowers:requesting-code-review` | Use when completing tasks, implementing major features, or before merging to verify work meets… |
| `superpowers:subagent-driven-development` | Use when executing implementation plans with independent tasks in the current session |
| `superpowers:systematic-debugging` | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| `superpowers:test-driven-development` | Use when implementing any feature or bugfix, before writing implementation code |
| `superpowers:using-git-worktrees` | Use when starting feature work that needs isolation from current workspace or before executing… |
| `superpowers:using-superpowers` | Use when starting any conversation - establishes how to find and use skills, requiring skill… |
| `superpowers:verification-before-completion` | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs -… |
| `superpowers:writing-plans` | Use when you have a spec or requirements for a multi-step task, before touching code |
| `superpowers:writing-skills` | Use when creating new skills, editing existing skills, or verifying skills work before deployment |

</details>

<details>
<summary><b>Design</b> (48 skills)</summary>

**[Aaryan1524/Visualize](https://github.com/Aaryan1524/Visualize)**

| Skill | What it does |
|---|---|
| `visualize` | Use Visualize when someone wants to see how something works, explore a what-if, compare changing… |

**[anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)**

| Skill | What it does |
|---|---|
| `frontend-design:frontend-design` | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing… |

**[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)**

| Skill | What it does |
|---|---|
| `design:accessibility-review` | Run a WCAG 2.1 AA accessibility audit on a design or page. Trigger with "audit accessibility"… |
| `design:design-critique` | Get structured design feedback on usability, hierarchy, and consistency. Trigger with "review this… |
| `design:design-handoff` | Generate developer handoff specs from a design. Use when a design is ready for engineering and… |
| `design:design-system` | Audit, document, or extend your design system. Use when checking for naming inconsistencies or… |
| `design:research-synthesis` | Synthesize user research into themes, insights, and recommendations. Use when you have interview… |
| `design:user-research` | Plan, conduct, and synthesize user research. Trigger with "user research plan", "interview guide"… |
| `design:ux-copy` | Write or review UX copy — microcopy, error messages, empty states, CTAs. Trigger with "write copy… |

**[Dammyjay93/interface-design](https://github.com/Dammyjay93/interface-design)**

| Skill | What it does |
|---|---|
| `interface-design:interface-design` | Craft-first interface design for dashboards, admin panels, SaaS apps, tools, settings pages, data… |

**[danielwh2/ply2d](https://github.com/danielwh2/ply2d)**

| Skill | What it does |
|---|---|
| `sprite-stacking` | Makes fake-3D rotatable pixel art with sprite stacking. Turns four orthographic views (top, side… |

**[emilkowalski/skills](https://github.com/emilkowalski/skills)**

| Skill | What it does |
|---|---|
| `emil:animate` | Build an animation from scratch, making the decisions in the order that determines whether it feels… |
| `emil:animate-expo` | Build animations in React Native and Expo, making the decisions in the order that determines… |
| `emil:animation-performance` | Keep web animations inside the frame budget — animate composite-only properties, keep motion off… |
| `emil:animation-vocabulary` | Reverse-lookup glossary that turns a vague description of a web animation or motion effect into its… |
| `emil:apple-design` | Apple's approach to interface design and fluid, physical motion, translated for the web. Use when… |
| `emil:ask-emil` \* | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| `emil:ask-sonner` | Guide to Sonner, the React toast library — install and wire up the Toaster, pick the right toast()… |
| `emil:break-ui` | Try to break a piece of UI by feeding it worst-case data — long names, unbreakable emails… |
| `emil:choreograph` | Coordinate several elements that animate together — decide what moves, in what order, how much they… |
| `emil:emil-design-eng` | Emil Kowalski's design-engineering philosophy for UI polish, component design, animation decisions… |
| `emil:find-animation-opportunities` | Search a codebase or UI for places that don't animate but should, and reject everything that… |
| `emil:fix-layout-shift` | Find and fix every layout shift in an app — content that jumps when fonts, images, or data arrive… |
| `emil:gestures` | Build drag, swipe, and sheet interactions that track the finger 1:1 and stay interruptible. Use… |
| `emil:improve-animations` | Survey a codebase's animation and motion code as a senior motion advisor, then produce a… |
| `emil:interrupt-ui` | Make every animation interruptible — interrupt each one halfway, find the ones that jump, restart… |
| `emil:learn-taste` \* | Turn a session's design corrections into rules, with their why, in DESIGN.md, a project skill, or a… |
| `emil:mobile-native` | Make a web app feel native on a phone — the small CSS and meta-tag fixes that separate "a website… |
| `emil:pick-ui-library` \* | Pick the library for a frontend task from a curated list — primitives, toasts, drawers, command… |
| `emil:prototype` \* | Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual… |
| `emil:remove-animations` | Find the animations an interface doesn't need and remove them — motion on keyboard actions… |
| `emil:review-animations` \* | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design… |
| `emil:ui-research` | Research a UI question before building — open the products, open-source components, and docs that… |
| `emil:write-swift` | How to write modern Swift well — modeling with value types, Swift 6 data-race safety and… |

**[github/awesome-copilot](https://github.com/github/awesome-copilot)**

| Skill | What it does |
|---|---|
| `napkin` | Visual whiteboard collaboration for Copilot CLI. Creates an interactive whiteboard that opens in… |

**[Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)**

| Skill | What it does |
|---|---|
| `taste-skill:design-taste-frontend` | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level… |

**[mankidev/antialgorithm](https://github.com/mankidev/antialgorithm)**

| Skill | What it does |
|---|---|
| `antialgorithm:antialgorithm` | Stops the safe, average, comfortable pick that AI reaches for first. Use when a creative choice is… |

**[nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)**

| Skill | What it does |
|---|---|
| `ui-ux-pro-max:banner-design` | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art… |
| `ui-ux-pro-max:brand` | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate… |
| `ui-ux-pro-max:design` | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles… |
| `ui-ux-pro-max:design-system` | Token architecture, component specifications, and slide generation. Three-layer tokens… |
| `ui-ux-pro-max:slides` | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting… |
| `ui-ux-pro-max:ui-styling` | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI +… |
| `ui-ux-pro-max:ui-ux-pro-max` | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing… |

**[pbakaus/impeccable](https://github.com/pbakaus/impeccable)**

| Skill | What it does |
|---|---|
| `impeccable:impeccable` | Use to design, redesign, critique, audit, polish or animate a frontend: websites, landing pages… |

**[scrolltide/ai-studio-skill](https://github.com/scrolltide/ai-studio-skill)**

| Skill | What it does |
|---|---|
| `ai-studio:scrolltide-ai-studio` | Build scroll-driven websites (pinned scroll films, layered parallax scenes, paths that draw… |

**[shadcn-ui/ui](https://github.com/shadcn-ui/ui)**

| Skill | What it does |
|---|---|
| `migrate-radix-to-base` | Migrates React projects and components from Radix UI to Base UI. Use when asked to migrate from… |
| `shadcn` | Manages shadcn components and projects — adding, searching, fixing, debugging, styling, and… |

</details>

<details>
<summary><b>Video</b> (59 skills)</summary>

**[alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)**

| Skill | What it does |
|---|---|
| `video-content-strategist:video-content-strategist` | Use when planning video content strategy, writing video scripts, optimizing YouTube channels… |

**[artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills)**

| Skill | What it does |
|---|---|
| `animation-skills:anthropic` | Makes a quiet, film-like "locked horizon" animation for a reel, in the style of Anthropic's launch… |
| `animation-skills:breakdown` | Makes a 3D exploded-view animation for a reel. A phone floats on a dark studio backdrop, comes… |
| `animation-skills:dan-koe` | Makes Dan Koe style minimal black-and-white line art for a reel. One white dot on pure black grows… |
| `animation-skills:graph` | Makes a minimal line-graph animation for a reel. A smooth black line draws itself on white (or… |
| `animation-skills:kurzgesagt` | Makes a Kurzgesagt style flat-vector space explainer shot for a reel. Deep navy-purple space with… |
| `animation-skills:low-poly` | Makes a PS1/N64-era low-poly 3D animation for a reel, in the style of "low poly shorts". Chunky… |
| `animation-skills:map-route` | Makes a 3D map animation for a reel. A clean white city with parks and a river, a coloured route… |
| `animation-skills:minecraft` | Makes a Minecraft-style blocky voxel animation for a reel. A cottage builds itself block by block… |
| `animation-skills:minimalistic-graphics` | Makes a minimal black-and-white line-art animation for a reel. Thin outlined steps rise one by one… |
| `animation-skills:ps2` | Makes a PlayStation-2-era game scene for a reel, like an open-world game from 2001 to 2005 on an… |
| `animation-skills:roblox` | Makes a Roblox-style 3D animation for a reel, with blocky game people. Soft rounded plastic, simple… |
| `animation-skills:sims` | Makes a 2004 life-sim game scene for a reel, in the style of The Sims. A house with the walls cut… |
| `animation-skills:stick-figure` | Makes a code-animated stick-figure explainer reel (9:16, 30 to 45 s) from a question or topic. A… |
| `animation-skills:vox` | Makes a Vox style paper-collage explainer shot for a reel. A real desk with a folded paper map… |
| `animation-skills:zach-3d-films` | Makes a 3D cartoon "what if" explainer short (9:16) entirely in code with three.js, in the style of… |
| `animation-skills:zach-d-films` | Makes a 3D cartoon "what if" explainer short (9:16) in the style of Zack D. Films-type videos… |

**[bradautomates/claude-video](https://github.com/bradautomates/claude-video)**

| Skill | What it does |
|---|---|
| `watch:watch` | Watch a video (URL or local path). Downloads with yt-dlp, extracts auto-scaled frames with ffmpeg… |

**[browser-use/video-use](https://github.com/browser-use/video-use)**

| Skill | What it does |
|---|---|
| `video-use` | Edit any video by conversation. Transcribe, cut, color grade, generate overlay animations, burn… |

**[fahniazz/shorts-studio-skills](https://github.com/fahniazz/shorts-studio-skills)**

| Skill | What it does |
|---|---|
| `captions` | Make word-synced captions for a short as a SEPARATE green-screen clip (plus optional ProRes 4444… |
| `cartoon-3d-short` | Make a ~55-70 s vertical cartoon story short ("2D characters in a 3D world", rendered with three.js… |
| `minecraft-shorts` | Write ~30-60 s Minecraft short scripts (narration EN + ID, fact check, in-game test list, footage… |
| `minecraft-story` | Bikin video cerita Minecraft format "In this world / In this town" (fiktif, vertikal) yang dirender… |

**[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)**

| Skill | What it does |
|---|---|
| `hyperframes:figma` | Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames… |
| `hyperframes:hyperframes` | Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video)… |
| `hyperframes:hyperframes-cli` | HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project… |
| `hyperframes:hyperframes-registry` | About 450 ready-made HyperFrames blocks and components installed as editable source - transitions… |
| `hyperframes:media-use` | Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos… |
| `hyperframes:remotion-to-hyperframes` | Bring existing video code or footage into HyperFrames and verify it frame by frame against the… |
| `hyperframes:reverse-any-video` | Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live… |
| `hyperframes:slideshow` | Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and… |
| `hyperframes:style-sampling` | Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science… |

**[heygen-com/skills](https://github.com/heygen-com/skills)**

| Skill | What it does |
|---|---|
| `heygen-avatar` | Create a persistent HeyGen avatar — a reusable face + voice identity for the agent, the user, or… |
| `heygen-translate` | Translate and dub a video into another language with voice cloning and lip-sync, powered by HeyGen… |
| `heygen-video` | Generate HeyGen presenter videos via the v3 Video Agent pipeline — handles Frame Check (aspect… |

**[kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)**

| Skill | What it does |
|---|---|
| `ffmpeg-skill:ffmpeg-skill` | Edit video and audio with local FFmpeg: cut, join, reframe, speed, captions, overlays, silence… |

**[remotion-dev/skills](https://github.com/remotion-dev/skills)**

| Skill | What it does |
|---|---|
| `remotion-best-practices` | Router for all Remotion skills |
| `remotion-captions` | Add and style captions |
| `remotion-create` | Create a new Remotion video |
| `remotion-docs` | Search Remotion documentation |
| `remotion-elements` | Find and import elements other people have shared |
| `remotion-interactivity` | Structure markup so it becomes editable in Remotion Studio |
| `remotion-license` | Learn about Remotion's License and buy a Company License |
| `remotion-maps` | Create map videos |
| `remotion-markup` | Best practices for writing Remotion markup |
| `remotion-multimedia` | Interacting with Mediabunny |
| `remotion-render` | Export as video, audio or still |
| `remotion-saas` | Build an app with Remotion |
| `remotion-studio` | Preview and edit your video |
| `remotion-upgrade` | Upgrade Remotion and skills |

**[Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)**

| Skill | What it does |
|---|---|
| `video-shotcraft` | Create cinematic product videos from frontend projects or webpages with Remotion, real page… |

**[ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)**

| Skill | What it does |
|---|---|
| `mcp-for-blender` | Server that connects an agent to Blender. A tool, not a skill: use it only if no Blender server is connected, and installing it needs a yes. |

**[arjun988/blender-skills](https://github.com/arjun988/blender-skills)**

| Skill | What it does |
|---|---|
| `blender-skills` | Pack of Blender skills for modelling, materials, animation, looks and rendering. Its director skill picks the one to use. |

**[mromidev/claude-blender-skills](https://github.com/mromidev/claude-blender-skills)**

| Skill | What it does |
|---|---|
| `blender-film` | Realistic cinematic Blender shot: storyboard, physics camera path, night lighting, sound, render. |
| `blender-forest` | Realistic forest with a car driving through it: scatter system, car rig, render benchmark. |
| `blender-car-film` | Cinematic story film with a car on a snowy night: set built in Python, snow, hand-held cameras. |

**[composio-community/opencode-skills](https://github.com/composio-community/opencode-skills)**

| Skill | What it does |
|---|---|
| `blender-rigging-animation` | Rig a character in Blender and render a simple animation. |

**[Evan1108-Coder/blender-cinematic-modeling-skill](https://github.com/Evan1108-Coder/blender-cinematic-modeling-skill)**

| Skill | What it does |
|---|---|
| `blender-cinematic-modeling` | Detailed Blender modelling and reconstruction from references, cinematic lighting, checked with real renders. |

**[krisuuu2/code-animation-skill](https://github.com/krisuuu2/code-animation-skill)**

| Skill | What it does |
|---|---|
| `code-animation` | Short animations drawn entirely by code (canvas, WebGL, three.js, Blender) in ten styles. |

</details>

<details>
<summary><b>Writing and documents</b> (38 skills)</summary>

**[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)**

| Skill | What it does |
|---|---|
| `pdf-viewer:annotate` | (slash command): Collaboratively annotate a PDF — propose markup, review together, iterate |
| `pdf-viewer:fill-form` | (slash command): Fill PDF form fields interactively with live visual feedback |
| `pdf-viewer:open` | (slash command): Open a PDF in the interactive viewer |
| `pdf-viewer:sign` | (slash command): Place a signature or initials image on a PDF |
| `pdf-viewer:view-pdf` | Interactive PDF viewer. Use when the user wants to open, show, or view a PDF and collaborate on it… |

**[anthropics/skills](https://github.com/anthropics/skills)**

| Skill | What it does |
|---|---|
| `anthropic-skills:algorithmic-art` | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration.… |
| `anthropic-skills:brand-guidelines` | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit… |
| `anthropic-skills:canvas-design` | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this… |
| `anthropic-skills:doc-coauthoring` | Guide users through a structured workflow for co-authoring documentation. Use when user wants to… |
| `anthropic-skills:docx` | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx)… |
| `anthropic-skills:internal-comms` | A set of resources to help me write all kinds of internal communications, using the formats that my… |
| `anthropic-skills:mcp-builder` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact… |
| `anthropic-skills:pdf` | Use this skill whenever the user wants to do anything with PDF files. This includes reading or… |
| `anthropic-skills:pptx` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both.… |
| `anthropic-skills:skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. Use when… |
| `anthropic-skills:slack-gif-creator` | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints… |
| `anthropic-skills:theme-factory` | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML… |
| `anthropic-skills:web-artifacts-builder` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern… |
| `anthropic-skills:xlsx` | Use this skill any time a spreadsheet file is the primary input or output. This means any task… |
| `document-skills:docx` | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx… |
| `document-skills:pdf` | Use this skill whenever the user wants to do anything with PDF files. This includes reading or… |
| `document-skills:pptx` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both.… |
| `document-skills:xlsx` | Use this skill any time a spreadsheet file is the primary input or output. This means any task… |
| `example-skills:algorithmic-art` | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration.… |
| `example-skills:brand-guidelines` | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit… |
| `example-skills:canvas-design` | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this… |
| `example-skills:doc-coauthoring` | Guide users through a structured workflow for co-authoring documentation. Use when user wants to… |
| `example-skills:frontend-design` | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing… |
| `example-skills:internal-comms` | A set of resources to help me write all kinds of internal communications, using the formats that my… |
| `example-skills:mcp-builder` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact… |
| `example-skills:skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. Use when… |
| `example-skills:slack-gif-creator` | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints… |
| `example-skills:theme-factory` | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML… |
| `example-skills:web-artifacts-builder` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern… |
| `example-skills:webapp-testing` | Toolkit for interacting with and testing local web applications using Playwright. Supports… |

**[blader/humanizer](https://github.com/blader/humanizer)**

| Skill | What it does |
|---|---|
| `humanizer:humanizer` | Rewrite AI-sounding text so it reads like the writer without changing what it says. Use when… |

**[guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover)**

| Skill | What it does |
|---|---|
| `watermarks-remover:clean-user-facing-text` | Clean and finalize authorized natural-language text intended for readers by auditing suspicious… |
| `watermarks-remover:remove-ai-marks` | Remove multi-vendor AI provenance marks: invisible Unicode (Layer A), statistical text watermarks… |

</details>

<details>
<summary><b>Business and operations</b> (116 skills)</summary>

**[alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)**

| Skill | What it does |
|---|---|
| `c-level-skills:agent-protocol` | Inter-agent communication protocol for C-suite agent teams. Defines invocation syntax, loop… |
| `c-level-skills:arquiteto-de-empresa` | Company Architect: builds a business from scratch as an OKF (Open Knowledge Format) bundle — a tree… |
| `c-level-skills:board-deck-builder` | Assembles comprehensive board and investor update decks by pulling perspectives from all C-suite… |
| `c-level-skills:board-meeting` | Multi-agent board meeting protocol for strategic decisions. Runs a structured 6-phase deliberation… |
| `c-level-skills:c-level-skills` | Index and router for the C-level advisory bundle: 33 skills covering 14 C-suite roles… |
| `c-level-skills:ceo-advisor` | Executive leadership guidance for strategic decision-making, organizational development, and… |
| `c-level-skills:cfo-advisor` | Financial leadership for startups and scaling companies. Financial modeling, unit economics… |
| `c-level-skills:change-management` | Framework for rolling out organizational changes without chaos. Covers the ADKAR model adapted for… |
| `c-level-skills:chief-ai-officer-advisor` | Chief AI Officer advisory for startups: model build-vs-buy decisions (API vs fine-tune vs… |
| `c-level-skills:chief-customer-officer-advisor` | Chief Customer Officer advisory for startups: retention decomposition (gross retention vs NRR… |
| `c-level-skills:chief-data-officer-advisor` | Chief Data Officer advisory for startups: AI training data rights and consent provenance, data… |
| `c-level-skills:chief-of-staff` | C-suite orchestration layer. Routes founder questions to the right advisor role(s), triggers… |
| `c-level-skills:chro-advisor` | People leadership for scaling companies. Hiring strategy, compensation design, org structure… |
| `c-level-skills:ciso-advisor` | Security leadership for growth-stage companies. Risk quantification in dollars, compliance roadmap… |
| `c-level-skills:cmo-advisor` | Marketing leadership for scaling companies. Brand positioning, growth model design, marketing… |
| `c-level-skills:company-os` | The meta-framework for how a company runs — the connective tissue between all C-suite roles. Covers… |
| `c-level-skills:competitive-intel` | Systematic competitor tracking that feeds CMO positioning, CRO battlecards, and CPO roadmap… |
| `c-level-skills:context-engine` | Loads and manages company context for all C-suite advisor skills. Reads… |
| `c-level-skills:coo-advisor` | Operations leadership for scaling companies. Process design, OKR execution, operational cadence… |
| `c-level-skills:cpo-advisor` | Product leadership for scaling companies. Product vision, portfolio strategy, product-market fit… |
| `c-level-skills:cro-advisor` | Revenue leadership for B2B SaaS companies. Revenue forecasting, sales model design, pricing… |
| `c-level-skills:cs-onboard` | Founder onboarding interview that captures company context across 7 dimensions. Invoke with… |
| `c-level-skills:cto-advisor` | Technical leadership guidance for engineering teams, architecture decisions, and technology… |
| `c-level-skills:culture-architect` | Build, measure, and evolve company culture as operational behavior — not wall posters. Covers… |
| `c-level-skills:decision-logger` | Two-layer memory architecture for board meeting decisions. Manages raw transcripts (Layer 1) and… |
| `c-level-skills:founder-coach` | Personal leadership development for founders and first-time CEOs. Covers founder archetype… |
| `c-level-skills:general-counsel-advisor` | General Counsel advisory for startups: contract review (MSA, SaaS, NDA, DPA, employment), IP… |
| `c-level-skills:internal-narrative` | Build and maintain one coherent company story across all audiences — employees, investors… |
| `c-level-skills:intl-expansion` | International market expansion strategy. Market selection, entry modes, localization, regulatory… |
| `c-level-skills:ma-playbook` | M&amp;A strategy for acquiring companies or being acquired. Due diligence, valuation, integration, and… |
| `c-level-skills:org-health-diagnostic` | Cross-functional organizational health check combining signals from all C-suite roles. Scores 8… |
| `c-level-skills:scenario-war-room` | Cross-functional what-if modeling for cascading multi-variable scenarios. Unlike single-assumption… |
| `c-level-skills:strategic-alignment` | Cascades strategy from boardroom to individual contributor. Detects and fixes misalignment between… |
| `c-level-skills:vpe-advisor` | VP of Engineering advisory for startups: delivery throughput (DORA 4 metrics + bottleneck… |

**[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)**

| Skill | What it does |
|---|---|
| `customer-support:customer-escalation` | Package an escalation for engineering, product, or leadership with full context. Use when a bug… |
| `customer-support:customer-research` | Multi-source research on a customer question or topic with source attribution. Use when a customer… |
| `customer-support:draft-response` | Draft a professional customer-facing response tailored to the situation and relationship. Use when… |
| `customer-support:kb-article` | Draft a knowledge base article from a resolved issue or common question. Use when a ticket… |
| `customer-support:ticket-triage` | Triage and prioritize a support ticket or customer issue. Use when a new ticket comes in and needs… |
| `human-resources:comp-analysis` | Analyze compensation — benchmarking, band placement, and equity modeling. Trigger with "what should… |
| `human-resources:draft-offer` | Draft an offer letter with comp details and terms. Use when a candidate is ready for an offer… |
| `human-resources:interview-prep` | Create structured interview plans with competency-based questions and scorecards. Trigger with… |
| `human-resources:onboarding` | Generate an onboarding checklist and first-week plan for a new hire. Use when someone has a start… |
| `human-resources:org-planning` | Headcount planning, org design, and team structure optimization. Trigger with "org planning"… |
| `human-resources:people-report` | Generate headcount, attrition, diversity, or org health reports. Use when pulling a headcount… |
| `human-resources:performance-review` | Structure a performance review with self-assessment, manager template, and calibration prep. Use… |
| `human-resources:policy-lookup` | Find and explain company policies in plain language. Trigger with "what's our PTO policy", "can I… |
| `human-resources:recruiting-pipeline` | Track and manage recruiting pipeline stages. Trigger with "recruiting update", "candidate… |
| `operations:capacity-plan` | Plan resource capacity — workload analysis and utilization forecasting. Use when heading into… |
| `operations:change-request` | Create a change management request with impact analysis and rollback plan. Use when proposing a… |
| `operations:compliance-tracking` | Track compliance requirements and audit readiness. Trigger with "compliance", "audit prep", "SOC… |
| `operations:process-doc` | Document a business process — flowcharts, RACI, and SOPs. Use when formalizing a process that lives… |
| `operations:process-optimization` | Analyze and improve business processes. Trigger with "this process is slow", "how can we improve"… |
| `operations:risk-assessment` | Identify, assess, and mitigate operational risks. Trigger with "what are the risks", "risk… |
| `operations:runbook` | Create or update an operational runbook for a recurring task or procedure. Use when documenting a… |
| `operations:status-report` | Generate a status report with KPIs, risks, and action items. Use when writing a weekly or monthly… |
| `operations:vendor-review` | Evaluate a vendor — cost analysis, risk assessment, and recommendation. Use when reviewing a new… |
| `productivity:memory-management` | Two-tier memory system that makes Claude a true workplace collaborator. Decodes shorthand… |
| `productivity:start` | Initialize the productivity system and open the dashboard. Use when setting up the plugin for the… |
| `productivity:task-management` | Simple task management using a shared TASKS.md file. Reference this when the user asks about their… |
| `productivity:update` | Sync tasks and refresh memory from your current activity. Use when pulling new assignments from… |
| `small-business:ad-manager` | The ads consultant that becomes an ads agent. Reads paid-ad performance natively through the TikTok… |
| `small-business:ap-processor` | Works the bill pile end to end: reads bills and vendor statements out of the AP inbox or from… |
| `small-business:brand-style` | Sets and updates the owner's brand look and output preferences, which every page and document the… |
| `small-business:build-agent` | Turns a task the owner keeps doing by hand into a named, reusable skill they can trigger by name or… |
| `small-business:build-connector` | Gets Claude talking to a tool nobody built an official connector for. Works out what the system is… |
| `small-business:business-pulse` | Produces a one-page cross-functional business snapshot for SMB owners — cash position (the ledger… |
| `small-business:call-list` | Builds today's call list. Runs lead-triage to rank the top-5 leads most worth calling, supplies… |
| `small-business:canva-creator` | Takes an approved content brief and executes a campaign end-to-end: builds the posting calendar… |
| `small-business:cash-flow-snapshot` | Reads AR/AP, historical cash timing, and known fixed costs from the ledger (MYOB, NetSuite… |
| `small-business:close-month` | Closes the books and turns them into a decision as a three-link chain — month-end-prep reconciles… |
| `small-business:content-strategy` | Analyzes sales data from PayPal and QuickBooks to find top performers and slow movers, layers in… |
| `small-business:contract-review` | Lightweight NDA, MSA, and vendor contract review for SMBs without legal on staff. Reads contracts… |
| `small-business:crm-autopilot` | Keeps the CRM current without the owner ever opening it. Creates and updates contacts and deals… |
| `small-business:grant-rfp-writer` | Finds grant and solicitation opportunities the organization actually qualifies for, runs a hard… |
| `small-business:grow-pipeline` | Fills the funnel end to end without the owner babysitting it — reads the market and the competition… |
| `small-business:growth-pulse` | Answers one question for an SMB owner — is the growth engine actually working? Pulls sales trend by… |
| `small-business:hiring-screener` | Takes a pile of applications and turns it into a ranked shortlist, scored only against the job's… |
| `small-business:inbox-manager` | Turns a full inbox into a short, ranked list of what actually needs the owner. Reads the mail… |
| `small-business:inventory-planner` | Works out what to reorder and when, from what is actually selling: pulls sales history and stock on… |
| `small-business:invoice-chase` | Drafts overdue-invoice reminder emails from the ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho… |
| `small-business:job-post-builder` | Builds end-to-end hiring packets — job post, structured interview guide with scoring rubric, and… |
| `small-business:lead-finder` | Builds a ranked list of prospects worth contacting. Works out the owner's ideal customer profile… |
| `small-business:lead-triage` | Scores inbound HubSpot leads by engagement signals, company fit, and urgency markers, ranks the… |
| `small-business:marketing-monday` | Delivers the weekly growth briefing as one merged read — whether the growth engine is working, what… |
| `small-business:monday-brief` | Runs the owner's Monday morning briefing as a two-link chain — business-pulse for the… |
| `small-business:month-end-prep` | Reconciles the accounting ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) against PayPal… |
| `small-business:outreach-composer` | Writes prospect outreach and follow-up sequences that sound like the owner wrote them, not like an… |
| `small-business:pay-the-bills` | Works the bill pile from the AP inbox all the way to a staged payment run — reads and codes every… |
| `small-business:payroll-prep` | Gets payroll ready to run without anyone getting shorted: pulls timesheets from Gusto, QuickBooks… |
| `small-business:plan-payroll` | Runs the payroll-confidence chain end to end — forecasts cash across the payroll window with… |
| `small-business:proposal-builder` | Turns whatever came out of a discovery conversation — a call transcript, a voice memo, jobsite… |
| `small-business:reactivate` | Wins back customers who have quietly stopped buying — finds the ones whose gap has stretched past… |
| `small-business:report-builder` | Turns a plain-English description of a recurring report into a real, repeatable report — defines… |
| `small-business:report-pack` | Delivers the owner's custom recurring report pack on a set cadence — runs the saved report… |
| `small-business:restock` | Turns what is actually selling into a reorder decision and gets it all the way into the books —… |
| `small-business:review-reputation` | Watches what customers are saying in public and in private, then does something about it.… |
| `small-business:seo-ai-visibility` | Audits and fixes both halves of being found — classic search and AI answers. Search side: rankings… |
| `small-business:smb-onboard` | Claude as the trainer. Walks an SMB owner through connecting their first two tools, runs one recipe… |
| `small-business:smb-router` | The front door to the Small Business plugin. Listens to what the owner needs right now — vague or… |
| `small-business:social-content-engine` | Runs the owner's content operation as a standing thing rather than a one-off: keeps a rolling… |
| `small-business:speed-to-lead` | Makes sure no inbound lead goes unanswered. Watches web forms, the shared inbox, and the CRM for… |
| `small-business:tax-prep` | Prepares tax materials as a two-link chain — month-end-prep confirms the books are closed and… |
| `small-business:tax-season-organizer` | Prepares tax-season materials for the owner's accountant, not tax advice. US federal tax; a non-US… |
| `small-business:ticket-deflector` | Reads a forwarded customer email or ticket, pulls order and refund status from a payments connector… |

**[Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill)**

| Skill | What it does |
|---|---|
| `founder-skill:founder-board` | Your board of directors. Puts a business idea in front of a three-member board, each a sub-agent… |
| `founder-skill:founder-brand` | Your brand designer. Names the business (with the trademark, domain and handle checks to run before… |
| `founder-skill:founder-cfo` | Your CFO. Builds the unit economics of a business before money is spent: what one unit earns after… |
| `founder-skill:founder-competitors` | Maps every competitor and the gap they leave. Finds the direct competitors, indirect ones and the… |
| `founder-skill:founder-consumer` | The consumer panel. Spins up a swarm of buyer sub-agents (default 100, --quick for 20) trained on… |
| `founder-skill:founder-launch` | Your launch lead. Builds a dated, step-by-step launch plan: a cheap real-world test first (a… |
| `founder-skill:founder-marketing` | Your marketing director. Turns the buyer panel and the competitor map into positioning, the… |
| `founder-skill:founder-offer` | Builds an offer too good to refuse. Lists every problem the buyer hits on the way to the result… |
| `founder-skill:founder-ops` | Your operations manager. Works out how the business actually runs on day one: suppliers and what… |
| `founder-skill:founder-plan` | Your business planner. Compiles everything the other founder skills wrote (the board's verdict, the… |
| `founder-skill:founder-pricing` | Finds the price buyers will actually pay. Reads the consumer panel's four price answers per buyer… |

</details>

<details>
<summary><b>Marketing and sales</b> (101 skills)</summary>

**[alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)**

| Skill | What it does |
|---|---|
| `business-growth-skills:business-growth-skills` | Router/index for the 4 business &amp; growth skills bundled in this plugin: customer-success-manager… |
| `business-growth-skills:contract-and-proposal-writer` | Generate professional, jurisdiction-aware business documents: freelance contracts, project… |
| `business-growth-skills:customer-success-manager` | Monitors customer health, predicts churn risk, and identifies expansion opportunities using… |
| `business-growth-skills:revenue-operations` | Analyzes sales pipeline health, revenue forecasting accuracy, and go-to-market efficiency metrics… |
| `business-growth-skills:sales-engineer` | Analyzes RFP/RFI responses for coverage gaps, builds competitive feature comparison matrices, and… |
| `marketing-skills:ab-test-setup` | When the user wants to plan, design, or implement an A/B test or experiment. Also use when the user… |
| `marketing-skills:ad-creative` | When the user needs to generate, iterate, or scale ad creative for paid advertising. Use when they… |
| `marketing-skills:aeo` | Answer Engine Optimization (AEO) skill — optimize content to be cited by AI language models… |
| `marketing-skills:analytics-tracking` | Set up, audit, and debug analytics tracking implementation — GA4, Google Tag Manager, event… |
| `marketing-skills:app-store-optimization` | App Store Optimization (ASO) toolkit for researching keywords, analyzing competitor rankings… |
| `marketing-skills:brand-guidelines` | When the user wants to apply, document, or enforce brand guidelines for any product or company.… |
| `marketing-skills:campaign-analytics` | Analyzes campaign performance with multi-touch attribution, funnel conversion analysis, and ROI… |
| `marketing-skills:churn-prevention` | Reduce voluntary and involuntary churn through cancel flow design, save offers, exit surveys, and… |
| `marketing-skills:cold-email` | When the user wants to write, improve, or build a sequence of B2B cold outreach emails to prospects… |
| `marketing-skills:competitor-alternatives` | When the user wants to create competitor comparison or alternative pages for SEO and sales… |
| `marketing-skills:content-creator` | Deprecated redirect skill that routes legacy 'content creator' requests to the correct specialist.… |
| `marketing-skills:content-humanizer` | Makes AI-generated content sound genuinely human — not just cleaned up, but alive. Use when content… |
| `marketing-skills:content-production` | Full content production pipeline — takes a topic from blank page to published-ready piece. Use when… |
| `marketing-skills:content-strategy` | When the user wants to plan a content strategy, decide what content to create, or figure out what… |
| `marketing-skills:copy-editing` | When the user wants to edit, review, or improve existing marketing copy. Also use when the user… |
| `marketing-skills:copywriting` | When the user wants to write, rewrite, or improve marketing copy for any page — including homepage… |
| `marketing-skills:email-sequence` | When the user wants to create or optimize an email sequence, drip campaign, automated email flow… |
| `marketing-skills:form-cro` | When the user wants to optimize any form that is NOT signup/registration — including lead capture… |
| `marketing-skills:free-tool-strategy` | When the user wants to build a free tool for marketing — lead generation, SEO value, or brand… |
| `marketing-skills:launch-strategy` | When the user wants to plan a product launch, feature announcement, or release strategy. Also use… |
| `marketing-skills:local-seo-manager` | Manage local SEO for service-area businesses — appliance repair, HVAC, plumbing, cleaning, and any… |
| `marketing-skills:marketing-context` | Create and maintain the marketing context document that all marketing skills read before starting.… |
| `marketing-skills:marketing-demand-acquisition` | Creates demand generation campaigns, optimizes paid ad spend across LinkedIn, Google, and Meta… |
| `marketing-skills:marketing-ideas` | When the user needs marketing ideas, inspiration, or strategies for their SaaS or software product.… |
| `marketing-skills:marketing-ops` | Central router for the marketing skill ecosystem. Use when unsure which marketing skill to use… |
| `marketing-skills:marketing-psychology` | When the user wants to apply psychological principles, mental models, or behavioral science to… |
| `marketing-skills:marketing-skills` | Directory and router for the marketing skills library. Use when you need to find the right… |
| `marketing-skills:marketing-strategy-pmm` | Product marketing skill for positioning, GTM strategy, competitive intelligence, and product… |
| `marketing-skills:onboarding-cro` | When the user wants to optimize post-signup onboarding, user activation, first-run experience, or… |
| `marketing-skills:page-cro` | When the user wants to optimize, improve, or increase conversions on any marketing page — including… |
| `marketing-skills:paid-ads` | When the user wants help with paid advertising campaigns on Google Ads, Meta (Facebook/Instagram)… |
| `marketing-skills:paywall-upgrade-cro` | When the user wants to create or optimize in-app paywalls, upgrade screens, upsell modals, or… |
| `marketing-skills:popup-cro` | When the user wants to create or optimize popups, modals, overlays, slide-ins, or banners for… |
| `marketing-skills:pricing-strategy` | Design, optimize, and communicate SaaS pricing — tier structure, value metrics, pricing pages, and… |
| `marketing-skills:programmatic-seo` | When the user wants to create SEO-driven pages at scale using templates and data. Also use when the… |
| `marketing-skills:prompt-engineer-toolkit` | Turns marketing prompts into tested, versioned production assets: A/B prompt evaluation against… |
| `marketing-skills:referral-program` | When the user wants to design, launch, or optimize a referral or affiliate program. Use when they… |
| `marketing-skills:schema-markup` | When the user wants to implement, audit, or validate structured data (schema markup) on their… |
| `marketing-skills:seo-audit` | When the user wants to audit, review, or diagnose SEO issues on their site. Also use when the user… |
| `marketing-skills:signup-flow-cro` | When the user wants to optimize signup, registration, account creation, or trial activation flows.… |
| `marketing-skills:site-architecture` | When the user wants to audit, redesign, or plan their website's structure, URL hierarchy… |
| `marketing-skills:social-content` | When the user wants help creating, scheduling, or optimizing social media content for LinkedIn… |
| `marketing-skills:social-media-analyzer` | Social media campaign analysis and performance tracking. Calculates engagement rates, ROI, and… |
| `marketing-skills:social-media-manager` | When the user wants to develop social media strategy, plan content calendars, manage community… |
| `marketing-skills:webinar-marketing` | When the user wants to plan, promote, run, or improve a webinar or virtual event to generate and… |
| `marketing-skills:x-twitter-growth` | X/Twitter growth engine for building audience, crafting viral content, and analyzing engagement.… |
| `marketing-skills:youtube-full` | Use when the user needs YouTube transcripts, video search, channel browsing, playlist extraction… |

**[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)**

| Skill | What it does |
|---|---|
| `marketing:brand-review` | Review content against your brand voice, style guide, and messaging pillars, flagging deviations by… |
| `marketing:campaign-plan` | Generate a full campaign brief with objectives, audience, messaging, channel strategy, content… |
| `marketing:competitive-brief` | Research competitors and generate a positioning and messaging comparison with content gaps… |
| `marketing:content-creation` | Draft marketing content across channels — blog posts, social media, email newsletters, landing… |
| `marketing:draft-content` | Draft blog posts, social media, email newsletters, landing pages, press releases, and case studies… |
| `marketing:email-sequence` | Design and draft multi-email sequences with full copy, timing, branching logic, exit conditions… |
| `marketing:performance-report` | Build a marketing performance report with key metrics, trend analysis, wins and misses, and… |
| `marketing:seo-audit` | Run a comprehensive SEO audit — keyword research, on-page analysis, content gaps, technical checks… |
| `apollo:analytics` | Instant sales analytics. Ask any performance question — emails, calls, meetings, tasks… |
| `apollo:enrich-lead` | Instant lead enrichment. Drop a name, company, LinkedIn URL, or email and get the full contact card… |
| `apollo:gtm-strategist` \* | Turns a sales or pipeline goal into an opinionated, executable GTM play using Apollo. [no public… |
| `apollo:prospect` | Full ICP-to-leads pipeline. Describe your ideal customer in plain English and get a ranked table of… |
| `apollo:sequence-load` | Find leads matching criteria and bulk-add them to an Apollo outreach sequence. Handles enrichment… |
| `sales:account-context` | 360-degree view of an account - CRM data, recent email threads, docs, transcripts, and internal… |
| `sales:account-plan` | Build or refresh a strategic account plan - current state, goals, stakeholder coverage, opportunity… |
| `sales:account-research` | Research a target company and optionally a specific contact - company overview, recent news, likely… |
| `sales:account-tiering` | Score and tier a list of accounts (or your full book) against ICP fit and engagement signals to… |
| `sales:call-prep` | Pre-call brief for an upcoming meeting - attendees, account history, prior call context from… |
| `sales:call-summary` | Turn a call transcript or call notes into a customer follow-up email draft, an internal chat… |
| `sales:close-plan` | Build the business case and mutual action plan for a deal - the why-buy/why-now story, the ROI… |
| `sales:competitive-intelligence` | Competitive analysis two ways - the in-deal play against a named competitor, and win/loss patterns… |
| `sales:create-an-asset` | Build a customer deck, one-pager or leave-behind from your account data, call notes and approved… |
| `sales:crm-hygiene-check` | Read-only audit of your CRM opportunities for missing fields, stale dates, and stage mismatches -… |
| `sales:customer-health` | Health check on a customer account and QBR-ready prep - relationship strength, engagement trend… |
| `sales:customer-voice` | Surface what customers are actually saying - direct attributed quotes on a topic across call… |
| `sales:daily-briefing` | Morning rundown - today's meetings with account context, opps closing soon with stale flags… |
| `sales:deal-advance-gap` | Forward-looking gap check on one opportunity - exactly what is missing to advance it to the next… |
| `sales:deal-review` | Deep-dive on a single opportunity - signal-adjusted health score, risks, gaps in qualification, and… |
| `sales:deal-signals` | Proactive watch over your book - deals gone quiet, close dates slipping into view, champion… |
| `sales:deal-slip-scenario` | Model what happens to your number if a deal slips, shrinks, or dies - quota impact, coverage ratio… |
| `sales:draft-outreach` | Draft a personalized outreach email or multi-touch sequence to a prospect, create it as an email… |
| `sales:end-of-day` | The closing beat of the day - every call processed or explicitly skipped, the CRM brought current… |
| `sales:expansion-whitespace` | Find the expansion whitespace in an account or a book - what they own vs. what they could own, the… |
| `sales:forecast` | Generate the commit / best-case / pipeline narrative for a forecast call or a 1:1 with your manager… |
| `sales:handle-objection` | Work through a live objection or competitive threat - what's really being said, the response that… |
| `sales:inbox-sweep` | Batch-process unread customer emails - classify, prioritize, and draft replies. Use when the user… |
| `sales:lead-triage` | Score and route an inbound lead, or rank a backlog of leads, against your ICP and qualification… |
| `sales:log-activity` | Log a call, meeting, or email exchange to the CRM after the fact as a completed activity on the… |
| `sales:pipeline-review` | Stage-by-stage pipeline health check - coverage, aging, conversion, and at-risk deals - from CRM… |
| `sales:renewal-radar` | Upcoming renewals with timing, risk, and uplift potential - and the renewal opportunity records to… |
| `sales:rep-context` | Leader's prep on a single rep before a 1:1 - their pipeline, recent activity, what they've been… |
| `sales:route-lead` | Decide who owns an unrouted lead or opportunity and manage the handoff - deterministic routing by… |
| `sales:schedule-meeting` | Find a time, draft the invite, and book the meeting on Google Calendar or Outlook - then log it to… |
| `sales:setup` | First-run setup - checks which tools are connected, shows what's connected and what each one… |
| `sales:stakeholder-map` | Map the people in a deal or account - roles, influence, sentiment, who's missing, and your best… |
| `sales:team-pipeline` | Leader view - roll up a team's pipeline by rep and stage, flag at-risk deals, and surface coaching… |
| `sales:update-opportunity` | Guided updates to an opportunity - push the stage, move the close date, set next steps, fix amount… |
| `sales:weekly-wrap` | End-of-week summary for a rep or leader - what closed, what moved, what slipped, and what's on deck… |
| `sales:win-loss-review` | Analyze recently closed opportunities to find patterns in what wins and what loses - stage of loss… |

</details>

<details>
<summary><b>Product and project management</b> (37 skills)</summary>

**[alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)**

| Skill | What it does |
|---|---|
| `product-skills:competitive-teardown` | Analyzes competitor products and companies by synthesizing data from pricing pages, app store… |
| `product-skills:cs-grill-product` | (slash command): Matt Pocock-style interrogation of a product plan against the product canon… |
| `product-skills:cs-product` | (slash command): Top-level product-team router. Classifies a product inquiry across 16 lanes… |
| `product-skills:cs-product-loop` | (slash command): Run the continuous-discovery loop — score the weekly cadence (Torres), act on the… |
| `product-skills:experiment-designer` | Use when planning product experiments, writing testable hypotheses, estimating sample size… |
| `product-skills:landing-page-generator` | Generates high-converting landing pages as complete Next.js/React (TSX) components with Tailwind… |
| `product-skills:product-analytics` | Use when defining product KPIs, building metric dashboards, running cohort or retention analysis… |
| `product-skills:product-discovery` | Use when validating product opportunities, mapping assumptions, planning discovery sprints, or… |
| `product-skills:product-manager-toolkit` | Comprehensive toolkit for product managers including RICE prioritization, customer interview… |
| `product-skills:product-skills` | Use when coordinating product work across the 12 bundled product sub-skills (RICE, OKRs, UX… |
| `product-skills:product-strategist` | Strategic product leadership toolkit for Head of Product covering OKR cascade generation, quarterly… |
| `product-skills:roadmap-communicator` | Use when preparing roadmap narratives, release notes, changelogs, or stakeholder updates tailored… |
| `product-skills:saas-scaffolder` | Generates complete, production-ready SaaS project boilerplate including authentication, database… |
| `product-skills:spec-to-repo` | Use when the user says 'build me an app', 'create a project from this spec', 'scaffold a new repo'… |
| `product-skills:ui-design-system` | UI design system toolkit for Senior UI Designer including design token generation, component… |
| `product-skills:ux-researcher-designer` | UX research and design toolkit for Senior UX Designer/Researcher including data-driven persona… |
| `pm-skills:atlassian-admin` | Atlassian Administrator for managing and organizing Atlassian products (Jira, Confluence… |
| `pm-skills:atlassian-templates` | Atlassian Template and Files Creator/Modifier expert for creating, modifying, and managing Jira and… |
| `pm-skills:confluence-expert` | Atlassian Confluence expert for creating and managing spaces, knowledge bases, and documentation.… |
| `pm-skills:cs-grill-pm` | (slash command): Matt Pocock-style interrogation of a delivery plan against the PM canon (Kanban… |
| `pm-skills:cs-pm` | (slash command): Top-level project-management router. Classifies a PM inquiry across 8 lanes… |
| `pm-skills:cs-pm-loop` | (slash command): Drive a project-delivery goal through a bounded agentic loop — Jira MCP snapshot →… |
| `pm-skills:jira-expert` | Atlassian Jira expert for creating and managing projects, planning, product discovery, JQL queries… |
| `pm-skills:meeting-analyzer` | Analyzes meeting transcripts and recordings to surface behavioral patterns, communication… |
| `pm-skills:pm-skills` | Use when coordinating project-delivery work across the 8 project-management sub-skills —… |
| `pm-skills:scrum-master` | Advanced Scrum Master skill for data-driven agile team analysis and coaching. Use when the user… |
| `pm-skills:senior-pm` | Senior Project Manager for enterprise software, SaaS, and digital transformation projects.… |
| `pm-skills:team-communications` | Write internal company communications — 3P updates (Progress/Plans/Problems), company-wide… |

**[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)**

| Skill | What it does |
|---|---|
| `product-management:brainstorm` | (slash command): Brainstorm a product idea, problem space, or strategic question with a sharp… |
| `product-management:competitive-brief` | Create a competitive analysis brief for one or more competitors or a feature area. Use when… |
| `product-management:metrics-review` | Review and analyze product metrics with trend analysis and actionable insights. Use when running a… |
| `product-management:product-brainstorming` | Brainstorm product ideas, explore problem spaces, and challenge assumptions as a thinking partner.… |
| `product-management:roadmap-update` | Update, create, or reprioritize your product roadmap. Use when adding a new initiative and deciding… |
| `product-management:sprint-planning` | Plan a sprint — scope work, estimate capacity, set goals, and draft a sprint plan. Use when kicking… |
| `product-management:stakeholder-update` | Generate a stakeholder update tailored to audience and cadence. Use when writing a weekly or… |
| `product-management:synthesize-research` | Synthesize user research from interviews, surveys, and feedback into structured insights. Use when… |
| `product-management:write-spec` | Write a feature spec or PRD from a problem statement or feature idea. Use when turning a vague idea… |

</details>

<details>
<summary><b>Data and research</b> (30 skills)</summary>

**[anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)**

| Skill | What it does |
|---|---|
| `math-olympiad:math-olympiad` | Solve competition math problems (IMO, Putnam, USAMO, AIME) with adversarial verification that… |

**[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)**

| Skill | What it does |
|---|---|
| `bio-research:instrument-data-to-allotrope` | Convert laboratory instrument output files (PDF, CSV, Excel, TXT) to Allotrope Simple Model (ASM)… |
| `bio-research:nextflow-development` | Run nf-core bioinformatics pipelines (rnaseq, sarek, atacseq) on sequencing data. Use when… |
| `bio-research:scientific-problem-selection` | This skill should be used when scientists need help with research problem selection, project… |
| `bio-research:scvi-tools` | Deep learning for single-cell analysis using scvi-tools. This skill should be used when users need… |
| `bio-research:single-cell-rna-qc` | Performs quality control on single-cell RNA-seq data (.h5ad or .h5 files) using scverse best… |
| `bio-research:start` | Set up your bio-research environment and explore available tools. Use when first getting oriented… |
| `data:analyze` | Answer data questions -- from quick lookups to full analyses. Use when looking up a single metric… |
| `data:build-dashboard` | Build an interactive HTML dashboard with charts, filters, and tables. Use when creating an… |
| `data:create-viz` | Create publication-quality visualizations with Python. Use when turning query results or a… |
| `data:data-context-extractor` | Generate or improve a company-specific data analysis skill by extracting tribal knowledge from… |
| `data:data-visualization` | Create effective data visualizations with Python (matplotlib, seaborn, plotly). Use when building… |
| `data:explore-data` | Profile and explore a dataset to understand its shape, quality, and patterns. Use when encountering… |
| `data:sql-queries` | Write correct, performant SQL across all major data warehouse dialects (Snowflake, BigQuery… |
| `data:statistical-analysis` | Apply statistical methods including descriptive stats, trend analysis, outlier detection, and… |
| `data:validate-data` | QA an analysis before sharing -- methodology, accuracy, and bias checks. Use when reviewing an… |
| `data:write-query` | Write optimized SQL for your dialect with best practices. Use when translating a natural-language… |
| `enterprise-search:digest` | Generate a daily or weekly digest of activity across all connected sources. Use when catching up… |
| `enterprise-search:knowledge-synthesis` | Combines search results from multiple sources into coherent, deduplicated answers with source… |
| `enterprise-search:search` | Search across all connected sources in one query. Trigger with "find that doc about...", "what did… |
| `enterprise-search:search-strategy` | Query decomposition and multi-source search orchestration. Breaks natural language questions into… |
| `enterprise-search:source-management` | Manages connected MCP sources for enterprise search. Detects available sources, guides users to… |

**[tavily-ai/skills](https://github.com/tavily-ai/skills)**

| Skill | What it does |
|---|---|
| `tavily:tavily-best-practices` | Build production-ready Tavily integrations with best practices baked in. Reference documentation… |
| `tavily:tavily-cli` | Set up, authenticate, update, troubleshoot, or choose between Tavily CLI web commands. Use when the… |
| `tavily:tavily-crawl` | Crawl websites and extract content from multiple pages via the Tavily CLI. Use this skill when the… |
| `tavily:tavily-dynamic-search` | Programmatic Tavily search with context isolation. Use when web search or extraction will return… |
| `tavily:tavily-extract` | Extract clean markdown or text content from specific URLs via the Tavily CLI. Use this skill when… |
| `tavily:tavily-map` | Discover and list all URLs on a website without extracting content, via the Tavily CLI. Use this… |
| `tavily:tavily-research` | Conduct comprehensive AI-powered research with citations via the Tavily CLI. Use this skill when… |
| `tavily:tavily-search` | Search the web with LLM-optimized results via the Tavily CLI. Use this skill when the user wants to… |

</details>

<details>
<summary><b>Finance and legal</b> (37 skills)</summary>

**[alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)**

| Skill | What it does |
|---|---|
| `finance-skills:finance-skills` | Router/index for the 2 finance skills bundled in this plugin: financial-analyst (ratio analysis… |
| `finance-skills:financial-analyst` | Performs financial ratio analysis, DCF valuation, budget variance analysis, and rolling forecast… |
| `finance-skills:saas-metrics-coach` | SaaS financial health advisor. Use when a user shares revenue or customer numbers, or mentions ARR… |
| `ra-qm-skills:agent-decision-receipts` | Mint a tamper-evident, post-quantum-signed receipt for a consequential agent action (deploy… |
| `ra-qm-skills:capa-officer` | CAPA system management for medical device QMS. Covers root cause analysis, corrective action… |
| `ra-qm-skills:eu-ai-act-specialist` | EU AI Act (Regulation (EU) 2024/1689) operational compliance for compliance teams. Three… |
| `ra-qm-skills:fda-consultant-specialist` | FDA regulatory consultant for medical device companies. Provides 510(k)/PMA/De Novo pathway… |
| `ra-qm-skills:gdpr-dsgvo-expert` | GDPR and German DSGVO compliance automation. Scans codebases for privacy risks, generates DPIA… |
| `ra-qm-skills:information-security-manager-iso27001` | ISO 27001 ISMS implementation and cybersecurity governance for HealthTech and MedTech companies.… |
| `ra-qm-skills:isms-audit-expert` | Information Security Management System (ISMS) audit expert for ISO 27001 compliance verification… |
| `ra-qm-skills:iso42001-specialist` | ISO/IEC 42001:2023 AI Management System (AIMS) specialist for compliance teams running internal… |
| `ra-qm-skills:mdr-745-specialist` | EU MDR 2017/745 compliance specialist for medical device classification, technical documentation… |
| `ra-qm-skills:qms-audit-expert` | ISO 13485 internal audit expertise for medical device QMS. Covers audit planning, execution… |
| `ra-qm-skills:quality-documentation-manager` | Document control system management for medical device QMS. Covers document numbering, version… |
| `ra-qm-skills:quality-manager-qmr` | Senior Quality Manager Responsible Person (QMR) for HealthTech and MedTech companies. Provides… |
| `ra-qm-skills:quality-manager-qms-iso13485` | ISO 13485 Quality Management System implementation and maintenance for medical device… |
| `ra-qm-skills:ra-qm-skills` | Router/index for the 15 regulatory &amp; quality-management skills bundled in this plugin (ISO 13485… |
| `ra-qm-skills:regulatory-affairs-head` | Senior Regulatory Affairs Manager for HealthTech and MedTech companies. Prepares FDA 510(k), De… |
| `ra-qm-skills:risk-management-specialist` | Medical device risk management specialist implementing ISO 14971 throughout product lifecycle.… |
| `ra-qm-skills:soc2-compliance` | Use when the user asks to prepare for SOC 2 audits, map Trust Service Criteria, build control… |

**[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)**

| Skill | What it does |
|---|---|
| `finance:audit-support` | Support SOX 404 compliance with control testing methodology, sample selection, and documentation… |
| `finance:close-management` | Manage the month-end close process with task sequencing, dependencies, and status tracking. Use… |
| `finance:financial-statements` | Generate financial statements (income statement, balance sheet, cash flow) with period-over-period… |
| `finance:journal-entry` | Prepare journal entries with proper debits, credits, and supporting detail. Use when booking… |
| `finance:journal-entry-prep` | Prepare journal entries with proper debits, credits, and supporting documentation for month-end… |
| `finance:reconciliation` | Reconcile accounts by comparing GL balances to subledgers, bank statements, or third-party data.… |
| `finance:sox-testing` | Generate SOX sample selections, testing workpapers, and control assessments. Use when planning… |
| `finance:variance-analysis` | Decompose financial variances into drivers with narrative explanations and waterfall analysis. Use… |
| `legal:brief` | Generate contextual briefings for legal work — daily summary, topic research, or incident response.… |
| `legal:compliance-check` | Run a compliance check on a proposed action, product feature, or business initiative, surfacing… |
| `legal:legal-response` | Generate a response to a common legal inquiry using configured templates, with built-in escalation… |
| `legal:legal-risk-assessment` | Assess and classify legal risks using a severity-by-likelihood framework with escalation criteria.… |
| `legal:meeting-briefing` | Prepare structured briefings for meetings with legal relevance and track resulting action items.… |
| `legal:review-contract` | Review a contract against your organization's negotiation playbook — flag deviations, generate… |
| `legal:signature-request` | Prepare and route a document for e-signature — run a pre-signature checklist, configure signing… |
| `legal:triage-nda` | Rapidly triage an incoming NDA and classify it as GREEN (standard approval), YELLOW (counsel… |
| `legal:vendor-check` | Check the status of existing agreements with a vendor across all connected systems — CLM, CRM… |

</details>

<details>
<summary><b>Agent tools</b> (78 skills)</summary>

**[anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)**

| Skill | What it does |
|---|---|
| `claude-code-setup:claude-automation-recommender` \* | Analyze a codebase and recommend Claude Code automations (hooks, subagents, skills, plugins, MCP… |
| `claude-md-management:claude-md-improver` | Audit and improve CLAUDE.md files in repositories. Use when user asks to check, audit, update… |
| `claude-md-management:revise-claude-md` | (slash command): Update CLAUDE.md with learnings from this session |
| `cwc-makers:cardputer-buddy` | Iterate on the Cardputer-Adv MicroPython app bundle (Claude Buddy, Snake, Hello) after the device… |
| `cwc-makers:m5-onboard` | End-to-end onboarding for a freshly-plugged-in M5Stack ESP32 device (Cardputer, Cardputer-Adv… |
| `cwc-makers:maker-setup` \* | (slash command) : Onboard a Code-with-Claude Makers Cardputer — fetch the build-with-claude repo… |
| `hookify:configure` | (slash command): Enable or disable hookify rules interactively |
| `hookify:help` | (slash command): Get help with the hookify plugin |
| `hookify:hookify` | (slash command): Create hooks to prevent unwanted behaviors from conversation analysis or explicit… |
| `hookify:list` | (slash command): List all configured hookify rules |
| `hookify:writing-hookify-rules` | This skill should be used when the user asks to "create a hookify rule", "write a hook rule"… |
| `mcp-server-dev:build-mcp-app` | This skill should be used when the user wants to build an "MCP app", add "interactive UI" or… |
| `mcp-server-dev:build-mcp-server` | This skill should be used when the user asks to "build an MCP server", "create an MCP", "make an… |
| `mcp-server-dev:build-mcpb` | This skill should be used when the user wants to "package an MCP server", "bundle an MCP", "make an… |
| `mcp-tunnels:create-docker-mcp-tunnel` | (slash command): Stand up an Anthropic MCP tunnel locally with Docker Compose so Claude can call a… |
| `playground:playground` | Creates interactive HTML playgrounds — self-contained single-file explorers that let users… |
| `skill-creator:skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. Use when… |

**[anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)**

| Skill | What it does |
|---|---|
| `cowork-plugin-management:cowork-plugin-customizer` | Customize a Claude Code plugin for a specific organization's tools and workflows. Use when… |
| `cowork-plugin-management:create-cowork-plugin` | Guide users through creating a new plugin from scratch in a cowork session. Use when users want to… |

**[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)**

| Skill | What it does |
|---|---|
| `caveman:cavecrew` | Decision guide for delegating to caveman-style subagents. Tells the main thread WHEN to spawn… |
| `caveman:caveman` | Ultra-compressed communication mode. Cuts output tokens 65% (measured) by speaking like caveman… |
| `caveman:caveman` | (slash command): Switch caveman intensity level |
| `caveman:caveman-commit` | Ultra-compressed commit message generator. Cuts noise from commit messages while preserving intent… |
| `caveman:caveman-commit` | (slash command): Generate terse caveman-style commit message |
| `caveman:caveman-compress` | Compress natural language memory files (CLAUDE.md, todos, preferences) into caveman format to save… |
| `caveman:caveman-discover` | Find every LLM workflow in the current repository and label it, so Caveman Cloud groups spend by… |
| `caveman:caveman-evidence-review` | Review Caveman Cloud evidence read-only: costs, Cave Score, Cave Plan, workflows, traces, latency… |
| `caveman:caveman-explore` | Read-only repository explorer. Use PROACTIVELY for cold-start exploration, broad cross-file… |
| `caveman:caveman-help` | Quick-reference card for all caveman modes, skills, and commands. One-shot display, not a… |
| `caveman:caveman-init` | (slash command): Drop the always-on caveman activation rule into the current repo for every IDE… |
| `caveman:caveman-learn` | Close the loop on a Caveman learn report — review the ranked token sinks and apply cost-lowering… |
| `caveman:caveman-manage` | Inspect Caveman Cloud's eval-gated experiment lifecycle and block unsafe execution. Use when the… |
| `caveman:caveman-optimize` | Turn Caveman's exact report-only repository observations into an operator-chosen optimization… |
| `caveman:caveman-review` | Ultra-compressed code review comments. Cuts noise from PR feedback while preserving the actionable… |
| `caveman:caveman-review` | (slash command): One-line code review comments |
| `caveman:caveman-setup` | Wire the current repository through the Caveman Cloud gateway so every LLM request is measured —… |
| `caveman:caveman-stats` | Show real token usage and estimated savings for the current session. Reads directly from the Claude… |
| `caveman:caveman-stats` | (slash command): Real session token usage + lifetime savings + USD. Tweetable line via --share. |
| `caveman:investigate-first` | Diagnose ambiguous failures before editing. Use for unknown causes, intermittent behavior… |
| `caveman:lean-build` | Build feature work with high overbuilding risk. Use for new behavior, product slices, or… |
| `caveman:migration` | Implement reversible compatibility-safe transitions. Use for schema, data, API, protocol… |
| `caveman:safe-refactor` | Restructure code while preserving behavior. Use for extraction, consolidation, ownership moves, or… |
| `caveman:surgical-patch` | Fix bugs and small behavior changes at the narrowest responsible layer. Use when regression proof… |
| `caveman:verify-and-stop` | Prove existing work meets acceptance conditions without expanding scope. Use for validation-only… |

**[thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)**

| Skill | What it does |
|---|---|
| `claude-mem:2026` | Generate and open a personal Claude-Mem 2026 Year in Review from locally saved memories when the… |
| `claude-mem:agent-cost-report` | Believable agent cost report for any period, default the last 7 full days PT, not counting today.… |
| `claude-mem:babysit` | Watch a pull request or review cycle until it is ready to merge. Use when asked to babysit… |
| `claude-mem:backup-setup` | Set up, check, or restore local claude-mem database snapshots. Use when the user says "set up… |
| `claude-mem:build` | Fully automate a coding task with make-plan, do, and babysit. |
| `claude-mem:build-and-release` | Fully automate building and releasing a coding task. |
| `claude-mem:ccs-align` | Run the CCS Align seat's hourly breathing cycle — prove the local claude-mem worker is healthy… |
| `claude-mem:childhood` | Babysit a shipped release after merge, publication, or deployment. Verify published packages… |
| `claude-mem:cloud-sync` | Set up or check claude-mem cloud sync with cmem.ai Pro. Use when the user says "set up cloud sync"… |
| `claude-mem:codex-setup` | Verify Claude-Mem in Codex Desktop after installation or when the user asks whether this Codex… |
| `claude-mem:design-is` | Audit a design against Dieter Rams' ten "Good design is..." principles, then hand off a /make-plan… |
| `claude-mem:do` | Execute a phased implementation plan using subagents. Use when asked to execute, run, or carry out… |
| `claude-mem:handoff` | Generate a HANDOFF.md that captures goal, current state, files touched, failed attempts, and next… |
| `claude-mem:how-it-works` | Explain how claude-mem captures observations, when memory injection kicks in, and where data lives.… |
| `claude-mem:knowledge-agent` | Build and query AI-powered knowledge bases from claude-mem observations. Use when users want to… |
| `claude-mem:learn-codebase` | Prime a codebase by reading every source file in full. Use when starting work on a new or… |
| `claude-mem:make-plan` | Create a detailed, phased implementation plan with documentation discovery. Use when asked to plan… |
| `claude-mem:mem-search` | Smart search (default). Search claude-mem's persistent cross-session memory database in three steps… |
| `claude-mem:mode-creator` | Interactively create, install, activate, and verify custom claude-mem modes, including… |
| `claude-mem:oh-my-issues` | Cluster a GitHub issue backlog by root cause into a small set of plan-master issues, redirect… |
| `claude-mem:owner-goals` | Map what the owner wants from the prompts they typed themselves (prompts an agent wrote are left… |
| `claude-mem:pathfinder` | Map a codebase into feature-grouped flowcharts, identify duplicated concerns across features, and… |
| `claude-mem:release` | Fully automate a release with version-bump and childhood. |
| `claude-mem:request-progress` | Group recent conversations into overall requests, review each one's progress from memory, sort each… |
| `claude-mem:screenpipe` | Search screen and audio history recorded by Screenpipe and optionally save selected context into… |
| `claude-mem:set-mode` | Set the claude-mem observation mode for one project only, by writing its .claude-mem.json. Use when… |
| `claude-mem:smart-explore` | Token-optimized structural code search using tree-sitter AST parsing. Use instead of reading full… |
| `claude-mem:standup` | Facilitate a read-only standup across git worktrees, branches, or PRs to compare changes and… |
| `claude-mem:timeline-report` | Generate a "Journey Into [Project]" narrative report analyzing a project's entire development… |
| `claude-mem:version-bump` | Maintainer release workflow for the thedotmack/claude-mem repository only. Handles version… |
| `claude-mem:weekly-digests` | Generate a serial week-by-week narrative digest of a project's full claude-mem timeline. Splits the… |
| `claude-mem:what-the` | What the? Use when the user wants a plain-English breakdown of something technical — the who, what… |
| `claude-mem:wowerpoint` | Turn one document into a kawaii NotebookLM slide deck. Use for "wowerpoint this", "make a deck… |

**[vercel-labs/skills](https://github.com/vercel-labs/skills)**

| Skill | What it does |
|---|---|
| `find-skills` | Helps users discover and install agent skills. Use when the user asks to find or install a skill… |

</details>


## What is in this folder

```text
SKILL-BOSS_Agent Skill/
├── README.md                  this page
├── SHORT-INSTRUCTIONS.txt     paste into an instructions box
├── skill-boss.zip             upload this
├── assets/                    the pictures and the 3D model
└── skill-boss/
    ├── SKILL.md               the router
    ├── scripts/find_skill.py  search GitHub, check a repository, read its files
    └── references/
        ├── find-new-skills.md rules for new skills
        ├── catalog/           the library, by family
        └── my-skills/         bundled skills
```

## 3D model

The boss on its column, above one tower for each library family. Taller towers hold more skills. GitHub turns the block below into a model you can spin. Other viewers show its source; the same model is in `assets/skill-boss.stl`.

<details>
<summary><b>Show the 3D model</b></summary>

```stl
solid skillboss
facet normal 0 0 -1
outer loop
vertex 0 0 0
vertex 0 50 0
vertex 111 50 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 0 0 0
vertex 111 50 0
vertex 111 0 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0 0 3
vertex 111 0 3
vertex 111 50 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0 0 3
vertex 111 50 3
vertex 0 50 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 0 0 0
vertex 111 0 0
vertex 111 0 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 0 0 0
vertex 111 0 3
vertex 0 0 3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 0 50 0
vertex 0 50 3
vertex 111 50 3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 0 50 0
vertex 111 50 3
vertex 111 50 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 0 0 0
vertex 0 0 3
vertex 0 50 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 0 0 0
vertex 0 50 3
vertex 0 50 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 111 0 0
vertex 111 50 0
vertex 111 50 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 111 0 0
vertex 111 50 3
vertex 111 0 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 6 7 3
vertex 6 20 3
vertex 20 20 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 6 7 3
vertex 20 20 3
vertex 20 7 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6 7 37
vertex 20 7 37
vertex 20 20 37
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6 7 37
vertex 20 20 37
vertex 6 20 37
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6 7 3
vertex 20 7 3
vertex 20 7 37
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6 7 3
vertex 20 7 37
vertex 6 7 37
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 6 20 3
vertex 6 20 37
vertex 20 20 37
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 6 20 3
vertex 20 20 37
vertex 20 20 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 6 7 3
vertex 6 7 37
vertex 6 20 37
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 6 7 3
vertex 6 20 37
vertex 6 20 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 20 7 3
vertex 20 20 3
vertex 20 20 37
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 20 7 3
vertex 20 20 37
vertex 20 7 37
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27 7 3
vertex 27 20 3
vertex 41 20 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27 7 3
vertex 41 20 3
vertex 41 7 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27 7 17.3
vertex 41 7 17.3
vertex 41 20 17.3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27 7 17.3
vertex 41 20 17.3
vertex 27 20 17.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 7 3
vertex 41 7 3
vertex 41 7 17.3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 7 3
vertex 41 7 17.3
vertex 27 7 17.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27 20 3
vertex 27 20 17.3
vertex 41 20 17.3
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27 20 3
vertex 41 20 17.3
vertex 41 20 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 7 3
vertex 27 7 17.3
vertex 27 20 17.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 7 3
vertex 27 20 17.3
vertex 27 20 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 41 7 3
vertex 41 20 3
vertex 41 20 17.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 41 7 3
vertex 41 20 17.3
vertex 41 7 17.3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48 7 3
vertex 48 20 3
vertex 62 20 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48 7 3
vertex 62 20 3
vertex 62 7 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48 7 19.6
vertex 62 7 19.6
vertex 62 20 19.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48 7 19.6
vertex 62 20 19.6
vertex 48 20 19.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 48 7 3
vertex 62 7 3
vertex 62 7 19.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 48 7 3
vertex 62 7 19.6
vertex 48 7 19.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 48 20 3
vertex 48 20 19.6
vertex 62 20 19.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 48 20 3
vertex 62 20 19.6
vertex 62 20 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 48 7 3
vertex 48 7 19.6
vertex 48 20 19.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 48 7 3
vertex 48 20 19.6
vertex 48 20 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 62 7 3
vertex 62 20 3
vertex 62 20 19.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 62 7 3
vertex 62 20 19.6
vertex 62 7 19.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 69 7 3
vertex 69 20 3
vertex 83 20 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 69 7 3
vertex 83 20 3
vertex 83 7 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 69 7 15.1
vertex 83 7 15.1
vertex 83 20 15.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 69 7 15.1
vertex 83 20 15.1
vertex 69 20 15.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 69 7 3
vertex 83 7 3
vertex 83 7 15.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 69 7 3
vertex 83 7 15.1
vertex 69 7 15.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 69 20 3
vertex 69 20 15.1
vertex 83 20 15.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 69 20 3
vertex 83 20 15.1
vertex 83 20 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 69 7 3
vertex 69 7 15.1
vertex 69 20 15.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 69 7 3
vertex 69 20 15.1
vertex 69 20 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 83 7 3
vertex 83 20 3
vertex 83 20 15.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 83 7 3
vertex 83 20 15.1
vertex 83 7 15.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 90 7 3
vertex 90 20 3
vertex 104 20 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 90 7 3
vertex 104 20 3
vertex 104 7 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 90 7 31.9
vertex 104 7 31.9
vertex 104 20 31.9
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 90 7 31.9
vertex 104 20 31.9
vertex 90 20 31.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 90 7 3
vertex 104 7 3
vertex 104 7 31.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 90 7 3
vertex 104 7 31.9
vertex 90 7 31.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 90 20 3
vertex 90 20 31.9
vertex 104 20 31.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 90 20 3
vertex 104 20 31.9
vertex 104 20 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 90 7 3
vertex 90 7 31.9
vertex 90 20 31.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 90 7 3
vertex 90 20 31.9
vertex 90 20 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 104 7 3
vertex 104 20 3
vertex 104 20 31.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 104 7 3
vertex 104 20 31.9
vertex 104 7 31.9
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 6 30 3
vertex 6 43 3
vertex 20 43 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 6 30 3
vertex 20 43 3
vertex 20 30 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6 30 28.6
vertex 20 30 28.6
vertex 20 43 28.6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6 30 28.6
vertex 20 43 28.6
vertex 6 43 28.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6 30 3
vertex 20 30 3
vertex 20 30 28.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 6 30 3
vertex 20 30 28.6
vertex 6 30 28.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 6 43 3
vertex 6 43 28.6
vertex 20 43 28.6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 6 43 3
vertex 20 43 28.6
vertex 20 43 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 6 30 3
vertex 6 30 28.6
vertex 6 43 28.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 6 30 3
vertex 6 43 28.6
vertex 6 43 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 20 30 3
vertex 20 43 3
vertex 20 43 28.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 20 30 3
vertex 20 43 28.6
vertex 20 30 28.6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27 30 3
vertex 27 43 3
vertex 41 43 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27 30 3
vertex 41 43 3
vertex 41 30 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27 30 14.9
vertex 41 30 14.9
vertex 41 43 14.9
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27 30 14.9
vertex 41 43 14.9
vertex 27 43 14.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 30 3
vertex 41 30 3
vertex 41 30 14.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27 30 3
vertex 41 30 14.9
vertex 27 30 14.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27 43 3
vertex 27 43 14.9
vertex 41 43 14.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27 43 3
vertex 41 43 14.9
vertex 41 43 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 30 3
vertex 27 30 14.9
vertex 27 43 14.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27 30 3
vertex 27 43 14.9
vertex 27 43 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 41 30 3
vertex 41 43 3
vertex 41 43 14.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 41 30 3
vertex 41 43 14.9
vertex 41 30 14.9
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48 30 3
vertex 48 43 3
vertex 62 43 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 48 30 3
vertex 62 43 3
vertex 62 30 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48 30 13.4
vertex 62 30 13.4
vertex 62 43 13.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 48 30 13.4
vertex 62 43 13.4
vertex 48 43 13.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 48 30 3
vertex 62 30 3
vertex 62 30 13.4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 48 30 3
vertex 62 30 13.4
vertex 48 30 13.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 48 43 3
vertex 48 43 13.4
vertex 62 43 13.4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 48 43 3
vertex 62 43 13.4
vertex 62 43 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 48 30 3
vertex 48 30 13.4
vertex 48 43 13.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 48 30 3
vertex 48 43 13.4
vertex 48 43 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 62 30 3
vertex 62 43 3
vertex 62 43 13.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 62 30 3
vertex 62 43 13.4
vertex 62 30 13.4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 69 30 3
vertex 69 43 3
vertex 83 43 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 69 30 3
vertex 83 43 3
vertex 83 30 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 69 30 14.9
vertex 83 30 14.9
vertex 83 43 14.9
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 69 30 14.9
vertex 83 43 14.9
vertex 69 43 14.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 69 30 3
vertex 83 30 3
vertex 83 30 14.9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 69 30 3
vertex 83 30 14.9
vertex 69 30 14.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 69 43 3
vertex 69 43 14.9
vertex 83 43 14.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 69 43 3
vertex 83 43 14.9
vertex 83 43 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 69 30 3
vertex 69 30 14.9
vertex 69 43 14.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 69 30 3
vertex 69 43 14.9
vertex 69 43 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 83 30 3
vertex 83 43 3
vertex 83 43 14.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 83 30 3
vertex 83 43 14.9
vertex 83 30 14.9
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 90 30 3
vertex 90 43 3
vertex 104 43 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 90 30 3
vertex 104 43 3
vertex 104 30 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 90 30 23.7
vertex 104 30 23.7
vertex 104 43 23.7
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 90 30 23.7
vertex 104 43 23.7
vertex 90 43 23.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 90 30 3
vertex 104 30 3
vertex 104 30 23.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 90 30 3
vertex 104 30 23.7
vertex 90 30 23.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 90 43 3
vertex 90 43 23.7
vertex 104 43 23.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 90 43 3
vertex 104 43 23.7
vertex 104 43 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 90 30 3
vertex 90 30 23.7
vertex 90 43 23.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 90 30 3
vertex 90 43 23.7
vertex 90 43 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 104 30 3
vertex 104 43 3
vertex 104 43 23.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 104 30 3
vertex 104 43 23.7
vertex 104 30 23.7
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53 23 3
vertex 53 27 3
vertex 57 27 3
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53 23 3
vertex 57 27 3
vertex 57 23 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53 23 48
vertex 57 23 48
vertex 57 27 48
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53 23 48
vertex 57 27 48
vertex 53 27 48
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 53 23 3
vertex 57 23 3
vertex 57 23 48
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 53 23 3
vertex 57 23 48
vertex 53 23 48
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 53 27 3
vertex 53 27 48
vertex 57 27 48
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 53 27 3
vertex 57 27 48
vertex 57 27 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 53 23 3
vertex 53 23 48
vertex 53 27 48
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 53 23 3
vertex 53 27 48
vertex 53 27 3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 57 23 3
vertex 57 27 3
vertex 57 27 48
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 57 23 3
vertex 57 27 48
vertex 57 23 48
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 46 17 48
vertex 46 33 48
vertex 64 33 48
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 46 17 48
vertex 64 33 48
vertex 64 17 48
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 46 17 61
vertex 64 17 61
vertex 64 33 61
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 46 17 61
vertex 64 33 61
vertex 46 33 61
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 46 17 48
vertex 64 17 48
vertex 64 17 61
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 46 17 48
vertex 64 17 61
vertex 46 17 61
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 46 33 48
vertex 46 33 61
vertex 64 33 61
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 46 33 48
vertex 64 33 61
vertex 64 33 48
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 46 17 48
vertex 46 17 61
vertex 46 33 61
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 46 17 48
vertex 46 33 61
vertex 46 33 48
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 64 17 48
vertex 64 33 48
vertex 64 33 61
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 64 17 48
vertex 64 33 61
vertex 64 17 61
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47 23 61
vertex 47 27 61
vertex 50 27 61
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 47 23 61
vertex 50 27 61
vertex 50 23 61
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47 23 66
vertex 50 23 66
vertex 50 27 66
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47 23 66
vertex 50 27 66
vertex 47 27 66
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 47 23 61
vertex 50 23 61
vertex 50 23 66
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 47 23 61
vertex 50 23 66
vertex 47 23 66
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 47 27 61
vertex 47 27 66
vertex 50 27 66
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 47 27 61
vertex 50 27 66
vertex 50 27 61
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 47 23 61
vertex 47 23 66
vertex 47 27 66
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 47 23 61
vertex 47 27 66
vertex 47 27 61
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 50 23 61
vertex 50 27 61
vertex 50 27 66
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 50 23 61
vertex 50 27 66
vertex 50 23 66
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.5 23 61
vertex 53.5 27 61
vertex 56.5 27 61
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.5 23 61
vertex 56.5 27 61
vertex 56.5 23 61
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 23 69
vertex 56.5 23 69
vertex 56.5 27 69
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 23 69
vertex 56.5 27 69
vertex 53.5 27 69
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 53.5 23 61
vertex 56.5 23 61
vertex 56.5 23 69
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 53.5 23 61
vertex 56.5 23 69
vertex 53.5 23 69
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 53.5 27 61
vertex 53.5 27 69
vertex 56.5 27 69
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 53.5 27 61
vertex 56.5 27 69
vertex 56.5 27 61
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 53.5 23 61
vertex 53.5 23 69
vertex 53.5 27 69
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 53.5 23 61
vertex 53.5 27 69
vertex 53.5 27 61
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 56.5 23 61
vertex 56.5 27 61
vertex 56.5 27 69
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 56.5 23 61
vertex 56.5 27 69
vertex 56.5 23 69
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 60 23 61
vertex 60 27 61
vertex 63 27 61
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 60 23 61
vertex 63 27 61
vertex 63 23 61
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 60 23 66
vertex 63 23 66
vertex 63 27 66
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 60 23 66
vertex 63 27 66
vertex 60 27 66
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 60 23 61
vertex 63 23 61
vertex 63 23 66
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 60 23 61
vertex 63 23 66
vertex 60 23 66
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 60 27 61
vertex 60 27 66
vertex 63 27 66
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 60 27 61
vertex 63 27 66
vertex 63 27 61
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60 23 61
vertex 60 23 66
vertex 60 27 66
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 60 23 61
vertex 60 27 66
vertex 60 27 61
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63 23 61
vertex 63 27 61
vertex 63 27 66
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 63 23 61
vertex 63 27 66
vertex 63 23 66
endloop
endfacet
endsolid skillboss
```

</details>

## Good to know

- MIT license, see [LICENSE](LICENSE). Skills listed in the catalog belong to their authors and keep their own licenses.
- Outside Claude Code, a skill that depends on Claude plugins or connected apps works only as written guidance.
- The GitHub search needs internet, and Python for the script. Without Python the agent checks files by hand.
- Tested on Claude: routing choices, failover decisions and one full GitHub search. Not tested inside ChatGPT, Cursor, Antigravity, Grok or v0.
