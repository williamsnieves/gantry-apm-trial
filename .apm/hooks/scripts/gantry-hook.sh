#!/bin/sh
exec python3 "${CLAUDE_PROJECT_DIR:-.}/.harness/bin/hook.py" claude
