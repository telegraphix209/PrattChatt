# Stats Command

<cite>
**Referenced Files in This Document**
- [llm_wiki.py](file://llm_wiki.py)
- [README.md](file://README.md)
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

## Introduction
The stats command provides a quick snapshot of your LLM Wiki's current state. It reports the wiki root location, verifies essential schema and file existence, counts raw sources and wiki pages, and breaks down wiki page distribution by category. This information helps you track growth, identify imbalances, and recognize potential structural issues early.

## Project Structure
The stats command operates against a standard LLM Wiki layout with three primary directories:
- Raw sources: immutable source documents stored under raw/ (organized by type)
- Wiki: LLM-maintained markdown pages organized by category
- Schema: AGENTS.md that defines the wiki structure and workflows

```mermaid
graph TB
Root["Repository Root"]
Raw["raw/ (immutable sources)"]
Wiki["wiki/ (wiki pages)"]
Schema["AGENTS.md (schema)"]
Index["wiki/index.md (catalog)"]
Log["wiki/log.md (activity log)"]
Entities["wiki/entities/ (entities)"]
Concepts["wiki/concepts/ (concepts)"]
Sources["wiki/sources/ (sources)"]
Analysis["wiki/analysis/ (synthesis)"]
Root --> Raw
Root --> Wiki
Root --> Schema
Wiki --> Index
Wiki --> Log
Wiki --> Entities
Wiki --> Concepts
Wiki --> Sources
Wiki --> Analysis
```

**Diagram sources**
- [README.md:64-80](file://README.md#L64-L80)
- [AGENTS.md:28-38](file://AGENTS.md#L28-L38)

**Section sources**
- [README.md:62-89](file://README.md#L62-L89)
- [AGENTS.md:11-26](file://AGENTS.md#L11-L26)

## Core Components
The stats command is implemented in the LLMWikiCLI class and consists of two main parts:
- Argument parsing that registers the stats subcommand
- The show_stats() method that computes and prints statistics

Key behaviors:
- Prints the absolute path to the wiki root
- Verifies presence of the schema file and essential wiki files
- Counts raw sources across all subdirectories
- Counts total wiki pages (all markdown files)
- Breaks down wiki pages by category (entities, concepts, sources, analysis)

**Section sources**
- [llm_wiki.py:180-181](file://llm_wiki.py#L180-L181)
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)

## Architecture Overview
The stats command follows a simple, deterministic flow that reads the filesystem and prints computed metrics.

```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "LLMWikiCLI"
participant FS as "Filesystem"
User->>CLI : "python llm_wiki.py stats"
CLI->>FS : Resolve wiki root path
CLI->>FS : Verify schema file existence
CLI->>FS : Verify index and log file existence
CLI->>FS : Count raw sources (recursive)
CLI->>FS : Count wiki pages (recursive)
CLI->>FS : Count pages by category
CLI-->>User : Print statistics summary
```

**Diagram sources**
- [llm_wiki.py:149-201](file://llm_wiki.py#L149-L201)
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)

## Detailed Component Analysis

### Command Registration and Execution
The stats command is registered as a subparser and mapped to the show_stats() method. When invoked, it instantiates the LLMWikiCLI and calls the statistics function.

```mermaid
flowchart TD
Start(["CLI Entry"]) --> ParseArgs["Parse Arguments"]
ParseArgs --> CheckCmd{"Command is 'stats'?"}
CheckCmd --> |Yes| Instantiate["Instantiate LLMWikiCLI"]
Instantiate --> CallStats["Call show_stats()"]
CallStats --> PrintStats["Print Statistics"]
PrintStats --> End(["Exit"])
CheckCmd --> |No| Help["Show Help/Usage"]
Help --> End
```

**Diagram sources**
- [llm_wiki.py:149-201](file://llm_wiki.py#L149-L201)

**Section sources**
- [llm_wiki.py:180-181](file://llm_wiki.py#L180-L181)
- [llm_wiki.py:196-197](file://llm_wiki.py#L196-L197)

### Statistics Computation Logic
The show_stats() method performs four distinct counting operations:

```mermaid
flowchart TD
Start(["show_stats()"]) --> Header["Print Header"]
Header --> Root["Print Wiki Root Path"]
Root --> SchemaCheck["Verify Schema File Exists"]
SchemaCheck --> IndexCheck["Verify Index File Exists"]
IndexCheck --> LogCheck["Verify Log File Exists"]
LogCheck --> RawCount["Count Raw Sources (Recursive)"]
RawCount --> WikiCount["Count Wiki Pages (Recursive)"]
WikiCount --> CategoryCounts["Count Pages By Category"]
CategoryCounts --> Footer["Print Blank Line"]
Footer --> End(["Return"])
```

**Diagram sources**
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)

**Section sources**
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)

### Data Model and Categories
The wiki organizes content into four categories, each represented by a dedicated directory:

```mermaid
erDiagram
WIKI_ROOT {
string raw_sources_count
string wiki_pages_total
}
ENTITIES {
int entity_page_count
}
CONCEPTS {
int concept_page_count
}
SOURCES {
int source_summary_count
}
ANALYSIS {
int analysis_page_count
}
WIKI_ROOT ||--o{ ENTITIES : "entities/"
WIKI_ROOT ||--o{ CONCEPTS : "concepts/"
WIKI_ROOT ||--o{ SOURCES : "sources/"
WIKI_ROOT ||--o{ ANALYSIS : "analysis/"
```

**Diagram sources**
- [AGENTS.md:34-37](file://AGENTS.md#L34-L37)
- [README.md:76-79](file://README.md#L76-L79)

**Section sources**
- [AGENTS.md:28-38](file://AGENTS.md#L28-L38)
- [README.md:76-79](file://README.md#L76-L79)

## Dependency Analysis
The stats command has minimal external dependencies and relies solely on Python standard library modules. Its dependencies are:

```mermaid
graph TB
StatsCmd["stats command"]
ArgParse["argparse"]
OS["os"]
Sys["sys"]
DateTime["datetime"]
PathLib["pathlib.Path"]
FS["Filesystem"]
StatsCmd --> ArgParse
StatsCmd --> OS
StatsCmd --> Sys
StatsCmd --> DateTime
StatsCmd --> PathLib
StatsCmd --> FS
```

**Diagram sources**
- [llm_wiki.py:12-16](file://llm_wiki.py#L12-L16)
- [llm_wiki.py:149-201](file://llm_wiki.py#L149-L201)

**Section sources**
- [llm_wiki.py:12-16](file://llm_wiki.py#L12-L16)
- [llm_wiki.py:149-201](file://llm_wiki.py#L149-L201)

## Performance Considerations
- Filesystem traversal: The stats command performs recursive directory scans for raw sources and wiki pages. On large repositories, this may take noticeable time.
- Memory usage: Statistics are computed and printed immediately; memory footprint remains minimal.
- Optimization opportunities: For very large wikis, consider caching directory sizes or using more efficient counting methods.

## Troubleshooting Guide
Common scenarios and their implications:

### Missing Essential Files
- If the schema file is missing, the stats output will indicate a missing schema. This suggests the repository may be incomplete or improperly configured.
- If index.md or log.md are missing, the wiki may be newly initialized or corrupted.

### Unexpected Counts
- Zero raw sources: Indicates no sources have been added yet. Use the add command to populate raw/.
- Zero wiki pages: Indicates no ingestion has occurred. Use the ingest command to process sources.
- Uneven category distribution: May indicate selective focus areas or incomplete ingestion.

### Interpreting Growth Patterns
- Steady increase in raw sources and wiki pages: Healthy growth trajectory.
- Rapid increase in sources but slow wiki growth: Indicates backlog in ingestion.
- Rapid increase in analysis pages: Suggests active synthesis and querying.

### Identifying Structural Issues
- Very few entities or concepts: May indicate insufficient entity extraction during ingestion.
- Many orphan pages: Pages without cross-references that should be integrated.
- Missing categories: Some directories may be absent if not yet populated.

**Section sources**
- [llm_wiki.py:77-100](file://llm_wiki.py#L77-L100)
- [AGENTS.md:121-131](file://AGENTS.md#L121-L131)

## Conclusion
The stats command provides a concise, reliable way to monitor your LLM Wiki's health and growth. By tracking raw sources, total pages, and category distributions, you can quickly assess whether your knowledge base is growing consistently, identify imbalances, and plan maintenance activities. Use these insights to guide ingestion priorities, ensure balanced coverage across categories, and maintain a healthy wiki ecosystem.