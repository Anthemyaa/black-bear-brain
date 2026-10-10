$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ProjectRoot

if (-not (Test-Path ".venv\Scripts\python.exe")) {
    throw "Ambiente não instalado. Execute .\install.ps1 primeiro."
}

& ".\.venv\Scripts\python.exe" -m app.main
