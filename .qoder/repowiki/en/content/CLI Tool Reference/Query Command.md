# Query Command

<cite>
**Referenced Files in This Document**
- [llm_wiki.py](file://llm_wiki.py)
- [README.md](file://README.md)
- [AGENTS.md](file://AGENTS.md)
- [EXAMPLE_WORKFLOW.md](file://EXAMPLE_WORKFLOW.md)
- [START_HERE.md](file://START_HERE.md)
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
This document explains the “query” command that generates intelligent search prompts for the wiki. It covers the command syntax, the standardized query prompt format, how the prompt instructs an LLM agent to search wiki/index.md, read relevant pages, synthesize answers with citations, and optionally create new analysis pages. It also provides examples of effective question phrasing, prompt variations for different question types, integration tips with LLM agents, interpretation guidance for the generated prompts, optimization strategies, and follow-up query practices.

## Project Structure
The query command is implemented in a CLI tool that orchestrates the wiki workflows. The key files are:
- CLI entrypoint and command routing
- Schema that defines the wiki structure and workflows
- Wiki index and log files that the LLM uses during queries
- Supporting documentation that demonstrates usage and workflows

```mermaid
graph TB
CLI["llm_wiki.py<br/>CLI entrypoint and commands"] --> Schema["AGENTS.md<br/>Schema and workflows"]
CLI --> Index["wiki/index.md<br/>Content catalog"]
CLI --> Log["wiki/log.md<br/>Activity log"]
Docs["README.md<br/>Usage and examples"] --> CLI
Docs2["EXAMPLE_WORKFLOW.md<br/>Workflow examples"] --> CLI
Docs3["START_HERE.md<br/>Quick start and usage"] --> CLI
```

**Diagram sources**
- [llm_wiki.py:149-206](file://llm_wiki.py#L149-L206)
- [AGENTS.md:87-120](file://AGENTS.md#L87-L120)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)
- [README.md:44-51](file://README.md#L44-L51)
- [EXAMPLE_WORKFLOW.md:88-101](file://EXAMPLE_WORKFLOW.md#L88-L101)
- [START_HERE.md:71-74](file://START_HERE.md#L71-L74)

**Section sources**
- [llm_wiki.py:149-206](file://llm_wiki.py#L149-L206)
- [README.md:44-51](file://README.md#L44-L51)
- [EXAMPLE_WORKFLOW.md:88-101](file://EXAMPLE_WORKFLOW.md#L88-L101)
- [START_HERE.md:71-74](file://START_HERE.md#L71-L74)

## Core Components
- CLI tool with subcommands: add, ingest, query, stats, lint
- Query command handler that prints a standardized prompt
- Schema that defines the wiki structure and the query workflow
- Wiki index and log files that the LLM references during queries

Key responsibilities:
- Parse the “query” command and extract the question
- Print a structured prompt that instructs the LLM to search the index, read relevant pages, synthesize answers with citations, and optionally create new analysis pages
- Reference the schema for consistent behavior across agents

**Section sources**
- [llm_wiki.py:176-195](file://llm_wiki.py#L176-L195)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [AGENTS.md:105-120](file://AGENTS.md#L105-L120)

## Architecture Overview
The query workflow is a two-stage process:
1. Prompt generation: The CLI prints a standardized prompt that encodes the query workflow.
2. Agent execution: An LLM agent executes the prompt against the wiki, using wiki/index.md as the catalog, reading relevant pages, synthesizing answers with citations, and optionally creating new analysis pages.

```mermaid
sequenceDiagram
participant User as "User"
participant CLI as "llm_wiki.py"
participant Agent as "LLM Agent"
participant Index as "wiki/index.md"
participant Pages as "Wiki Pages"
participant Log as "wiki/log.md"
User->>CLI : "python llm_wiki.py query \"<question>\""
CLI->>Agent : "Print standardized query prompt"
Agent->>Index : "Read index to find relevant pages"
Agent->>Pages : "Read relevant wiki pages"
Agent->>Agent : "Synthesize answer with citations"
Agent->>Pages : "Optionally create new analysis page"
Agent->>Log : "Append query entry"
Agent-->>User : "Answer with citations"
```

**Diagram sources**
- [llm_wiki.py:176-195](file://llm_wiki.py#L176-L195)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [AGENTS.md:105-120](file://AGENTS.md#L105-L120)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

## Detailed Component Analysis

### Query Command Implementation
The query command is implemented as a subparser that accepts a single positional argument for the question. On invocation, it prints a standardized prompt that:
- Identifies the question
- Specifies the workflow steps: read the index, read relevant pages, synthesize with citations, optionally create new analysis pages, and log the query
- Encourages the agent to indicate whether new pages were created

```mermaid
flowchart TD
Start(["User runs 'query'"]) --> Parse["Parse question argument"]
Parse --> PrintPrompt["Print standardized query prompt"]
PrintPrompt --> Agent["User copies prompt to LLM agent"]
Agent --> Execute["Agent executes workflow against wiki"]
Execute --> End(["User receives answer with citations"])
```

**Diagram sources**
- [llm_wiki.py:176-195](file://llm_wiki.py#L176-L195)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)

**Section sources**
- [llm_wiki.py:176-195](file://llm_wiki.py#L176-L195)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)

### Standardized Query Prompt Format
The prompt printed by the CLI follows a consistent structure:
- Header identifying the question
- Workflow steps:
  - Read wiki/index.md to find relevant pages
  - Read the relevant wiki pages
  - Synthesize an answer with citations
  - If valuable new insight emerges, save it as a new page in wiki/analysis/
  - Log the query in wiki/log.md
- Request to indicate whether new pages were created

This format ensures the LLM agent interprets the task consistently and performs the expected actions.

**Section sources**
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [AGENTS.md:105-120](file://AGENTS.md#L105-L120)

### Integration with LLM Agents
To integrate the query prompt with an LLM agent:
- Copy the printed prompt into your agent’s chat
- Ensure the agent has access to the schema (AGENTS.md) so it understands the wiki structure and workflows
- Confirm that the agent can read wiki/index.md and write to wiki/analysis/ and wiki/log.md as needed
- For agents that auto-read project files, ensure AGENTS.md is present at the project root

Documentation references:
- Using the CLI to generate prompts and integrate with agents
- Recommended agent setups and context injection

**Section sources**
- [README.md:13-19](file://README.md#L13-L19)
- [README.md:101-116](file://README.md#L101-L116)
- [START_HERE.md:103-115](file://START_HERE.md#L103-L115)

### Interpreting Generated Prompts
When you receive a prompt from the CLI:
- Treat it as a precise instruction set for the agent
- The agent should:
  - Locate relevant pages by scanning wiki/index.md
  - Load those pages and synthesize a response with citations
  - Decide whether to create a new analysis page based on the depth and value of insights
  - Record the query in wiki/log.md
- If the agent reports creating new pages, confirm the creation and review the content

**Section sources**
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [AGENTS.md:105-120](file://AGENTS.md#L105-L120)

### Effective Question Phrasing and Variations
Effective questions tend to:
- Be specific and scoped to a domain or concept
- Request synthesis across multiple pages
- Ask comparative or evaluative questions that surface insights
- Invite structured outputs (tables, diagrams, or canvases) when helpful

Example patterns:
- Comparative: “Compare the attention mechanisms described in X and Y.”
- Evaluative: “Which approach to transformer architectures is most promising and why?”
- Synthesis: “Summarize the evolution of attention mechanisms across the wiki.”

These patterns align with the schema’s query workflow and encourage the agent to cite sources and create new analysis pages when valuable insights arise.

**Section sources**
- [AGENTS.md:115-120](file://AGENTS.md#L115-L120)
- [EXAMPLE_WORKFLOW.md:88-101](file://EXAMPLE_WORKFLOW.md#L88-L101)

### Follow-Up Queries and Knowledge Building
Follow-up queries:
- Build on prior knowledge by referencing earlier analysis pages
- Ask for deeper dives or comparisons that expand on previous synthesis
- Request updates to existing pages when new sources are ingested

The schema’s query workflow supports iterative knowledge building by encouraging synthesis and new page creation when insights are valuable.

**Section sources**
- [AGENTS.md:105-120](file://AGENTS.md#L105-L120)
- [EXAMPLE_WORKFLOW.md:88-101](file://EXAMPLE_WORKFLOW.md#L88-L101)

## Dependency Analysis
The query command depends on:
- CLI argument parsing and routing
- The schema for consistent behavior
- Wiki index and log for agent reference

```mermaid
graph TB
QueryCmd["query command<br/>llm_wiki.py:176-195"] --> Prompt["Standardized prompt<br/>llm_wiki.py:56-76"]
Prompt --> Schema["Schema and workflows<br/>AGENTS.md:105-120"]
Prompt --> Index["wiki/index.md"]
Prompt --> Log["wiki/log.md"]
```

**Diagram sources**
- [llm_wiki.py:176-195](file://llm_wiki.py#L176-L195)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [AGENTS.md:105-120](file://AGENTS.md#L105-L120)
- [wiki/index.md:1-14](file://wiki/index.md#L1-L14)
- [wiki/log.md:1-4](file://wiki/log.md#L1-L4)

**Section sources**
- [llm_wiki.py:176-195](file://llm_wiki.py#L176-L195)
- [llm_wiki.py:56-76](file://llm_wiki.py#L56-L76)
- [AGENTS.md:105-120](file://AGENTS.md#L105-L120)

## Performance Considerations
- Keep questions focused to reduce unnecessary page reads
- Prefer comparative or evaluative questions to trigger synthesis and potential new analysis pages
- Use structured outputs when beneficial to improve clarity and reuse
- Periodically run lint checks to keep the index and cross-references healthy

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- No relevant pages found: Reframe the question to be more specific or include broader concepts
- Overly broad answers: Ask for structured outputs or request a comparison/table
- Missing citations: Remind the agent to cite sources and update the index accordingly
- New analysis pages not created: Ask the agent to explicitly create a new page if the insight is valuable

**Section sources**
- [AGENTS.md:105-120](file://AGENTS.md#L105-L120)
- [EXAMPLE_WORKFLOW.md:88-101](file://EXAMPLE_WORKFLOW.md#L88-L101)

## Conclusion
The “query” command provides a standardized, repeatable way to generate prompts that instruct an LLM agent to search the wiki, synthesize answers with citations, and create new analysis pages when valuable insights emerge. By following the prompt format and integrating with the schema, you can leverage the wiki as a compounding knowledge base that grows richer over time.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Command Syntax and Usage
- Syntax: python llm_wiki.py query "<question>"
- Typical usage: After ingesting several sources, run the query command to synthesize insights and optionally create new analysis pages

**Section sources**
- [README.md:44-51](file://README.md#L44-L51)
- [START_HERE.md:71-74](file://START_HERE.md#L71-L74)

### Schema References for Query Workflow
- Query workflow steps and output expectations
- Index and log formats for agent reference

**Section sources**
- [AGENTS.md:105-120](file://AGENTS.md#L105-L120)
- [AGENTS.md:133-177](file://AGENTS.md#L133-L177)