#!/usr/bin/env bash
# Secure one-command deploy for the GitHub Pages site.
# Authenticate with `gh auth login` first; never put tokens in URLs or files.
set -euo pipefail

command -v gh >/dev/null || { echo "GitHub CLI (gh) is required: https://cli.github.com/" >&2; exit 1; }
gh auth status >/dev/null 2>&1 || { echo "Run 'gh auth login' first." >&2; exit 1; }
OWNER="$(gh api user --jq .login)"
REPO="${OWNER}.github.io"
TARGET="https://github.com/${OWNER}/${REPO}.git"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  git init -q
  git config user.name "$OWNER"
  git config user.email "${OWNER}@users.noreply.github.com"
fi

git add -A
if ! git diff --cached --quiet; then
  git commit -m "Deploy GEO site"
fi
git branch -M main

if gh repo view "${OWNER}/${REPO}" >/dev/null 2>&1; then
  ORIGIN="$(git remote get-url origin 2>/dev/null || true)"
  if [[ -z "$ORIGIN" ]]; then
    echo "Repository ${OWNER}/${REPO} already exists. Clone it first; refusing to create a remote or overwrite it." >&2
    exit 1
  fi
  ORIGIN_CLEAN="${ORIGIN%.git}"
  TARGET_CLEAN="${TARGET%.git}"
  if [[ "$ORIGIN_CLEAN" != "$TARGET_CLEAN" ]]; then
    echo "The existing origin is not $TARGET; refusing to push." >&2
    exit 1
  fi
  git push -u origin main
else
  if git remote get-url origin >/dev/null 2>&1; then
    echo "An origin remote is already configured; refusing to change it." >&2
    exit 1
  fi
  gh repo create "$REPO" --public --source=. --remote=origin --push
fi

# Best-effort Pages enablement; a workflow run still requires Pages source=GitHub Actions.
if ! gh api "repos/${OWNER}/${REPO}/pages" >/dev/null 2>&1; then
  gh api --method POST "repos/${OWNER}/${REPO}/pages" -f build_type=workflow >/dev/null 2>&1 || true
fi

echo "Pushed to $TARGET"
echo "Pages: https://${OWNER}.github.io"
echo "If deployment is not enabled yet, select GitHub Actions at repository Settings > Pages."
