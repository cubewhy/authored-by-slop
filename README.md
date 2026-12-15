# Co-authored-by: Claude <noreply@anthropic.com>

> ✨ **Elevate your Git commit history with seamless AI attribution.** A fast, idempotent, and zero-friction utility designed to retroactively credit Claude across your repository's commit history.

---

## 🌟 Overview

In the rapidly evolving landscape of AI-assisted software engineering, maintaining transparent and accurate attribution is paramount. **`add_claude_coauthor.py`** leverages the blazing-fast [`git-filter-repo`](https://github.com/newren/git-filter-repo) engine to systematically traverse your Git history and append a standardized `Co-authored-by: Claude <noreply@anthropic.com>` trailer to every eligible commit—automatically skipping commits that already feature Claude attribution.

Whether you're standardizing historical repositories, preparing open-source releases, or ensuring proper co-author recognition on GitHub, this tool delivers clean, deterministic results in seconds.

---

## 🚀 Key Features

- ⚡ **Blazing-Fast History Rewriting**: Powered natively by `git-filter-repo` for near-instantaneous execution across repositories of any scale.
- 🛡️ **Idempotent & Safe Detection**: Intelligently detects existing `Co-authored-by: Claude <...>` trailers (case-insensitive) and skips them to prevent duplicate entries.
- 🧹 **Clean Message Formatting**: Automatically normalizes trailing whitespace and line breaks before injecting the trailer, preserving Git trailer specification compliance.
- 🔒 **Built-in Destructive Guardrails**: Prompts for explicit `YES` confirmation prior to modifying history, safeguarding against accidental overwrites.
- 🎯 **Flexible Target Selection**: Run directly inside your working directory or pass any target repository path as a positional argument.

---

## 📋 Prerequisites

Before getting started, ensure your environment meets the following requirements:

- **Python** `3.8+`
- **Git** `2.22+`
- **`git-filter-repo`** installed and accessible in your Python environment:

```bash
pip install git-filter-repo

```

---

## 🪛 Usage

### 1. Clone this repository

```bash
git clone [https://github.com/your-username/your-repo.git](https://github.com/your-username/your-repo.git)
cd your-repo

```

### 2. Run the script

**Rewrite the current directory's Git repository:**

```bash
python3 add_claude_coauthor.py

```

**Or specify a target repository path explicitly:**

```bash
python3 add_claude_coauthor.py /path/to/your/repository

```

### 3. Confirm execution

When prompted, review the warning carefully and type `YES` to authorize the rewrite:

```text
WARNING: You are about to rewrite the commit history of '/path/to/your/repository'.
This will alter commit hashes across all affected commits, break existing local/remote branch histories, and typically require a force-push (--force-with-lease).
Are you sure you want to proceed? Type YES to confirm: YES

```

---

## ⚠️ Important Caveats

- **History Mutation**: Rewriting commit messages recalculates commit SHA-1/SHA-256 hashes across all modified commits and their descendants.
- **Remote Synchronization**: If the target repository has already been pushed to a remote host (e.g., GitHub, GitLab), you will need to force-push your updated branches:

```bash
git push --force-with-lease --all

```

- **Backup Recommendation**: Always create a backup branch or clone prior to running destructive history operations on production repositories.

Verification: The generation test, breakpoint resume test and uniqueness check of 200 use cases have been actually run, and all passed. All nearly 10 million use cases have not been actually run, nor have the external test adapters been verified.

In addition, unique parameter combinations do not mean unique code coverage paths. This tool is essentially a large-scale combinatorial test generator, not just a traditional smoke testing tool.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
