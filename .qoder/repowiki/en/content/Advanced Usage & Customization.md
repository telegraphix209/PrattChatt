# Advanced Usage & Customization

<cite>
**Referenced Files in This Document**
- [AGENTS.md](file://AGENTS.md)
- [EXAMPLE_WORKFLOW.md](file://EXAMPLE_WORKFLOW.md)
- [README.md](file://README.md)
- [QUICK_REFERENCE.md](file://QUICK_REFERENCE.md)
- [START_HERE.md](file://START_HERE.md)
- [llm_wiki.py](file://llm_wiki.py)
- [wiki/index.md](file://wiki/index.md)
- [wiki/log.md](file://wiki/log.md)
- [.gitignore](file://.gitignore)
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
This document provides advanced usage and customization guidance for the LLM Wiki system. It focuses on sophisticated workflows, schema evolution strategies, maintenance procedures, and integration patterns. It explains how to tailor the AGENTS.md schema for specialized domains, implement custom workflows beyond the standard add-ingest-query-lint cycle, and integrate with external tools like Obsidian. It also covers advanced querying techniques, batch processing strategies, performance optimization, troubleshooting, and adaptation for diverse knowledge work patterns.

## Project Structure
The repository implements a minimal yet powerful knowledge base pattern with three layers and a CLI tool:
- Raw sources: immutable source documents under raw/ organized by type (articles, papers, data, assets)
- Wiki: LLM-generated markdown pages under wiki/ organized by category (entities, concepts, sources, analysis), plus index.md and log.md
- Schema: AGENTS.md defines the structure, conventions, and workflows
- CLI: llm_wiki.py provides commands to add sources, generate prompts for ingestion/query/lint, show statistics, and manage the system

```mermaid
graph TB
subgraph "Repository Root"
AG["AGENTS.md"]
CLI["llm_wiki.py"]
DOC1["README.md"]
DOC2["QUICK_REFERENCE.md"]
DOC3["EXAMPLE_WORKFLOW.md"]
DOC4["START_HERE.md"]
GI[".gitignore"]
end
subgraph "Raw Layer"
RAW["raw/"]
ART["raw/articles/"]
PAP["raw/papers/"]
DAT["raw/data/"]
ASS["raw/assets/"]
end
subgraph "Wiki Layer"
WIKI["wiki/"]
IDX["wiki/index.md"]
LOG["wiki/log.md"]
ENT["wiki/entities/"]
CON["wiki/concepts/"]
SRC["wiki/sources/"]
ANA["wiki/analysis/"]
end
CLI --> RAW
CLI --> WIKI
AG --> CLI
WIKI --> IDX
WIKI --> LOG
WIKI --> ENT
WIKI --> CON
WIKI --> SRC
WIKI --> ANA
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [README.md:64-80](file://README.md#L64-L80)
- [AGENTS.md:13-38](file://AGENTS.md#L13-L38)

**Section sources**
- [README.md:62-80](file://README.md#L62-L80)
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:13-38](file://AGENTS.md#L13-L38)

## Core Components
- AGENTS.md: The schema that instructs the LLM on structure, conventions, and workflows. It defines page formats, cross-references, metadata, and operational logs.
- llm_wiki.py: A CLI that orchestrates the system by generating prompts for ingestion, querying, and linting, and by reporting statistics.
- wiki/: The persistent knowledge base maintained by the LLM, including index.md and log.md for navigation and auditability.
- raw/: Immutable source documents that feed the system.

Key responsibilities:
- Ingestion: Read a source, discuss key takeaways, create/update pages across entities, concepts, sources, and analysis, update index and log.
- Querying: Search index, read relevant pages, synthesize answers with citations, optionally file new analysis.
- Linting: Health checks for contradictions, stale claims, orphans, missing pages, missing cross-references, and data gaps.

**Section sources**
- [AGENTS.md:87-131](file://AGENTS.md#L87-L131)
- [llm_wiki.py:56-146](file://llm_wiki.py#L56-L146)
- [README.md:90-99](file://README.md#L90-L99)

## Architecture Overview
The system follows a three-layer architecture:
- Raw Sources: immutable inputs
- Wiki: LLM-managed knowledge pages
- Schema: evolving instructions

```mermaid
graph TB
subgraph "Layer 1: Raw Sources"
RS["raw/ (articles, papers, data, assets)"]
end
subgraph "Layer 2: Wiki"
WI["wiki/ (entities, concepts, sources, analysis)"]
IDX["wiki/index.md"]
LOG["wiki/log.md"]
end
subgraph "Layer 3: Schema"
SCH["AGENTS.md"]
end
subgraph "Agent"
LLM["LLM Agent"]
end
RS --> LLM
SCH --> LLM
LLM --> WI
WI --> IDX
WI --> LOG
```

**Diagram sources**
- [AGENTS.md:9-26](file://AGENTS.md#L9-L26)
- [README.md:82-88](file://README.md#L82-L88)
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)

## Detailed Component Analysis

### AGENTS.md: Schema, Conventions, and Evolving Patterns
AGENTS.md defines:
- Three-layer architecture and roles
- Wiki structure and page format
- Cross-reference conventions and optional frontmatter
- Three workflows: ingest, query, lint
- Index and log formats
- Tips for the LLM and evolution guidelines

Customization strategies:
- Domain-specific categories: add new directories under wiki/ and update schema to reflect new page types (e.g., methodologies, tools, artifacts).
- Enhanced metadata: extend frontmatter to include domain-specific fields (e.g., confidence, provenance, maturity).
- Output formats: expand query workflow to support richer outputs (tables, charts, diagrams).
- Integration hooks: add steps to synchronize with external systems (e.g., export to Obsidian, update dashboards).

```mermaid
flowchart TD
Start(["Schema Update"]) --> Identify["Identify Changes Needed"]
Identify --> Options{"New Categories?<br/>Enhanced Metadata?<br/>Output Formats?"}
Options --> |Categories| AddDirs["Add new wiki/<category>/"]
Options --> |Metadata| ExtendFrontmatter["Extend YAML frontmatter"]
Options --> |Outputs| ModifyQuery["Modify query workflow outputs"]
AddDirs --> UpdateSchema["Update AGENTS.md"]
ExtendFrontmatter --> UpdateSchema
ModifyQuery --> UpdateSchema
UpdateSchema --> Test["Test with CLI and LLM"]
Test --> Iterate["Iterate until stable"]
Iterate --> End(["Schema Live"])
```

**Diagram sources**
- [AGENTS.md:189-199](file://AGENTS.md#L189-L199)
- [AGENTS.md:75-86](file://AGENTS.md#L75-L86)
- [AGENTS.md:115-120](file://AGENTS.md#L115-L120)

**Section sources**
- [AGENTS.md:28-38](file://AGENTS.md#L28-L38)
- [AGENTS.md:42-66](file://AGENTS.md#L42-L66)
- [AGENTS.md:75-86](file://AGENTS.md#L75-L86)
- [AGENTS.md:87-131](file://AGENTS.md#L87-L131)
- [AGENTS.md:133-176](file://AGENTS.md#L133-L176)
- [AGENTS.md:178-199](file://AGENTS.md#L178-L199)

### llm_wiki.py: CLI Orchestration and Extension Points
The CLI provides:
- add: copies sources into raw/ with type-based organization
- ingest: prints a structured prompt for ingestion
- query: prints a structured prompt for querying
- lint: prints a structured prompt for health checks
- stats: prints counts for raw sources and wiki pages by category

Extension opportunities:
- Batch operations: add multiple sources, ingest queues, bulk query dispatch
- Output formatting: JSON or structured outputs for downstream processing
- Integration hooks: pre/post actions for external tools (e.g., Obsidian sync)
- Validation: pre-ingest checks for duplicates or malformed metadata

```mermaid
classDiagram
class LLMWikiCLI {
+__init__(wiki_root)
+add_source(source_path, source_type)
+ingest_source(source_name)
+query_wiki(question)
+show_stats()
+lint_wiki()
}
class CLI {
+main()
}
CLI --> LLMWikiCLI : "instantiates"
```

**Diagram sources**
- [llm_wiki.py:19-206](file://llm_wiki.py#L19-L206)

**Section sources**
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [llm_wiki.py:77-101](file://llm_wiki.py#L77-L101)
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [llm_wiki.py:149-202](file://llm_wiki.py#L149-L202)

### Wiki Index and Log: Navigation and Auditability
- index.md: content catalog by category with one-line summaries; updated on every ingest
- log.md: chronological append-only record of operations with entries prefixed by date

Best practices:
- Keep index concise and accurate; ensure every page appears in index after ingestion
- Use log.md to track decisions, contradictions flagged, and maintenance actions
- Treat log.md as a lightweight audit trail for troubleshooting

**Section sources**
- [AGENTS.md:133-176](file://AGENTS.md#L133-L176)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

### Obsidian Integration: Visualization and Graph Navigation
Obsidian enhances the system by:
- Opening wiki/ as a vault
- Enabling wikilinks for navigation
- Using Graph View to visualize connections
- Plugins like Dataview for dynamic queries

Integration steps:
- Configure Obsidian to point to wiki/
- Enable wikilinks in settings
- Use Graph View to explore emergent knowledge patterns
- Optionally export or sync selected pages for external analysis

**Section sources**
- [README.md:143-151](file://README.md#L143-L151)
- [EXAMPLE_WORKFLOW.md:162](file://EXAMPLE_WORKFLOW.md#L162)

## Dependency Analysis
The system exhibits low coupling and high cohesion:
- CLI depends on filesystem paths and AGENTS.md for prompts
- Wiki is a pure markdown artifact; no runtime dependencies
- AGENTS.md is the single source of truth for LLM behavior

Potential risks:
- No explicit validation in CLI for duplicate sources or malformed pages
- No automated cross-reference enforcement

```mermaid
graph LR
AG["AGENTS.md"] --> CLI["llm_wiki.py"]
CLI --> RAW["raw/"]
CLI --> WIKI["wiki/"]
WIKI --> IDX["wiki/index.md"]
WIKI --> LOG["wiki/log.md"]
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:23-26](file://AGENTS.md#L23-L26)

**Section sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:23-26](file://AGENTS.md#L23-L26)

## Performance Considerations
- Ingest scale: A single source can touch 10–15 wiki pages; batching ingestion reduces overhead
- Query efficiency: Use index.md to pre-filter relevant pages before reading full content
- Lint cadence: Run periodic lint checks to prevent accumulation of contradictions and orphan pages
- Storage hygiene: Use .gitignore to exclude large binaries from version control; keep raw/ separate if desired
- Memory footprint: Keep markdown files readable; avoid extremely large pages; split when necessary

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Missing AGENTS.md context: Ensure AGENTS.md is loaded by the LLM agent; for manual agents, paste its contents into the system prompt
- Duplicate sources: The CLI warns on duplicates; resolve by renaming or removing duplicates
- Orphan pages: Use lint workflow to identify and link orphan pages back into the graph
- Contradictions: Use lint workflow to flag and reconcile conflicting claims
- Index desynchronization: After manual edits, regenerate index entries to match actual pages
- Obsidian graph anomalies: Verify wikilinks and ensure all linked pages exist

**Section sources**
- [README.md:101-116](file://README.md#L101-L116)
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [AGENTS.md:178-187](file://AGENTS.md#L178-L187)

## Conclusion
The LLM Wiki system offers a robust foundation for building a persistent, compounding knowledge base. By customizing AGENTS.md, extending the CLI for advanced workflows, and integrating with tools like Obsidian, teams can adapt the pattern to diverse knowledge work domains. Regular linting, thoughtful schema evolution, and disciplined human-in-the-loop curation ensure quality and longevity.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Advanced Workflow Patterns
- Batch ingestion pipeline: Queue multiple sources, ingest systematically, and run a post-mortem lint pass
- Domain-specific synthesis: Extend query workflow to produce comparative tables or diagrams for specialized analysis
- Incremental maintenance: Schedule weekly lint runs and monthly deep reviews of contradictions and missing cross-references
- Export and archival: Periodically export wiki/ for backup or migration to external systems

**Section sources**
- [EXAMPLE_WORKFLOW.md:102-116](file://EXAMPLE_WORKFLOW.md#L102-L116)
- [AGENTS.md:115-120](file://AGENTS.md#L115-L120)

### Schema Evolution Strategies
- Observe patterns: Track which page types and outputs yield the most value
- Incremental changes: Add new categories or output formats gradually and document rationale
- Versioned evolution: Keep a changelog in AGENTS.md describing changes and their impact
- Community feedback: Incorporate team feedback to refine conventions and tips

**Section sources**
- [AGENTS.md:189-199](file://AGENTS.md#L189-L199)

### Customization Examples
- Scientific literature: Add “methods” and “datasets” categories under wiki/ and extend frontmatter with publication details
- Engineering knowledge: Add “patterns,” “tools,” and “projects” categories; include provenance and maturity metadata
- Research synthesis: Enhance query workflow to generate comparative matrices and visualizations

**Section sources**
- [AGENTS.md:28-38](file://AGENTS.md#L28-L38)
- [AGENTS.md:75-86](file://AGENTS.md#L75-L86)
- [AGENTS.md:115-120](file://AGENTS.md#L115-L120)

### Expert-Level Usage Patterns
- Dual-mode operation: Use Obsidian for browsing and the LLM for synthesis; switch contexts fluidly
- Curated prompts: Pre-define reusable prompt templates for domain-specific queries
- Continuous improvement: Evolve AGENTS.md iteratively; maintain a changelog and rationale for each change
- Observability: Use log.md to track decisions and measure system effectiveness over time

**Section sources**
- [README.md:143-151](file://README.md#L143-L151)
- [EXAMPLE_WORKFLOW.md:152-164](file://EXAMPLE_WORKFLOW.md#L152-L164)
- [AGENTS.md:189-199](file://AGENTS.md#L189-L199)

### Integration Scenarios
- Obsidian vault: Point Obsidian to wiki/ and enable wikilinks; use Graph View for discovery
- External tools: Export selected pages for spreadsheets, notebooks, or documentation systems
- CI/CD: Use log.md and index.md as inputs for automated quality gates or documentation builds

**Section sources**
- [README.md:143-151](file://README.md#L143-L151)
- [EXAMPLE_WORKFLOW.md:162](file://EXAMPLE_WORKFLOW.md#L162)