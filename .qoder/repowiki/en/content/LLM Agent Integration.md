# LLM Agent Integration

<cite>
**Referenced Files in This Document**
- [AGENTS.md](file://AGENTS.md)
- [README.md](file://README.md)
- [START_HERE.md](file://START_HERE.md)
- [EXAMPLE_WORKFLOW.md](file://EXAMPLE_WORKFLOW.md)
- [QUICK_REFERENCE.md](file://QUICK_REFERENCE.md)
- [llm_wiki.py](file://llm_wiki.py)
- [wiki/index.md](file://wiki/index.md)
- [wiki/log.md](file://wiki/log.md)
</cite>

## Table of Contents
1. [Introduction](#introduction)
2. [Project Structure](#project-structure)
3. [Core Components](#core-components)
4. [Architecture Overview](#architecture-overview)
5. [Detailed Component Analysis](#detailed-component-analysis)
6. [Dependency Analysis](#dependency-analysis)
7. [Performance Considerations](#performance-considerations)
8. [Troubleshooting Guide](#troubleshooting-guide)
9. [Conclusion](#conclusion)
10. [Appendices](#appendices)

## Introduction
This document explains how the AGENTS.md schema serves as the LLM’s instruction manual for maintaining a persistent, compounding knowledge base. It describes the schema structure, instruction patterns, and how different LLM agents consume the schema. It also provides agent-specific setup instructions, prompt injection techniques, troubleshooting tips, and guidance on evolving the schema over time.

## Project Structure
The LLM Wiki system is organized around three layers and a shared schema that instructs the LLM on how to operate:
- Raw Sources: immutable source documents (articles, papers, data, assets)
- Wiki: LLM-generated markdown pages (entities, concepts, sources, analysis)
- Schema: AGENTS.md, the canonical instruction manual for the LLM

```mermaid
graph TB
subgraph "Project Root"
AG["AGENTS.md"]
RAW["raw/"]
WIKI["wiki/"]
CLI["llm_wiki.py"]
end
subgraph "Wiki Subdirectories"
IDX["wiki/index.md"]
LOG["wiki/log.md"]
ENT["wiki/entities/"]
CON["wiki/concepts/"]
SRC["wiki/sources/"]
ANA["wiki/analysis/"]
end
RAW --> CLI
WIKI --> CLI
AG --> CLI
CLI --> IDX
CLI --> LOG
WIKI --> ENT
WIKI --> CON
WIKI --> SRC
WIKI --> ANA
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

**Section sources**
- [README.md:62-89](file://README.md#L62-L89)
- [START_HERE.md:15-40](file://START_HERE.md#L15-L40)
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)

## Core Components
- AGENTS.md: Defines the schema, conventions, and workflows for the wiki. It is the authoritative instruction manual for the LLM.
- CLI tool (llm_wiki.py): Generates prompts for ingestion, querying, and linting, and provides commands to manage the wiki.
- Wiki index and log: Central coordination artifacts that the LLM reads and updates during workflows.
- Wiki subdirectories: Entities, concepts, sources, and analysis pages that the LLM creates and maintains.

Key responsibilities:
- AGENTS.md: Establishes page format, cross-reference conventions, metadata, workflows, and quality checks.
- CLI: Produces structured prompts that embed the schema into each agent session.
- Wiki index/log: Provide deterministic entry points for reading and logging operations.

**Section sources**
- [AGENTS.md:28-199](file://AGENTS.md#L28-L199)
- [llm_wiki.py:56-146](file://llm_wiki.py#L56-L146)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

## Architecture Overview
The LLM operates as a disciplined knowledge compiler guided by AGENTS.md. It reads raw sources, writes and updates wiki pages, and maintains index and log. The CLI automates prompt generation and statistics.

```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "llm_wiki.py"
participant LLM as "LLM Agent"
participant Schema as "AGENTS.md"
participant Raw as "raw/"
participant Wiki as "wiki/"
User->>CLI : "add" or "ingest" or "query" or "lint"
CLI->>Schema : "Load schema content"
CLI-->>User : "Print prepared prompt"
User->>LLM : "Paste prompt + schema context"
LLM->>Raw : "Read source document"
LLM->>Wiki : "Create/Update pages per schema"
LLM->>Wiki : "Update index.md and log.md"
LLM-->>User : "Response + optional new pages"
```

**Diagram sources**
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)
- [AGENTS.md:87-131](file://AGENTS.md#L87-L131)

## Detailed Component Analysis

### AGENTS.md: The Instruction Manual
AGENTS.md defines:
- Three-layer architecture and roles
- Wiki structure and conventions (page format, cross-references, optional frontmatter)
- Workflows: ingest, query, lint
- Index and log formats
- Tips for the LLM and evolution policy

Agent consumption patterns:
- Claude Code: automatically reads AGENTS.md from project root
- Other agents: paste AGENTS.md content into system prompt or project instructions
- Manual usage: open any LLM chat, paste AGENTS.md as context, and instruct the model to follow the schema

Prompt injection techniques:
- Use explicit “Follow the schema” statements
- Encourage adherence to page format and cross-reference rules
- Request contradiction flags and lint suggestions
- Ask the LLM to propose new questions and missing pages

Customization and evolution:
- Update AGENTS.md as you discover what works
- Add new page types or categories
- Introduce domain-specific patterns
- Incorporate tool integrations or output formats

**Section sources**
- [AGENTS.md:1-199](file://AGENTS.md#L1-L199)
- [README.md:101-116](file://README.md#L101-L116)
- [START_HERE.md:103-114](file://START_HERE.md#L103-L114)

### CLI Tool: Prompt Generation and Operations
The CLI tool prepares structured prompts embedding AGENTS.md and coordinates:
- Ingestion: reads a source, identifies key takeaways, creates summaries, updates index, entity/concept pages, logs operations
- Query: searches index, reads relevant pages, synthesizes answers with citations, optionally files new analysis
- Lint: checks for contradictions, stale claims, orphans, missing pages, cross-references, and data gaps

```mermaid
flowchart TD
Start([CLI invoked]) --> ChooseCmd{"Command?"}
ChooseCmd --> |add| AddSrc["Copy source to raw/<type>/"]
ChooseCmd --> |ingest| GenIngest["Generate ingest prompt"]
ChooseCmd --> |query| GenQuery["Generate query prompt"]
ChooseCmd --> |lint| GenLint["Generate lint prompt"]
ChooseCmd --> |stats| ShowStats["Show wiki stats"]
GenIngest --> InjectSchema["Embed AGENTS.md context"]
GenQuery --> InjectSchema
GenLint --> InjectSchema
InjectSchema --> Output["Print prompt to console"]
AddSrc --> Output
ShowStats --> Output
Output --> End([User copies prompt to LLM])
```

**Diagram sources**
- [llm_wiki.py:149-201](file://llm_wiki.py#L149-L201)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)

**Section sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)

### Wiki Index and Log: Coordination Artifacts
- index.md: content catalog updated on every ingest
- log.md: chronological append-only record of operations

LLM responsibilities:
- Read index to locate relevant pages
- Update index when creating/updating pages
- Append entries to log for ingest, query, and lint operations

**Section sources**
- [AGENTS.md:133-177](file://AGENTS.md#L133-L177)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

### Agent-Specific Setup and Patterns
- Claude Code (Anthropic): automatically reads AGENTS.md from project root; start chatting
- OpenAI Codex: rename AGENTS.md to AGENTS.md or paste its contents into the session
- Cursor/OpenCode/Other agents: paste AGENTS.md content into system prompt or project instructions
- Manual usage: open any LLM chat, paste AGENTS.md as context, and instruct the model to follow the schema

Prompt injection techniques:
- Explicitly instruct the LLM to follow the schema
- Require contradiction flags and cross-reference updates
- Ask for structured outputs (tables, diagrams) when appropriate
- Encourage proposing new questions and missing pages

**Section sources**
- [README.md:101-116](file://README.md#L101-L116)
- [START_HERE.md:103-114](file://START_HERE.md#L103-L114)
- [AGENTS.md:178-188](file://AGENTS.md#L178-L188)

### Example Workflows and Effective Prompts
- Ingest workflow: read source, discuss takeaways, create summary, update index, entity/concept pages, note contradictions, update analysis, log operation
- Query workflow: read index, read relevant pages, synthesize answer with citations, optionally file new analysis, log query
- Lint workflow: find contradictions, update stale claims, find orphans, identify missing pages, add cross-references, suggest investigations, log lint

Effective prompt patterns:
- Use the CLI to generate prompts; then paste them into the agent with AGENTS.md context
- Guide emphasis during ingestion (e.g., “Emphasize comparisons”)
- Request specific outputs (e.g., “Create a comparison table”)
- Save valuable analyses as new wiki pages

**Section sources**
- [EXAMPLE_WORKFLOW.md:23-101](file://EXAMPLE_WORKFLOW.md#L23-L101)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)

## Dependency Analysis
The system exhibits low coupling and high cohesion:
- CLI depends on AGENTS.md for prompt templates and on wiki/index.md and wiki/log.md for coordination
- Wiki is a pure output surface; the LLM owns creation and maintenance
- AGENTS.md evolves independently and is consumed by all agents

```mermaid
graph LR
AG["AGENTS.md"] --> CLI["llm_wiki.py"]
CLI --> IDX["wiki/index.md"]
CLI --> LOG["wiki/log.md"]
CLI --> RAW["raw/"]
CLI --> WIKI["wiki/"]
WIKI --> ENT["wiki/entities/"]
WIKI --> CON["wiki/concepts/"]
WIKI --> SRC["wiki/sources/"]
WIKI --> ANA["wiki/analysis/"]
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:23-27](file://AGENTS.md#L23-L27)

**Section sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:23-27](file://AGENTS.md#L23-L27)

## Performance Considerations
- Keep prompts concise while preserving schema context
- Batch ingestion to reduce overhead when handling multiple sources
- Use index.md to minimize redundant reads
- Schedule periodic lint checks to prevent accumulation of contradictions and orphans
- Maintain a healthy balance between depth and breadth of cross-references

## Troubleshooting Guide
Common issues and resolutions:
- Agent not following schema: ensure AGENTS.md is pasted into system prompt or project instructions; explicitly instruct the LLM to follow the schema
- Missing cross-references: enable wikilink syntax and require updates to Related/Sources sections
- Orphan pages: run lint checks and add inbound links from related pages
- Contradictions: flag with prominent notation and resolve by updating affected pages
- Stale information: periodically review and update older pages during lint
- Obsidian integration: ensure wikilinks are enabled and use graph view for navigation

**Section sources**
- [AGENTS.md:68-86](file://AGENTS.md#L68-L86)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [README.md:143-151](file://README.md#L143-L151)

## Conclusion
AGENTS.md is the backbone of the LLM Wiki system, defining structure, conventions, and workflows. The CLI tool streamlines prompt generation and operations, while the wiki index and log provide deterministic coordination points. By embedding AGENTS.md into each agent session and following the documented workflows, teams can maintain a persistent, compounding knowledge base that improves over time.

## Appendices

### Best Practices for Maintaining the Schema Over Time
- Evolve AGENTS.md as you learn what works
- Add new page types or categories
- Incorporate domain-specific patterns
- Integrate new tooling or output formats
- Keep tips and evolution notes current

**Section sources**
- [AGENTS.md:189-199](file://AGENTS.md#L189-L199)

### Quick Reference: Agent Setup and Prompts
- Claude Code: automatic schema ingestion
- Other agents: paste AGENTS.md into system prompt
- Use CLI to generate prompts for ingestion, querying, and linting

**Section sources**
- [README.md:101-116](file://README.md#L101-L116)
- [QUICK_REFERENCE.md:49-53](file://QUICK_REFERENCE.md#L49-L53)