# Connect This Kit to the Actual Roblox Game

This repository is the reusable toolkit; the actual Roblox game remains a separate repository.

## Recommended setup
1. Keep this repository available to Codex as a reference workspace.
2. In the actual game repository, add a small `AGENTS.md` that points to this kit's `AGENTS.md` and the relevant skill files, or copy the selected skill folders into that game repository.
3. Keep game-specific design truth (map decisions, kingdom names, progression rules, current build status) in the game repository, not in this generic kit.
4. Use the `Assets/External/` folder in the game workspace for downloaded packs; do not put large binary assets into the source-only kit unless the repository storage plan allows it.
5. Keep the asset manifest and attribution file in sync between the kit and game repository.

## Codex skill discovery
Codex-compatible skills live at `.agents/skills/<skill-name>/SKILL.md`. Open the relevant skill before a task. If the game repository is the active workspace, make sure the selected skills are present in that workspace or that Codex has the kit repository available as a linked/reference workspace.

## Important
A private GitHub repository does not automatically become available to every Codex workspace. The user must open/clone this repository or explicitly add it as a project/reference. Do not claim the game project can see these files until that connection is made.
