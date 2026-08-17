<div align="center">

# Citation-Validator-Lite

**A lightweight CLI tool that validates the citations in RAG model outputs against their source documents using fuzzy matching.**

*Ported into [dsh-library](https://github.com/PerryLink/dsh-library) — part of the PerryLink DSH Plugin Family.*

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

[English](README.md) · [简体中文](README.zh.md)

</div>

---

## What it does

Citation-Validator-Lite extracts citation markers such as `[1]` or `[2]` from an AI-generated answer and checks each one against a dictionary of source documents. It scores the match between the sentence around each citation and the corresponding source using fuzzy string matching, flagging citations below a configurable threshold.

## Features

- Regex extraction of `[1]`, `[2]`, … citation markers
- Fuzzy matching (FuzzyWuzzy partial ratio) with a configurable 0–100 threshold
- Invalid citations rendered with red strikethrough in the terminal
- Answer and sources accepted as text or from files
- Optional JSON output
- Importable as a Python library

## Quick start

Requires Python 3.8+.

```bash
git clone https://github.com/PerryLink/Citation-Validator-Lite.git
cd Citation-Validator-Lite
pip install -e .
```

## Usage

```bash
citation-validator-lite --answer-file answer.txt --sources-file sources.json
```

Sources are a JSON object mapping each citation number to its text:

```json
{
  "1": "Python is a high-level, interpreted programming language that emphasizes code readability.",
  "2": "Guido van Rossum created Python and first released it in 1991."
}
```

| Option | Default | Description |
|--------|---------|-------------|
| `--answer` | — | Answer text |
| `--answer-file` | — | Read the answer from a file |
| `--sources` | — | JSON object of source documents |
| `--sources-file` | — | Read sources from a JSON file |
| `--threshold` | `80` | Match threshold (0–100) |
| `--json` | off | Print results as JSON |

Use it as a library:

```python
from citation_validator_lite import validate_citations

result = validate_citations(answer, sources, threshold=80)
```

## Development

```bash
pip install -e ".[dev]"
pytest tests/ -v
```

## License

[Apache License 2.0](LICENSE) © 2026 PerryLink
