# Contributing to Citation Validator Lite

## Project Status | 项目状态

This is currently a personal project maintained by Chance Dean ([@PerryLink](https://github.com/PerryLink)). While contributions are welcome, please note that this project is primarily developed and maintained by a single person.

这是一个由 Chance Dean ([@PerryLink](https://github.com/PerryLink)) 维护的个人项目。虽然欢迎贡献，但请注意这个项目主要由一个人开发和维护。

---

## How to Report Issues | 如何报告问题

If you encounter a bug or have a feature request, please:

如果你遇到 bug 或有功能请求，请：

1. Check the [existing issues](https://github.com/PerryLink/citation-validator-lite/issues) to avoid duplicates | 检查[现有问题](https://github.com/PerryLink/citation-validator-lite/issues)以避免重复
2. Create a new issue with a clear title and description | 创建一个新问题，包含清晰的标题和描述
3. Include:
   - Steps to reproduce the issue | 重现问题的步骤
   - Expected behavior | 期望的行为
   - Actual behavior | 实际的行为
   - Python version and OS | Python 版本和操作系统
   - Relevant code snippets or error messages | 相关代码片段或错误信息

---

## Development Environment Setup | 开发环境搭建

### Prerequisites | 前置要求

- Python 3.8 or higher | Python 3.8 或更高版本
- Git

### Setup Steps | 设置步骤

1. Fork and clone the repository | Fork 并克隆仓库：

```bash
git clone https://github.com/PerryLink/citation-validator-lite.git
cd citation-validator-lite
```

2. Create a virtual environment | 创建虚拟环境：

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install the package in editable mode with development dependencies | 以可编辑模式安装包及开发依赖：

```bash
pip install -e ".[dev]"
```

4. Verify the installation | 验证安装：

```bash
pytest tests/ -v
```

---

## Code Standards | 代码规范

This project follows [PEP 8](https://peps.python.org/pep-0008/) style guidelines.

本项目遵循 [PEP 8](https://peps.python.org/pep-0008/) 代码风格指南。

### Formatting | 代码格式化

We use `black` for code formatting with a line length of 100 characters:

我们使用 `black` 进行代码格式化，行长度为 100 个字符：

```bash
black src/ tests/
```

### Linting | 代码检查

We use `ruff` for linting:

我们使用 `ruff` 进行代码检查：

```bash
ruff check src/ tests/
```

### Before Committing | 提交前

Run these commands to ensure code quality:

运行这些命令以确保代码质量：

```bash
# Format code | 格式化代码
black src/ tests/

# Check linting | 检查代码
ruff check src/ tests/

# Run tests | 运行测试
pytest tests/ -v

# Check test coverage | 检查测试覆盖率
pytest tests/ --cov=citation_validator_lite --cov-report=term-missing
```

---

## Pull Request Process | 提交 Pull Request 的流程

1. Create a new branch for your feature or bugfix | 为你的功能或 bug 修复创建新分支：

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bugfix-name
```

2. Make your changes and commit them with clear, descriptive messages | 进行更改并使用清晰、描述性的提交信息：

```bash
git add .
git commit -m "Add feature: description of your changes"
```

3. Push your branch to your fork | 推送分支到你的 fork：

```bash
git push origin feature/your-feature-name
```

4. Open a Pull Request with:
   - A clear title summarizing the change | 清晰的标题总结更改
   - A description of what changed and why | 描述更改了什么以及为什么
   - Reference to any related issues | 引用相关问题
   - Screenshots or examples if applicable | 如果适用，提供截图或示例

5. Wait for review and address any feedback | 等待审查并处理任何反馈

---

## Testing Guidelines | 测试指南

- Write tests for new features and bug fixes | 为新功能和 bug 修复编写测试
- Ensure all tests pass before submitting a PR | 在提交 PR 前确保所有测试通过
- Aim for high test coverage (>80%) | 追求高测试覆盖率（>80%）
- Place test files in the `tests/` directory | 将测试文件放在 `tests/` 目录中
- Name test files with the `test_` prefix | 测试文件名使用 `test_` 前缀

---

## Questions? | 有问题？

If you have questions about contributing, feel free to:

如果你对贡献有疑问，可以：

- Open an issue for discussion | 开启一个问题进行讨论
- Contact the maintainer at novelnexusai@outlook.com | 联系维护者：novelnexusai@outlook.com

---

Thank you for contributing to Citation Validator Lite! 🎉

感谢你为 Citation Validator Lite 做出贡献！🎉
