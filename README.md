# Citation Validator Lite

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A lightweight CLI tool to validate citations in RAG (Retrieval-Augmented Generation) model outputs.

一个轻量级的 CLI 工具，用于验证 RAG（检索增强生成）模型输出中的引用真实性。

---

## Features | 核心特性

- **Citation Extraction**: Automatically extract citation markers (e.g., [1], [2]) from AI-generated text using regex patterns
- **Fuzzy Matching**: Validate citation authenticity using FuzzyWuzzy algorithm with configurable threshold
- **Visual Feedback**: Highlight fake citations in terminal with rich formatting (red strikethrough + "❌ Fake Source")
- **Flexible Input**: Support both direct text input and file-based input for answers and sources
- **JSON Output**: Optional JSON format output for programmatic integration

- **引用提取**：使用正则表达式自动提取 AI 生成文本中的引用标记（如 [1], [2]）
- **模糊匹配**：使用 FuzzyWuzzy 算法验证引用真实性，支持可配置的匹配阈值
- **可视化反馈**：在终端中以丰富格式高亮显示假引用（红色删除线 + "❌ Fake Source"）
- **灵活输入**：支持直接文本输入和基于文件的输入方式
- **JSON 输出**：可选的 JSON 格式输出，便于程序化集成

---

## Quick Start | 快速开始

### Installation | 安装

```bash
pip install citation-validator-lite
```

Or install from source | 或从源码安装：

```bash
git clone https://github.com/PerryLink/citation-validator-lite.git
cd citation-validator-lite
pip install -e .
```

### Basic Usage | 基本用法

```bash
citation-validator-lite --answer-file answer.txt --sources-file sources.json
```

---

## Usage Guide | 使用指南

### Command Line Arguments | 命令行参数

- `--answer TEXT`: Provide AI answer text directly | 直接提供 AI 回答文本
- `--answer-file PATH`: Read AI answer from file | 从文件读取 AI 回答
- `--sources TEXT`: JSON-formatted source documents dictionary | JSON 格式的源文档字典
- `--sources-file PATH`: Read source documents from JSON file | 从 JSON 文件读取源文档
- `--threshold INTEGER`: Matching threshold (0-100), default 80 | 匹配阈值（0-100），默认 80
- `--json`: Output results in JSON format | 以 JSON 格式输出结果

### Example | 示例

Create test files | 创建测试文件：

**answer.txt:**
```
According to [1], Python is a high-level programming language.
The language was created by [2] in 1991.
However, [3] states it was invented in 1995.
```

**sources.json:**
```json
{
  "1": "Python is a high-level, interpreted programming language that emphasizes code readability.",
  "2": "Python was created by Guido van Rossum and first released in 1991.",
  "3": "Java was released in 1995 by Sun Microsystems."
}
```

Run validation | 运行验证：

```bash
citation-validator-lite --answer-file answer.txt --sources-file sources.json
```

### Use as Python Library | 作为 Python 库使用

```python
from citation_validator_lite import validate_citations

answer = "According to [1], Python is great."
sources = {"1": "Python is a versatile programming language."}

result = validate_citations(answer, sources, threshold=80)

for citation in result.results:
    print(f"[{citation.number}] Valid: {citation.is_valid}, Score: {citation.score}%")
```

---

## Project Structure | 项目结构

```
citation-validator-lite/
├── src/
│   └── citation_validator_lite/
│       ├── __init__.py       # Package initialization
│       ├── core.py           # Core validation logic
│       ├── cli.py            # CLI interface
│       └── utils.py          # Utility functions
├── tests/                    # Test suite
├── examples/                 # Usage examples
├── pyproject.toml           # Project configuration
└── README.md                # This file
```

---

## Tech Stack | 技术栈

- **Python 3.8+**: Base runtime environment | 基础运行环境
- **Click**: CLI framework | CLI 框架
- **FuzzyWuzzy + python-Levenshtein**: Fuzzy matching algorithm | 模糊匹配算法
- **Rich**: Terminal formatting and output | 终端美化输出

---

## Development | 开发

### Install Development Dependencies | 安装开发依赖

```bash
pip install -e ".[dev]"
```

### Run Tests | 运行测试

```bash
pytest tests/ -v
```

### Test Coverage | 测试覆盖率

```bash
pytest tests/ --cov=citation_validator_lite --cov-report=html
```

---

## License | 许可证

Apache License 2.0 - See [LICENSE](LICENSE) file for details.

Apache License 2.0 - 详见 [LICENSE](LICENSE) 文件。

Copyright 2026 Chance Dean (novelnexusai@outlook.com)

---

## Contributing | 贡献

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

详见 [CONTRIBUTING.md](CONTRIBUTING.md) 了解贡献指南。
