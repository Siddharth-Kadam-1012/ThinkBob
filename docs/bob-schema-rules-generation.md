# How We Used Bob to Generate Schema & Rules Files

This document details the prompts and interactions with Bob AI to generate the structured context files used by our agentic workflows.

---

## 1. Generating the Naming Convention Agent Schema (`naming-convention-agent-schema.jsonld`)

### Objective

Create a JSON-LD schema that defines the Naming Convention Check Agent — its capabilities, rules, input/output formats, and validation patterns.

### Prompt Used with Bob

```
Create a JSON-LD schema for a Naming Convention Check Agent that validates:
- kebab-case for regular JS/TS files
- PascalCase for React/Vue components
- SCREAMING_SNAKE_CASE for constants
- camelCase for variables and functions
- PascalCase for classes and interfaces

Include:
- Capabilities for file-naming and code-identifier validation
- Rules with regex patterns, valid/invalid examples, and severity levels
- Input/output schemas
- Configuration section with options for:
  - enabling/disabling file naming checks
  - enabling/disabling code identifier checks
  - strict mode (treat warnings as errors)
  - exclude patterns for node_modules, dist, build
  - custom rule overrides
- Example input/output sections showing:
  1. File naming violations (UserService.js, api_client.ts, userProfile.jsx)
  2. Code identifier violations (const api_key, function GetUserData)
  with summary including violation counts by severity.
```

**Bob's Response:** Generated the full JSON-LD schema with `@context` using schema.org and custom `cs:` vocabulary, defined 5 rules with regex patterns, structured agent capabilities, configuration options, input/output schemas, and example violations. The file was created at [`context-studio-files/ontology/naming-convention-agent-schema.jsonld`](../context-studio-files/ontology/naming-convention-agent-schema.jsonld).

### Key Decisions Bob Helped With

| Decision | Bob's Recommendation |
|----------|---------------------|
| Schema format | JSON-LD with `@context` for semantic interoperability |
| Severity model | `error` for file naming, `warning` for code identifiers |
| Component detection | File extension-based (`.jsx`, `.tsx`, `.vue`) |
| Constant detection | `const` keyword + primitive/frozen value condition |
| Exclude patterns | Default exclude for `node_modules`, `dist`, `build`, config files |

---

## 2. Generating the Naming Convention Rules (`naming-convention-rules.json`)

### Objective

Create a standalone rules JSON file with simplified rule definitions for runtime validation.

### Prompts Used with Bob

#### Prompt 1: Rules Extraction

```
Extract the rules from the naming-convention-agent-schema.jsonld into a 
standalone JSON rules file. Each rule should have:
- id, name, category, severity
- pattern with name, regex, description
- appliesTo with fileTypes, excludePatterns, conditions
- examples with valid and invalid arrays

Keep it flat and easy to parse at runtime.
```

**Bob's Response:** Generated `naming-convention-rules.json` with 5 rules in a clean array structure optimized for runtime parsing. The file was created at [`context-studio-files/data-sources/naming-convention-rules.json`](../context-studio-files/data-sources/naming-convention-rules.json).

#### Prompt 2: Regex Validation

```
Verify the regex patterns for each naming convention:
- kebab-case: ^[a-z0-9]+(-[a-z0-9]+)*$
- PascalCase: ^[A-Z][a-zA-Z0-9]*$
- SCREAMING_SNAKE_CASE: ^[A-Z][A-Z0-9]*(_[A-Z0-9]+)*$
- camelCase: ^[a-z][a-zA-Z0-9]*$

Test against the provided valid/invalid examples.
```

**Bob's Response:** Confirmed all patterns are correct and validated each against the example sets.

---

## 3. Generating the Compliance Ontology (`compliance-ontology.jsonld`)

### Objective

Create a domain ontology in JSON-LD that defines the entities, states, operations, and relationships for the compliance review workflow.

### Prompt Used with Bob

