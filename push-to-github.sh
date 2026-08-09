#!/usr/bin/env bash
# ============================================================
#  Push BLOXFORGE to  github.com/connthi/BloxForge
#  and switch on GitHub Pages.
#
#  Run from inside this folder:
#      bash push-to-github.sh
# ============================================================
set -euo pipefail

OWNER="connthi"
REPO="BloxForge"
REMOTE_URL="https://github.com/$OWNER/$REPO.git"
PAGES_URL="https://$OWNER.github.io/$REPO/"

cd "$(dirname "$0")"

echo "============================================================"
echo " Target : $OWNER/$REPO  (public, currently empty)"
echo " Folder : $(pwd)"
echo "============================================================"
echo

# --- 0. Clear stale lock files -------------------------------------------
# The repo was initialised in a sandbox that couldn't clean these up.
# They're empty and safe to remove — no git process is actually running.
if [ -d .git ]; then
  find .git -name "*.lock" -type f -delete 2>/dev/null || true
fi

# --- 1. Make sure the local repo and commit exist -------------------------
if [ ! -d .git ]; then
  echo "==> Initialising git repo..."
  git init -q
fi

git branch -M main 2>/dev/null || true
git config user.name  "Connor Thibault"
git config user.email "conthi@uw.edu"

echo "==> Staging files..."
git add -A

if git rev-parse HEAD >/dev/null 2>&1; then
  if [ -n "$(git status --porcelain)" ]; then
    git commit -q -m "docs: BLOXFORGE master guide" || true
  fi
else
  git commit -q -m "docs: BLOXFORGE master guide v1 — 12 chapters, starter kit, deploy instructions"
fi

echo "    $(git ls-files | wc -l | tr -d ' ') files tracked, $(git rev-list --count HEAD) commit(s)."
echo

# --- 2. Point at the remote ----------------------------------------------
if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "$REMOTE_URL"
else
  git remote add origin "$REMOTE_URL"
fi
echo "==> Remote set to $REMOTE_URL"
echo

# --- 3. Authenticate and push --------------------------------------------
if command -v gh >/dev/null 2>&1; then
  if ! gh auth status >/dev/null 2>&1; then
    echo "==> Signing in to GitHub (a browser window will open)..."
    gh auth login --hostname github.com --git-protocol https --web
  fi
  gh auth setup-git 2>/dev/null || true
  echo "==> Pushing..."
  git push -u origin main
else
  cat <<'NOTE'
==> The GitHub CLI (gh) isn't installed.

    Plain git will still work, but GitHub will ask for a username and a
    Personal Access Token (NOT your account password).

    Easier option — install gh first, then re-run this script:
        macOS:    brew install gh
        Windows:  winget install GitHub.cli

    Continuing with plain git in 5 seconds. Ctrl+C to cancel.
NOTE
  sleep 5
  echo "==> Pushing..."
  git push -u origin main
fi

# --- 4. Turn on GitHub Pages ---------------------------------------------
echo
echo "==> Enabling GitHub Pages..."
if command -v gh >/dev/null 2>&1 && gh auth status >/dev/null 2>&1; then
  if gh api -X POST "repos/$OWNER/$REPO/pages" \
       -f "source[branch]=main" \
       -f "source[path]=/" >/dev/null 2>&1; then
    echo "    Pages enabled."
  else
    echo "    Already enabled, or needs doing by hand:"
    echo "    https://github.com/$OWNER/$REPO/settings/pages"
    echo "    → Source: Deploy from a branch · Branch: main · Folder: / (root)"
  fi
else
  echo "    Do this by hand at https://github.com/$OWNER/$REPO/settings/pages"
  echo "    → Source: Deploy from a branch · Branch: main · Folder: / (root)"
fi

# --- 5. Done --------------------------------------------------------------
cat <<EOF

============================================================
 Done.

   Repo : https://github.com/$OWNER/$REPO
   Site : $PAGES_URL

 Pages takes a minute or two to build the first time.
============================================================

To update it later, from this folder:

   git add .
   git commit -m "docs: whatever changed"
   git push

EOF

# ============================================================
#  MANUAL FALLBACK — if this script fails entirely
#
#    git remote add origin https://github.com/connthi/BloxForge.git
#    git branch -M main
#    git add -A
#    git commit -m "docs: BLOXFORGE master guide v1"
#    git push -u origin main
#
#  Then: repo → Settings → Pages → Source: Deploy from a branch
#        → Branch: main, Folder: / (root) → Save
# ============================================================
