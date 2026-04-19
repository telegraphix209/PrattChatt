#!/usr/bin/env python3
"""
Gemini-Powered LLM Wiki - Web Interface

A Flask web application that integrates with Google's Gemini API to automate
LLM Wiki ingestion and query workflows.

Usage:
    python3 gemini_app.py
    
Access:
    http://localhost:5001
"""

import os
import json
from pathlib import Path
from datetime import datetime
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from dotenv import load_dotenv
from gemini_client import GeminiWikiAgent

# Load environment variables
load_dotenv()

app = Flask(__name__, 
            template_folder='gemini_templates',
            static_folder='gemini_static')
app.secret_key = os.urandom(24)

# Add utility function to Jinja context
@app.context_processor
def utility_processor():
    return {'get_api_key': get_api_key}

# Configuration
WIKI_ROOT = Path(os.getenv('WIKI_ROOT', Path(__file__).parent))
RAW_DIR = WIKI_ROOT / "raw"
WIKI_DIR = WIKI_ROOT / "wiki"


def get_api_key():
    """Get Gemini API key from environment or session."""
    return os.getenv('GEMINI_API_KEY') or session.get('gemini_api_key')


def get_agent():
    """Create Gemini Wiki Agent instance."""
    api_key = get_api_key()
    if not api_key:
        return None
    return GeminiWikiAgent(api_key, str(WIKI_ROOT))


# Routes

@app.route('/')
def index():
    """Home page - redirect to setup or dashboard."""
    if not get_api_key():
        return redirect(url_for('setup'))
    return redirect(url_for('dashboard'))


@app.route('/setup', methods=['GET', 'POST'])
def setup():
    """API key setup page."""
    if request.method == 'POST':
        api_key = request.form.get('api_key', '').strip()
        
        if not api_key:
            flash('Please enter an API key', 'error')
            return render_template('setup.html')
        
        # Test the API key
        try:
            test_agent = GeminiWikiAgent(api_key, str(WIKI_ROOT))
            if test_agent.test_api_key():
                # Save to session for now (can be saved to .env later)
                session['gemini_api_key'] = api_key
                flash('✓ API key validated successfully!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid API key. Please check and try again.', 'error')
        except Exception as e:
            flash(f'Error testing API key: {str(e)}', 'error')
    
    return render_template('setup.html')


@app.route('/dashboard')
def dashboard():
    """Main dashboard with wiki statistics."""
    agent = get_agent()
    if not agent:
        return redirect(url_for('setup'))
    
    # Get wiki statistics
    stats = {
        'raw_sources': sum(1 for _ in RAW_DIR.rglob('*') if _.is_file()) if RAW_DIR.exists() else 0,
        'wiki_pages': sum(1 for _ in WIKI_DIR.rglob('*.md') if _.is_file()) if WIKI_DIR.exists() else 0,
    }
    
    # Get recent log entries
    log_file = WIKI_DIR / "log.md"
    recent_logs = []
    if log_file.exists():
        content = log_file.read_text()
        entries = content.split('## [')[1:]  # Split by log entries
        recent_logs = entries[-5:]  # Last 5 entries
    
    # List available sources
    sources = []
    if RAW_DIR.exists():
        for source_file in RAW_DIR.rglob('*'):
            if source_file.is_file():
                rel_path = source_file.relative_to(RAW_DIR)
                sources.append({
                    'name': source_file.name,
                    'path': str(rel_path),
                    'type': rel_path.parts[0] if rel_path.parts else 'unknown'
                })
    
    return render_template('dashboard.html', 
                         stats=stats, 
                         recent_logs=recent_logs,
                         sources=sources)


