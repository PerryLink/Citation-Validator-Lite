<!-- perrylink-dsh-ported-banner -->
> **Status: Reference Archive — Active development moved to `PerryLink/dsh-library`.**
> 核心能力已迁入 `dsh-library` 持续演进，本仓作为独立 Python 参考实现归档保存。

<div align="center">

# Citation-Validator-Lite
[![Gitee](https://img.shields.io/badge/Gitee-mirror-c71d23?logo=gitee)](https://gitee.com/perrylink/citation-validator-lite)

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

**answer.txt:**

```text
According to [1], Python is a high-level programming language that emphasizes code readability.
Python was created by Guido van Rossum and first released in [2], and it has become one of the most popular programming languages.
However, [3] incorrectly states that Python was invented in 1995.
```

**sources.json:**

```json
{
  "1": "Python is a high-level, interpreted programming language that emphasizes code readability and simplicity.",
  "2": "Python was created by Guido van Rossum and first released in 1991.",
  "3": "Java was released in 1995 by Sun Microsystems."
}
```

Here citation `[3]` does not match its source, so it is flagged as fake.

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

Built with Click, FuzzyWuzzy + python-Levenshtein, and Rich; tests use pytest.

## Development

```bash
pip install -e ".[dev]"
pytest tests/ -v
```

## Related

- [dsh-library](https://github.com/PerryLink/dsh-library) — the DSH plugin this tool was ported into
- [PerryLink](https://github.com/PerryLink) — the PerryLink DSH Plugin Family

## License

[Apache License 2.0](LICENSE) © 2026 PerryLink
