#!/bin/bash
echo "========================================="
echo " KHOI DONG HE THONG MULTI-AGENT LANGGRAPH"
echo "========================================="
echo ""

# Kich hoat moi truong ao
source .venv/Scripts/activate

# Set encoding UTF-8
export PYTHONIOENCODING="utf-8"

# Chay file chinh bang py hoac python
py main.py || python main.py

echo ""
echo "========================================="
echo " DA CHAY XONG! Kiem tra thu muc 'output' "
echo "========================================="
