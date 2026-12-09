#!/usr/bin/env bash
# Run every DesignRange check that works offline. Exit non-zero if any fails.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
status=0

step() { printf '\n== %s\n' "$1"; }

step "Repository validator"
python3 tests/validation/validate_repo.py || status=1

step "Script unit tests"
python3 -m unittest discover -s tests/validation -p 'test_*.py' || status=1

step "Claude Code plugin manifest"
if command -v claude >/dev/null 2>&1; then
  claude plugin validate . || status=1
else
  echo "skipped: claude CLI not installed"
fi

step "Agent Skills reference validator (optional)"
if command -v skills-ref >/dev/null 2>&1; then
  skills-ref validate skills/design-range || status=1
else
  echo "skipped: skills-ref not installed (pip install skills-ref)"
fi

echo
if [ "$status" -eq 0 ]; then echo "All checks passed."; else echo "Some checks failed."; fi
exit "$status"
