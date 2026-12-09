@echo off
chcp 65001 >nul
cd /d "%~dp0"
python -c "import markitdown" 2>nul || pip install -r requirements.txt
python .claude\skills\markitdown\scripts\batch_convert.py input output
echo.
pause
