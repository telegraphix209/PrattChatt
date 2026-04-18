# File Structure & Organization

<cite>
**Referenced Files in This Document**
- [README.md](file://README.md)
- [llm_wiki.py](file://llm_wiki.py)
- [AGENTS.md](file://AGENTS.md)
- [.gitignore](file://.gitignore)
- [wiki/.gitignore](file://wiki/.gitignore)
- [wiki/index.md](file://wiki/index.md)
- [wiki/log.md](file://wiki/log.md)
- [EXAMPLE_WORKFLOW.md](file://EXAMPLE_WORKFLOW.md)
- [QUICK_REFERENCE.md](file://QUICK_REFERENCE.md)
- [START_HERE.md](file://START_HERE.md)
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
This document explains the file structure and organization of the LLM Wiki system, focusing on the raw and wiki directories, immutable source principles, naming conventions, and directory hierarchy. It also covers backup and version control strategies, file management best practices, Git workflow integration, and guidance for organizing large collections of sources, managing file types and formats, and implementing efficient file discovery mechanisms. Storage optimization, file permissions, and cross-platform compatibility considerations are addressed to support reliable, scalable knowledge base maintenance.

## Project Structure
The repository is organized around three primary layers:
- Raw sources: Immutable source documents stored under raw/ and categorized by type.
- Wiki: LLM-generated markdown pages organized into entities, concepts, sources, analysis, plus index and log.
- Schema: AGENTS.md defines structure, conventions, and workflows for the LLM.

```mermaid
graph TB
root["Repository Root"]
raw["raw/"]
wiki["wiki/"]
schema["AGENTS.md"]
articles["raw/articles/"]
papers["raw/papers/"]
data["raw/data/"]
assets["raw/assets/"]
root --> raw
root --> wiki
root --> schema
raw --> articles
raw --> papers
raw --> data
raw --> assets
wiki --> index["wiki/index.md"]
wiki --> log["wiki/log.md"]
wiki --> entities["wiki/entities/"]
wiki --> concepts["wiki/concepts/"]
wiki --> sources["wiki/sources/"]
wiki --> analysis["wiki/analysis/"]
```

**Diagram sources**
- [README.md:62-80](file://README.md#L62-L80)
- [START_HERE.md:17-40](file://START_HERE.md#L17-L40)
- [AGENTS.md:13-26](file://AGENTS.md#L13-L26)

**Section sources**
- [README.md:62-80](file://README.md#L62-L80)
- [START_HERE.md:17-40](file://START_HERE.md#L17-L40)
- [AGENTS.md:13-26](file://AGENTS.md#L13-L26)

## Core Components
- Raw sources directory: Stores immutable source documents categorized by type (articles, papers, data, assets). The LLM reads these files but does not modify them.
- Wiki directory: Contains LLM-generated markdown pages and operational files:
  - index.md: Content catalog of all wiki pages.
  - log.md: Chronological, append-only record of operations.
  - entities/: Entity pages (people, organizations, places, things).
  - concepts/: Concept pages (ideas, theories, methods).
  - sources/: Summary pages for each raw source.
  - analysis/: Synthesis, comparisons, and deep-dive pages.
- Schema file: AGENTS.md defines structure, conventions, and workflows for the LLM.

Key responsibilities:
- Immutable source principle: raw/ is treated as read-only by the LLM.
- Wiki ownership: The LLM creates, updates, and maintains all pages under wiki/.
- Schema evolution: AGENTS.md evolves alongside the knowledge base to refine structure and workflows.

**Section sources**
- [AGENTS.md:13-26](file://AGENTS.md#L13-L26)
- [README.md:84-88](file://README.md#L84-L88)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

## Architecture Overview
The system follows a layered architecture:
- Layer 1: Raw Sources (immutable)
- Layer 2: Wiki (LLM-owned)
- Layer 3: Schema (instructions)

```mermaid
graph TB
subgraph "Layer 1: Raw Sources"
raw_root["raw/"]
raw_articles["raw/articles/"]
raw_papers["raw/papers/"]
raw_data["raw/data/"]
raw_assets["raw/assets/"]
raw_root --> raw_articles
raw_root --> raw_papers
raw_root --> raw_data
raw_root --> raw_assets
end
subgraph "Layer 2: Wiki"
wiki_root["wiki/"]
wiki_index["wiki/index.md"]
wiki_log["wiki/log.md"]
wiki_entities["wiki/entities/"]
wiki_concepts["wiki/concepts/"]
wiki_sources["wiki/sources/"]
wiki_analysis["wiki/analysis/"]
wiki_root --> wiki_index
wiki_root --> wiki_log
wiki_root --> wiki_entities
wiki_root --> wiki_concepts
wiki_root --> wiki_sources
wiki_root --> wiki_analysis
end
subgraph "Layer 3: Schema"
schema_file["AGENTS.md"]
end
raw_root --- wiki_root
schema_file -.-> wiki_root
```

**Diagram sources**
- [README.md:62-80](file://README.md#L62-L80)
- [AGENTS.md:13-26](file://AGENTS.md#L13-L26)
- [START_HERE.md:17-40](file://START_HERE.md#L17-L40)

## Detailed Component Analysis

### Raw Directory Organization
- Purpose: Store immutable source documents curated by the human operator.
- Categories:
  - articles/: Web articles, blog posts, and textual sources.
  - papers/: Academic papers, conference proceedings, technical reports.
  - data/: Datasets, spreadsheets, logs, and structured data files.
  - assets/: Images, diagrams, figures, and other media referenced by wiki pages.
- Immutable source principle:
  - The LLM reads raw/ but never writes to it.
  - This ensures the source of truth remains unchanged and traceable.
- File naming conventions:
  - Prefer descriptive, lowercase-with-hyphens or snake_case filenames.
  - Include meaningful identifiers (e.g., year, title keywords) to aid discovery.
  - Maintain consistent extensions (.md, .pdf, .csv, .xlsx, .png, etc.).
- Directory hierarchy:
  - Flat per category for simplicity and ease of scanning.
  - Subdirectories are optional; if used, keep depth minimal.

Backup and version control strategies:
- raw/ is intended to be immutable; version control is optional.
- If tracking raw sources, consider excluding large binary files from frequent commits or using sparse-checkout for selective history.
- Use .gitattributes or Git LFS for large binaries if needed.

Storage optimization:
- Compress or deduplicate large datasets.
- Prefer lossless image formats for archival; use thumbnails or external hosting for previews.
- Archive old or superseded sources externally if repository size becomes unwieldy.

Cross-platform compatibility:
- Avoid Windows reserved characters in filenames.
- Normalize paths and use forward slashes in references.
- Test filename length limits on target platforms.

**Section sources**
- [AGENTS.md:13-16](file://AGENTS.md#L13-L16)
- [README.md:84](file://README.md#L84)
- [.gitignore:40-47](file://.gitignore#L40-L47)

### Wiki Directory Organization
- index.md: Content catalog of all wiki pages grouped by entities, concepts, sources, and analysis.
- log.md: Chronological append-only log of ingest, query, and lint operations.
- entities/: Entity pages for people, organizations, places, and named things.
- concepts/: Concept pages for ideas, theories, methods, and techniques.
- sources/: Summary pages for each ingested raw source.
- analysis/: Synthesis, comparisons, and deep-dive pages derived from queries and cross-page reasoning.

Naming conventions:
- Use descriptive, hyphenated or underscored filenames aligned with page titles.
- Maintain consistent markdown filenames ending with .md.
- Use wikilink syntax [[Page Title]] for internal cross-references.

File management best practices:
- Keep pages focused; split long pages into smaller, linked pages.
- Maintain Related and Sources sections on every page.
- Regularly run lint checks to identify contradictions, orphans, and missing cross-references.

Efficient file discovery:
- Use wiki/index.md as the primary index for human and LLM navigation.
- Leverage Obsidian or similar tools for graph-based discovery and link analysis.

Backup and version control:
- Treat wiki/ as a git repository; commit frequently after major operations.
- Use branch-based experimentation for schema or page restructuring.
- Maintain a clean separation between raw/ and wiki/ in .gitignore rules.

**Section sources**
- [AGENTS.md:28-38](file://AGENTS.md#L28-L38)
- [AGENTS.md:135-157](file://AGENTS.md#L135-L157)
- [AGENTS.md:158-177](file://AGENTS.md#L158-L177)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)
- [README.md:74-79](file://README.md#L74-L79)

### CLI Tool Integration (llm_wiki.py)
The CLI tool coordinates ingestion, querying, statistics, and linting:
- add: Copies a source file into raw/<type>s/ with type validation.
- ingest: Generates a structured prompt for the LLM to process a source and update wiki pages.
- query: Generates a structured prompt for the LLM to search the wiki and optionally file new insights.
- stats: Prints counts of raw sources and wiki pages by category.
- lint: Generates a structured prompt for the LLM to perform a health check.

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
- [llm_wiki.py:19-147](file://llm_wiki.py#L19-L147)

Operational flows:
- Adding a source:
  - Validates existence and target directory creation.
  - Copies file to raw/<type>s/ and prints next steps.
- Ingestion:
  - Outputs a standardized prompt instructing the LLM to summarize, update index, create/update entity/concept pages, note contradictions, update analysis, and append to log.
- Query:
  - Outputs a standardized prompt instructing the LLM to search the index, read relevant pages, synthesize with citations, optionally create analysis pages, and log the query.
- Lint:
  - Outputs a standardized prompt instructing the LLM to check for contradictions, stale claims, orphans, missing pages, missing cross-references, and data gaps.

**Section sources**
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)
- [llm_wiki.py:125-147](file://llm_wiki.py#L125-L147)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [llm_wiki.py:77-101](file://llm_wiki.py#L77-L101)

### Workflow Sequences

#### Ingestion Sequence
```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "LLMWikiCLI"
participant LLM as "LLM Agent"
participant Raw as "raw/<type>s/"
participant Wiki as "wiki/"
User->>CLI : "add" or place file in raw/
CLI-->>User : Confirmation and next steps
User->>CLI : "ingest <source>"
CLI-->>User : Ingest prompt
User->>LLM : Copy ingest prompt
LLM->>Raw : Read source
LLM->>Wiki : Create/update sources/<title>.md
LLM->>Wiki : Update entities/ and concepts/
LLM->>Wiki : Update wiki/index.md
LLM->>Wiki : Append entry to wiki/log.md
LLM-->>User : Results and next steps
```

**Diagram sources**
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)
- [llm_wiki.py:125-147](file://llm_wiki.py#L125-L147)
- [AGENTS.md:89-103](file://AGENTS.md#L89-L103)

#### Query Sequence
```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "LLMWikiCLI"
participant LLM as "LLM Agent"
participant Wiki as "wiki/"
User->>CLI : "query <question>"
CLI-->>User : Query prompt
User->>LLM : Copy query prompt
LLM->>Wiki : Read wiki/index.md
LLM->>Wiki : Read relevant pages
LLM-->>User : Answer with citations
alt Valuable insight
LLM->>Wiki : Create/update analysis/<topic>.md
end
LLM->>Wiki : Append entry to wiki/log.md
```

**Diagram sources**
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [AGENTS.md:105-114](file://AGENTS.md#L105-L114)

#### Lint Sequence
```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "LLMWikiCLI"
participant LLM as "LLM Agent"
participant Wiki as "wiki/"
User->>CLI : "lint"
CLI-->>User : Lint prompt
User->>LLM : Copy lint prompt
LLM->>Wiki : Scan for contradictions
LLM->>Wiki : Identify orphans and missing cross-references
LLM->>Wiki : Suggest missing pages and investigations
LLM->>Wiki : Update relevant pages
LLM->>Wiki : Append entry to wiki/log.md
```

**Diagram sources**
- [llm_wiki.py:102-124](file://llm_wiki.py#L102-L124)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

### File Management Best Practices
- Organize large collections of sources:
  - Use consistent naming and categorization in raw/.
  - Maintain a spreadsheet or inventory for large datasets.
  - Group related sources (e.g., papers on the same topic) for easier ingestion batches.
- Managing file types and formats:
  - Convert web articles to markdown before placing in raw/articles/.
  - Preserve original binary formats in raw/data/ and raw/assets/ for reference.
  - Use lightweight formats for quick ingestion; rely on wiki/sources/ for summaries.
- Efficient file discovery:
  - Keep wiki/index.md updated after every ingestion.
  - Use wikilinks to connect related pages; this improves both human and LLM navigation.
  - Periodically review orphan pages and missing cross-references.

**Section sources**
- [EXAMPLE_WORKFLOW.md:7-21](file://EXAMPLE_WORKFLOW.md#L7-L21)
- [EXAMPLE_WORKFLOW.md:23-58](file://EXAMPLE_WORKFLOW.md#L23-L58)
- [AGENTS.md:68-74](file://AGENTS.md#L68-L74)

### Version Control and Backup Strategies
- Treat wiki/ as a git repository; commit after ingestion, queries, and lint passes.
- Use branches for experimental schema changes or major restructuring.
- Separate raw/ from wiki/ in .gitignore rules; optionally exclude large binaries from frequent commits.
- Maintain a clean log.md with entries for ingest, query, and lint operations to simplify audits.
- Consider using wiki/.gitignore to avoid committing OS-specific temporary files.

**Section sources**
- [.gitignore:40-47](file://.gitignore#L40-L47)
- [wiki/.gitignore:1-5](file://wiki/.gitignore#L1-L5)
- [AGENTS.md:158-177](file://AGENTS.md#L158-L177)

## Dependency Analysis
High-level dependencies:
- llm_wiki.py depends on the presence of raw/ and wiki/ directories and relies on AGENTS.md for schema-driven prompts.
- wiki/index.md and wiki/log.md are updated by ingestion and query operations.
- Entities and concepts pages depend on cross-references established during ingestion.

```mermaid
graph LR
CLI["llm_wiki.py"] --> Raw["raw/<type>s/"]
CLI --> Wiki["wiki/"]
CLI --> Schema["AGENTS.md"]
Wiki --> Index["wiki/index.md"]
Wiki --> Log["wiki/log.md"]
Wiki --> Entities["wiki/entities/"]
Wiki --> Concepts["wiki/concepts/"]
Wiki --> Sources["wiki/sources/"]
Wiki --> Analysis["wiki/analysis/"]
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:13-26](file://AGENTS.md#L13-L26)
- [README.md:62-80](file://README.md#L62-L80)

**Section sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:13-26](file://AGENTS.md#L13-L26)

## Performance Considerations
- Limit the number of files in raw/ to improve scanning performance; archive or prune older sources.
- Keep wiki/ lean by removing unused or redundant pages; use lint to identify orphans.
- Prefer incremental ingestion and periodic lint checks to avoid large-scale reprocessing.
- Use efficient markdown editors and tools (e.g., Obsidian) for faster navigation and editing.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Missing or invalid source type during add:
  - Ensure the --type argument matches supported categories (article, paper, data, asset).
- Target file already exists in raw/<type>s/:
  - Rename or remove duplicates; the CLI prevents overwriting.
- Ingest prompt not working:
  - Verify AGENTS.md is present and readable; confirm the source filename exists in raw/<type>s/.
- Wiki index not updating:
  - After ingestion, ensure wiki/index.md is regenerated or updated according to schema.
- Lint not identifying issues:
  - Confirm the LLM follows the lint prompt and updates pages accordingly; re-run lint after corrections.

**Section sources**
- [llm_wiki.py:168-170](file://llm_wiki.py#L168-L170)
- [llm_wiki.py:45-47](file://llm_wiki.py#L45-L47)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

## Conclusion
The LLM Wiki system’s file structure enforces an immutable source principle, enabling reliable, compounding knowledge growth. By organizing raw sources and wiki pages consistently, leveraging the CLI tool, and following schema-defined workflows, teams can maintain a robust, version-controlled knowledge base. Regular ingestion, querying, and linting—combined with sound version control practices—ensure quality, discoverability, and scalability across large collections of sources.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Appendix A: Directory and File Reference
- raw/: Immutable source documents (articles/, papers/, data/, assets/)
- wiki/: LLM-generated knowledge base (index.md, log.md, entities/, concepts/, sources/, analysis/)
- AGENTS.md: Schema defining structure, conventions, and workflows
- .gitignore: Global ignore rules; consider excluding raw/ and large binaries
- wiki/.gitignore: Wiki-specific ignore rules

**Section sources**
- [README.md:62-80](file://README.md#L62-L80)
- [START_HERE.md:17-40](file://START_HERE.md#L17-L40)
- [.gitignore:40-47](file://.gitignore#L40-L47)
- [wiki/.gitignore:1-5](file://wiki/.gitignore#L1-L5)