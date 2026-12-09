#!/usr/bin/env bash
# Chuyển mọi file trong input/ sang Markdown trong output/
set -e
cd "$(dirname "$0")"
python3 -c "import markitdown" 2>/dev/null || pip install -q -r requirements.txt
python3 .claude/skills/markitdown/scripts/batch_convert.py input output
