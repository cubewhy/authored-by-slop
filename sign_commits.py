#!/usr/bin/env python3
import argparse
import re
from pathlib import Path

import git_filter_repo as fr

TRAILER = b"Co-authored-by: Claude <noreply@anthropic.com>"
PATTERN = re.compile(rb"(?im)^Co-authored-by:\s*Claude\s*<[^>]+>\s*$")


def append_trailer(commit, metadata):
    msg = commit.message
    if PATTERN.search(msg):
        return

    stripped = msg.rstrip(b"\r\n")
    if stripped:
        commit.message = stripped + b"\n\n" + TRAILER + b"\n"
    else:
        commit.message = TRAILER + b"\n"


def confirm_destructive_rewrite(repo_path: Path) -> bool:
    print(f"WARNING: You are about to rewrite the commit history of '{repo_path}'.")
    print(
        "This will alter commit hashes across all affected commits, break existing "
        "local/remote branch histories, and typically require a force-push (--force-with-lease)."
    )
    try:
        answer = input(
            "Are you sure you want to proceed? Type YES to confirm: "
        ).strip()
    except (EOFError, KeyboardInterrupt):
        print("\nOperation canceled.")
        return False
    return answer == "YES"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Append a Claude Co-authored-by trailer to commits missing it (destructive history rewrite)."
    )
    parser.add_argument(
        "repo_dir",
        nargs="?",
        default=".",
        help="Path to the target Git repository (default: current directory '.')",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    repo_path = Path(args.repo_dir).resolve()

    if not repo_path.is_dir():
        raise SystemExit(f"Error: Directory does not exist -> {repo_path}")

    if not confirm_destructive_rewrite(repo_path):
        raise SystemExit("Aborted.")

    opts = fr.FilteringOptions.parse_args(
        ["--force", "--source", str(repo_path), "--target", str(repo_path)]
    )
    fr.RepoFilter(opts, commit_callback=append_trailer).run()
