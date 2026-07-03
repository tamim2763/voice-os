"""Tests for the AI Intent Parser.

Run with: python -m pytest tests/test_intent_parser.py -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


def test_empty_input():
    """Empty input should return an 'empty' action."""
    from ai.intent_parser import IntentParser
    parser = IntentParser()
    result = parser.parse("")
    assert result["action"] == "empty"


def test_parse_web_search():
    """Test that a search command is parsed correctly."""
    from ai.intent_parser import IntentParser
    parser = IntentParser()
    result = parser.parse("search for calculus on Google")
    assert result["action"] == "web_search"
    assert "query" in result


def test_parse_youtube():
    """Test that a YouTube command is parsed correctly."""
    from ai.intent_parser import IntentParser
    parser = IntentParser()
    result = parser.parse("play lofi music on YouTube")
    assert result["action"] == "youtube_play"
    assert "query" in result
