"""核心验证逻辑模块"""
import re
from dataclasses import dataclass
from typing import Dict, List, Tuple
from fuzzywuzzy import fuzz


@dataclass
class CitationMatch:
    """引用匹配结果"""
    number: str
    context: str
    is_valid: bool
    score: int
    start_pos: int
    end_pos: int
    reason: str = ""


@dataclass
class ValidationResult:
    """验证结果"""
    results: List[CitationMatch]
    threshold: int


def extract_citations(text: str) -> List[Tuple[str, int, int]]:
    """提取文本中的所有引用标记"""
    pattern = r'\[(\d+)\]'
    return [(m.group(1), m.start(), m.end()) for m in re.finditer(pattern, text)]


def extract_sentence_with_citation(text: str, citation_pos: int, window: int = 150) -> str:
    """提取引用周围的上下文"""
    sentence_endings = ['.', '!', '?', '\n']

    start = citation_pos
    for i in range(citation_pos - 1, max(0, citation_pos - window), -1):
        if text[i] in sentence_endings:
            start = i + 1
            break
    else:
        start = max(0, citation_pos - window)

    end = citation_pos
    for i in range(citation_pos, min(len(text), citation_pos + window)):
        if text[i] in sentence_endings:
            end = i + 1
            break
    else:
        end = min(len(text), citation_pos + window)

    return text[start:end].strip()


def validate_citation(claim: str, source: str, threshold: int = 80) -> Tuple[bool, int]:
    """验证单个引用的真实性"""
    score = fuzz.partial_ratio(claim, source)
    return score >= threshold, score


def validate_citations(answer: str, sources: Dict[str, str], threshold: int = 80) -> ValidationResult:
    """验证所有引用"""
    citations = extract_citations(answer)
    results = []

    for number, start_pos, end_pos in citations:
        context = extract_sentence_with_citation(answer, start_pos)

        if number not in sources:
            results.append(CitationMatch(
                number=number, context=context, is_valid=False, score=0,
                start_pos=start_pos, end_pos=end_pos, reason="Source not found"
            ))
            continue

        is_valid, score = validate_citation(context, sources[number], threshold)
        results.append(CitationMatch(
            number=number, context=context, is_valid=is_valid, score=score,
            start_pos=start_pos, end_pos=end_pos,
            reason="" if is_valid else f"Low match score: {score}%"
        ))

    return ValidationResult(results=results, threshold=threshold)
