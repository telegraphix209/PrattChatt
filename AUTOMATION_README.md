# LLM Wiki Automation Scripts

These scripts automate the wiki workflows without needing an external API key.

## Quick Start

### Option 1: Interactive Assistant (Easiest)

```bash
python3 wiki_assistant.py
```

This gives you a menu-driven interface:
- 📥 Ingest source files
- ❓ Query the wiki
- 🔍 Lint/health-check
- 📊 View statistics

### Option 2: Command Line (Faster)

```bash
# View statistics
python3 auto_wiki.py stats

# Generate ingest prompt
python3 auto_wiki.py ingest raw/articles/my-article.md

# Generate query prompt
python3 auto_wiki.py query "What is machine learning?"

# Generate lint prompt
python3 auto_wiki.py lint
```

## How It Works

### 1. Generate Prompt

The script reads your source/wiki and creates a comprehensive prompt that includes:
- AGENTS.md schema (with Persona)
- Source content or wiki context
- Detailed instructions for the LLM

### 2. Use with Any LLM

Copy the generated prompt and paste it into:
- **Gemini Web**: https://gemini.google.com/ (FREE, no API limits)
- **ChatGPT**: https://chat.openai.com/
- **Claude**: https://claude.ai/
- **Any LLM interface**

### 3. Apply Changes

The LLM will return formatted wiki pages. Create the files as instructed.

## Example Workflow

### Ingesting a Source

```bash
# Step 1: Generate the prompt
python3 auto_wiki.py ingest raw/articles/new-source.md

# Step 2: Copy the prompt (saved to ingest_prompt.txt)
cat ingest_prompt.txt | pbcopy  # Mac
# or
cat ingest_prompt.txt | xclip   # Linux

# Step 3: Paste into Gemini web interface
# Go to: https://gemini.google.com/

# Step 4: LLM returns formatted pages
# Step 5: Create the files as instructed
```

### Querying the Wiki

```bash
# Step 1: Ask a question
python3 auto_wiki.py query "What are neural networks?"

# Step 2: Copy the prompt
cat query_prompt.txt | pbcopy

# Step 3: Paste into Gemini
# Step 4: Get your answer with citations!
```

## Benefits

✅ **No API key needed** - Use free web interfaces
✅ **No quota limits** - Gemini web has generous free tier
✅ **Works with any LLM** - Gemini, ChatGPT, Claude, etc.
✅ **Automated prompt generation** - Scripts handle all the complexity
✅ **Persona-driven** - Maintains consistent tone and style
✅ **Save prompts** - Prompts saved to files for reuse

## File Structure

```
auto_wiki.py           # Command-line automation
wiki_assistant.py      # Interactive menu-driven assistant
ingest_prompt.txt      # Generated ingest prompt
query_prompt.txt       # Generated query prompt
lint_prompt.txt        # Generated lint prompt
```

## Comparison

| Method | Speed | Cost | Automation |
|--------|-------|------|------------|
| **Gemini App** (port 5001) | 30-60 sec | API quota | Fully automated |
| **Scripts + Web LLM** | 5-10 min | FREE | Semi-automated |
| **Manual** | 10-15 min | FREE | Manual |

## Tips

1. **Use `pbcopy`** (Mac) or `xclip` (Linux) to quickly copy prompts:
   ```bash
   cat ingest_prompt.txt | pbcopy
   ```

2. **Batch ingest** multiple sources by running the script in a loop

3. **Save valuable queries** - If you get a great answer, save it to `wiki/analysis/`

4. **Use Gemini web for images** - The web interface supports image upload, perfect for ingesting visual content

## Troubleshooting

**"No source files found"**:
- Add files to `raw/articles/`, `raw/papers/`, or `raw/data/`

**Prompt too long**:
- Some LLMs have context limits
- Try splitting large sources into smaller chunks

**Want more automation?**:
- Enable billing on Gemini API for the fully automated app (port 5001)
