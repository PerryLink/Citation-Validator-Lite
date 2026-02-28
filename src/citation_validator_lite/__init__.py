"""Citation Validator Lite - 验证 RAG 模型输出中的引用真实性"""

from .core import (
    CitationMatch,
    ValidationResult,
    extract_citations,
    extract_sentence_with_citation,
    validate_citation,
    validate_citations,
)

__version__ = "0.1.0"
__all__ = [
    "CitationMatch",
    "ValidationResult",
    "extract_citations",
    "extract_sentence_with_citation",
    "validate_citation",
    "validate_citations",
]
