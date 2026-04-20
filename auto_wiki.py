#!/usr/bin/env python3
"""
LLM Wiki Automation Script

This script automates wiki ingestion and queries using a local LLM agent.
It reads AGENTS.md, processes sources, and writes wiki pages automatically.

Usage:
    python3 auto_wiki.py ingest raw/articles/my-article.md
    python3 auto_wiki.py query "What is machine learning?"
    python3 auto_wiki.py lint
    python3 auto_wiki.py stats
"""

import os
import sys
import argparse
from pathlib import Path
from datetime import datetime


class WikiAutomation:
    """Automates LLM Wiki workflows."""
    
    def __init__(self, wiki_root="."):
        self.wiki_root = Path(wiki_root)
        self.agents_md = self.wiki_root / "AGENTS.md"
        self.wiki_dir = self.wiki_root / "wiki"
        self.raw_dir = self.wiki_root / "raw"
        
    def load_schema(self):
        """Load AGENTS.md schema."""
        if not self.agents_md.exists():
            raise FileNotFoundError("AGENTS.md not found")
        return self.agents_md.read_text()
    
    def ingest_source(self, source_path):
        """
        Generate an ingest prompt for a source file.
        
        This creates a comprehensive prompt that can be used with any LLM
        to automatically ingest the source into the wiki.
        """
        full_path = self.wiki_root / source_path
        if not full_path.exists():
            raise FileNotFoundError(f"Source file not found: {full_path}")
        
        source_content = full_path.read_text()
        schema = self.load_schema()
        
        # Build the ingest prompt
        prompt = f"""{schema}

---

## TASK: Ingest New Source

**Source File**: {source_path}

**Source Content**:
```
{source_content}
```

## Instructions

You are "The Librarian" - follow your persona guidelines from the schema above.

Execute the Ingest Workflow:

1. **Read the source** - Understand the content thoroughly
2. **Create source summary** - Write a new page in wiki/sources/
3. **Update wiki/index.md** - Add entries for all new/updated pages
4. **Create/update entity pages** - Write pages in wiki/entities/
5. **Create/update concept pages** - Write pages in wiki/concepts/
6. **Note contradictions** - Flag any conflicts with existing knowledge
7. **Update log.md** - Append an entry for this ingest

## Output Format

Return your response as a series of file operations:

```
=== FILE: wiki/sources/example.md ===
[markdown content here]

=== FILE: wiki/entities/example.md ===
[markdown content here]

=== FILE: wiki/concepts/example.md ===
[markdown content here]

=== UPDATE: wiki/index.md ===
- [[New Page]] - One-line summary

=== LOG ENTRY ===
[Brief description of what was ingested]
```

**IMPORTANT**:
- Follow the Persona guidelines for tone and style
- Use **bolding** for key concepts
- Include citations for every claim
- Create focused, well-structured pages
- Add proper cross-references in ## Related sections
- Use wikilinks: [[Page Name]]
"""
        
        return prompt
    
    def query_wiki(self, question):
        """
        Generate a query prompt to answer questions from the wiki.
        """
        schema = self.load_schema()
        
        # Read wiki index
        index_file = self.wiki_dir / "index.md"
        index_content = ""
        if index_file.exists():
            index_content = index_file.read_text()
        
        # Build the query prompt
        prompt = f"""{schema}

---

## TASK: Answer Question from Wiki

**Question**: {question}

**Current Wiki Index**:
```
{index_content}
```

## Instructions

You are "The Librarian" - follow your persona guidelines from the schema above.

Execute the Query Workflow:

1. **Search the wiki** - Use the index above to identify relevant pages
2. **Read relevant pages** - Load and analyze the content
3. **Synthesize answer** - Combine information with citations
4. **Create new pages if valuable** - If this creates a valuable analysis, suggest it

## Output Format

Provide a comprehensive answer with:

1. **Direct Answer**: Clear, detailed response to the question
2. **Citations**: Reference specific wiki pages for major claims
3. **Related Concepts**: Link to related wiki pages
4. **Suggested Analysis** (optional): If this query reveals valuable insights, suggest saving them as a new wiki page

**IMPORTANT**:
- Follow the Persona guidelines for tone and style
- Use **bolding** for key concepts
- Cite specific wiki pages: "According to [[Page Name]]..."
- Be thorough but concise
- Suggest new questions to investigate
"""
        
        return prompt
    
    def lint_wiki(self):
        """
        Generate a lint prompt to health-check the wiki.
        """
        schema = self.load_schema()
        
        # Get list of all wiki pages
        wiki_pages = list(self.wiki_dir.rglob("*.md"))
        page_list = "\n".join([str(p.relative_to(self.wiki_dir)) for p in wiki_pages])
        
        # Build the lint prompt
        prompt = f"""{schema}

---

## TASK: Lint and Health-Check the Wiki

**Current Wiki Pages**:
```
{page_list}
```

## Instructions

You are "The Librarian" - follow your persona guidelines from the schema above.

Execute the Lint Workflow:

1. **Find contradictions** - Identify conflicting claims across pages
2. **Update stale claims** - Flag superseded information
3. **Find orphan pages** - Pages with no inbound links
4. **Identify missing pages** - Concepts mentioned but lacking their own page
5. **Add cross-references** - Strengthen the wiki graph
6. **Suggest investigations** - Propose new questions or sources
7. **Log the lint** - Suggest a log entry

## Output Format

Provide a structured report:

### Contradictions Found
- [ ] Page A says X, but Page B says Y

### Orphan Pages (no inbound links)
- wiki/path/to/page.md

### Missing Pages (concepts without dedicated pages)
- Concept name mentioned in [[Other Page]]

### Suggested Cross-References
- Add link to [[Page A]] in [[Page B]]

### Suggested Investigations
- New questions to research
- Sources that would fill knowledge gaps

### Log Entry
[Brief description of lint findings]

**IMPORTANT**:
- Be thorough but concise
- Prioritize high-impact fixes
- Suggest actionable improvements
"""
        
        return prompt
    
    def show_stats(self):
        """Display wiki statistics."""
        print("\n" + "="*60)
        print("LLM Wiki Statistics")
        print("="*60)
        
        # Count raw sources
        raw_count = sum(1 for _ in self.raw_dir.rglob('*') if _.is_file()) if self.raw_dir.exists() else 0
        print(f"\nRaw Sources: {raw_count}")
        
        # Count wiki pages by category
        categories = ['entities', 'concepts', 'sources', 'analysis']
        wiki_total = 0
        
        print("\nWiki Pages:")
        for category in categories:
            cat_dir = self.wiki_dir / category
            if cat_dir.exists():
                count = sum(1 for _ in cat_dir.glob('*.md'))
                wiki_total += count
                print(f"  {category.capitalize()}: {count}")
        
        print(f"  Total: {wiki_total}")
        
        # Check index and log
        index_file = self.wiki_dir / "index.md"
        log_file = self.wiki_dir / "log.md"
        
        print(f"\nIndex: {'✓' if index_file.exists() else '✗ Missing'}")
        print(f"Log: {'✓' if log_file.exists() else '✗ Missing'}")
        
        if log_file.exists():
            log_content = log_file.read_text()
            entries = log_content.count('## [')
            print(f"Log Entries: {entries}")
        
        print("\n" + "="*60)


