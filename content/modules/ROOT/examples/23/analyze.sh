#!/bin/bash
echo "=== Code Review ==="
cat "$1" | deepagents --skill code-reviewer -n "review this code" -q

echo ""
echo "=== Beginner Explanation ==="
cat "$1" | deepagents --skill code-explainer -n "explain for a beginner" -q
