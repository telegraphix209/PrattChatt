# Add Command

<cite>
**Referenced Files in This Document**
- [llm_wiki.py](file://llm_wiki.py)
- [README.md](file://README.md)
- [EXAMPLE_WORKFLOW.md](file://EXAMPLE_WORKFLOW.md)
- [QUICK_REFERENCE.md](file://QUICK_REFERENCE.md)
- [AGENTS.md](file://AGENTS.md)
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
This document explains the add command functionality for adding source documents to the raw/ directory with proper file type categorization. It covers the command syntax, supported source types, target directories, file copying behavior, duplicate detection, error handling, and the post-addition workflow that leads to ingestion by an LLM agent.

## Project Structure
The add command integrates with the overall LLM Wiki project layout:
- raw/: immutable source documents organized by type
- wiki/: LLM-managed knowledge base (not written by add)
- AGENTS.md: schema that instructs the LLM on how to maintain the wiki

```mermaid
graph TB
subgraph "Project Root"
CLI["llm_wiki.py"]
AG["AGENTS.md"]
end
subgraph "Raw Sources"
RAW["raw/"]
ART["raw/articles/"]
PAP["raw/papers/"]
DAT["raw/data/"]
ASS["raw/assets/"]
end
subgraph "Wiki"
WIKI["wiki/"]
IDX["wiki/index.md"]
LOG["wiki/log.md"]
end
CLI --> RAW
CLI --> WIKI
AG --> WIKI
```

**Diagram sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:13-26](file://AGENTS.md#L13-L26)

**Section sources**
- [llm_wiki.py:19-31](file://llm_wiki.py#L19-L31)
- [AGENTS.md:13-26](file://AGENTS.md#L13-L26)

## Core Components
- Command definition: The add subcommand is defined with positional argument source and optional --type/-t with choices article, paper, data, asset.
- Implementation: The add_source method validates the file existence, ensures the target raw/<type>s directory exists, checks for duplicates, and copies the file into place.
- Post-addition guidance: After a successful add, the CLI prints instructions to ingest the newly added source.

Key behaviors:
- Supported types and targets:
  - article → raw/articles/
  - paper → raw/papers/
  - data → raw/data/
  - asset → raw/assets/
- Duplicate detection: If a file with the same name already exists in the target directory, the operation is aborted and a warning is printed.
- Error handling: Non-existent source files produce an error message and the function returns False.

**Section sources**
- [llm_wiki.py:166-170](file://llm_wiki.py#L166-L170)
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)
- [README.md:20-28](file://README.md#L20-L28)
- [QUICK_REFERENCE.md:14](file://QUICK_REFERENCE.md#L14)

## Architecture Overview
The add command participates in a two-layer ingestion pipeline:
- Layer 1 (Raw): immutable sources stored under raw/<type>/ directories.
- Layer 2 (Wiki): LLM-managed markdown pages under wiki/.

```mermaid
sequenceDiagram
participant U as "User"
participant CLI as "llm_wiki.py"
participant FS as "Filesystem"
participant LLM as "LLM Agent"
U->>CLI : "add <source_path> [--type TYPE]"
CLI->>FS : "Validate source exists"
FS-->>CLI : "Exists or Not Found"
CLI->>FS : "Ensure target raw/<type>s/ exists"
CLI->>FS : "Check for duplicate filename"
FS-->>CLI : "Duplicate or Available"
CLI->>FS : "Copy source to raw/<type>s/<filename>"
FS-->>CLI : "Success or Failure"
CLI-->>U : "Status and next-step guidance"
U->>CLI : "ingest \"<filename>\""
CLI-->>U : "Prompt to send to LLM"
U->>LLM : "Execute ingestion"
LLM->>FS : "Write wiki pages under wiki/"
```

**Diagram sources**
- [llm_wiki.py:166-170](file://llm_wiki.py#L166-L170)
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)

## Detailed Component Analysis

### Command Syntax and Parsing
- Syntax: python llm_wiki.py add <source> [--type TYPE]
- Positional argument: source (path to the file to add)
- Optional argument: --type or -t with allowed values article, paper, data, asset
- Defaults to article if not specified

Behavior:
- The parser enforces allowed choices for --type.
- The add command delegates to add_source(source, type).

**Section sources**
- [llm_wiki.py:166-170](file://llm_wiki.py#L166-L170)
- [llm_wiki.py:186-191](file://llm_wiki.py#L186-L191)

### File Type Categorization and Target Directories
Supported types and their target directories:
- article → raw/articles/
- paper → raw/papers/
- data → raw/data/
- asset → raw/assets/

Implementation details:
- The target directory is constructed as raw/<type>s/.
- The directory is created if it does not exist.
- The file is copied into the target directory with the same filename.

**Section sources**
- [llm_wiki.py:40-41](file://llm_wiki.py#L40-L41)
- [llm_wiki.py:44-50](file://llm_wiki.py#L44-L50)
- [README.md:68-72](file://README.md#L68-L72)

### File Copying Process
- Validation: The source file must exist; otherwise, an error is reported.
- Target preparation: The target directory raw/<type>s/ is created if missing.
- Duplicate check: If a file with the same name already exists in the target directory, the operation is aborted and a warning is printed.
- Copy: On success, the file is copied into raw/<type>s/ and a success message is printed.

Post-addition guidance:
- The CLI prints instructions to ingest the source next.

**Section sources**
- [llm_wiki.py:35-37](file://llm_wiki.py#L35-L37)
- [llm_wiki.py:40-41](file://llm_wiki.py#L40-L41)
- [llm_wiki.py:45-47](file://llm_wiki.py#L45-L47)
- [llm_wiki.py:50-54](file://llm_wiki.py#L50-L54)

### Duplicate Detection
- Duplicate detection compares filenames only.
- If a file with the same basename already exists in raw/<type>s/, the operation fails and returns False.
- The user receives a warning indicating the conflict.

**Section sources**
- [llm_wiki.py:45-47](file://llm_wiki.py#L45-L47)

### Error Handling
Common error scenarios:
- Missing source file: The function reports an error and returns False.
- Duplicate filename: A warning is printed and the function returns False.
- Permission errors: While not explicitly handled in the add_source method, filesystem permission issues during mkdir or copy will surface as exceptions. The CLI does not catch or translate these into user-friendly messages.

Recommendations:
- Ensure the user has write permissions to raw/<type>s/.
- Verify the destination directory is writable.

**Section sources**
- [llm_wiki.py:35-37](file://llm_wiki.py#L35-L37)
- [llm_wiki.py:45-47](file://llm_wiki.py#L45-L47)

### Post-Addition Workflow
After a successful add:
- The CLI prints a message indicating the file was added and suggests the next step.
- The user should run the ingest command to generate a prompt for the LLM agent.
- The ingest prompt instructs the LLM to read the source from raw/, create summaries, update wiki pages, and log the operation.

```mermaid
flowchart TD
Start(["Add Command"]) --> Validate["Validate source exists"]
Validate --> Exists{"Exists?"}
Exists --> |No| Err["Print error and exit"]
Exists --> |Yes| Prep["Ensure target raw/<type>s/ exists"]
Prep --> DupCheck["Check for duplicate filename"]
DupCheck --> Dup{"Duplicate?"}
Dup --> |Yes| Warn["Print warning and exit"]
Dup --> |No| Copy["Copy file to raw/<type>s/"]
Copy --> Done(["Success"])
Done --> Next["Print next-step guidance"]
Next --> Ingest["Run ingest command"]
```

**Diagram sources**
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)

**Section sources**
- [llm_wiki.py:52-53](file://llm_wiki.py#L52-L53)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)

## Dependency Analysis
The add command depends on:
- argparse for CLI parsing
- pathlib.Path for path manipulation
- shutil for file copying
- os and sys for environment and process control

```mermaid
graph LR
Parser["argparse"] --> CLI["LLMWikiCLI.add_source"]
Pathlib["pathlib.Path"] --> CLI
Shutil["shutil"] --> CLI
OS["os"] --> CLI
SYS["sys"] --> CLI
```

**Diagram sources**
- [llm_wiki.py:12-16](file://llm_wiki.py#L12-L16)
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)

**Section sources**
- [llm_wiki.py:12-16](file://llm_wiki.py#L12-L16)
- [llm_wiki.py:32-54](file://llm_wiki.py#L32-L54)

## Performance Considerations
- The add command performs a single file copy operation. For large files, this may take noticeable time.
- Duplicate detection is O(1) because it only checks for the presence of a file with the same basename.
- Directory creation is performed once per run if the target directory does not exist.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Permission errors
  - Symptom: Operation fails when creating the target directory or copying the file.
  - Resolution: Ensure the user has write permissions to the raw/ directory and the specific raw/<type>s/ subdirectory.
- Invalid file types
  - Symptom: The --type argument is not one of article, paper, data, asset.
  - Resolution: Use one of the supported types. The parser enforces this constraint.
- Existing file conflicts
  - Symptom: A file with the same name already exists in raw/<type>s/.
  - Resolution: Rename the source file or remove the existing file in the target directory.
- Missing source file
  - Symptom: The CLI reports the file was not found.
  - Resolution: Verify the path to the source file and ensure it exists.

Post-addition steps:
- After a successful add, run the ingest command to generate a prompt for the LLM agent.
- The ingest prompt instructs the LLM to read the source and update wiki pages accordingly.

**Section sources**
- [llm_wiki.py:35-37](file://llm_wiki.py#L35-L37)
- [llm_wiki.py:45-47](file://llm_wiki.py#L45-L47)
- [llm_wiki.py:52-53](file://llm_wiki.py#L52-L53)
- [llm_wiki.py:125-146](file://llm_wiki.py#L125-L146)

## Conclusion
The add command provides a simple, robust way to deposit source documents into the appropriate raw/<type>s/ directory with built-in duplicate detection and helpful post-addition guidance. By following the supported types and ensuring proper permissions, users can reliably populate the raw layer and continue with the ingestion workflow to build and maintain the wiki.