# 示例文件

这个目录包含了使用 Citation Validator Lite 的示例文件。

## 快速开始

运行以下命令测试工具：

```bash
citation-validator-lite --answer-file examples/answer.txt --sources-file examples/sources.json
```

## 文件说明

- `answer.txt` - 包含引用标记的 AI 回答示例
- `sources.json` - 源文档的 JSON 格式

## 预期结果

运行上述命令后，你应该看到：
- 引用 [1] 和 [2] 被标记为有效（绿色）
- 引用 [3] 被标记为无效（红色删除线 + ❌ Fake Source）

这是因为引用 [3] 的上下文声称"Python was invented in 1995"，但源文档 [3] 实际上是关于 Java 的。
