# Getting Started

<cite>
**Referenced Files in This Document**
- [README.md](file://README.md)
- [START_HERE.md](file://START_HERE.md)
- [llm_wiki.py](file://llm_wiki.py)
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
This guide introduces the PrattChatt LLM Wiki system, a persistent knowledge base pattern inspired by Andrej Karpathy’s “idea file.” Unlike traditional Retrieval-Augmented Generation (RAG) systems that rediscover knowledge on every query, this system incrementally builds and maintains a persistent wiki. Knowledge is compiled once and kept current, enabling compounding insights over time.

Key benefits:
- Knowledge is stored as structured, interlinked markdown pages
- The LLM performs the heavy lifting of summarization, cross-referencing, and maintenance
- You curate sources, explore topics, and ask the right questions; the LLM handles the bookkeeping

**Section sources**
- [README.md:1-170](file://README.md#L1-L170)
- [START_HERE.md:1-150](file://START_HERE.md#L1-L150)

## Project Structure
The system is organized into three layers:
- Raw Sources: Immutable source documents (articles, papers, data, assets)
- Wiki: LLM-generated markdown pages (entities, concepts, sources, analysis)
- Schema: AGENTS.md, which instructs the LLM on structure and workflows

```mermaid
graph TB
A["PrattChatt Root"] --> B["raw/"]
A --> C["wiki/"]
A --> D["AGENTS.md"]
B --> B1["articles/"]
B --> B2["papers/"]
B --> B3["data/"]
B --> B4["assets/"]
C --> C1["index.md"]
C --> C2["log.md"]
C --> C3["entities/"]
C --> C4["concepts/"]
C --> C5["sources/"]
C --> C6["analysis/"]
```

**Diagram sources**
- [README.md:62-89](file://README.md#L62-L89)

**Section sources**
- [README.md:62-89](file://README.md#L62-L89)
- [START_HERE.md:15-40](file://START_HERE.md#L15-L40)

## Core Components
- CLI Tool (llm_wiki.py): Provides commands to add sources, generate prompts for ingestion and querying, view statistics, and prepare lint checks
- AGENTS.md: The schema that defines structure, conventions, and workflows for the wiki
- Wiki Folders: Entities, Concepts, Sources, Analysis, Index, and Log

Key capabilities:
- Add sources to raw/ with type classification
- Generate ingest prompts for the LLM
- Generate query prompts for the LLM
- Show statistics across wiki categories
- Generate lint prompts for periodic maintenance

**Section sources**
- [llm_wiki.py:19-206](file://llm_wiki.py#L19-L206)
- [AGENTS.md:1-199](file://AGENTS.md#L1-L199)
- [README.md:117-134](file://README.md#L117-L134)

## Architecture Overview
The system follows a three-layer architecture:
- Raw Sources: Immutable inputs for the LLM to read
- Wiki: LLM-owned layer that creates and updates pages
- Schema: AGENTS.md defines how the LLM should behave

```mermaid
graph TB
subgraph "Raw Layer"
RS["raw/ (articles/, papers/, data/, assets/)"]
end
subgraph "Wiki Layer"
WI["wiki/ (index.md, log.md, entities/, concepts/, sources/, analysis/)"]
end
subgraph "Schema Layer"
SC["AGENTS.md"]
end
RS --> SC
SC --> WI
```

**Diagram sources**
- [README.md:82-89](file://README.md#L82-L89)
- [AGENTS.md:9-27](file://AGENTS.md#L9-L27)

**Section sources**
- [README.md:82-89](file://README.md#L82-L89)
- [AGENTS.md:9-27](file://AGENTS.md#L9-L27)

## Detailed Component Analysis

### CLI Tool (llm_wiki.py)
The CLI provides five primary commands:
- add: Adds a source to raw/ with a type (article, paper, data, asset)
- ingest: Generates an ingest prompt for the LLM
- query: Generates a query prompt for the LLM
- stats: Prints statistics about raw sources and wiki pages
- lint: Generates a lint prompt for maintenance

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
- [llm_wiki.py:19-206](file://llm_wiki.py#L19-L206)

Operational flow for add:
```mermaid
flowchart TD
Start(["User runs add"]) --> Validate["Validate source path"]
Validate --> Exists{"Exists?"}
Exists --> |No| Error["Print error and exit"]
Exists --> |Yes| TargetDir["Create target dir raw/{type}s"]
TargetDir --> Copy["Copy file to raw/{type}s/<name>"]
Copy --> Success["Print success and next steps"]
```

**Diagram sources**
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)

Operational flow for ingest:
```mermaid
flowchart TD
Start(["User runs ingest"]) --> PrintPrompt["Print ingest prompt"]
PrintPrompt --> CopyToAgent["Copy prompt to LLM agent"]
CopyToAgent --> LLM["LLM reads raw/<source>"]
LLM --> CreatePages["Create/update pages in sources/, entities/, concepts/"]
CreatePages --> UpdateIndex["Update wiki/index.md"]
UpdateIndex --> LogEntry["Append to wiki/log.md"]
LogEntry --> Done(["Done"])
```

**Diagram sources**
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [AGENTS.md:89-103](file://AGENTS.md#L89-L103)

Sequence for querying:
```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "llm_wiki.py"
participant Agent as "LLM Agent"
participant Wiki as "wiki/"
User->>CLI : query "question"
CLI->>User : Print query prompt
User->>Agent : Paste prompt
Agent->>Wiki : Read index.md and relevant pages
Agent->>Agent : Synthesize answer with citations
Agent->>Wiki : Optionally create analysis page
Agent->>Wiki : Append log entry
Agent-->>User : Answer with citations
```

**Diagram sources**
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [AGENTS.md:105-114](file://AGENTS.md#L105-L114)

**Section sources**
- [llm_wiki.py:19-206](file://llm_wiki.py#L19-L206)
- [AGENTS.md:87-131](file://AGENTS.md#L87-L131)

### Schema (AGENTS.md)
AGENTS.md defines:
- Three-layer architecture and ownership model
- Page format and conventions (wikilinks, related sections, sources)
- Workflows: Ingest, Query, and Lint
- Index and Log formats
- Tips for the LLM and evolution of the schema

```mermaid
flowchart TD
A["Ingest Workflow"] --> B["Read source"]
B --> C["Discuss takeaways"]
C --> D["Create source summary"]
D --> E["Update index"]
E --> F["Update entities/concepts"]
F --> G["Note contradictions"]
G --> H["Update synthesis"]
H --> I["Log operation"]
```

**Diagram sources**
- [AGENTS.md:89-103](file://AGENTS.md#L89-L103)

**Section sources**
- [AGENTS.md:1-199](file://AGENTS.md#L1-L199)

### Example Workflow (EXAMPLE_WORKFLOW.md)
This guide demonstrates a complete workflow:
- Adding a first source
- Generating and copying the ingest prompt
- Observing the creation of multiple wiki pages
- Iterating with more sources
- Querying the wiki
- Performing periodic lint checks

```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "llm_wiki.py"
participant Agent as "LLM Agent"
participant Wiki as "wiki/"
User->>CLI : add "attention-mechanisms-explained.md"
User->>CLI : ingest "attention-mechanisms-explained.md"
CLI-->>User : Print ingest prompt
User->>Agent : Paste prompt
Agent->>Wiki : Create/update pages
Agent->>Wiki : Update index and log
User->>CLI : query "How has attention mechanism design evolved?"
CLI-->>User : Print query prompt
User->>Agent : Paste prompt
Agent->>Wiki : Synthesize answer and possibly create analysis
Agent->>Wiki : Append log entry
```

**Diagram sources**
- [EXAMPLE_WORKFLOW.md:7-101](file://EXAMPLE_WORKFLOW.md#L7-L101)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)

**Section sources**
- [EXAMPLE_WORKFLOW.md:1-186](file://EXAMPLE_WORKFLOW.md#L1-L186)

### Quick Reference (QUICK_REFERENCE.md)
Provides a concise overview of:
- Directory structure
- CLI commands
- Workflows
- Wiki structure
- Using with LLM agents
- Page format
- Key principles and tips

**Section sources**
- [QUICK_REFERENCE.md:1-103](file://QUICK_REFERENCE.md#L1-L103)

## Dependency Analysis
High-level dependencies:
- llm_wiki.py depends on AGENTS.md for schema-driven prompts
- Wiki index and log are updated by ingestion and query operations
- LLM agent consumes prompts generated by llm_wiki.py

```mermaid
graph LR
CLI["llm_wiki.py"] --> AG["AGENTS.md"]
CLI --> RAW["raw/"]
CLI --> WIKI["wiki/"]
AG --> WIKI
WIKI --> LOG["wiki/log.md"]
WIKI --> IDX["wiki/index.md"]
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:1-27](file://AGENTS.md#L1-L27)

**Section sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:1-27](file://AGENTS.md#L1-L27)

## Performance Considerations
- Start small: Ingest 2–3 sources to observe the pattern before scaling
- Stay involved: Review summaries and guide emphasis during ingestion
- Use Obsidian Web Clipper: Quickly convert web articles to markdown
- Download images locally: Enables direct LLM reference
- Version control: Commit regularly; the wiki is a git repository
- Evolve the schema: Update AGENTS.md as you discover what works

**Section sources**
- [README.md:152-159](file://README.md#L152-L159)
- [START_HERE.md:128-134](file://START_HERE.md#L128-L134)

## Troubleshooting Guide
Common beginner issues and resolutions:
- File not found when adding sources
  - Ensure the source path exists and is accessible
  - Verify the target raw/{type}s directory is created
- LLM agent not following instructions
  - Confirm AGENTS.md is pasted into the agent’s system prompt or available as context
  - For Claude Code, ensure AGENTS.md is present at the project root
- Missing index or log files
  - These are created automatically during ingestion and querying
  - Check that the LLM successfully appended entries to wiki/log.md
- Orphan pages or broken links
  - Run a lint check to identify orphan pages and missing cross-references
  - Strengthen links using wikilinks and review the index

**Section sources**
- [llm_wiki.py:35-37](file://llm_wiki.py#L35-L37)
- [README.md:101-116](file://README.md#L101-L116)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

## Conclusion
You now have the foundational concepts and practical steps to start building a persistent, compounding knowledge base with the PrattChatt LLM Wiki system. By combining human curation with LLM-driven maintenance, you can scale your learning and insights over time. Begin with a small set of sources, follow the ingestion and querying workflows, and periodically run maintenance checks to keep the wiki healthy and interconnected.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Prerequisites
- Basic command-line usage
- Access to an LLM agent (Claude, ChatGPT, etc.)
- Familiarity with markdown and wikilinks
- Optional: Obsidian for visualization

**Section sources**
- [README.md:101-116](file://README.md#L101-L116)
- [START_HERE.md:103-114](file://START_HERE.md#L103-L114)

### Step-by-Step Setup
1. Set up your LLM agent
   - For Claude Code: ensure AGENTS.md is present at the project root
   - For other agents: paste AGENTS.md content into the system prompt
2. Add your first source
   - Use the CLI to add a document to raw/ with the appropriate type
   - Alternatively, place files directly into raw/articles/, raw/papers/, raw/data/, or raw/assets/
3. Ingest the source
   - Generate an ingest prompt with the CLI
   - Copy the prompt to your LLM agent and let it create/update pages
4. Query the wiki
   - Generate a query prompt with the CLI
   - Ask questions and review synthesized answers with citations
5. Maintain the wiki
   - Periodically run a lint check to identify contradictions, orphans, and missing cross-references

**Section sources**
- [README.md:13-59](file://README.md#L13-L59)
- [llm_wiki.py:149-202](file://llm_wiki.py#L149-L202)
- [AGENTS.md:87-131](file://AGENTS.md#L87-L131)

### Practical Examples
- Adding a source
  - Use the add command with a type (article, paper, data, asset)
- Ingesting content
  - Generate an ingest prompt and follow the LLM’s workflow
- Querying the wiki
  - Generate a query prompt and ask targeted questions
- Running maintenance checks
  - Generate a lint prompt and address contradictions and missing links

**Section sources**
- [README.md:20-59](file://README.md#L20-L59)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [llm_wiki.py:102-123](file://llm_wiki.py#L102-L123)