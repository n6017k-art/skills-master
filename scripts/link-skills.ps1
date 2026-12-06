# Makes Claude Code see the shared skills by linking .claude/skills -> .agents/skills.
# Uses a directory junction, which needs no admin rights or Developer Mode.
# Run from anywhere:  powershell -ExecutionPolicy Bypass -File scripts/link-skills.ps1

$root   = Split-Path -Parent $PSScriptRoot
$target = Join-Path $root '.agents\skills'
$link   = Join-Path $root '.claude\skills'

New-Item -ItemType Directory -Force (Join-Path $root '.claude') | Out-Null

if (Test-Path $link) {
    $item = Get-Item $link -Force
    if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
        Write-Host ".claude\skills is already linked -> $($item.Target)"
        exit 0
    }
    Write-Error ".claude\skills exists as a real folder. Move its skills into .agents\skills, delete it, then re-run."
    exit 1
}

New-Item -ItemType Junction -Path $link -Target $target | Out-Null
Write-Host "Linked .claude\skills -> .agents\skills"
