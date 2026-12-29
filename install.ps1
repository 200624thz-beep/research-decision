# Windows PowerShell 5.1 and PowerShell 7+. No administrator rights required.
[CmdletBinding(DefaultParameterSetName = 'Host')]
param(
    [Parameter(Position = 0, ParameterSetName = 'Host')]
    [ValidateSet('codex','claude','claude-code','antigravity','workbuddy','all')]
    [string] $Target,

    [Parameter(ParameterSetName = 'Directory', Mandatory = $true)]
    [ValidateNotNullOrEmpty()]
    [string] $SkillsDir,

    [Parameter(ParameterSetName = 'Host')]
    [ValidateNotNullOrEmpty()]
    [string] $HomeDir = $HOME,

    [switch] $Update
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$name = 'research-decision'
$sourceDir = Join-Path $PSScriptRoot "skills/$name"
$files = @(
    'SKILL.md', 'agents/openai.yaml', 'assets/decision-record.md',
    'references/dispute-search.md', 'references/evidence.md',
    'references/methods.md', 'references/synthesis.md', 'scripts/audit_units.py'
)
foreach ($file in $files) {
    $info = Get-Item -LiteralPath (Join-Path $sourceDir $file) -Force
    if ($info.PSIsContainer -or $info.Length -eq 0) { throw "Incomplete package: $file" }
}
if ($PSCmdlet.ParameterSetName -eq 'Directory') {
    $dirs = @($SkillsDir)
} else {
    if (-not $Target) { throw 'Use .\install.ps1 codex|claude|antigravity|workbuddy|all [-Update] or -SkillsDir PATH' }
    $paths = [ordered]@{
        codex = '.agents/skills'
        claude = '.claude/skills'
        antigravity = '.gemini/config/skills'
        workbuddy = '.workbuddy/skills'
    }
    if ($Target -eq 'claude-code') { $Target = 'claude' }
    $keys = if ($Target -eq 'all') { $paths.Keys } else { $Target }
    $dirs = foreach ($key in $keys) { Join-Path $HomeDir $paths[$key] }
}

function Install-ResearchDecision {
    param([string] $Directory)
    $root = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Directory)
    $dest = Join-Path $root $name
    $existing = Get-Item -LiteralPath $dest -Force -ErrorAction SilentlyContinue
    if ($null -ne $existing) {
        if ($existing.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw "Refusing a link or junction: $dest"
        }
        $entry = Join-Path $dest 'SKILL.md'
        if (-not $existing.PSIsContainer -or
            -not (Test-Path -LiteralPath $entry -PathType Leaf) -or
            -not (Select-String -LiteralPath $entry -Pattern '^name: research-decision\s*$' -Quiet -Encoding UTF8)) {
            throw "Unrecognized existing path: $dest"
        }
        if (-not $Update) {
            Write-Output "Skipped existing $dest (use -Update to back up and replace)"
            return
        }
        if ($existing.FullName -eq (Get-Item -LiteralPath $sourceDir).FullName) {
            throw 'Source and destination are identical'
        }
    }
    $id = [guid]::NewGuid().ToString('N')
    $stage = Join-Path $root ".rd-install.$id"
    $backup = $null
    [void][IO.Directory]::CreateDirectory($stage)
    try {
        foreach ($file in $files) {
            $to = Join-Path $stage $file
            [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($to))
            [IO.File]::Copy((Join-Path $sourceDir $file), $to)
        }
        if ($null -ne $existing) {
            $parent = [IO.Directory]::GetParent($root).FullName
            $backup = Join-Path $parent ".research-decision-backup.$id/$name"
            [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($backup))
            [IO.Directory]::Move($dest, $backup)
            Write-Output "Previous version: $backup"
        }
        try {
            [IO.Directory]::Move($stage, $dest)
        } catch {
            if ($backup -and -not (Test-Path -LiteralPath $dest)) {
                [IO.Directory]::Move($backup, $dest)
            }
            throw
        }
        Write-Output "Installed $dest"
    } finally {
        if ([IO.Directory]::Exists($stage)) { [IO.Directory]::Delete($stage, $true) }
    }
}
foreach ($dir in $dirs) { Install-ResearchDecision $dir }
