"""核心逻辑单元测试"""
import pytest
from citation_validator_lite.core import (
    extract_citations,
    extract_sentence_with_citation,
    validate_citation,
    validate_citations,
)
from .fixtures import SAMPLE_ANSWER, SAMPLE_SOURCES, EXPECTED_CITATIONS


class TestExtractCitations:
    def test_single_citation(self):
        text = "This is a test [1] citation."
        result = extract_citations(text)
        assert len(result) == 1
        assert result[0] == ("1", 15, 18)

    def test_multiple_citations(self):
        text = "First [1] and second [2] citations."
        result = extract_citations(text)
        assert len(result) == 2
        assert result[0] == ("1", 6, 9)
        assert result[1] == ("2", 21, 24)

    def test_no_citations(self):
        text = "No citations in this text."
        result = extract_citations(text)
        assert len(result) == 0


class TestValidateCitation:
    def test_exact_match(self):
        claim = "Python is a high-level programming language"
        source = "Python is a high-level programming language that emphasizes readability."
        is_valid, score = validate_citation(claim, source, threshold=80)
        assert is_valid
        assert score >= 80

    def test_no_match(self):
        claim = "Python was invented in 1995"
        source = "Java was released in 1995 by Sun Microsystems."
        is_valid, score = validate_citation(claim, source, threshold=80)
        assert not is_valid
        assert score < 80


class TestValidateCitations:
    def test_valid_citations(self):
        answer = "According to [1], Python is a high-level language."
        sources = {"1": "Python is a high-level programming language."}
        result = validate_citations(answer, sources, threshold=80)
        assert len(result.results) == 1
        assert result.results[0].is_valid

    def test_missing_source(self):
        answer = "According to [99], something is true."
        sources = {"1": "Some content."}
        result = validate_citations(answer, sources, threshold=80)
        assert len(result.results) == 1
        assert not result.results[0].is_valid
        assert "Source not found" in result.results[0].reason

    def test_mixed_citations(self):
        result = validate_citations(SAMPLE_ANSWER, SAMPLE_SOURCES, threshold=80)
        assert len(result.results) == 3
        assert result.results[0].is_valid
        assert result.results[1].is_valid
        assert not result.results[2].is_valid
