"""CLI 接口模块"""
import json
import sys
import click
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from .core import validate_citations


console = Console()


def load_sources(sources_text: str = None, sources_file: str = None) -> dict:
    """加载源文档"""
    if sources_file:
        with open(sources_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    elif sources_text:
        return json.loads(sources_text)
    else:
        raise click.UsageError("Must provide either --sources or --sources-file")


def display_results(answer: str, validation_result):
    """使用 Rich 显示验证结果"""
    text = Text()
    last_pos = 0

    for result in sorted(validation_result.results, key=lambda x: x.start_pos):
        text.append(answer[last_pos:result.start_pos])
        citation = answer[result.start_pos:result.end_pos]
        if result.is_valid:
            text.append(citation, style="green")
        else:
            text.append(citation, style="red strike")
            text.append(" [X] Fake Source", style="red")
        last_pos = result.end_pos

    text.append(answer[last_pos:])
    console.print(Panel(text, title="Validation Results", border_style="blue"))

    valid_count = sum(1 for r in validation_result.results if r.is_valid)
    invalid_count = len(validation_result.results) - valid_count

    console.print(f"\n[+] Valid: {valid_count}/{len(validation_result.results)}", style="green")
    console.print(f"[-] Invalid: {invalid_count}/{len(validation_result.results)}", style="red")

    if invalid_count > 0:
        console.print("\nInvalid Citations:", style="bold red")
        for result in validation_result.results:
            if not result.is_valid:
                console.print(f"  [{result.number}] - Score: {result.score}% - {result.reason}")
                console.print(f"    Context: {result.context[:80]}...", style="dim")


def display_json(validation_result):
    """以 JSON 格式输出结果"""
    output = {
        "threshold": validation_result.threshold,
        "results": [
            {"number": r.number, "is_valid": r.is_valid, "score": r.score,
             "context": r.context, "reason": r.reason}
            for r in validation_result.results
        ]
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))


@click.command()
@click.option('--answer', help='直接提供 AI 回答文本')
@click.option('--answer-file', type=click.Path(exists=True), help='从文件读取 AI 回答')
@click.option('--sources', help='JSON 格式的源文档字典')
@click.option('--sources-file', type=click.Path(exists=True), help='从 JSON 文件读取源文档')
@click.option('--threshold', default=80, type=int, help='匹配阈值 (0-100)，默认 80')
@click.option('--json', 'output_json', is_flag=True, help='以 JSON 格式输出结果')
def main(answer, answer_file, sources, sources_file, threshold, output_json):
    """Citation Validator Lite - 验证 RAG 模型输出中的引用真实性"""
    try:
        if answer_file:
            with open(answer_file, 'r', encoding='utf-8') as f:
                answer_text = f.read()
        elif answer:
            answer_text = answer
        else:
            raise click.UsageError("Must provide either --answer or --answer-file")

        sources_dict = load_sources(sources, sources_file)
        result = validate_citations(answer_text, sources_dict, threshold)

        if output_json:
            display_json(result)
        else:
            display_results(answer_text, result)

    except Exception as e:
        console.print(f"Error: {str(e)}", style="bold red")
        sys.exit(1)


if __name__ == '__main__':
    main()
