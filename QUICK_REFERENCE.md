# Quick Reference Card

## LLM Wiki - Karpathy Pattern

### Directory Structure
```
raw/     → Source documents (IMMUTABLE - LLM reads only)
wiki/    → Knowledge base (LLM owns and maintains)
AGENTS.md → Schema file (LLM instructions)
```

### CLI Commands
```bash
python3 llm_wiki.py add file.md --type article    # Add source to raw/
python3 llm_wiki.py ingest "file.md"              # Get ingest prompt for LLM
python3 llm_wiki.py query "your question"         # Get query prompt for LLM
python3 llm_wiki.py stats                         # Show wiki statistics
python3 llm_wiki.py lint                          # Get lint check prompt for LLM
```

### Three Workflows

#### 1. INGEST (Add Knowledge)
```
Add source → Generate prompt → LLM reads → Creates/updates 10-15 wiki pages
```

#### 2. QUERY (Extract Knowledge)
```
Ask question → LLM searches wiki → Synthesizes answer → Files insights back
```

#### 3. LINT (Maintain Quality)
```
Health check → Find contradictions → Fix orphans → Strengthen links
```

### Wiki Structure
```
wiki/
├── index.md          # Catalog of all pages
├── log.md            # Activity log
├── entities/         # People, orgs, places, things
├── concepts/         # Ideas, theories, methods
├── sources/          # Source summaries
└── analysis/         # Synthesis, comparisons
```

### Using with LLM Agents

**Claude Code:** Automatically reads AGENTS.md
**Other agents:** Paste AGENTS.md content into system prompt

### Page Format
```markdown
# Title

## Overview
[Brief summary]

## Key Points
- Point 1
- Point 2

## Details
[Full content]

## Related
- [[Related Page]]

## Sources
- [[Source Title]]
```

### Key Principles

✅ **You do:** Source curation, exploration, asking questions  
✅ **LLM does:** Summarizing, cross-referencing, filing, maintenance  
✅ **Wiki compounds:** Gets richer with every source and query  
❌ **Not RAG:** Knowledge isn't rediscovered on every query  

### Pro Tips

1. Stay involved during ingestion - guide the LLM
2. Review summaries before they're filed
3. Save good analyses as wiki pages
4. Run lint checks regularly
5. Use Obsidian for visualization (optional)
6. Version control everything with git

### Getting Started

1. Add first source: `python3 llm_wiki.py add article.md`
2. Get ingest prompt: `python3 llm_wiki.py ingest "article.md"`
3. Copy prompt to LLM agent
4. Review and guide the LLM's work
5. Repeat with more sources
6. Query the wiki after 3-5 sources

---
Based on Andrej Karpathy's LLM Wiki pattern
https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
