# JewelSEO Uninstaller for Windows (PowerShell)
# Version: 1.1.0

$ErrorActionPreference = "Stop"

Write-Host ""
Write-Host "============================================" -ForegroundColor Red
Write-Host "  Uninstalling JewelSEO v1.1.0             " -ForegroundColor Red
Write-Host "============================================" -ForegroundColor Red
Write-Host ""

$ClaudeDir = "$env:USERPROFILE\.claude"
$SkillsDir = "$ClaudeDir\skills"
$AgentsDir = "$ClaudeDir\agents"

# Remove skill folders
$SkillFolders = @(
    "jewelseo", "jewelseo-audit", "jewelseo-product", "jewelseo-schema",
    "jewelseo-images", "jewelseo-shopify", "jewelseo-local", "jewelseo-content",
    "jewelseo-technical", "jewelseo-geo", "jewelseo-competitor", "jewelseo-sitemap",
    "jewelseo-trust", "jewelseo-social", "jewelseo-plan", "jewelseo-suppliers",
    "jewelseo-accessibility", "jewelseo-backlinks", "jewelseo-international",
    "jewelseo-visual"
)

foreach ($folder in $SkillFolders) {
    $Path = Join-Path $SkillsDir $folder
    if (Test-Path $Path) {
        Remove-Item $Path -Recurse -Force
        Write-Host "  Removed: $folder" -ForegroundColor Yellow
    }
}

# Remove agent files
$AgentFiles = Get-ChildItem -Path $AgentsDir -Filter "jewelseo-*.md" -ErrorAction SilentlyContinue
foreach ($agent in $AgentFiles) {
    Remove-Item $agent.FullName -Force
    Write-Host "  Removed agent: $($agent.Name)" -ForegroundColor Yellow
}

# Remove scripts folder
$ScriptsPath = Join-Path $ClaudeDir "jewelseo-scripts"
if (Test-Path $ScriptsPath) {
    Remove-Item $ScriptsPath -Recurse -Force
    Write-Host "  Removed: jewelseo-scripts" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "JewelSEO has been uninstalled." -ForegroundColor Green
Write-Host ""
