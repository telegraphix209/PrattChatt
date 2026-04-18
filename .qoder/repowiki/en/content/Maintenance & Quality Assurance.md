# Maintenance & Quality Assurance

<cite>
**Referenced Files in This Document**
- [llm_wiki.py](file://llm_wiki.py)
- [README.md](file://README.md)
- [AGENTS.md](file://AGENTS.md)
- [EXAMPLE_WORKFLOW.md](file://EXAMPLE_WORKFLOW.md)
- [QUICK_REFERENCE.md](file://QUICK_REFERENCE.md)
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
This document provides comprehensive maintenance and quality assurance guidance for the LLM Wiki system. It explains the lint command’s health check procedures, outlines continuous monitoring workflows, and describes periodic maintenance schedules. It also covers quality metrics tracking, problem resolution strategies, interpretation of lint results, and preventive maintenance practices. Guidance is included for monitoring knowledge base growth, analyzing category distributions, and maintaining optimal system performance over time.

## Project Structure
The LLM Wiki system consists of three primary layers:
- Raw Sources: Immutable source documents stored under raw/. The LLM reads these sources but does not modify them.
- The Wiki: LLM-generated markdown pages organized into categories under wiki/.
- The Schema: AGENTS.md, which defines structure, conventions, and workflows for the LLM to maintain the wiki.

Key directories and files:
- raw/: articles/, papers/, data/, assets/
- wiki/: index.md, log.md, entities/, concepts/, sources/, analysis/

```mermaid
graph TB
subgraph "Root"
CLI["llm_wiki.py"]
Schema["AGENTS.md"]
end
subgraph "Raw Sources"
Raw["raw/"]
Articles["raw/articles/"]
Papers["raw/papers/"]
Data["raw/data/"]
Assets["raw/assets/"]
end
subgraph "Wiki"
WikiDir["wiki/"]
Index["wiki/index.md"]
Log["wiki/log.md"]
Entities["wiki/entities/"]
Concepts["wiki/concepts/"]
Sources["wiki/sources/"]
Analysis["wiki/analysis/"]
end
CLI --> Raw
CLI --> WikiDir
Schema --> CLI
WikiDir --> Index
WikiDir --> Log
WikiDir --> Entities
WikiDir --> Concepts
WikiDir --> Sources
WikiDir --> Analysis
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:13-38](file://AGENTS.md#L13-L38)

**Section sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:13-38](file://AGENTS.md#L13-L38)

## Core Components
- CLI Tool: Provides commands to add sources, ingest, query, view statistics, and prepare lint checks.
- Schema: Defines conventions, page formats, workflows, and maintenance tasks for the LLM.
- Wiki Index and Log: Centralized catalog and chronological log used for navigation and auditability.

Key responsibilities:
- Add Source: Copies a file into raw/ and prints the next steps.
- Ingest: Generates a structured prompt for the LLM to summarize sources, update index, and create/update entity/concept pages.
- Query: Generates a prompt for the LLM to search the wiki and synthesize answers.
- Stats: Prints counts of raw sources and wiki pages per category.
- Lint: Generates a structured prompt instructing the LLM to perform a health check.

**Section sources**
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)

## Architecture Overview
The maintenance and quality assurance architecture centers on the LLM acting as a disciplined maintainer guided by AGENTS.md. The CLI orchestrates operations and prepares prompts. The LLM performs ingestion, querying, and linting, updating wiki pages and logging activities.

```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "LLMWikiCLI"
participant LLM as "LLM Agent"
participant Raw as "raw/"
participant Wiki as "wiki/"
User->>CLI : "add" or "ingest" or "query" or "stats" or "lint"
CLI->>LLM : "Generate prompt"
LLM->>Raw : "Read source documents"
LLM->>Wiki : "Create/Update pages"
LLM->>Wiki : "Update index.md and log.md"
LLM-->>User : "Prompt output"
```

**Diagram sources**
- [llm_wiki.py:149-202](file://llm_wiki.py#L149-L202)
- [AGENTS.md:89-131](file://AGENTS.md#L89-L131)

**Section sources**
- [llm_wiki.py:149-202](file://llm_wiki.py#L149-L202)
- [AGENTS.md:89-131](file://AGENTS.md#L89-L131)

## Detailed Component Analysis

### Lint Command and Health Checks
The lint command prepares a structured prompt for the LLM to perform a health check. The prompt instructs the LLM to:
- Detect contradictions across pages
- Identify stale claims superseded by newer sources
- Find orphan pages with no inbound links
- Identify missing pages for concepts that are discussed but lack dedicated pages
- Strengthen cross-references to improve the wiki graph
- Suggest investigations for data gaps

```mermaid
flowchart TD
Start(["User runs 'python llm_wiki.py lint'"]) --> Prompt["CLI generates lint prompt"]
Prompt --> LLM["LLM performs health check"]
LLM --> Contradictions["Detect contradictions"]
LLM --> StaleClaims["Flag stale claims"]
LLM --> Orphans["Find orphan pages"]
LLM --> MissingPages["Identify missing pages"]
LLM --> CrossRefs["Add missing cross-references"]
LLM --> Gaps["Suggest investigations"]
LLM --> Update["Update relevant pages"]
Update --> LogEntry["Append lint entry to wiki/log.md"]
LogEntry --> End(["Maintenance complete"])
```

**Diagram sources**
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

Interpretation guidelines:
- Contradictions: Look for flagged entries and resolve by editing conflicting pages to align facts or add disclaimers.
- Stale Claims: Replace outdated statements with updated information and cite newer sources.
- Orphan Pages: Either connect them via inbound links or remove if irrelevant.
- Missing Pages: Create dedicated pages for important concepts and link them from related pages.
- Cross-Reference Gaps: Add wikilinks to strengthen the graph and improve discoverability.
- Data Gaps: Use suggested investigations to expand coverage with targeted sources.

Corrective actions:
- Edit pages directly in wiki/ to resolve issues.
- Update wiki/index.md to reflect new or renamed pages.
- Append entries to wiki/log.md summarizing changes made during the lint pass.

**Section sources**
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [README.md:58-60](file://README.md#L58-L60)

### Continuous Monitoring Workflow
Recommended cadence:
- Weekly or after every 10 sources, run a lint check to catch emerging issues early.
- After major ingestion sessions, perform a quick review of index.md and log.md to confirm completeness.

Monitoring signals:
- Index completeness: Ensure all new pages appear in wiki/index.md.
- Log entries: Confirm recent entries for ingest, query, and lint operations.
- Category balance: Use stats to track growth across entities, concepts, sources, and analysis.

**Section sources**
- [EXAMPLE_WORKFLOW.md:104-108](file://EXAMPLE_WORKFLOW.md#L104-L108)
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

### Periodic Maintenance Schedules
- Daily: Quick scan of recent log entries and index updates.
- Weekly: Full lint pass to detect contradictions, orphans, and cross-reference gaps.
- Monthly: Review category distribution and identify underrepresented areas for targeted sourcing.

Metrics to track:
- Total wiki pages per category
- Number of orphan pages
- Number of missing cross-references
- Frequency of contradictions reported

**Section sources**
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

### Quality Metrics Tracking
- Growth tracking: Use stats to monitor raw sources and wiki pages over time.
- Category distribution: Track counts per category to ensure balanced development.
- Index coverage: Verify that newly created pages are reflected in wiki/index.md.
- Log frequency: Ensure regular entries for ingest, query, and lint operations.

**Section sources**
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

### Problem Resolution Strategies
Common issues and resolutions:
- Contradictions: Edit pages to reconcile differences; add disclaimers if context requires.
- Stale Claims: Update with current understanding and reference newer sources.
- Orphan Pages: Link from related pages or archive/remove if obsolete.
- Missing Pages: Create concept/entity pages and integrate into the graph.
- Missing Cross-References: Add wikilinks to improve navigation and graph density.
- Data Gaps: Add targeted sources and re-run lint to validate improvements.

Preventive maintenance:
- Maintain AGENTS.md with evolving best practices.
- Encourage the LLM to flag contradictions prominently.
- Use wikilinks consistently across pages.
- Regularly review index.md and log.md for completeness.

**Section sources**
- [AGENTS.md:180-187](file://AGENTS.md#L180-L187)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [README.md:58-60](file://README.md#L58-L60)

### Interpreting Lint Results and Health Indicators
- Contradictions: Look for explicit flags and prioritize resolving them.
- Orphan Pages: Investigate whether they should be linked or removed.
- Cross-Reference Gaps: Focus on high-degree nodes and frequently cited pages.
- Stale Claims: Update with authoritative newer information.
- Data Gaps: Treat suggestions as actionable items for future sourcing.

Health indicators:
- Index completeness: All new pages present in wiki/index.md.
- Log recency: Recent entries indicate active maintenance.
- Category balance: Balanced growth across entities, concepts, sources, and analysis.

**Section sources**
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

### Knowledge Base Growth Monitoring and Category Distribution
- Growth monitoring: Use stats to observe increases in raw sources and wiki pages.
- Category distribution: Track counts per category to ensure balanced development.
- Trend analysis: Compare monthly counts to identify saturation or underdevelopment in specific categories.

Recommendations:
- If entities/concepts lag behind sources/analysis, add targeted sources to fill gaps.
- If analysis pages are sparse, encourage synthesis-focused queries and lint suggestions.

**Section sources**
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)
- [AGENTS.md:28-38](file://AGENTS.md#L28-L38)

## Dependency Analysis
The CLI depends on AGENTS.md for schema-driven workflows and interacts with raw/ and wiki/ directories. The LLM relies on AGENTS.md to understand expectations for ingestion, querying, and linting.

```mermaid
graph LR
CLI["llm_wiki.py"] --> Schema["AGENTS.md"]
CLI --> Raw["raw/"]
CLI --> Wiki["wiki/"]
Wiki --> Index["wiki/index.md"]
Wiki --> Log["wiki/log.md"]
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:13-38](file://AGENTS.md#L13-L38)

**Section sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:13-38](file://AGENTS.md#L13-L38)

## Performance Considerations
- Prompt efficiency: Keep prompts concise while retaining all necessary instructions.
- Index updates: Minimize redundant index writes by batching updates after major operations.
- Log management: Append-only logs are efficient; avoid frequent rewrites.
- Category growth: Monitor growth rates to prevent any single category from dominating storage and navigation.

## Troubleshooting Guide
Common issues and resolutions:
- Lint prompt not executed: Ensure AGENTS.md is present and the LLM is instructed to follow the schema.
- Orphan pages persist: Add inbound links from related pages or remove if irrelevant.
- Missing cross-references: Use the LLM to suggest and add links to strengthen the graph.
- Stale claims remain: Update pages with current information and cite authoritative sources.
- Data gaps: Add targeted sources and re-run lint to validate improvements.

Diagnostic steps:
- Verify presence of AGENTS.md and wiki/index.md.
- Check wiki/log.md for recent entries.
- Use stats to confirm raw and wiki page counts.
- Review index.md to ensure completeness.

**Section sources**
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

## Conclusion
The LLM Wiki’s maintenance and quality assurance rely on a disciplined lint workflow, consistent schema adherence, and periodic reviews. By interpreting lint results, tracking growth metrics, and applying corrective actions, teams can maintain a healthy, interconnected knowledge base that compounds over time. Regular monitoring, preventive practices, and iterative refinement of AGENTS.md will sustain optimal performance and reliability.

## Appendices

### Appendix A: CLI Commands for Maintenance
- Add a source: add file --type {article|paper|data|asset}
- Ingest a source: ingest "file.md"
- Query the wiki: query "question"
- Show statistics: stats
- Prepare lint check: lint

**Section sources**
- [llm_wiki.py:166-184](file://llm_wiki.py#L166-L184)
- [QUICK_REFERENCE.md:12-19](file://QUICK_REFERENCE.md#L12-L19)

### Appendix B: Lint Health Check Scope
- Contradictions
- Stale claims
- Orphan pages
- Missing pages
- Missing cross-references
- Data gaps

**Section sources**
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)