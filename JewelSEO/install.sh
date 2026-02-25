#!/bin/bash
# JewelSEO Installer for Unix/macOS
# Version: 1.1.0
# Author: Pulpo (Rochdi, Edmonton, Alberta, Canada)
# Usage: chmod +x install.sh && ./install.sh

set -e

echo ""
echo "============================================"
echo "  Installing JewelSEO v1.1.0               "
echo "  The Ultimate Jewelry SEO Skill            "
echo "============================================"
echo ""

# Define paths
CLAUDE_DIR="$HOME/.claude"
SKILLS_DIR="$CLAUDE_DIR/skills"
AGENTS_DIR="$CLAUDE_DIR/agents"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Check if Claude Code directory exists
if [ ! -d "$CLAUDE_DIR" ]; then
    echo "Creating Claude Code directory at $CLAUDE_DIR..."
    mkdir -p "$CLAUDE_DIR"
fi

# Create skills directory
if [ ! -d "$SKILLS_DIR" ]; then
    echo "Creating skills directory..."
    mkdir -p "$SKILLS_DIR"
fi

# Create agents directory
if [ ! -d "$AGENTS_DIR" ]; then
    echo "Creating agents directory..."
    mkdir -p "$AGENTS_DIR"
fi

echo "Installing JewelSEO skills..."

# List of skill folders
SKILL_FOLDERS=(
    "jewelseo"
    "jewelseo-audit"
    "jewelseo-product"
    "jewelseo-schema"
    "jewelseo-images"
    "jewelseo-shopify"
    "jewelseo-local"
    "jewelseo-content"
    "jewelseo-technical"
    "jewelseo-geo"
    "jewelseo-competitor"
    "jewelseo-sitemap"
    "jewelseo-trust"
    "jewelseo-social"
    "jewelseo-plan"
    "jewelseo-suppliers"
    "jewelseo-accessibility"
    "jewelseo-backlinks"
    "jewelseo-international"
    "jewelseo-visual"
)

for folder in "${SKILL_FOLDERS[@]}"; do
    SOURCE="$SCRIPT_DIR/$folder"
    DEST="$SKILLS_DIR/$folder"

    if [ -d "$SOURCE" ]; then
        if [ -d "$DEST" ]; then
            echo "  Updating: $folder"
            rm -rf "$DEST"
        else
            echo "  Installing: $folder"
        fi
        cp -r "$SOURCE" "$DEST"
    else
        echo "  Warning: Source not found: $folder"
    fi
done

echo ""
echo "Installing JewelSEO agents..."

# Copy agent files
if [ -d "$SCRIPT_DIR/agents" ]; then
    for agent_file in "$SCRIPT_DIR/agents"/jewelseo-*.md; do
        if [ -f "$agent_file" ]; then
            agent_name=$(basename "$agent_file")
            echo "  Installing agent: $agent_name"
            cp "$agent_file" "$AGENTS_DIR/$agent_name"
        fi
    done
else
    echo "  Warning: No agents/ folder found"
fi

# Copy scripts folder (Playwright capture + visual analysis scripts)
SCRIPTS_SOURCE="$SCRIPT_DIR/scripts"
SCRIPTS_DEST="$CLAUDE_DIR/jewelseo-scripts"
if [ -d "$SCRIPTS_SOURCE" ]; then
    echo ""
    echo "Installing visual analysis scripts..."
    rm -rf "$SCRIPTS_DEST"
    cp -r "$SCRIPTS_SOURCE" "$SCRIPTS_DEST"
    echo "  Scripts installed to: $SCRIPTS_DEST"
fi

echo ""
echo "============================================"
echo "  JewelSEO v1.1.0 installed successfully!  "
echo "============================================"
echo ""
echo "Get started in Claude Code:"
echo "  /jewelseo help"
echo "  /jewelseo audit https://yourjewelrystore.com"
echo "  /jewelseo quick https://yourjewelrystore.com"
echo ""
echo "Visual analysis (optional — requires Playwright):"
echo "  pip install -r requirements.txt"
echo "  playwright install chromium"
echo "  /jewelseo visual https://yourjewelrystore.com"
echo ""
echo "Skills installed to: $SKILLS_DIR"
echo "Agents installed to: $AGENTS_DIR"
echo ""
echo "Documentation: $SCRIPT_DIR/docs/"
echo ""
