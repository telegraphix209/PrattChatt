#!/usr/bin/env python3
"""
Interactive LLM Wiki Assistant

A simpler, interactive way to use the wiki automation.
Run this script and follow the prompts.

Usage:
    python3 wiki_assistant.py
"""

import sys
from pathlib import Path
from auto_wiki import WikiAutomation


def main():
    wiki = WikiAutomation(".")
    
    print("\n" + "="*60)
    print("📚 LLM Wiki Assistant")
    print("="*60)
    print("\nWhat would you like to do?\n")
    print("1. 📥 Ingest a source file")
    print("2. ❓ Query the wiki")
    print("3. 🔍 Lint/health-check the wiki")
    print("4. 📊 View statistics")
    print("5. 🚪 Exit\n")
    
    choice = input("Enter your choice (1-5): ").strip()
    
    if choice == "1":
        print("\n📥 Ingest Source\n")
        print("Available sources in raw/:")
        
        raw_dir = Path("raw")
        if not raw_dir.exists():
            print("  No raw/ directory found")
            return
        
        sources = list(raw_dir.rglob("*"))
        sources = [s for s in sources if s.is_file()]
        
        if not sources:
            print("  No source files found")
            print("\nAdd files to raw/articles/, raw/papers/, or raw/data/")
            return
        
        for i, source in enumerate(sources, 1):
            print(f"  {i}. {source.relative_to(raw_dir)}")
        
        print()
        source_choice = input(f"Select source (1-{len(sources)}): ").strip()
        
        try:
            idx = int(source_choice) - 1
            if 0 <= idx < len(sources):
                source_path = str(sources[idx].relative_to(Path(".")))
                prompt = wiki.ingest_source(source_path)
                
                prompt_file = Path("ingest_prompt.txt")
                prompt_file.write_text(prompt)
                
                print(f"\n✅ Prompt saved to: {prompt_file}")
                print(f"📋 Now:")
                print(f"   1. Open the file: cat {prompt_file}")
                print(f"   2. Copy the entire content")
                print(f"   3. Paste into your LLM (Gemini, ChatGPT, etc.)")
                print(f"   4. Follow the LLM's instructions to create wiki files\n")
            else:
                print("Invalid selection")
        except ValueError:
            print("Invalid input")
    
    elif choice == "2":
        print("\n❓ Query Wiki\n")
        question = input("Enter your question: ").strip()
        
        if not question:
            print("No question entered")
            return
        
        prompt = wiki.query_wiki(question)
        
        prompt_file = Path("query_prompt.txt")
        prompt_file.write_text(prompt)
        
        print(f"\n✅ Prompt saved to: {prompt_file}")
        print(f"📋 Now:")
        print(f"   1. Open the file: cat {prompt_file}")
        print(f"   2. Copy the entire content")
        print(f"   3. Paste into your LLM")
        print(f"   4. Read the answer\n")
    
    elif choice == "3":
        print("\n🔍 Lint Wiki\n")
        prompt = wiki.lint_wiki()
        
        prompt_file = Path("lint_prompt.txt")
        prompt_file.write_text(prompt)
        
        print(f"✅ Prompt saved to: {prompt_file}")
        print(f"📋 Now:")
        print(f"   1. Open the file: cat {prompt_file}")
        print(f"   2. Copy the entire content")
        print(f"   3. Paste into your LLM")
        print(f"   4. Follow the lint recommendations\n")
    
    elif choice == "4":
        wiki.show_stats()
    
    elif choice == "5":
        print("\nGoodbye! 👋\n")
        sys.exit(0)
    
    else:
        print("\nInvalid choice")


if __name__ == "__main__":
    try:
        while True:
            main()
            input("\nPress Enter to continue...")
    except KeyboardInterrupt:
        print("\n\nGoodbye! 👋\n")
        sys.exit(0)
