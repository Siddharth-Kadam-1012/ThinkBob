# ThinkBob - Agentic Security & Compliance Workflows

## Problem Statement and Solution

### The Problem

Modern software development teams face two critical challenges:

1. **Security Vulnerabilities in Dependencies and Source Code** – Applications rely on numerous third-party libraries and custom code that may contain OWASP Top 10 vulnerabilities (SQL Injection, XSS, Broken Access Control, Cryptographic Failures, etc.). Manual code reviews are time-consuming, inconsistent, and fail to scale.

2. **Inconsistent Naming Conventions** – Large codebases developed by distributed teams suffer from inconsistent file naming, variable naming, and code identifier conventions, leading to reduced readability, maintenance overhead, and onboarding friction.

### Why It Matters

- **Security breaches** caused by undetected vulnerabilities cost organizations millions in damages and regulatory penalties.
- **Technical debt** from inconsistent code style compounds over time, slowing delivery and increasing bug rates.
- **Manual review processes** cannot keep pace with modern CI/CD pipelines that deploy multiple times per day.

### The Solution

We built **two agentic workflows** using **ICA Context Studio** and **ICA App Studio** that automate:

| Workflow | Purpose | Context Used |
|----------|---------|--------------|
| **OWASP Security Review Agent** | Scans source code for OWASP Top 10 violations, PII compliance issues, and generates compliance reports | `owasp-rules.json`, `compliance-ontology.jsonld` |
| **Naming Convention Check Agent** | Validates file names, code identifiers, and component naming against team conventions | `naming-convention-agent-schema.jsonld`, `naming-convention-rules.json` |

### Target Users

- **Developers** – Get immediate feedback on security and style issues before committing code.
- **Security Engineers** – Automate compliance audits and track remediation tasks.
- **Team Leads / Architects** – Enforce consistent standards across repositories without manual gatekeeping.

### Business Value & Impact

- **Shift-left security** – Catch vulnerabilities at development time, not in production.
- **Consistent enforcement** – Rules are applied uniformly via structured context, eliminating human bias.
- **Audit-ready reports** – Compliance reports (PDF/JSON/HTML) generated automatically for stakeholders.
- **Reduced review cycles** – Automate 80%+ of repetitive review comments.

---

## Prompt and Bob Usage

Bob AI was instrumental in generating the structured context files (Schema.jsonld and Rules JSON) that power both workflows.

👉 **[How We Used Bob to Generate Schema & Rules Files](./docs/bob-schema-rules-generation.md)**

This document covers:
- Prompts used to generate `naming-convention-agent-schema.jsonld`
- Prompts used to generate `naming-convention-rules.json`
- Prompts used to generate `owasp-rules.json`
- Prompts used to generate `compliance-ontology.jsonld`
- How Bob assisted with JSON-LD schema design, rule definitions, and validation patterns

---

## Workflow Results

See how the agentic workflows solve real user tasks:

👉 **[Workflow Execution Results & User Tasks](./docs/workflow-results.md)**

This document covers:
- Running the OWASP Security Review workflow against sample file
- Running the Naming Convention checker against sample file
- Sample compliance reports generated
- Remediation suggestions provided by the agent

---

## User Guidance

### Prerequisites

- Access to **ICA App Studio** (for workflow execution)
- Access to **ICA Context Studio** (for context package management)
- Bob AI assistant configured in your environment

### Setup Steps

**Configure Bob MCP** – Use the provided `mcp.json` file in the project root to configure Bob's MCP connection. This connects to the compliance reporter workflow via the Langflow streamable HTTP endpoint.

### Usage Flow

```mermaid
flowchart LR
    A[Submit Code for Review] --> B[Agent Loads Context Rules]
    B --> C[Run Analysis Pipeline]
    C --> D{Findings?}
    D -->|Yes| E[Generate Compliance Report]
    D -->|No| F[Pass - No Violations]
    E --> G[Create Remediation Tasks]
    G --> H[Developer Fixes Issues]
    H --> I[Re-submit for Verification]
```

