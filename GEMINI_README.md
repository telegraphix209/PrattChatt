# Gemini-Powered LLM Wiki

This is an automated web interface that integrates with Google's Gemini API to manage your LLM Wiki.

## Features

- **Automated Ingestion**: Select a source file and let Gemini automatically create wiki pages
- **AI-Powered Queries**: Ask questions about your wiki and get answers with citations
- **Persona-Driven**: "The Librarian" maintains consistent tone and style across all pages
- **Contradiction Detection**: Automatically flags conflicts with existing wiki content

## Quick Start

### 1. Get a Gemini API Key

1. Go to https://aistudio.google.com/
2. Sign in with your Google account
3. Click "Get API key" in the left sidebar
4. Create and copy your API key
5. **Free tier**: 60 requests/minute, 1M tokens/day (perfect for personal use!)

### 2. Run the App

```bash
python3 gemini_app.py
```

The app will start at: **http://localhost:5001**

### 3. Setup

1. Open the app in your browser
2. You'll be redirected to the setup page
3. Paste your Gemini API key
4. Click "Test & Save"

### 4. Start Using

**Ingest a Source:**
- Go to the "Ingest" page
- Select a source file from your `raw/` directory
- Click "Ingest with Gemini"
- Review the created files

**Query the Wiki:**
- Go to the "Query" page
- Type your question
- Click "Ask Gemini"
- Get an answer with citations

## Architecture

The app uses the **Persona pattern** from AGENTS.md:

1. **Role**: "The Librarian" - a disciplined knowledge architect
2. **Tone**: Professional, direct, slightly academic
3. **Boundaries**: 
   - Asks permission before creating new concept pages
   - Flags contradictions with ⚠️ warnings
   - Maintains consistent formatting

## Files Created

- `gemini_app.py` - Main Flask application
- `gemini_client.py` - Gemini API wrapper
- `gemini_templates/` - HTML templates
- `gemini_static/` - CSS and JavaScript
- `.env.example` - Environment template (copy to `.env`)

## Differences from Main App

| Feature | Main App (port 5000) | Gemini App (port 5001) |
|---------|---------------------|------------------------|
| LLM Integration | Manual (copy-paste prompts) | Automated (direct API calls) |
| File Creation | Manual | Automatic |
| Workflow Time | 10-15 min/source | 30-60 sec/source |
| Setup Required | None | Gemini API key |

## Troubleshooting

**"Invalid API key" error:**
- Make sure you copied the entire key
- Check that you're using Gemini (not another provider)

**No sources showing:**
- Make sure you have files in the `raw/` directory
- Supported formats: .md, .txt, .csv

**Slow responses:**
- Gemini free tier has rate limits (60 req/min)
- Large sources take longer to process

## Security Notes

- API key stored in session (not persistent)
- For production, save to `.env` file
- Never commit `.env` to git (already in `.gitignore`)
