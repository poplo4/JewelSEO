#!/bin/bash
# JewelSEO Uninstaller for Unix/macOS
# Version: 1.1.0

CLAUDE_DIR="$HOME/.claude"
SKILLS_DIR="$CLAUDE_DIR/skills"
AGENTS_DIR="$CLAUDE_DIR/agents"

echo "Uninstalling JewelSEO..."

SKILL_FOLDERS=(
    "jewelseo" "jewelseo-audit" "jewelseo-product" "jewelseo-schema"
    "jewelseo-images" "jewelseo-shopify" "jewelseo-local" "jewelseo-content"
    "jewelseo-technical" "jewelseo-geo" "jewelseo-competitor" "jewelseo-sitemap"
    "jewelseo-trust" "jewelseo-social" "jewelseo-plan" "jewelseo-suppliers"
    "jewelseo-accessibility" "jewelseo-backlinks" "jewelseo-international"
    "jewelseo-visual"
)

for folder in "${SKILL_FOLDERS[@]}"; do
    PATH_TO_REMOVE="$SKILLS_DIR/$folder"
    if [ -d "$PATH_TO_REMOVE" ]; then
        rm -rf "$PATH_TO_REMOVE"
        echo "  Removed: $folder"
    fi
done

# Remove agent files
for agent_file in "$AGENTS_DIR"/jewelseo-*.md; do
    if [ -f "$agent_file" ]; then
        rm "$agent_file"
        echo "  Removed agent: $(basename $agent_file)"
    fi
done

# Remove scripts folder
SCRIPTS_PATH="$CLAUDE_DIR/jewelseo-scripts"
if [ -d "$SCRIPTS_PATH" ]; then
    rm -rf "$SCRIPTS_PATH"
    echo "  Removed: jewelseo-scripts"
fi

echo ""
echo "JewelSEO has been uninstalled."
echo ""