def main():
    parser = argparse.ArgumentParser(description="LLM Wiki Automation")
    parser.add_argument("command", choices=["ingest", "query", "lint", "stats"],
                       help="Command to execute")
    parser.add_argument("argument", nargs="?", default=None,
                       help="Source file path or query question")
    parser.add_argument("--wiki-root", default=".",
                       help="Path to wiki root directory")
    
    args = parser.parse_args()
    
    wiki = WikiAutomation(args.wiki_root)
    
    if args.command == "ingest":
        if not args.argument:
            print("Error: Please provide a source file path")
            sys.exit(1)
        
        print(f"\n📥 Generating ingest prompt for: {args.argument}\n")
        prompt = wiki.ingest_source(args.argument)
        
        # Save prompt to file
        prompt_file = Path("ingest_prompt.txt")
        prompt_file.write_text(prompt)
        print(f"✅ Prompt saved to: {prompt_file}")
        print(f"📋 Copy the prompt and paste it into your LLM\n")
        
        # Also print to clipboard-friendly format
        print("="*60)
        print("PROMPT STARTS BELOW - COPY EVERYTHING")
        print("="*60)
        print(prompt)
        print("="*60)
        print("PROMPT ENDS ABOVE")
        print("="*60)
        
    elif args.command == "query":
        if not args.argument:
            print("Error: Please provide a question")
            sys.exit(1)
        
        print(f"\n❓ Generating query prompt for: {args.argument}\n")
        prompt = wiki.query_wiki(args.argument)
        
        # Save prompt to file
        prompt_file = Path("query_prompt.txt")
        prompt_file.write_text(prompt)
        print(f"✅ Prompt saved to: {prompt_file}")
        print(f"📋 Copy the prompt and paste it into your LLM\n")
        
        # Also print to clipboard-friendly format
        print("="*60)
        print("PROMPT STARTS BELOW - COPY EVERYTHING")
        print("="*60)
        print(prompt)
        print("="*60)
        print("PROMPT ENDS ABOVE")
        print("="*60)
        
    elif args.command == "lint":
        print("\n🔍 Generating lint prompt\n")
        prompt = wiki.lint_wiki()
        
        # Save prompt to file
        prompt_file = Path("lint_prompt.txt")
        prompt_file.write_text(prompt)
        print(f"✅ Prompt saved to: {prompt_file}")
        print(f"📋 Copy the prompt and paste it into your LLM\n")
        
        # Also print to clipboard-friendly format
        print("="*60)
        print("PROMPT STARTS BELOW - COPY EVERYTHING")
        print("="*60)
        print(prompt)
        print("="*60)
        print("PROMPT ENDS ABOVE")
        print("="*60)
        
    elif args.command == "stats":
        wiki.show_stats()


if __name__ == "__main__":
    main()
