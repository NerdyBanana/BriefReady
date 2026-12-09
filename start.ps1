param([ValidateRange(1024,65535)][int]$Port = 8010)
$ErrorActionPreference = 'Stop'
$taskPython = Join-Path $PSScriptRoot '.venv2\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $taskPython)) {
    throw 'Create .venv2 and install BriefReady_MVP/requirements.txt first. See README.md.'
}
Write-Host "BriefReady: http://127.0.0.1:$Port"
Push-Location (Join-Path $PSScriptRoot 'BriefReady_MVP')
try {
    & $taskPython -m uvicorn app:app --host 127.0.0.1 --port $Port
} finally {
    Pop-Location
}