@app.route('/ingest', methods=['GET', 'POST'])
def ingest():
    """Source ingestion page."""
    agent = get_agent()
    if not agent:
        return redirect(url_for('setup'))
    
    if request.method == 'POST':
        source_path = request.form.get('source_path')
        
        if not source_path:
            flash('Please select a source file', 'error')
            return redirect(url_for('ingest'))
        
        try:
            # Execute ingest workflow
            result = agent.ingest_source(source_path)
            
            # Check for errors
            if 'error' in result:
                flash(f"Error: {result['error']}", 'error')
                return redirect(url_for('ingest'))
            
            # Write files to disk
            files_created = []
            
            # Create source summary
            if 'source_summary' in result:
                file_path = WIKI_ROOT / result['source_summary']['filename']
                file_path.parent.mkdir(parents=True, exist_ok=True)
                file_path.write_text(result['source_summary']['content'])
                files_created.append(result['source_summary']['filename'])
            
            # Create entity pages
            for entity in result.get('entities', []):
                file_path = WIKI_ROOT / entity['filename']
                file_path.parent.mkdir(parents=True, exist_ok=True)
                file_path.write_text(entity['content'])
                files_created.append(entity['filename'])
            
            # Create concept pages
            for concept in result.get('concepts', []):
                file_path = WIKI_ROOT / concept['filename']
                file_path.parent.mkdir(parents=True, exist_ok=True)
                file_path.write_text(concept['content'])
                files_created.append(concept['filename'])
            
            # Update index.md
            if 'index_updates' in result and result['index_updates']:
                index_file = WIKI_DIR / "index.md"
                if index_file.exists():
                    current_index = index_file.read_text()
                    # Append new entries (simple approach - can be improved)
                    new_entries = '\n'.join([f"- {entry}" for entry in result['index_updates']])
                    # This is simplified - real implementation would parse and merge properly
                    flash(f"Index updates ready: {len(result['index_updates'])} entries", 'info')
            
            # Update log.md
            if 'log_entry' in result:
                log_file = WIKI_DIR / "log.md"
                if log_file.exists():
                    current_log = log_file.read_text()
                    new_log = f"\n## [2026-04-19] ingest | Automated via Gemini\n{result['log_entry']}\n"
                    log_file.write_text(current_log + new_log)
            
            # Show results
            return render_template('ingest_result.html',
                                 files_created=files_created,
                                 contradictions=result.get('contradictions', []),
                                 requires_review=result.get('requires_user_review', False),
                                 review_reason=result.get('review_reason', ''))
            
        except Exception as e:
            flash(f'Error during ingestion: {str(e)}', 'error')
            return redirect(url_for('ingest'))
    
    # GET request - show ingest form
    sources = []
    if RAW_DIR.exists():
        for source_file in RAW_DIR.rglob('*'):
            if source_file.is_file():
                rel_path = source_file.relative_to(RAW_DIR)
                sources.append({
                    'name': source_file.name,
                    'path': str(rel_path),
                    'type': rel_path.parts[0] if rel_path.parts else 'unknown'
                })
    
    return render_template('ingest.html', sources=sources)


@app.route('/query', methods=['GET', 'POST'])
def query():
    """Query the wiki page."""
    agent = get_agent()
    if not agent:
        return redirect(url_for('setup'))
    
    if request.method == 'POST':
        question = request.form.get('question', '').strip()
        
        if not question:
            flash('Please enter a question', 'error')
            return redirect(url_for('query'))
        
        try:
            # Execute query workflow
            result = agent.query_wiki(question)
            
            if 'error' in result:
                flash(f"Error: {result['error']}", 'error')
                return redirect(url_for('query'))
            
            return render_template('query_result.html',
                                 question=question,
                                 answer=result.get('answer', ''),
                                 citations=result.get('citations', []),
                                 suggested_analysis=result.get('suggested_analysis'))
            
        except Exception as e:
            flash(f'Error during query: {str(e)}', 'error')
            return redirect(url_for('query'))
    
    return render_template('query.html')


@app.route('/settings', methods=['GET', 'POST'])
def settings():
    """Settings page for API key management."""
    if request.method == 'POST':
        api_key = request.form.get('api_key', '').strip()
        
        if api_key:
            session['gemini_api_key'] = api_key
            flash('API key updated', 'success')
        else:
            session.pop('gemini_api_key', None)
            flash('API key removed', 'info')
        
        return redirect(url_for('dashboard'))
    
    return render_template('settings.html', 
                         has_key=get_api_key() is not None)


if __name__ == '__main__':
    print("\n" + "="*60)
    print("Gemini-Powered LLM Wiki")
    print("="*60)
    print(f"\nWiki Root: {WIKI_ROOT}")
    print(f"Raw Sources: {RAW_DIR}")
    print(f"Wiki Directory: {WIKI_DIR}")
    
    api_key = os.getenv('GEMINI_API_KEY')
    if api_key:
        print(f"API Key: Configured ✓")
    else:
        print(f"API Key: Not configured - visit /setup to configure")
    
    print(f"\nAccess the UI at: http://localhost:5001")
    print(f"Press Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='127.0.0.1', port=5001)
