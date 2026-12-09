#!/usr/bin/env python3
"""Convert every supported file in a folder (recursively) to Markdown.

Usage: python batch_convert.py <input_dir> <output_dir>
"""
import sys
from pathlib import Path

from markitdown import MarkItDown

EXTS = {".pdf", ".docx", ".pptx", ".xlsx", ".xls", ".html", ".htm", ".csv",
        ".json", ".xml", ".epub", ".zip", ".txt", ".jpg", ".jpeg", ".png"}


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    md = MarkItDown()
    ok = fail = 0
    for f in sorted(src.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in EXTS:
            continue
        out = dst / f.relative_to(src).with_suffix(".md")
        out.parent.mkdir(parents=True, exist_ok=True)
        try:
            out.write_text(md.convert(str(f)).text_content, encoding="utf-8")
            print(f"OK   {f} -> {out}")
            ok += 1
        except Exception as e:  # keep going on bad files
            print(f"FAIL {f}: {e}")
            fail += 1
    print(f"\nDone: {ok} converted, {fail} failed")
    return 0 if fail == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
