# LLM Wiki - Personal Knowledge Base

A pattern for building personal knowledge bases using LLMs, based on [Andrej Karpathy's idea file](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

## What is this?

Instead of traditional RAG (Retrieval-Augmented Generation) where the LLM rediscovers knowledge from scratch on every query, this system incrementally builds and maintains a **persistent wiki** — a structured, interlinked collection of markdown files that compounds over time.

**The key difference:** Knowledge is compiled once and kept current, not re-derived on every query.

## Quick Start

### Option 1: Web UI (Recommended)

```bash
# Install dependencies
pip install -r requirements.txt

# Start the web server
python app.py

# Open your browser to:
# http://localhost:5000
```

The web UI provides:
- 📊 Dashboard with statistics and quick actions
- 📁 Source management with drag-and-drop upload
- 📖 Wiki browser with rendered markdown
- ❓ Query interface for generating LLM prompts
- 🔍 Lint check for wiki health monitoring

### Option 2: Command Line Interface

Copy the contents of [`AGENTS.md`](AGENTS.md) to your LLM agent's context. This is the schema that tells the LLM how to maintain the wiki.

**For Claude Code:** The agent will automatically read `AGENTS.md` (or `CLAUDE.md`)
**For other agents:** Paste the schema file content into your agent's system prompt

### 2. Add your first source

```bash
# Using the CLI tool
python llm_wiki.py add my-article.pdf --type article

# Or manually: just drop files into raw/
cp ~/Downloads/interesting-paper.pdf raw/papers/
```

### 3. Ingest the source

```bash
# Generate the ingest prompt
python llm_wiki.py ingest "my-article.pdf"
```

Then copy the generated prompt to your LLM agent. The LLM will:
- Read the source
- Create a summary in `wiki/sources/`
- Update entity and concept pages
- Update the index
- Log the ingestion

### 4. Query the wiki

```bash
# Generate a query prompt
python llm_wiki.py query "What are the key findings about transformer architectures?"
```

The LLM will search the wiki, synthesize an answer, and optionally save valuable insights as new wiki pages.

### 5. Maintain the wiki

```bash
# Periodically run a lint check
python llm_wiki.py lint
```

The LLM will health-check the wiki for contradictions, orphan pages, and missing cross-references.

## Architecture

```
PrattChatt/
├── AGENTS.md           # Schema file (LLM instructions)
├── llm_wiki.py         # CLI tool
├── raw/                # Immutable source documents
│   ├── articles/
│   ├── papers/
│   ├── data/
│   └── assets/
└── wiki/               # LLM-maintained knowledge base
    ├── index.md        # Content catalog
    ├── log.md          # Chronological activity log
    ├── entities/       # Entity pages (people, orgs, places)
    ├── concepts/       # Concept pages (ideas, methods)
    ├── sources/        # Source summaries
    └── analysis/       # Synthesis and deep-dives
```

### Three Layers

1. **Raw Sources** (`raw/`) - Your curated collection of source documents. **Immutable** - the LLM reads but never modifies.

2. **The Wiki** (`wiki/`) - LLM-generated markdown files. The LLM owns this layer entirely - creating, updating, and maintaining all pages.

3. **The Schema** (`AGENTS.md`) - Instructions for the LLM on how to structure and maintain the wiki. Co-evolved over time.

## Workflows

### Ingest
Drop a source → LLM reads it → Updates 10-15 wiki pages → Knowledge compounds

### Query  
Ask a question → LLM searches wiki → Synthesizes answer with citations → Files valuable insights back into wiki

### Lint
Periodic health check → Find contradictions → Fix orphan pages → Strengthen cross-references

## Using with Different LLM Agents

### Claude Code (Anthropic)
Claude Code automatically reads `AGENTS.md` or `CLAUDE.md` from your project root. Just start chatting!

### OpenAI Codex
Rename `AGENTS.md` to `AGENTS.md` or paste its contents into your Codex session.

### Cursor / OpenCode / Other Agents
Paste the contents of `AGENTS.md` into your agent's system prompt or project instructions.

### Manual Usage (Any LLM)
1. Open your LLM chat
2. Paste the contents of `AGENTS.md` as context
3. Tell it: "I have an LLM Wiki. Please help me ingest/query/maintain it following the schema."

## CLI Tool

```bash
# Add a source document
python llm_wiki.py add document.pdf --type paper

# Prepare ingest prompt
python llm_wiki.py ingest "document.pdf"

# Query the wiki
python llm_wiki.py query "What does the wiki say about X?"

# Show statistics
python llm_wiki.py stats

# Prepare lint check
python llm_wiki.py lint
```

## Why This Works

The tedious part of maintaining a knowledge base isn't the reading or thinking — it's the **bookkeeping**: summarizing, cross-referencing, filing, updating links, tracking contradictions. LLMs excel at this grunt work.

**You do:** Sourcing, exploration, asking the right questions  
**LLM does:** Summarizing, cross-referencing, filing, maintenance

## Integration with Obsidian (Optional)

This system works great with Obsidian:

1. Point Obsidian to the `wiki/` directory
2. Use Obsidian's graph view to visualize connections
3. Enable wikilinks for easy navigation
4. Use plugins like Dataview for dynamic queries

## Tips

- **Start small:** Ingest 2-3 sources to see the pattern emerge
- **Stay involved:** Review the LLM's summaries and guide what to emphasize
- **Use Obsidian Web Clipper:** Quickly convert web articles to markdown
- **Download images locally:** So the LLM can reference them directly
- **Version control:** The wiki is just a git repo - commit regularly
- **Evolve the schema:** Update `AGENTS.md` as you discover what works

## Learn More

- [Karpathy's Original Gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [Karpathy's Viral Tweet](https://x.com/karpathy/status/...)
- [Complete Guide to LLM Wiki](https://antigravity.codes/blog/karpathy-llm-wiki-idea-file)

## License

This is a pattern/idea file - use it freely for your own projects.
