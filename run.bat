@echo off
echo =========================================
echo  KHOI DONG HE THONG MULTI-AGENT LANGGRAPH
echo =========================================
echo.

REM Kich hoat moi truong ao Python
call .\.venv\Scripts\activate.bat

REM Set encoding UTF-8 de khong bi loi text tieng Viet tren Windows
set PYTHONIOENCODING=utf-8

REM Chay file chinh
py main.py

echo.
echo =========================================
echo  DA CHAY XONG! Kiem tra thu muc 'output'
echo =========================================
pause
