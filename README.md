# Chuyển tài liệu sang Markdown (tiết kiệm token cho Claude)

Dùng thư viện [MarkItDown](https://github.com/microsoft/markitdown) để đổi PDF, Word, Excel, PowerPoint, CSV, HTML... sang Markdown.

## Cách dùng

1. Bỏ file cần chuyển vào thư mục `input/` (có thể có thư mục con).
2. Chạy:

   ```bash
   ./convert.sh
   ```

3. Lấy kết quả `.md` trong thư mục `output/` (giữ nguyên cấu trúc thư mục).

Lần đầu chạy, script tự cài thư viện từ `requirements.txt` (cần Python 3.10+).

## Đổi một file lẻ

```bash
markitdown input/baocao.pdf -o output/baocao.md
```

## Với Claude Code

Skill `markitdown` nằm ở `.claude/skills/markitdown/`. Chỉ cần nói "đổi file X sang markdown" là Claude tự dùng.
