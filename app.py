#!/usr/bin/env python3
"""
LLM Wiki Web UI - A Flask-based web interface for managing your LLM Wiki.

This web application provides a graphical interface for:
- Uploading and managing source documents
- Generating ingest and query prompts
- Browsing wiki pages with rendered markdown
- Viewing wiki statistics and activity log
"""

import os
import re
import yaml
import markdown
from pathlib import Path
from datetime import datetime
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, send_from_directory
from slugify import slugify

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For flash messages

# Configuration
WIKI_ROOT = Path(__file__).parent
RAW_DIR = WIKI_ROOT / "raw"
WIKI_DIR = WIKI_ROOT / "wiki"
ALLOWED_EXTENSIONS = {'md', 'txt', 'pdf', 'csv', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB


def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_stats():
    """Get wiki statistics."""
    stats = {
        'raw_sources': 0,
        'wiki_pages': 0,
        'entities': 0,
        'concepts': 0,
        'sources': 0,
        'analysis': 0,
    }
    
    # Count raw sources
    if RAW_DIR.exists():
        stats['raw_sources'] = sum(1 for _ in RAW_DIR.rglob('*') if _.is_file())
    
    # Count wiki pages
    if WIKI_DIR.exists():
        stats['wiki_pages'] = sum(1 for _ in WIKI_DIR.rglob('*.md') if _.is_file())
        
        # Count by category
        for category in ['entities', 'concepts', 'sources', 'analysis']:
            cat_dir = WIKI_DIR / category
            if cat_dir.exists():
                stats[category] = sum(1 for _ in cat_dir.glob('*.md'))
    
    return stats


def get_recent_log_entries(n=5):
    """Get recent log entries from wiki/log.md."""
    log_file = WIKI_DIR / "log.md"
    if not log_file.exists():
        return []
    
    content = log_file.read_text()
    # Parse log entries (start with ## [YYYY-MM-DD])
    entries = re.split(r'\n(?=## \[\d{4}-\d{2}-\d{2}\])', content)
    entries = [e.strip() for e in entries if e.strip() and e.startswith('##')]
    
    return entries[-n:]  # Return last n entries


def list_sources():
    """List all source files in raw/ directory."""
    sources = []
    if not RAW_DIR.exists():
        return sources
    
    for source_file in RAW_DIR.rglob('*'):
        if source_file.is_file():
            rel_path = source_file.relative_to(RAW_DIR)
            sources.append({
                'name': source_file.name,
                'path': str(rel_path),
                'type': rel_path.parts[0] if rel_path.parts else 'unknown',
                'size': source_file.stat().st_size,
                'modified': datetime.fromtimestamp(source_file.stat().st_mtime).strftime('%Y-%m-%d %H:%M')
            })
    
    return sorted(sources, key=lambda x: x['modified'], reverse=True)


def list_wiki_pages():
    """List all wiki pages organized by category."""
    pages = {
        'entities': [],
        'concepts': [],
        'sources': [],
        'analysis': [],
        'other': []
    }
    
    if not WIKI_DIR.exists():
        return pages
    
    for md_file in WIKI_DIR.rglob('*.md'):
        if md_file.name in ['index.md', 'log.md']:
            continue
        
        rel_path = md_file.relative_to(WIKI_DIR)
        category = rel_path.parts[0] if rel_path.parts else 'other'
        
        if category in pages:
            pages[category].append({
                'name': md_file.stem.replace('-', ' ').title(),
                'filename': md_file.name,
                'path': str(rel_path),
                'category': category
            })
    
    # Sort each category
    for category in pages:
        pages[category].sort(key=lambda x: x['name'])
    
    return pages


def read_wiki_page(filepath):
    """Read and parse a wiki page."""
    full_path = WIKI_DIR / filepath
    
    # Security check: prevent path traversal
    if not full_path.exists() or not str(full_path.resolve()).startswith(str(WIKI_DIR.resolve())):
        return None
    
    content = full_path.read_text()
    
    # Parse YAML frontmatter if present
    frontmatter = {}
    body = content
    
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            try:
                frontmatter = yaml.safe_load(parts[1]) or {}
                body = parts[2]
            except:
                pass
    
    return {
        'frontmatter': frontmatter,
        'content': body,
        'filepath': filepath
    }


def resolve_wikilinks(html_content):
    """Convert [[wikilinks]] to HTML links."""
    def replace_wikilink(match):
        page_name = match.group(1)
        # Convert page name to potential filename
        filename = slugify(page_name) + '.md'
        
        # Search for the file in wiki directory
        found_path = None
        for md_file in WIKI_DIR.rglob(filename):
            if md_file.is_file():
                found_path = str(md_file.relative_to(WIKI_DIR))
                break
        
        if found_path:
            return f'<a href="/wiki/{found_path}" class="wikilink">{page_name}</a>'
        else:
            # Return as link anyway (page might not exist yet)
            return f'<a href="#" class="wikilink wikilink-missing" title="Page not yet created">{page_name}</a>'
    
    # Match [[Page Name]] pattern
    html_content = re.sub(r'\[\[(.+?)\]\]', replace_wikilink, html_content)
    
    return html_content


def render_markdown(text):
    """Convert markdown to HTML."""
    md = markdown.Markdown(extensions=[
        'tables',
        'fenced_code',
        'codehilite',
        'toc',
        'nl2br',
        'sane_lists'
    ])
    
    html = md.convert(text)
    html = resolve_wikilinks(html)
    
    return html, md.toc


def generate_ingest_prompt(source_name):
    """Generate ingest prompt for LLM."""
    return f"""Please ingest this source following the LLM Wiki workflow:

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

Be thorough - a single source might touch 10-15 wiki pages."""


def generate_query_prompt(question):
    """Generate query prompt for LLM."""
    return f"""I have an LLM Wiki set up following Karpathy's pattern.

Please answer this question by searching the wiki:

**Question:** {question}

Workflow:
1. Read wiki/index.md to find relevant pages
2. Read the relevant wiki pages
3. Synthesize an answer with citations
4. If this creates valuable new insight, save it as a new page in wiki/analysis/
5. Log this query in wiki/log.md

Provide your answer here, and let me know if you create any new wiki pages."""


def generate_lint_prompt():
    """Generate lint prompt for LLM."""
    return """Please perform a health check on the wiki.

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

After the check, update the relevant pages and log this lint pass in wiki/log.md."""


# Routes

@app.route('/')
def dashboard():
    """Dashboard with overview and statistics."""
    stats = get_stats()
    recent_logs = get_recent_log_entries(5)
    return render_template('dashboard.html', stats=stats, recent_logs=recent_logs)


@app.route('/sources', methods=['GET', 'POST'])
def sources():
    """Source management page."""
    if request.method == 'POST':
        # Handle file upload
        if 'file' not in request.files:
            flash('No file selected', 'error')
            return redirect(request.url)
        
        file = request.files['file']
        source_type = request.form.get('type', 'article')
        
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(request.url)
        
        if not allowed_file(file.filename):
            flash(f'File type not allowed. Allowed: {", ".join(ALLOWED_EXTENSIONS)}', 'error')
            return redirect(request.url)
        
        # Create target directory
        target_dir = RAW_DIR / f"{source_type}s"
        target_dir.mkdir(parents=True, exist_ok=True)
        
        # Save file
        target_path = target_dir / file.filename
        if target_path.exists():
            flash(f'{file.filename} already exists', 'warning')
        else:
            file.save(target_path)
            flash(f'✓ Added source: {file.filename} → raw/{source_type}s/', 'success')
        
        return redirect(url_for('sources'))
    
    # GET request - show sources list
    sources_list = list_sources()
    return render_template('sources.html', sources=sources_list)


@app.route('/sources/<path:source_name>/ingest')
def get_ingest_prompt(source_name):
    """Get ingest prompt for a source."""
    prompt = generate_ingest_prompt(source_name)
    return jsonify({'prompt': prompt})


@app.route('/sources/<path:source_name>/delete', methods=['POST'])
def delete_source(source_name):
    """Delete a source file."""
    full_path = RAW_DIR / source_name
    
    # Security check
    if not full_path.exists() or not str(full_path.resolve()).startswith(str(RAW_DIR.resolve())):
        flash('Source not found', 'error')
        return redirect(url_for('sources'))
    
    full_path.unlink()
    flash(f'Deleted source: {source_name}', 'success')
    return redirect(url_for('sources'))


@app.route('/wiki')
def wiki_browser():
    """Wiki browser page."""
    pages = list_wiki_pages()
    return render_template('wiki_browser.html', pages=pages)


@app.route('/wiki/<path:filename>')
def wiki_page(filename):
    """View individual wiki page."""
    page_data = read_wiki_page(filename)
    
    if page_data is None:
        flash('Page not found', 'error')
        return redirect(url_for('wiki_browser'))
    
    html_content, toc = render_markdown(page_data['content'])
    
    return render_template(
        'wiki_page.html',
        page=page_data,
        html_content=html_content,
        toc=toc
    )


@app.route('/query', methods=['GET', 'POST'])
def query():
    """Query interface page."""
    prompt = None
    question = None
    
    if request.method == 'POST':
        question = request.form.get('question', '').strip()
        if question:
            prompt = generate_query_prompt(question)
        else:
            flash('Please enter a question', 'warning')
    
    return render_template('query.html', prompt=prompt, question=question)


@app.route('/lint')
def lint():
    """Lint check page."""
    prompt = generate_lint_prompt()
    return render_template('lint.html', prompt=prompt)


# API Endpoints

@app.route('/api/stats')
def api_stats():
    """API endpoint for statistics."""
    return jsonify(get_stats())


@app.route('/api/sources')
def api_sources():
    """API endpoint for sources list."""
    return jsonify(list_sources())


@app.route('/api/wiki')
def api_wiki():
    """API endpoint for wiki pages structure."""
    return jsonify(list_wiki_pages())


@app.route('/api/wiki/<path:filename>')
def api_wiki_page(filename):
    """API endpoint for individual wiki page."""
    page_data = read_wiki_page(filename)
    if page_data is None:
        return jsonify({'error': 'Page not found'}), 404
    return jsonify(page_data)


if __name__ == '__main__':
    # Ensure directories exist
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    WIKI_DIR.mkdir(parents=True, exist_ok=True)
    
    print("\n" + "="*60)
    print("LLM Wiki Web UI")
    print("="*60)
    print(f"\nStarting server...")
    print(f"Access the UI at: http://localhost:5000")
    print(f"Press Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='127.0.0.1', port=5000)
