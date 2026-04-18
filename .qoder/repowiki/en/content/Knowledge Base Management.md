# Knowledge Base Management

<cite>
**Referenced Files in This Document**
- [README.md](file://README.md)
- [START_HERE.md](file://START_HERE.md)
- [QUICK_REFERENCE.md](file://QUICK_REFERENCE.md)
- [EXAMPLE_WORKFLOW.md](file://EXAMPLE_WORKFLOW.md)
- [AGENTS.md](file://AGENTS.md)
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
This document explains how to manage a persistent, compounding knowledge base using LLMs. It covers the wiki directory structure with four categories—entities, concepts, sources, and analysis—along with standardized page formats, wikilink syntax, cross-referencing principles, content creation guidelines, page organization strategies, and the relationship between raw sources and generated wiki pages. It also documents the index catalog system, activity logging, and how the LLM maintains and updates content. Best practices for organizing information hierarchies, managing cross-references, and ensuring knowledge compounding are included, alongside content quality standards, page naming conventions, and the division of labor between human curation and AI maintenance.

## Project Structure
The system is organized around three layers:
- Raw sources: immutable source documents dropped into the raw/ directory.
- Wiki: LLM-generated markdown pages maintained under wiki/.
- Schema: AGENTS.md that instructs the LLM on structure, conventions, and workflows.

```mermaid
graph TB
raw["raw/<type>/"] --> llm["LLM Agent"]
llm --> wiki_index["wiki/index.md"]
llm --> wiki_log["wiki/log.md"]
llm --> wiki_entities["wiki/entities/*.md"]
llm --> wiki_concepts["wiki/concepts/*.md"]
llm --> wiki_sources["wiki/sources/*.md"]
llm --> wiki_analysis["wiki/analysis/*.md"]
```

**Diagram sources**
- [README.md:62-80](file://README.md#L62-L80)
- [START_HERE.md:17-40](file://START_HERE.md#L17-L40)

**Section sources**
- [README.md:62-89](file://README.md#L62-L89)
- [START_HERE.md:17-40](file://START_HERE.md#L17-L40)

## Core Components
- Raw sources directory: immutable inputs for the LLM. Organized by type (articles, papers, data, assets).
- Wiki directory: LLM-owned markdown pages organized by category (entities, concepts, sources, analysis), plus index.md and log.md.
- CLI tool: llm_wiki.py provides commands to add sources, generate prompts for ingestion and querying, show statistics, and prepare lint checks.
- Schema: AGENTS.md defines page formats, cross-references, workflows, and conventions.

Key responsibilities:
- Raw sources: curated by the human; ingested by the LLM.
- Wiki: created, updated, and maintained by the LLM; human reviews and guides emphasis.
- Schema: evolves over time to refine structure and workflows.

**Section sources**
- [README.md:82-89](file://README.md#L82-L89)
- [AGENTS.md:11-26](file://AGENTS.md#L11-L26)
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)

## Architecture Overview
The LLM Wiki follows a three-layer architecture:
- Layer 1 (Raw Sources): Immutable inputs.
- Layer 2 (Wiki): LLM-generated markdown pages.
- Layer 3 (Schema): Instructions for the LLM.

```mermaid
graph TB
subgraph "Layer 1: Raw Sources"
raw_articles["raw/articles/"]
raw_papers["raw/papers/"]
raw_data["raw/data/"]
raw_assets["raw/assets/"]
end
subgraph "Layer 2: Wiki"
wiki_index["wiki/index.md"]
wiki_log["wiki/log.md"]
wiki_entities["wiki/entities/"]
wiki_concepts["wiki/concepts/"]
wiki_sources["wiki/sources/"]
wiki_analysis["wiki/analysis/"]
end
subgraph "Layer 3: Schema"
agents["AGENTS.md"]
end
raw_articles --> agents
raw_papers --> agents
raw_data --> agents
raw_assets --> agents
agents --> wiki_index
agents --> wiki_log
agents --> wiki_entities
agents --> wiki_concepts
agents --> wiki_sources
agents --> wiki_analysis
```

**Diagram sources**
- [README.md:68-79](file://README.md#L68-L79)
- [AGENTS.md:13-26](file://AGENTS.md#L13-L26)

## Detailed Component Analysis

### Wiki Directory Structure and Categories
- entities/: pages for people, organizations, places, and things.
- concepts/: pages for ideas, theories, methods, and frameworks.
- sources/: summary pages for each raw source.
- analysis/: synthesis, comparisons, and deep dives.
- index.md: content-oriented catalog of all wiki pages.
- log.md: chronological, append-only activity log.

```mermaid
graph TB
wiki_index["wiki/index.md"]
wiki_log["wiki/log.md"]
entities["wiki/entities/"]
concepts["wiki/concepts/"]
sources["wiki/sources/"]
analysis["wiki/analysis/"]
wiki_index --> entities
wiki_index --> concepts
wiki_index --> sources
wiki_index --> analysis
```

**Diagram sources**
- [AGENTS.md:28-38](file://AGENTS.md#L28-L38)
- [README.md:74-79](file://README.md#L74-L79)

**Section sources**
- [AGENTS.md:28-38](file://AGENTS.md#L28-L38)
- [README.md:74-79](file://README.md#L74-L79)

### Standardized Page Formats
Every wiki page follows a consistent structure:
- Title header (# Title)
- Overview: 2–3 sentence summary
- Key Points: bullet list of highlights
- Details: full content
- Related: wikilinks to related pages
- Sources: wikilinks to source pages

Wikilink syntax: [[Page Name]]

Optional frontmatter (YAML) may include created date, updated date, sources count, tags, and category.

**Section sources**
- [AGENTS.md:42-85](file://AGENTS.md#L42-L85)

### Cross-Referencing Principles
- Use wikilinks: [[Page Name]]
- Every page should include a Related section
- Update cross-references when adding new content
- During lint passes, check for orphan pages and missing cross-references

**Section sources**
- [AGENTS.md:68-74](file://AGENTS.md#L68-L74)

### Content Creation Guidelines
- Be thorough but concise
- Always update cross-references
- Flag contradictions prominently
- Use bullet points for readability
- Keep pages focused; split if they get too long
- Suggest new questions and propose missing sources
- When in doubt, create a new page rather than cramming into existing ones

**Section sources**
- [AGENTS.md:178-187](file://AGENTS.md#L178-L187)

### Page Organization Strategies
- Organize by categories: entities, concepts, sources, analysis
- Maintain a clean hierarchy: one topic per page; link to related topics
- Use descriptive titles and consistent naming conventions
- Keep index.md updated after every ingestion
- Use log.md to track changes and decisions

**Section sources**
- [AGENTS.md:133-157](file://AGENTS.md#L133-L157)

### Relationship Between Raw Sources and Generated Wiki Pages
- Raw sources are immutable and owned by the human.
- The LLM reads raw sources and writes wiki pages across categories.
- A single source may touch 10–15 wiki pages during ingestion.
- After ingestion, index.md is updated and a log entry is appended.

```mermaid
sequenceDiagram
participant Human as "Human Curator"
participant LLM as "LLM Agent"
participant Raw as "raw/<type>/"
participant Wiki as "wiki/"
participant Index as "wiki/index.md"
participant Log as "wiki/log.md"
Human->>Raw : "Add source"
Human->>LLM : "Ingest prompt"
LLM->>Raw : "Read source"
LLM->>Wiki : "Create/update pages"
LLM->>Index : "Update catalog"
LLM->>Log : "Append operation log"
LLM-->>Human : "Summaries and insights"
```

**Diagram sources**
- [AGENTS.md:89-103](file://AGENTS.md#L89-L103)
- [README.md:30-43](file://README.md#L30-L43)

**Section sources**
- [AGENTS.md:89-103](file://AGENTS.md#L89-L103)
- [README.md:30-43](file://README.md#L30-L43)

### Index Catalog System
- Content-oriented catalog of all wiki pages
- Sections for Entities, Concepts, Sources, Analysis
- Each entry includes a wikilink and a one-line summary
- Updated on every ingestion

**Section sources**
- [AGENTS.md:135-157](file://AGENTS.md#L135-L157)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)

### Activity Logging
- Chronological, append-only record of operations
- Entries include date, operation type, and brief description
- Types: ingest, query, lint
- Each entry starts with a date header for easy parsing

**Section sources**
- [AGENTS.md:158-177](file://AGENTS.md#L158-L177)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

### LLM Maintenance and Updates
- Ingest workflow: read → discuss → summarize → update index → update entities/concepts → note contradictions → update synthesis → log
- Query workflow: read index → read pages → synthesize answer with citations → optionally create new analysis → log
- Lint workflow: find contradictions → update stale claims → find orphans → identify missing pages → add cross-references → suggest investigations → log

**Section sources**
- [AGENTS.md:87-132](file://AGENTS.md#L87-L132)

### CLI Tool: llm_wiki.py
Capabilities:
- add: copy a source into raw/<type>/ with optional type selection
- ingest: generate an ingest prompt for the LLM
- query: generate a query prompt for the LLM
- stats: show wiki statistics (counts by category)
- lint: generate a lint prompt for the LLM

```mermaid
classDiagram
class LLMWikiCLI {
+Path wiki_root
+Path raw_dir
+Path wiki_dir
+Path index_file
+Path log_file
+Path schema_file
+add_source(source_path, source_type) bool
+ingest_source(source_name) void
+query_wiki(question) void
+show_stats() void
+lint_wiki() void
}
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)

**Section sources**
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [llm_wiki.py:77-101](file://llm_wiki.py#L77-L101)
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)

### Example Workflow
A complete example demonstrates adding a source, generating an ingest prompt, reviewing and guiding the LLM, and repeating with additional sources. After several ingestions, querying the wiki yields synthesized answers and opportunities to file new analysis pages.

**Section sources**
- [EXAMPLE_WORKFLOW.md:1-186](file://EXAMPLE_WORKFLOW.md#L1-L186)

### Best Practices for Hierarchies and Cross-References
- Prefer shallow, focused pages; link to related pages rather than cramming content
- Use wikilinks consistently to form a dense, navigable graph
- During lint, identify and resolve contradictions; remove orphans; add missing cross-references
- Evolve AGENTS.md as patterns emerge

**Section sources**
- [AGENTS.md:178-187](file://AGENTS.md#L178-L187)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

### Content Quality Standards
- Clear, concise summaries in Overview
- Bullet lists for Key Points
- Rich, well-sourced Details
- Explicit Related and Sources sections
- Consistent wikilink usage
- Regular lint checks to detect contradictions and missing links

**Section sources**
- [AGENTS.md:42-85](file://AGENTS.md#L42-L85)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

### Page Naming Conventions
- Use descriptive, readable names
- Prefer hyphens or underscores for spaces
- Maintain consistency across Related and Sources sections
- Titles should reflect the primary topic of the page

**Section sources**
- [AGENTS.md:68-74](file://AGENTS.md#L68-L74)

### Human Curation vs. AI Maintenance
- Human responsibilities: source curation, exploration, asking the right questions, guiding emphasis, reviewing summaries, and evolving the schema.
- AI responsibilities: summarizing, cross-referencing, filing, updating links, tracking contradictions, and periodic maintenance.

**Section sources**
- [README.md:136-142](file://README.md#L136-L142)
- [START_HERE.md:81-96](file://START_HERE.md#L81-L96)

## Dependency Analysis
The LLM depends on AGENTS.md for structure and workflows. The CLI tool orchestrates interactions between the human, the LLM, raw sources, and the wiki. The wiki’s index and log are updated by the LLM during ingestion and queries.

```mermaid
graph TB
agents["AGENTS.md"]
cli["llm_wiki.py"]
raw["raw/"]
wiki_index["wiki/index.md"]
wiki_log["wiki/log.md"]
wiki_cats["wiki/entities/, wiki/concepts/, wiki/sources/, wiki/analysis/"]
agents --> cli
cli --> raw
cli --> wiki_cats
cli --> wiki_index
cli --> wiki_log
```

**Diagram sources**
- [AGENTS.md:11-26](file://AGENTS.md#L11-L26)
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)

**Section sources**
- [AGENTS.md:11-26](file://AGENTS.md#L11-L26)
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)

## Performance Considerations
- Keep pages focused to improve query performance and readability.
- Maintain a healthy graph with frequent cross-references to reduce search breadth.
- Use the CLI stats command to monitor growth and identify imbalances across categories.
- Run lint periodically to prevent fragmentation and contradictions that degrade retrieval.

**Section sources**
- [llm_wiki.py:77-101](file://llm_wiki.py#L77-L101)

## Troubleshooting Guide
Common issues and resolutions:
- Missing cross-references: Use lint to identify and add links.
- Orphan pages: Remove or connect them to strengthen the graph.
- Contradictions: Flag with prominent indicators and reconcile content.
- Stale claims: Update or annotate superseded information.
- Unmaintained index/log: Ensure the LLM updates these after every operation.

**Section sources**
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [AGENTS.md:158-177](file://AGENTS.md#L158-L177)

## Conclusion
This knowledge base pattern leverages an LLM to compile and maintain a persistent, interlinked wiki. By following standardized page formats, consistent wikilink usage, and structured workflows, the system compounds knowledge over time. The human curates sources and asks the right questions; the LLM handles the heavy lifting of summarization, cross-referencing, and maintenance. Regular linting and schema evolution keep the wiki healthy and useful.

## Appendices

### Quick Reference
- Directory structure: raw/ (immutable), wiki/ (LLM-maintained), AGENTS.md (schema)
- CLI commands: add, ingest, query, stats, lint
- Three workflows: Ingest, Query, Lint
- Page format: Overview, Key Points, Details, Related, Sources
- Wikilink syntax: [[Page Name]]

**Section sources**
- [QUICK_REFERENCE.md:5-73](file://QUICK_REFERENCE.md#L5-L73)