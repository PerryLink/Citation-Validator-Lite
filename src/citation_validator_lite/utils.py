"""辅助工具函数"""
import re


def sanitize_text(text: str) -> str:
    """清理文本中的多余空白和格式"""
    return re.sub(r'\s+', ' ', text).strip()


def format_score(score: int) -> str:
    """格式化分数为百分比"""
    return f"{score}%"
