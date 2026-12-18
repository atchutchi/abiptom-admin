"""Read-only documentation impact detector for Git diffs.

Run: python3 tools/knowledge_ai/impact.py --changes changes.txt --articles docs/knowledge
No network, no writes, no AI calls. Exit code 0 even when articles are flagged.
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

SUPPORTED = {".md", ".mdx"}
def tokens(value: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", value.lower()) if len(t) >= 3}

def assess(changed_paths: list[str], articles_dir: Path) -> list[dict]:
    results = []
    for article in sorted(articles_dir.rglob("*")):
        if not article.is_file() or article.suffix.lower() not in SUPPORTED:
            continue
        content = article.read_text(encoding="utf-8")
        title = article.stem.replace("-", " ").replace("_", " ")
        # Explicit links in Markdown take precedence; token similarity is only a hint.
        matched = [path for path in changed_paths if path and path in content]
        if not matched:
            doc_tokens = tokens(title)
            matched = [path for path in changed_paths if len(doc_tokens & tokens(path)) >= 2]
        if matched:
            results.append({"article": str(article), "status": "review_required",
                            "changed_files": sorted(set(matched)),
                            "reason": "explicit_reference" if any(p in content for p in matched) else "title_overlap"})
    return results

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--changes", type=Path, required=True)
    parser.add_argument("--articles", type=Path, required=True)
    args = parser.parse_args()
    if not args.changes.is_file() or not args.articles.is_dir():
        parser.error("Changes file and articles directory must exist")
    changes = [line.strip() for line in args.changes.read_text(encoding="utf-8").splitlines() if line.strip()]
    print(json.dumps({"changed_files": len(changes), "flagged_articles": assess(changes, args.articles)},
                     ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
