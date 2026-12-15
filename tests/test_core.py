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


class TestSentenceExtraction:
    def test_citation_after_period_belongs_to_preceding_sentence(self):
        text = "Python is a language.[1] Java is compiled."
        context = extract_sentence_with_citation(text, text.index("[1]"))

        assert context == "Python is a language."
        assert "Java" not in context

    def test_citation_after_period_and_space_belongs_to_preceding_sentence(self):
        text = "Python is a language. [1] Java is compiled."
        context = extract_sentence_with_citation(text, text.index("[1]"))

        assert context == "Python is a language."
        assert "Java" not in context

    def test_citation_inside_sentence_keeps_whole_sentence(self):
        text = "According to [1], Python is a language."
        context = extract_sentence_with_citation(text, text.index("[1]"))

        assert context == text

    def test_citation_at_start_of_line_stays_on_that_line(self):
        text = "First line.\n[1] Next line."
        context = extract_sentence_with_citation(text, text.index("[1]"))

        assert context == "[1] Next line."


class TestCitationAfterPeriodValidation:
    def test_validation_uses_preceding_sentence(self):
        answer = "Python is a language.[1] Java is compiled."
        sources = {"1": "Python is a language."}

        result = validate_citations(answer, sources, threshold=80)

        assert len(result.results) == 1
        assert result.results[0].is_valid
        assert result.results[0].context == "Python is a language."


def test_examples_match_documented_expectation():
    import json
    from pathlib import Path

    examples = Path(__file__).resolve().parents[1] / "examples"
    answer = (examples / "answer.txt").read_text(encoding="utf-8")
    sources = json.loads((examples / "sources.json").read_text(encoding="utf-8"))

    result = validate_citations(answer, sources, threshold=80)

    assert [r.is_valid for r in result.results] == [True, True, False]
