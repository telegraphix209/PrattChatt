# Example Workflow: Using Your LLM Wiki

This guide walks you through a complete workflow example.

## Scenario: Building a Knowledge Base about Machine Learning

### Step 1: Add Your First Source

Let's say you found an interesting article about attention mechanisms. Save it as markdown in the raw directory:

```bash
# If you have a PDF or web article, convert it to markdown first
# Then add it using the CLI:
python3 llm_wiki.py add attention-mechanisms-explained.md --type article
```

Or manually:
```bash
# Just copy it to the raw directory
cp ~/Downloads/attention-article.md raw/articles/
```

### Step 2: Ingest the Source

Generate the ingest prompt:

```bash
python3 llm_wiki.py ingest "attention-mechanisms-explained.md"
```

This outputs a prompt like:

```
Please ingest this source following the LLM Wiki workflow:

**Source:** attention-mechanisms-explained.md

Workflow:
1. Read the source from raw/
2. Identify key takeaways and discuss them with me
3. Create a summary page in wiki/sources/
4. Update wiki/index.md with the new page
5. Create/update entity pages in wiki/entities/
6. Create/update concept pages in wiki/concepts/
7. Note any contradictions with existing knowledge
8. Update synthesis/analysis pages if needed
9. Append an entry to wiki/log.md
```

**Copy this prompt to your LLM agent** (Claude, GPT-4, etc.)

The LLM will create multiple wiki pages:
- `wiki/sources/attention-mechanisms-explained.md` - Summary of the article
- `wiki/entities/attention-mechanism.md` - Entity page
- `wiki/concepts/self-attention.md` - Concept page
- `wiki/concepts/transformer-architecture.md` - Concept page
- Updates to `wiki/index.md`
- Entry in `wiki/log.md`

### Step 3: Review and Guide

The LLM might say:

> "I've read the article. Key takeaways:
> 1. Attention mechanisms allow models to focus on relevant parts of input
> 2. Self-attention computes relationships between all positions
> 3. Multi-head attention captures different types of relationships
> 
> Should I proceed with creating the wiki pages?"

You respond:
> "Yes, proceed. Also emphasize the comparison between single-head and multi-head attention."

### Step 4: Add More Sources

Repeat with more sources:

```bash
python3 llm_wiki.py add transformer-paper.md --type paper
python3 llm_wiki.py ingest "transformer-paper.md"
```

Now when the LLM ingests the second source, it will:
- Update EXISTING entity and concept pages
- Note any contradictions or new insights
- Strengthen cross-references

### Step 5: Query the Wiki

After ingesting 3-5 sources, try querying:

```bash
python3 llm_wiki.py query "How has attention mechanism design evolved?"
```

The LLM will:
1. Read `wiki/index.md` to find relevant pages
2. Read the relevant wiki pages
3. Synthesize an answer with citations
4. Optionally create a new analysis page: `wiki/analysis/evolution-of-attention.md`

### Step 6: Periodic Maintenance

Once a week (or after every 10 sources), run a lint check:

```bash
python3 llm_wiki.py lint
```

The LLM will check for:
- Contradictions between pages
- Orphan pages with no links
- Missing cross-references
- Stale information
- Gaps in knowledge

### Example Session

Here's what a real session might look like:

```
You: [Paste AGENTS.md context]
     "I want to build an ML research wiki. I have 3 papers to start with."

LLM: "Great! I'll help you set up the wiki and ingest your sources.
      Let's start with the first paper..."

You: [Add paper to raw/papers/]
     "Please ingest 'attention-is-all-you-need.pdf'"

LLM: [Reads paper, creates summary, discusses key points]
     "I've identified these key concepts:
      - Multi-head attention
      - Positional encoding  
      - Encoder-decoder architecture
      
      I'll create wiki pages for each. Should I proceed?"

You: "Yes, and also create a page for 'transformer' as an entity"

LLM: [Creates 5-7 wiki pages, updates index and log]
     "Done! I created:
      - wiki/sources/attention-is-all-you-need.md
      - wiki/concepts/multi-head-attention.md
      - wiki/concepts/positional-encoding.md
      - wiki/entities/transformer.md
      - Updated wiki/index.md and wiki/log.md"

You: "Great! Now let me add another source..."
```

## Tips for Success

1. **Stay involved in ingestion** - Don't just batch process. Review summaries and guide emphasis.

2. **Ask for specific outputs** - "Create a comparison table of attention mechanisms"

3. **File good answers** - When the LLM gives a great analysis, say "Save this as a wiki page"

4. **Use wikilinks** - The LLM should use `[[Page Name]]` syntax for easy navigation

5. **Check the graph** - If using Obsidian, view the graph to see connections emerge

6. **Evolve the schema** - Update AGENTS.md as you discover what works

## Common Commands

```bash
# Quick reference
python3 llm_wiki.py add file.md --type article    # Add source
python3 llm_wiki.py ingest "file.md"              # Get ingest prompt
python3 llm_wiki.py query "question"              # Get query prompt
python3 llm_wiki.py stats                         # View statistics
python3 llm_wiki.py lint                          # Get lint prompt
```

## Next Steps

1. Add your first source
2. Ingest it with your LLM agent
3. Watch the wiki grow
4. Query it for insights
5. Maintain it regularly

Happy knowledge building! 🚀
