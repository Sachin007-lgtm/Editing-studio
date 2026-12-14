#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HF_VERSION="0.9.104"

echo "=== Editing Studio — macOS Setup ==="
echo "Repo: $REPO_ROOT"

# 1. Homebrew check
if ! command -v brew >/dev/null 2>&1; then
  echo "[!] Homebrew not found. Install it first:"
  echo '    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
  exit 1
fi

# Ensure Homebrew is on PATH (Apple Silicon & Intel)
if [ -x /opt/homebrew/bin/brew ]; then
  eval "$(/opt/homebrew/bin/brew shellenv)"
elif [ -x /usr/local/bin/brew ]; then
  eval "$(/usr/local/bin/brew shellenv)"
fi

echo ""
echo "--- 1/6 Installing system dependencies (ffmpeg, node@22, python@3.12, yt-dlp, gh) ---"
brew install ffmpeg node@22 python@3.12 yt-dlp gh || true

# Link node@22 if node is missing or older than 20
if ! command -v node >/dev/null 2>&1 || [ "$(node -v | sed 's/v//' | cut -d. -f1)" -lt 20 ]; then
  export PATH="$(brew --prefix node@22)/bin:$PATH"
  echo 'export PATH="$(brew --prefix node@22)/bin:$PATH"' >> "${HOME}/.zshrc"
fi

echo ""
echo "--- 2/6 Initializing git submodules (youtube-research-skills) ---"
if [ -f "$REPO_ROOT/.gitmodules" ]; then
  git -C "$REPO_ROOT" submodule update --init --recursive || true
fi

echo ""
echo "--- 3/6 Creating Python virtual environment (.venv) & installing packages ---"
PY_BIN="$(command -v python3.12 || command -v python3)"
if [ ! -d "$REPO_ROOT/.venv" ]; then
  "$PY_BIN" -m venv "$REPO_ROOT/.venv"
fi
"$REPO_ROOT/.venv/bin/pip" install --upgrade pip
"$REPO_ROOT/.venv/bin/pip" install -r "$REPO_ROOT/requirements.txt"

echo ""
echo "--- 4/6 Installing HyperFrames v${HF_VERSION} & headless Chromium ---"
npm install -g "hyperframes@${HF_VERSION}"
hyperframes browser ensure

echo ""
echo "--- 5/6 Installing global HyperFrames skills into ~/.gemini/config/skills ---"
mkdir -p "${HOME}/.gemini/config/skills"
for skill in hyperframes hyperframes-cli; do
  if [ -d "$REPO_ROOT/.agents/skills/$skill" ]; then
    rm -rf "${HOME}/.gemini/config/skills/$skill"
    cp -R "$REPO_ROOT/.agents/skills/$skill" "${HOME}/.gemini/config/skills/$skill"
    echo "  installed ~/.gemini/config/skills/$skill"
  fi
done

echo ""
echo "--- 6/6 Verifying installation ---"
echo "  ffmpeg      : $(ffmpeg -version | head -n 1)"
echo "  node        : $(node -v)"
echo "  python      : $("$REPO_ROOT/.venv/bin/python" --version)"
echo "  yt-dlp      : $(yt-dlp --version)"
echo "  gh          : $(gh --version | head -n 1)"
echo "  hyperframes : $(hyperframes --version 2>/dev/null || echo 'installed via npm')"

echo ""
echo "=== Setup complete! ==="
echo "Next steps:"
echo "  1. Activate Python env in your terminal:  source .venv/bin/activate"
echo "  2. Open this folder in Antigravity or Claude Code (all .agents/skills/ load automatically)."
echo "  3. Optional cloud render login — see MAC_SETUP.md for GCP Cloud Run, AWS Lambda, Modal, and GitHub Actions."
