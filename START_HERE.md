# 🎉 Your LLM Wiki is Ready!

Based on Andrej Karpathy's viral GitHub Gist, I've built you a complete **LLM-powered personal knowledge base** system.

## What You Have

This is **not** a traditional chatbot. It's something more powerful - a **persistent, compounding knowledge base** that grows smarter over time.

### The Core Innovation

**Traditional RAG:** Upload files → LLM retrieves chunks at query time → Generates answer → Nothing is saved → Rediscovery on every query

**Your LLM Wiki:** Add sources → LLM builds a persistent wiki → Knowledge compounds → Cross-references accumulate → Contradictions flagged → Synthesis improves

## Files Created

```
PrattChatt/
├── AGENTS.md              ← Schema file (instructions for the LLM)
├── llm_wiki.py            ← CLI tool for managing the wiki
├── README.md              ← Full documentation
├── QUICK_REFERENCE.md     ← Quick reference card
├── EXAMPLE_WORKFLOW.md    ← Step-by-step workflow example
├── .gitignore             ← Git ignore rules
│
├── raw/                   ← Drop source documents here (IMMUTABLE)
│   ├── articles/
│   ├── papers/
│   ├── data/
│   └── assets/
│
└── wiki/                  ← LLM-maintained knowledge base
    ├── index.md           ← Catalog of all wiki pages
    ├── log.md             ← Activity log
    ├── .gitignore
    ├── entities/          ← Entity pages (people, orgs, places)
    ├── concepts/          ← Concept pages (ideas, methods)
    ├── sources/           ← Source summaries
    └── analysis/          ← Synthesis and deep-dives
```

## How to Use It

### Quick Start (3 Steps)

#### 1. Add a Source Document
```bash
# Drop any article, paper, or document into raw/
python3 llm_wiki.py add my-article.md --type article
```

#### 2. Generate Ingest Prompt
```bash
python3 llm_wiki.py ingest "my-article.md"
```
This generates a prompt. **Copy it to your LLM agent** (Claude, GPT-4, etc.)

#### 3. Watch the Magic Happen
The LLM will:
- Read the source
- Create a summary in `wiki/sources/`
- Create/update entity pages in `wiki/entities/`
- Create/update concept pages in `wiki/concepts/`
- Update the index and log
- **Touch 10-15 wiki pages from a single source**

### Ongoing Workflows

**📥 INGEST** - Add new sources (repeat step 1-3 above)

**❓ QUERY** - Ask questions:
```bash
python3 llm_wiki.py query "What does the wiki say about X?"
```

**🔍 LINT** - Health check:
```bash
python3 llm_wiki.py lint
```

## The Human-LLM Division of Labor

**YOU do:**
- Curate sources
- Explore the topic
- Ask the right questions
- Guide the LLM's emphasis

**LLM does:**
- Summarize documents
- Cross-reference pages
- File and organize
- Update links
- Track contradictions
- All the tedious bookkeeping

## Why This Works

The hard part of knowledge management isn't reading or thinking - it's the **bookkeeping**: summarizing, filing, linking, updating. LLMs excel at this grunt work.

The result? A wiki that gets **richer with every source and every query**. Knowledge actually compounds.

## Using with Different LLMs

### Claude Code (Recommended)
Just start chatting! Claude automatically reads `AGENTS.md`.

### ChatGPT / GPT-4
1. Open ChatGPT
2. Paste the contents of `AGENTS.md`
3. Say: "I have an LLM Wiki. Help me use it."

### Any Other LLM
Same as above - paste `AGENTS.md` as context and go.

## Optional: Obsidian Integration

For the best experience (as Karpathy does):

1. Install [Obsidian](https://obsidian.md/)
2. Open the `wiki/` folder as an Obsidian vault
3. Enable wikilinks in settings
4. Use Graph View to visualize connections
5. Use Obsidian Web Clipper to save articles

**Karpathy's setup:** "I have the LLM agent open on one side and Obsidian open on the other. The LLM makes edits, and I browse the results in real time."

## Next Steps

1. ✅ **Read** `QUICK_REFERENCE.md` for a one-page overview
2. ✅ **Review** `EXAMPLE_WORKFLOW.md` for a detailed walkthrough
3. ✅ **Add** your first source document to `raw/`
4. ✅ **Ingest** it using your LLM agent
5. ✅ **Watch** your knowledge base grow

## Learn More

- [Karpathy's Original Gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [Complete Guide & Breakdown](https://antigravity.codes/blog/karpathy-llm-wiki-idea-file)

## The Vision

> "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase."
> 
> — Andrej Karpathy

This system transforms how you accumulate knowledge. Instead of scattered documents and ephemeral chat sessions, you get a **living, evolving knowledge base** that reflects everything you've learned.

**Ready to start?** Add your first source and watch the wiki come to life! 🚀
