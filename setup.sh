#!/usr/bin/env bash
set -euo pipefail

echo "Setting up Tasker CLI..."

if command -v python &> /dev/null; then
    PY_CMD="python"
elif command -v python3 &> /dev/null; then
    PY_CMD="python3"
else
    echo "Error: Python is not installed." >&2
    exit 1
fi

echo "Found Python: $($PY_CMD --version)"

chmod +x tasker.py

echo "Running quick check..."
$PY_CMD tasker.py --help

echo "Setup complete! You can now run: $PY_CMD tasker.py list"