```
Create a JSON-LD ontology for a code review compliance system with entities:
- CodeReview (submitted code for analysis)
- ComplianceReport (generated findings report)
- OWASPRule (security rules from OWASP)
- SecurityFinding (OWASP violations found)
- PIIFinding (PII violations found)
- Agent (the AI that performs analysis)
- ContextPackage (bundled rules from Context Studio)
- RemediationTask (fix tasks assigned to developers)

Each entity should have:
- Identity key, human reference format
- Attributes with types
- Invariants (business rules)
- States with transitions
- Relationships to other entities
- Events emitted

Define the operations (state transitions) for the workflow:
1. SubmitCodeReview: Pending → InProgress
2. RunAgentAnalysis: InProgress → Completed
3. RejectCodeReview: InProgress → Rejected
4. FinalizeReport: Draft → Finalized
5. ArchiveReport: Finalized → Archived
6. AcknowledgeFinding: Open → Acknowledged
7. ResolveFinding: Acknowledged → Resolved
8. MarkFalsePositive: Open → FalsePositive
9. PublishContextPackage: Draft → Published
10. DeprecateRule: Active → Deprecated
11. WaiveRemediationTask: InProgress → Waived

Each operation needs preconditions and postconditions.

Define the @context with:
- sec: namespace for security ontology
- schema: for schema.org compatibility
- Shorthand aliases for common properties (id, type, name, description)
- Typed references for relationships (@type: @id)
- State and Operation as base types
```

**Bob's Response:** Generated the full `@graph` with 9 entities, complete state machines, 11 operations with preconditions/postconditions, and a clean `@context` block with proper JSON-LD aliasing. The file was created at [`context-studio-files/ontology/compliance-ontology.jsonld`](../context-studio-files/ontology/compliance-ontology.jsonld).

---

## 4. Generating the OWASP Rules (`owasp-rules.json`)

### Objective

Create a comprehensive OWASP Top 10 (2021) rules file with sub-rules, detection patterns, code examples, and remediation guidance.

### Prompts Used with Bob

#### Prompt 1: OWASP Top 10 Rule Structure

```
Create an OWASP rules JSON file covering the OWASP Top 10 2021 categories:
- A01: Broken Access Control
- A02: Cryptographic Failures
- A03: Injection
- A04: Insecure Design
- A05: Security Misconfiguration
- A06: Vulnerable and Outdated Components
- A07: Identification and Authentication Failures
- A08: Software and Data Integrity Failures
- A09: Security Logging and Monitoring Failures
- A10: Server-Side Request Forgery

For each category include:
- CWE references
- Sub-rules with detection patterns
- Insecure and secure code examples
- Remediation guidance
- Severity levels
- Applicable languages
```

**Bob's Response:** Generated 30 total rules (top-level categories + sub-rules) with complete CWE mappings, detection patterns for static analysis, and code examples in Python/JavaScript. The file was created at [`context-studio-files/data-sources/owasp-rules.json`](../context-studio-files/data-sources/owasp-rules.json).


#### Prompt 2: Severity Classification

```
Apply severity levels:
- CRITICAL: A01, A02, A03, A07 (direct exploit paths)
- HIGH: A04, A05, A06, A08, A10 (significant risk)
- MEDIUM: A09 (supporting risk)

Sub-rules should inherit parent severity unless they represent 
a direct RCE or data breach vector (then CRITICAL).
```

**Bob's Response:** Applied consistent severity model across all rules and sub-rules.

---

## Summary of Bob's Contributions

| Artifact | Lines Generated | Key Contribution |
|----------|----------------|-----------------|
| `naming-convention-agent-schema.jsonld` | ~350 lines | Full JSON-LD agent definition with I/O schemas |
| `naming-convention-rules.json` | ~100 lines | Runtime-optimized rule definitions |
| `owasp-rules.json` | ~750 lines | 30 OWASP rules with detection patterns |
| `compliance-ontology.jsonld` | ~730 lines | Domain ontology with state machines |

### How Bob Accelerated Development

1. **Schema Design** – Bob recommended JSON-LD format for semantic interoperability between Context Studio and App Studio.
2. **Pattern Accuracy** – Bob validated all regex patterns against example sets before finalizing.
3. **Completeness** – Bob ensured all OWASP Top 10 categories were covered with CWE references.
4. **Consistency** – Bob maintained consistent severity models and structure across all files.
5. **Best Practices** – Bob suggested including exclude patterns, configuration options, and auto-fix metadata.
