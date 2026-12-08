param(
    [ValidateSet("user", "project")]
    [string]$Scope = "user"
)

$ErrorActionPreference = "Stop"
$Source = Split-Path -Parent $PSScriptRoot

if ($Scope -eq "project") {
    $TargetRoot = Join-Path (Get-Location) ".agents\skills"
} else {
    $TargetRoot = Join-Path $HOME ".agents\skills"
}

$Target = Join-Path $TargetRoot "professional-writing"
New-Item -ItemType Directory -Force -Path $TargetRoot | Out-Null
if (Test-Path $Target) {
    Write-Host "Existing installation found: $Target"
    Write-Host "Back it up or remove it before reinstalling."
    exit 2
}
Copy-Item $Source $Target -Recurse
Write-Host "Installed Professional Writing Skill to: $Target"
Write-Host "Reload Codex and test with: '请按 Professional Writing Skill 编制一份政企数字化建设方案。'"
