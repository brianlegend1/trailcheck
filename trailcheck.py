"""Check simple relative links in Markdown without network access."""
import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


def issues(doc):
    fence = ""
    for number, line in enumerate(doc.read_text(encoding="utf-8-sig").splitlines(), 1):
        if fence:
            if re.fullmatch(re.escape(fence[0]) + "{" + str(len(fence)) + ",}", line.strip()):
                fence = ""
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening[1]
            continue
        line = re.sub(r"`[^`]*`", "", line)
        for match in re.finditer(
            r'\]\(\s*(?:<([^>]*)>|([^\s()<>]+))'
            r"""(?:\s+(?:"[^"]*"|'[^']*'|\([^()]*\)))?\s*\)""", line
        ):
            raw = match[1] or match[2]
            if not raw or raw.startswith(("/", "\\")):
                continue
            try:
                url = urlsplit(raw)
                target = Path(unquote(url.path))
                if url.scheme or not url.path or target.anchor:
                    continue
                if not (doc.parent / target).exists():
                    yield f"{doc}:{number}: missing {raw}"
            except (OSError, ValueError) as error:
                yield f"{doc}:{number}: {error}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, nargs="?", default=Path.cwd())
    root = parser.parse_args().path
    docs = sorted(root.rglob("*.md")) if root.is_dir() else [root]
    if not docs:
        parser.error("No Markdown files found")
    count = 0
    for doc in docs:
        try:
            for issue in issues(doc):
                print(issue)
                count += 1
        except (OSError, UnicodeError) as error:
            parser.error(f"{doc}: {error}")
    print(f"Checked {len(docs)} file(s), found {count} issue(s).")
    return int(count > 0)


if __name__ == "__main__":
    raise SystemExit(main())
