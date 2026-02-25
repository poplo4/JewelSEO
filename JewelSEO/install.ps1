# JewelSEO Installer for Windows (PowerShell)
# Version: 1.1.0
# Author: Pulpo (Rochdi, Edmonton, Alberta, Canada)
# Usage: Right-click install.ps1 > Run with PowerShell

$ErrorActionPreference = "Stop"

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  Installing JewelSEO v1.1.0               " -ForegroundColor Cyan
Write-Host "  The Ultimate Jewelry SEO Skill            " -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Define paths
$ClaudeDir = "$env:USERPROFILE\.claude"
$SkillsDir = "$ClaudeDir\skills"
$AgentsDir = "$ClaudeDir\agents"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Check if Claude Code is installed
if (-not (Test-Path $ClaudeDir)) {
    Write-Host "Claude Code directory not found at: $ClaudeDir" -ForegroundColor Yellow
    Write-Host "Creating Claude Code directory..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $ClaudeDir -Force | Out-Null
}

# Create skills directory if it doesn't exist
if (-not (Test-Path $SkillsDir)) {
    Write-Host "Creating skills directory..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $SkillsDir -Force | Out-Null
}

# Create agents directory if it doesn't exist
if (-not (Test-Path $AgentsDir)) {
    Write-Host "Creating agents directory..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $AgentsDir -Force | Out-Null
}

Write-Host "Installing JewelSEO skills..." -ForegroundColor Green

# Copy all jewelseo skill folders
$SkillFolders = @(
    "jewelseo",
    "jewelseo-audit",
    "jewelseo-product",
    "jewelseo-schema",
    "jewelseo-images",
    "jewelseo-shopify",
    "jewelseo-local",
    "jewelseo-content",
    "jewelseo-technical",
    "jewelseo-geo",
    "jewelseo-competitor",
    "jewelseo-sitemap",
    "jewelseo-trust",
    "jewelseo-social",
    "jewelseo-plan",
    "jewelseo-suppliers",
    "jewelseo-accessibility",
    "jewelseo-backlinks",
    "jewelseo-international",
    "jewelseo-visual"
)

foreach ($folder in $SkillFolders) {
    $Source = Join-Path $ScriptDir $folder
    $Dest = Join-Path $SkillsDir $folder

    if (Test-Path $Source) {
        if (Test-Path $Dest) {
            Write-Host "  Updating: $folder" -ForegroundColor Yellow
            Remove-Item $Dest -Recurse -Force
        } else {
            Write-Host "  Installing: $folder" -ForegroundColor Green
        }
        Copy-Item $Source $Dest -Recurse -Force
    } else {
        Write-Host "  Warning: Source not found: $folder" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "Installing JewelSEO agents..." -ForegroundColor Green

# Copy all agent files
$AgentFiles = Get-ChildItem -Path (Join-Path $ScriptDir "agents") -Filter "jewelseo-*.md" -ErrorAction SilentlyContinue

if ($AgentFiles) {
    foreach ($agent in $AgentFiles) {
        $Dest = Join-Path $AgentsDir $agent.Name
        Write-Host "  Installing agent: $($agent.Name)" -ForegroundColor Green
        Copy-Item $agent.FullName $Dest -Force
    }
} else {
    Write-Host "  Warning: No agent files found in agents/ folder" -ForegroundColor Yellow
}

# Copy scripts folder (Playwright capture + visual analysis scripts)
$ScriptsSource = Join-Path $ScriptDir "scripts"
$ScriptsDest = Join-Path $ClaudeDir "jewelseo-scripts"
if (Test-Path $ScriptsSource) {
    Write-Host ""
    Write-Host "Installing visual analysis scripts..." -ForegroundColor Green
    if (Test-Path $ScriptsDest) { Remove-Item $ScriptsDest -Recurse -Force }
    Copy-Item $ScriptsSource $ScriptsDest -Recurse -Force
    Write-Host "  Scripts installed to: $ScriptsDest" -ForegroundColor Green
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Green
Write-Host "  JewelSEO v1.1.0 installed successfully!  " -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""
Write-Host "Get started in Claude Code:" -ForegroundColor Cyan
Write-Host "  /jewelseo help" -ForegroundColor White
Write-Host "  /jewelseo audit https://yourjewelrystore.com" -ForegroundColor White
Write-Host "  /jewelseo quick https://yourjewelrystore.com" -ForegroundColor White
Write-Host ""
Write-Host "Visual analysis (optional — requires Playwright):" -ForegroundColor Cyan
Write-Host "  pip install -r requirements.txt" -ForegroundColor White
Write-Host "  playwright install chromium" -ForegroundColor White
Write-Host "  /jewelseo visual https://yourjewelrystore.com" -ForegroundColor White
Write-Host ""
Write-Host "Skills installed to: $SkillsDir" -ForegroundColor Gray
Write-Host "Agents installed to: $AgentsDir" -ForegroundColor Gray
Write-Host ""
Write-Host "Documentation: $ScriptDir\docs\" -ForegroundColor Gray
Write-Host ""
