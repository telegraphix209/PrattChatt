# Lint Command

<cite>
**Referenced Files in This Document**
- [llm_wiki.py](file://llm_wiki.py)
- [README.md](file://README.md)
- [START_HERE.md](file://START_HERE.md)
- [EXAMPLE_WORKFLOW.md](file://EXAMPLE_WORKFLOW.md)
- [QUICK_REFERENCE.md](file://QUICK_REFERENCE.md)
- [AGENTS.md](file://AGENTS.md)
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
This document explains the lint command that generates a standardized health check prompt for maintaining a Karpathy-style LLM Wiki. The lint command helps you periodically assess the quality and coherence of your knowledge base by prompting the LLM to detect contradictions, stale claims, orphan pages, missing pages, missing cross-references, and data gaps. It also provides guidance on copying the generated prompt to your LLM agent, prioritizing fixes, and iterating improvements over time.

## Project Structure
The lint command is implemented in the CLI tool and integrates with the wiki’s index and log files. The relevant directories and files are:
- CLI tool: llm_wiki.py
- Wiki index: wiki/index.md
- Wiki log: wiki/log.md
- Schema and conventions: AGENTS.md
- Documentation: README.md, START_HERE.md, EXAMPLE_WORKFLOW.md, QUICK_REFERENCE.md

```mermaid
graph TB
CLI["CLI Tool<br/>llm_wiki.py"] --> Lint["Lint Prompt Generator"]
Lint --> Index["Wiki Index<br/>wiki/index.md"]
Lint --> Log["Wiki Log<br/>wiki/log.md"]
CLI --> Schema["Schema<br/>AGENTS.md"]
Docs["Documentation<br/>README.md / START_HERE.md / EXAMPLE_WORKFLOW.md / QUICK_REFERENCE.md"] --> CLI
```

**Diagram sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

**Section sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

## Core Components
- Lint prompt generator: The CLI’s lint command prints a standardized prompt instructing the LLM to check for six categories of issues and to update the wiki and log accordingly.
- Wiki index: Used by the LLM to locate pages during queries and by the lint process to understand the catalog structure.
- Wiki log: Used by the LLM to record the results of the lint pass and to maintain a chronological history of maintenance actions.

Key behaviors:
- The lint prompt enumerates six categories: contradictions, stale claims, orphan pages, missing pages, missing cross-references, and data gaps.
- The LLM is instructed to describe each issue, suggest a fix, and update the relevant pages and the log.

**Section sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:162-176](file://wiki/log.md#L162-L176)

## Architecture Overview
The lint workflow is a simple, deterministic prompt that the LLM executes against the wiki. The CLI tool prints the prompt; the LLM performs the checks and updates the wiki and log.

```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "CLI Tool<br/>llm_wiki.py"
participant Agent as "LLM Agent"
participant Wiki as "Wiki<br/>wiki/"
participant Index as "Index<br/>wiki/index.md"
participant Log as "Log<br/>wiki/log.md"
User->>CLI : "Run lint"
CLI->>Agent : "Print standardized lint prompt"
Agent->>Index : "Read index to understand structure"
Agent->>Wiki : "Scan pages for issues"
Agent->>Wiki : "Update pages as needed"
Agent->>Log : "Append lint entry"
Agent-->>User : "Report findings and suggested fixes"
```

**Diagram sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:162-176](file://wiki/log.md#L162-L176)

## Detailed Component Analysis

### Lint Command Implementation
The lint command is implemented as a dedicated method in the CLI tool. It prints a standardized prompt that instructs the LLM to:
- Check for contradictions
- Update stale claims
- Identify orphan pages
- Identify missing pages
- Strengthen cross-references
- Suggest data gaps for investigation
- Update the relevant pages and log

```mermaid
flowchart TD
Start(["User runs 'python llm_wiki.py lint'"]) --> PrintPrompt["CLI prints standardized lint prompt"]
PrintPrompt --> CopyToAgent["User copies prompt to LLM agent"]
CopyToAgent --> AgentExecutes["Agent scans wiki and identifies issues"]
AgentExecutes --> UpdatePages["Agent updates wiki pages"]
UpdatePages --> UpdateLog["Agent appends entry to wiki/log.md"]
UpdateLog --> Done(["User reviews findings and fixes"])
```

**Diagram sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [wiki/log.md:162-176](file://wiki/log.md#L162-L176)

**Section sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)

### Standardized Lint Prompt Format
The prompt printed by the CLI follows a consistent structure:
- A header indicating the purpose
- A numbered list of six categories to check
- Guidance on describing issues, suggesting fixes, and flagging contradictions
- An instruction to update relevant pages and log the lint pass

This format ensures reproducible, comparable results across lint passes and helps the LLM focus on the right aspects of wiki quality.

**Section sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)

### Six Key Areas Checked by the LLM
The LLM is instructed to check for:
1. Contradictions: Conflicting claims between different pages
2. Stale claims: Information superseded by newer sources
3. Orphan pages: Pages with no inbound wikilinks from other pages
4. Missing pages: Concepts mentioned in pages but lacking their own page
5. Missing cross-references: Opportunities to strengthen the wiki graph
6. Data gaps: Important questions that could be investigated

These categories align with the schema’s lint workflow and support a coherent, interconnected knowledge base.

**Section sources**
- [llm_wiki.py:109-115](file://llm_wiki.py#L109-L115)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

### Copying the Generated Prompt to Your LLM Agent
After running the lint command, the CLI prints a prompt that you should copy to your LLM agent. The prompt includes:
- The purpose of the lint check
- The six categories to scan for
- Guidance on reporting and fixing issues
- The instruction to update the wiki and log

This ensures the LLM understands the scope and expectations of the maintenance pass.

**Section sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)

### Examples of Common Issues Detected
Common issues the LLM may surface during a lint pass include:
- Contradictions: Two pages assert opposing facts about the same concept or entity
- Stale claims: Outdated statements that should be updated with newer sources
- Orphan pages: Pages that exist but are not linked from any other page
- Missing pages: Concepts frequently referenced but not present as standalone pages
- Missing cross-references: Opportunities to link related pages to strengthen the graph
- Data gaps: Important questions that the wiki does not currently address

These examples illustrate the breadth of potential maintenance tasks the LLM can identify.

**Section sources**
- [llm_wiki.py:109-115](file://llm_wiki.py#L109-L115)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

### Prioritizing Fixes Based on Severity
Prioritize fixes based on impact and urgency:
- High severity: Contradictions and stale claims that misrepresent knowledge
- Medium severity: Orphan pages and missing cross-references that harm navigation and cohesion
- Low severity: Missing pages and data gaps that represent opportunities for expansion

Use the LLM’s suggestions to triage issues and apply fixes incrementally.

**Section sources**
- [llm_wiki.py:117-122](file://llm_wiki.py#L117-L122)

### Best Practices for Maintaining Wiki Quality
- Run lint checks periodically (e.g., weekly or after every 10 sources)
- Stay involved during ingestion and review summaries before they are filed
- Use wikilinks consistently to strengthen cross-references
- Save good analyses as wiki pages to enrich synthesis
- Evolve the schema as you discover what works
- Maintain the index and log to keep the catalog current

**Section sources**
- [EXAMPLE_WORKFLOW.md:102-116](file://EXAMPLE_WORKFLOW.md#L102-L116)
- [QUICK_REFERENCE.md:82-89](file://QUICK_REFERENCE.md#L82-L89)
- [AGENTS.md:178-187](file://AGENTS.md#L178-L187)

### Iterative Nature of Linting and Tracking Improvements
- Schedule regular lint passes to catch issues early
- Record each lint pass in the log to track progress over time
- Compare findings across iterations to measure improvement
- Adjust the schema and workflows as you refine the maintenance process

**Section sources**
- [EXAMPLE_WORKFLOW.md:102-116](file://EXAMPLE_WORKFLOW.md#L102-L116)
- [wiki/log.md:162-176](file://wiki/log.md#L162-L176)

## Dependency Analysis
The lint command depends on:
- The CLI tool to generate the prompt
- The wiki index to understand the catalog structure
- The wiki log to record maintenance actions

```mermaid
graph TB
LintCmd["Lint Command<br/>llm_wiki.py:102-124"] --> Prompt["Standardized Prompt"]
Prompt --> Agent["LLM Agent"]
Agent --> Index["wiki/index.md"]
Agent --> Log["wiki/log.md"]
```

**Diagram sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:162-176](file://wiki/log.md#L162-L176)

**Section sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:162-176](file://wiki/log.md#L162-L176)

## Performance Considerations
- Keep the wiki organized by categories to reduce scanning overhead
- Maintain a clean index to help the LLM quickly locate pages
- Use consistent naming conventions to improve cross-reference reliability
- Limit the scope of each lint pass to manageable batches for timely feedback

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
- If the LLM does not find issues, ensure the wiki contains sufficient content and that the prompt is copied verbatim
- If the log is not updated, confirm that the LLM was instructed to append entries to the log
- If cross-references are missing, verify that the LLM is using the correct wikilink syntax and that related pages exist
- If contradictions persist, revisit the schema and clarify expectations for flagging and resolving conflicts

**Section sources**
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [wiki/log.md:162-176](file://wiki/log.md#L162-L176)

## Conclusion
The lint command provides a simple, repeatable way to maintain the quality and coherence of your LLM Wiki. By running periodic health checks, you can detect and resolve contradictions, stale claims, orphans, missing pages, weak cross-references, and data gaps. Use the standardized prompt, prioritize fixes by severity, and iterate over time to build a robust, evolving knowledge base.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Command Syntax and Usage
- Command: python llm_wiki.py lint
- Purpose: Generate a standardized prompt for a wiki health check
- Output: A printed prompt that you copy to your LLM agent

**Section sources**
- [README.md:55-58](file://README.md#L55-L58)
- [START_HERE.md:76-79](file://START_HERE.md#L76-L79)
- [QUICK_REFERENCE.md:12-19](file://QUICK_REFERENCE.md#L12-L19)