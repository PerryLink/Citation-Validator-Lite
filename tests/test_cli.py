"""CLI 回归测试"""
import json

from click.testing import CliRunner

from citation_validator_lite.cli import main


def test_invalid_citation_uses_documented_marker():
    runner = CliRunner()
    result = runner.invoke(
        main,
        [
            "--answer",
            "Python is a language[2].",
            "--sources",
            json.dumps({"1": "Python is a language."}),
            "--threshold",
            "80",
        ],
    )

    assert result.exit_code == 0
    assert "❌ Fake Source" in result.output
    assert "[X]" not in result.output
