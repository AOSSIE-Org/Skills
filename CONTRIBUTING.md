# Contributing to AOSSIE Skills

⭐ First off, thank you for considering contributing to **AOSSIE Skills** (Skills Core)! ⭐

We welcome contributions from everyone. By participating in this project, you agree to abide by our Code of Conduct.

## IMPORTANT: Discord Communication is Mandatory

**All project communication MUST happen on Discord. We do not pay attention to GitHub notifications.**

- Join our [Discord server](https://discord.gg/hjUhu33uAn) before starting any work
- Post your PR/issue updates in the [project's Discord channel](https://discord.com/channels/1022871757289422898/1458764598562783323) (**MANDATORY**)
- All discussions, questions, and updates should be on Discord
- GitHub is for code only - Discord is for communication

**PRs without Discord updates will not be reviewed or may face delays.**

## Table of Contents

- [How Can I Contribute?](#how-can-i-contribute)
- [Coding with AI](#coding-with-ai)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Pull Request Guidelines](#pull-request-guidelines)
- [Code Style Guidelines](#code-style-guidelines)
- [Debugging Pre-commit Hooks](#debugging-pre-commit-hooks)
- [Community Guidelines](#community-guidelines)

## 🤝 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- Clear and descriptive title
- Steps to reproduce the issue
- Expected behavior vs actual behavior
- Screenshots/Video (if applicable)
- Environment details (OS, browser, versions, etc.)

### Suggesting Features

Feature suggestions are welcome! Please:

- Check if the feature has already been suggested
- Check [GLOSSARY.md](./GLOSSARY.md) and existing skill folders so you do not duplicate an existing skill's trigger scope
- Provide a clear description of the skill or improvement
- Explain why it would be useful across the AOSSIE Skills Ecosystem
- Include examples of when the skill should trigger

### Contributing Code or Skills

1. **Read `AGENTS.md` First**: Review [AGENTS.md](./AGENTS.md) and [Brand.md](./Brand.md) to understand the repository's public interface and terminology rules.
2. **Submit an Issue First**: For features, bugs, or enhancements, create an issue first.
3. **Get Assigned**: Wait to be assigned before starting work (preferable).
4. **Submit Your PR**: Once assigned, create a PR addressing the issue.
5. **Unrelated PRs**: Pull requests unrelated to issues may be closed or take longer to review.

## 🤖 Coding with AI

We accept the use of AI-powered tools (GitHub Copilot, ChatGPT, Claude, Cursor, etc.) for contributions, whether for code, tests, or documentation.

⚠️ However, transparency is required: if you use AI assistance, please mention it in your PR description. This helps maintainers during code review and ensures the quality of contributions. See also [`GIT-DIS-AIPolicy/SKILL.md`](./GIT-DIS-AIPolicy/SKILL.md).

What we expect:
- **Disclose AI usage**: Specify the tool used (e.g., "Used GitHub Copilot for autocompletion" or "Drafted initial skill documentation with Claude").
- **Specify the scope**: Indicate which parts of your contribution involved AI assistance.
- **Review AI-generated content**: Ensure you understand and have verified any AI-generated code, scripts, or skill definitions before submitting.

## 🚀 Getting Started

### Prerequisites

- **Git** for version control
- **Python 3.x** (only required if running the `InteractiveSimulation` demo locally or runnable scripts under `<skill-name>/scripts/`)
- **pre-commit** (optional, recommended for running repository hygiene checks locally)

Editing or adding `SKILL.md` files and documentation requires **no build step or Node.js/npm setup** — skills are plain Markdown files consumed directly by sync scripts in downstream AOSSIE repositories.

### Setup

1. **Fork the Repository**
   ```bash
   # Click the 'Fork' button at the top right of https://github.com/AOSSIE-Org/Skills
   ```

2. **Clone Your Fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/Skills.git
   cd Skills
   ```

3. **Add Upstream Remote**
   ```bash
   git remote add upstream https://github.com/AOSSIE-Org/Skills.git
   ```

4. **Run the Interactive Simulation (Optional)**
   `InteractiveSimulation/` is a standalone static demo app (separate from the skill catalog). To preview it locally:
   ```bash
   cd InteractiveSimulation
   python -m http.server 8000
   ```
   Then open `http://localhost:8000` in your browser.

## 🔄 Development Workflow

### 1. Create a Feature Branch

Always work on a new branch, never on `main`:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
# or
git checkout -b docs/your-doc-update
```

### 2. Make Your Changes

- Follow the repository layout and `SKILL.md` frontmatter schema described in [AGENTS.md](./AGENTS.md) (`<skill-name>/SKILL.md`, optional `references/`, optional `scripts/`).
- Treat folder names, frontmatter fields (`name`, `description`), and `references/` paths as a **public interface** — renaming or moving them breaks downstream sync scripts in **Skill Bot**, **PR Dashboard**, and project repositories until they re-sync.
- Keep `SKILL.md` concise and move detailed reference material into `references/`.
- Do not hand-edit `checklist-status.json`; it is generated by the OpenSSF checklist tooling referenced in [BestPracticesChecklist.md](./BestPracticesChecklist.md).

### 3. Validate Your Changes

Run local checks appropriate to the files you edited:

```bash
# Run pre-commit hooks (YAML/JSON/TOML syntax, whitespace, line endings, secrets)
pre-commit run --all-files

# If you modified InteractiveSimulation/, verify it serves cleanly locally
cd InteractiveSimulation && python -m http.server 8000
```

In addition, manually verify:
- Every `SKILL.md` has valid YAML frontmatter with `name` (kebab-case, prefixed with `aossie-` for org-wide skills) and `description` (written as a trigger condition).
- All relative links (`./GLOSSARY.md`, `references/...`) resolve to existing files.
- Any new load-bearing **bolded term** is defined in [GLOSSARY.md](./GLOSSARY.md).
- If you edited files under `<skill-name>/scripts/`, run those scripts directly to verify they behave as expected.

### 4. Commit Your Changes

Write clear, concise commit messages:

```bash
git add .
git commit -m "feat: add new org-wide skill"
# or
git commit -m "docs: update contributing guidelines"
```

**Commit Message Format:**
- `feat:` for new features or skills
- `fix:` for bug fixes
- `docs:` for documentation changes
- `style:` for formatting changes
- `refactor:` for restructuring without changing behavior
- `test:` for adding tests
- `chore:` for maintenance tasks

### 5. Keep Your Branch Updated

```bash
git fetch upstream
git rebase upstream/main
```

### 6. Push Your Changes

```bash
git push origin feature/your-feature-name
```

## 📤 Pull Request Guidelines

### Before Submitting

- [ ] Your changes follow [AGENTS.md](./AGENTS.md), [Brand.md](./Brand.md), and [GLOSSARY.md](./GLOSSARY.md)
- [ ] You have validated changed files (pre-commit checks, frontmatter, links, and `InteractiveSimulation/` if touched)
- [ ] You have updated relevant documentation (`README.md`, `GLOSSARY.md`, etc.)
- [ ] Your commits are clean and well-organized
- [ ] You have rebased with the latest `upstream/main`
- [ ] You have disclosed any AI assistance used

### Submitting a Pull Request

1. Go to [AOSSIE-Org/Skills](https://github.com/AOSSIE-Org/Skills) on GitHub.
2. Click **New Pull Request** and select your fork and branch.
3. Fill out the [PR template](./.github/PULL_REQUEST_TEMPLATE.md), including:
   - Linked issue (`Fixes #<issue_number>`)
   - Clear description of changes (note if downstream `org-wide-skills/` mirrors will need to re-sync)
   - Screenshots or recordings (for `InteractiveSimulation/` UI changes)
   - Validation steps performed and AI usage disclosure

### After Submission

- Post your PR in the project's Discord channel for visibility (**IMPORTANT**)
- Respond to review comments promptly
- Make requested changes in new commits
- Be patient — maintainers will review when available
- Use `[WIP]` in your PR title for incomplete PRs. Don't use this as a way to gatekeep; focus on one change until it gets merged.

### Reviewing PRs

- Instead of opening duplicate PRs, help review and improve existing ones.
- When reviewing, assess whether the change is actually necessary before diving into implementation details and functionality testing.

## 📝 Code Style Guidelines

### Skills & Markdown (`SKILL.md`, `README.md`, `docs`)

- Follow terminology and capitalization rules in [Brand.md](./Brand.md) (e.g., **AOSSIE Skills Ecosystem**, **Skills Core**, **PR Dashboard**, **Skill Bot**, **Skill Updater**, `` `AGENTS.md` ``, `` `.agents` ``, **local-first**, **zero knowledge loss**).
- Write each skill's `description` frontmatter as an agent trigger condition, not a feature summary.
- Keep `SKILL.md` short and push detailed guidelines into `references/`.
- Follow [`.editorconfig`](./.editorconfig): UTF-8, LF line endings, final newline, and preserve significant trailing spaces only in `.md` files where intentional.

### Scripts (`<skill-name>/scripts/`, `InteractiveSimulation/`)

- Keep functions small and focused, avoid code duplication, and remove debug logs before committing.
- For **Python**: follow PEP 8, use type hints where applicable, and write docstrings for functions/classes.
- For **JavaScript/HTML/CSS** (such as `InteractiveSimulation/`): use ES6+ syntax, prefer `const` over `let`, and avoid `var`.

## 🔧 Debugging Pre-commit Hooks

Pre-commit hooks help maintain code quality by running automated checks before each commit. This repository uses [`.pre-commit-config.yaml`](./.pre-commit-config.yaml).

### Initial Setup

```bash
pip install pre-commit
pre-commit install
```

### Common Errors and Solutions

#### 1. **Pre-commit Hook Failed: Trailing Whitespace**

**Error:**
```text
Trim Trailing Whitespace.................................................Failed
- hook id: trailing-whitespace
- exit code: 1
- files were modified by this hook
```

**Solution:**
```bash
# Pre-commit automatically fixes this. Just re-stage and commit:
git add .
git commit -m "your message"
```

#### 2. **Pre-commit Hook Failed: End of File Fixer**

**Error:**
```text
Fix End of Files.........................................................Failed
- hook id: end-of-file-fixer
- exit code: 1
- files were modified by this hook
```

**Solution:**
```bash
# Files are automatically fixed. Re-add and commit:
git add .
git commit -m "your message"
```

#### 3. **Pre-commit Hook Failed: Check YAML/JSON/TOML**

**Error:**
```text
Check Yaml..........................................Failed
- hook id: check-yaml
- exit code: 1

File .github/workflows/test.yml: mapping values are not allowed here
```

**Solution:**
Fix the syntax error at the reported line number (indentation, missing colons, or invalid characters), then re-stage and commit.

#### 4. **Pre-commit Hook Failed: Detect Secrets**

**Error:**
```text
detect-secrets...........................................................Failed
- hook id: detect-secrets
- exit code: 1
```

**Solution:**
Remove any hardcoded secrets and load them from environment variables instead.

#### 5. **Pre-commit Hook Failed: Mixed Line Endings**

**Error:**
```text
Mixed line ending........................................................Failed
- hook id: mixed-line-ending
- exit code: 1
```

**Solution:**
```bash
# Automatically fixed to LF. Re-add and commit:
git add .
git commit -m "your message"
```

#### 6. **Pre-commit Hook Failed: Large Files & Merge Conflict Markers**

- For `check-added-large-files`: remove unintended large binaries with `git rm --cached <file>`.
- For `check-merge-conflict`: resolve `<<<<<<<`, `=======`, and `>>>>>>>` markers and re-stage.

### Running Pre-commit Manually

```bash
# Run all hooks on all files
pre-commit run --all-files

# Run a specific hook
pre-commit run check-yaml --all-files
```

## 🌟 Community Guidelines

### Communication

- Be respectful and inclusive
- Provide constructive feedback
- Help others when you can
- Ask questions — no question is too small!

### Progress Updates

- If your work is taking longer than expected, comment on Discord with updates
- Issues should be completed within 5–30 days depending on complexity
- If you can no longer work on an issue, let maintainers know on Discord

### Getting Help

- Check existing documentation (`AGENTS.md`, `README.md`, `GLOSSARY.md`) first
- Search closed issues for similar problems
- Ask on [Discord](https://discord.gg/hjUhu33uAn)
- Tag maintainers on Discord if your PR is unattended for 1–2 weeks

## 🎯 Issue Assignment

- One contributor per issue (unless specified otherwise)
- If there are no active PRs for an issue for 2+ days, mention your intent under the issue and begin
- Avoid working on issues which are assigned to someone, even if they are inactive
- Check for existing PRs before starting to avoid duplication, as there may be PRs that didn't mention the related issue

Thank you for contributing to AOSSIE Skills! Your efforts help make this project better for everyone. 🚀
