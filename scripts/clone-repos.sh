#!/usr/bin/env bash
set -euo pipefail

# Move to the repository root relative to this script
cd "$(dirname "$0")/.."

# Ensure local working folders exist
mkdir -p brand clients renders work repos

clone_repo() {
  local name="$1"
  local url="$2"
  local target="repos/${name}"

  if [[ -d "${target}" ]]; then
    echo "[skip] ${target} already exists"
    return 0
  fi

  echo "[clone] ${name} <- ${url}"
  git clone --depth 1 "${url}" "${target}"
}

clone_repo "hyperframes" "https://github.com/heygen-com/hyperframes.git"
clone_repo "ghost-editor" "https://github.com/kurbaitaev/ghost-editor.git"
clone_repo "claude-animation-skill" "https://github.com/buildwithhanif/claude-animation-skill.git"
clone_repo "PDoomVideo" "https://github.com/JohnHeibel/PDoomVideo.git"
clone_repo "awesome-opus-5-5-videos" "https://github.com/athemeroy/awesome-opus-5-5-videos.git"
clone_repo "Battle-of-Austerlitz-Film" "https://github.com/WinterArc21/Battle-of-Austerlitz-Film.git"
clone_repo "ClaudeAnimationBase" "https://github.com/JohnHeibel/ClaudeAnimationBase.git"
clone_repo "claude-remotion-skill" "https://github.com/haidrrrry/claude-remotion-skill.git"
clone_repo "claudedesignskills" "https://github.com/freshtechbro/claudedesignskills.git"
clone_repo "capcut-cli" "https://github.com/renezander030/capcut-cli.git"
clone_repo "awesome-ai-motion" "https://github.com/guanmo-ai/awesome-ai-motion.git"
clone_repo "awesome-claude-video-skills" "https://github.com/zhuyansen/awesome-claude-video-skills.git"

echo "Done. Local workspace folders and reference repos are ready."
