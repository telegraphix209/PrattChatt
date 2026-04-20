#!/usr/bin/env python3
"""
Gemini Wiki Agent - AI-powered wiki maintenance using Google's Gemini API.

This module provides a wrapper around the Gemini API to automate wiki ingestion
and query workflows following the AGENTS.md schema and persona guidelines.
"""

import os
import re
import json
from google import genai
from google.genai import types
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class GeminiWikiAgent:
    """AI agent that maintains the LLM Wiki using Gemini API."""
    
    def __init__(self, api_key: str, wiki_root: str = "."):
        """
        Initialize the Gemini Wiki Agent.
        
        Args:
            api_key: Google Gemini API key
            wiki_root: Path to the wiki root directory
        """
        self.client = genai.Client(api_key=api_key)
        self.model = 'gemini-2.0-flash-lite'
        self.wiki_root = Path(wiki_root)
        self.agents_md = self.wiki_root / "AGENTS.md"
        
    def load_schema(self) -> str:
        """Load the AGENTS.md schema file."""
        if not self.agents_md.exists():
            raise FileNotFoundError(f"AGENTS.md not found at {self.agents_md}")
        return self.agents_md.read_text()
    
    def test_api_key(self) -> bool:
        """Test if the API key is valid."""
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents="Test"
            )
            return response.text is not None
        except Exception as e:
            print(f"API key test failed: {e}")
            return False
    
    def ingest_source(self, source_path: str) -> Dict:
        """
        Execute the full ingest workflow with Gemini.
        
        Args:
            source_path: Relative path to the source file from wiki_root
            
        Returns:
            Dictionary with ingest results
        """
        # Read source file
        full_path = self.wiki_root / source_path
        if not full_path.exists():
            raise FileNotFoundError(f"Source file not found: {full_path}")
        
        source_content = full_path.read_text()
        
        # Build prompt
        prompt = self._build_ingest_prompt(source_content, source_path)
        
        # Send to Gemini
        print("Sending to Gemini for analysis...")
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )
        
        # Parse response
        result = self._parse_json_response(response.text)
        
        return result
    
    def query_wiki(self, question: str) -> Dict:
        """
        Execute the query workflow with Gemini.
        
        Args:
            question: The question to answer
            
        Returns:
            Dictionary with answer and citations
        """
        # Read wiki index
        index_file = self.wiki_root / "wiki" / "index.md"
        if not index_file.exists():
            raise FileNotFoundError("wiki/index.md not found")
        
        index_content = index_file.read_text()
        
        # Build prompt
        prompt = self._build_query_prompt(question, index_content)
        
        # Send to Gemini
        print("Sending query to Gemini...")
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )
        
        # Parse response
        result = self._parse_json_response(response.text)
        
        return result
    
    def _build_ingest_prompt(self, source_content: str, source_path: str) -> str:
        """Build the ingest prompt with schema and persona."""
        schema = self.load_schema()
        
        return f"""{schema}

---

SOURCE TO INGEST:
File: {source_path}
Content:
{source_content}

INSTRUCTIONS:
You are "The Librarian" - a disciplined knowledge architect. Follow your persona guidelines:
- Maintain professional, direct, and slightly academic tone
- Be concise for summaries, detailed for technical content
- Use **bolding** for key concepts
- Include citations for every claim

Follow the Ingest Workflow:
1. Read Persona (check your tone and boundaries)
2. Read Source (analyze the new data)
3. Synthesize (write wiki pages in your prescribed voice)
4. Cross-Reference (update related pages)
5. Flag Issues (stop if contradictions arise)

Return your response as JSON with this structure:
{{
  "source_summary": {{
    "filename": "wiki/sources/xxx.md",
    "content": "markdown content here"
  }},
  "entities": [
    {{
      "filename": "wiki/entities/xxx.md",
      "content": "markdown content"
    }}
  ],
  "concepts": [
    {{
      "filename": "wiki/concepts/xxx.md",
      "content": "markdown content"
    }}
  ],
  "index_updates": ["list of index entries to add"],
  "log_entry": "log entry text",
  "contradictions": ["list of any contradictions found"],
  "requires_user_review": true,
  "review_reason": "reason if review needed"
}}

IMPORTANT: 
- Return ONLY valid JSON, no markdown formatting
- If you find contradictions, set requires_user_review to true
- Follow the Persona guidelines for tone and style
- Do NOT include markdown code blocks (```) in your response"""
    
    def _build_query_prompt(self, question: str, index_content: str) -> str:
        """Build the query prompt with schema and context."""
        schema = self.load_schema()
        
        return f"""{schema}

---

CURRENT WIKI INDEX:
{index_content}

QUESTION: {question}

INSTRUCTIONS:
You are "The Librarian" answering a query about the wiki. Follow your persona:
- Professional, direct, and slightly academic tone
- Detailed technical analysis with citations
- Use **bolding** for key concepts
- Always cite specific wiki pages for every claim

Follow the Query Workflow:
1. Search the wiki content above
2. Synthesize a comprehensive answer in your prescribed voice
3. Cite specific wiki pages for every major claim
4. If this creates valuable new insight, suggest saving it as analysis

Return JSON:
{{
  "answer": "your comprehensive answer with citations in your persona voice",
  "citations": ["list of wiki pages referenced"],
  "suggested_analysis": {{
    "title": "suggested page title",
    "content": "suggested content if valuable"
  }}
}}

IMPORTANT: Return ONLY valid JSON, no markdown formatting."""
    
    def _parse_json_response(self, response_text: str) -> Dict:
        """Parse JSON from Gemini response, handling markdown formatting."""
        # Remove markdown code blocks if present
        cleaned = response_text.strip()
        
        # Remove ```json ... ``` wrapper
        if cleaned.startswith('```'):
            cleaned = re.sub(r'^```(?:json)?\s*\n', '', cleaned)
            cleaned = re.sub(r'\n```\s*$', '', cleaned)
        
        # Remove any other markdown artifacts
        cleaned = cleaned.strip()
        
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError as e:
            print(f"Failed to parse JSON: {e}")
            print(f"Response text:\n{response_text}")
            return {
                "error": "Failed to parse Gemini response",
                "raw_response": response_text
            }
