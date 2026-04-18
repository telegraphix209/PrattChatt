#!/usr/bin/env python3
"""
LLM Wiki CLI - A simple command-line interface for managing your LLM Wiki.

This tool helps you:
- Add sources to the raw/ directory
- Query the wiki
- View wiki statistics
- Perform lint checks
"""

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path


class LLMWikiCLI:
    def __init__(self, wiki_root=None):
        if wiki_root is None:
            self.wiki_root = Path(__file__).parent
        else:
            self.wiki_root = Path(wiki_root)
        
        self.raw_dir = self.wiki_root / "raw"
        self.wiki_dir = self.wiki_root / "wiki"
        self.index_file = self.wiki_dir / "index.md"
        self.log_file = self.wiki_dir / "log.md"
        self.schema_file = self.wiki_root / "AGENTS.md"
    
    def add_source(self, source_path, source_type="article"):
        """Add a source document to the raw/ directory."""
        source = Path(source_path)
        if not source.exists():
            print(f"Error: File {source_path} not found")
            return False
        
        # Create target directory
        target_dir = self.raw_dir / f"{source_type}s"
        target_dir.mkdir(parents=True, exist_ok=True)
        
        # Copy file
        target_path = target_dir / source.name
        if target_path.exists():
            print(f"Warning: {source.name} already exists in raw/{source_type}s/")
            return False
        
        import shutil
        shutil.copy2(source, target_path)
        print(f"✓ Added source: {source.name} → raw/{source_type}s/")
        print(f"\nNext step: Ask your LLM agent to ingest this source")
        print(f"Command: 'Please ingest the source: raw/{source_type}s/{source.name}'")
        return True
    
    def query_wiki(self, question):
        """Prepare a query template for the LLM."""
        print(f"\n📝 Query: {question}\n")
        print("Copy this prompt to your LLM agent:\n")
        print("=" * 60)
        print(f"""I have an LLM Wiki set up following Karpathy's pattern.

Please answer this question by searching the wiki:

**Question:** {question}

Workflow:
1. Read wiki/index.md to find relevant pages
2. Read the relevant wiki pages
3. Synthesize an answer with citations
4. If this creates valuable new insight, save it as a new page in wiki/analysis/
5. Log this query in wiki/log.md

Provide your answer here, and let me know if you create any new wiki pages.""")
        print("=" * 60)
    
    def show_stats(self):
        """Show wiki statistics."""
        print("\n📊 Wiki Statistics\n")
        print(f"Wiki root: {self.wiki_root}")
        print(f"Schema: {self.schema_file.exists()}")
        print(f"Index: {self.index_file.exists()}")
        print(f"Log: {self.log_file.exists()}\n")
        
        # Count sources
        raw_count = sum(1 for _ in self.raw_dir.rglob('*') if _.is_file())
        print(f"Raw sources: {raw_count}")
        
        # Count wiki pages
        wiki_count = sum(1 for _ in self.wiki_dir.rglob('*.md') if _.is_file())
        print(f"Wiki pages: {wiki_count}")
        
        # Count by category
        for category in ['entities', 'concepts', 'sources', 'analysis']:
            cat_dir = self.wiki_dir / category
            if cat_dir.exists():
                count = sum(1 for _ in cat_dir.glob('*.md'))
                print(f"  - {category}: {count}")
        
        print()
    
    def lint_wiki(self):
        """Prepare a lint prompt for the LLM."""
        print("\n🔍 Wiki Lint Check\n")
        print("Copy this prompt to your LLM agent:\n")
        print("=" * 60)
        print("""Please perform a health check on the wiki.

Check for:
1. **Contradictions** - Conflicting claims between different pages
2. **Stale claims** - Information superseded by newer sources
3. **Orphan pages** - Pages with no inbound wikilinks from other pages
4. **Missing pages** - Concepts mentioned in pages but lacking their own page
5. **Missing cross-references** - Opportunities to strengthen the wiki graph
6. **Data gaps** - Important questions that could be investigated

For each issue found:
- Describe the issue
- Suggest a fix
- If it's a contradiction, flag it prominently

After the check, update the relevant pages and log this lint pass in wiki/log.md.""")
        print("=" * 60)
    
    def ingest_source(self, source_name):
        """Prepare an ingest prompt for the LLM."""
        print(f"\n📥 Source Ingestion: {source_name}\n")
        print("Copy this prompt to your LLM agent:\n")
        print("=" * 60)
        print(f"""Please ingest this source following the LLM Wiki workflow:

**Source:** {source_name}

Workflow:
1. Read the source from raw/
2. Identify key takeaways and discuss them with me
3. Create a summary page in wiki/sources/
4. Update wiki/index.md with the new page
5. Create/update entity pages in wiki/entities/
6. Create/update concept pages in wiki/concepts/
7. Note any contradictions with existing knowledge (flag with ⚠️ CONTRADICTION:)
8. Update synthesis/analysis pages if needed
9. Append an entry to wiki/log.md

Be thorough - a single source might touch 10-15 wiki pages.""")
        print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="LLM Wiki CLI - Manage your Karpathy-style knowledge base",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s add article.pdf --type paper
  %(prog)s ingest "2026-04-attention-is-all-you-need.md"
  %(prog)s query "What are the key transformer architectures?"
  %(prog)s stats
  %(prog)s lint
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # Add source command
    add_parser = subparsers.add_parser('add', help='Add a source document')
    add_parser.add_argument('source', help='Path to the source file')
    add_parser.add_argument('--type', '-t', default='article', 
                           choices=['article', 'paper', 'data', 'asset'],
                           help='Type of source (default: article)')
    
    # Ingest command
    ingest_parser = subparsers.add_parser('ingest', help='Prepare ingest prompt')
    ingest_parser.add_argument('source', help='Source file name to ingest')
    
    # Query command
    query_parser = subparsers.add_parser('query', help='Prepare query prompt')
    query_parser.add_argument('question', help='Question to ask the wiki')
    
    # Stats command
    subparsers.add_parser('stats', help='Show wiki statistics')
    
    # Lint command
    subparsers.add_parser('lint', help='Prepare lint check prompt')
    
    args = parser.parse_args()
    
    wiki = LLMWikiCLI()
    
    if args.command == 'add':
        wiki.add_source(args.source, args.type)
    elif args.command == 'ingest':
        wiki.ingest_source(args.source)
    elif args.command == 'query':
        wiki.query_wiki(args.question)
    elif args.command == 'stats':
        wiki.show_stats()
    elif args.command == 'lint':
        wiki.lint_wiki()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
