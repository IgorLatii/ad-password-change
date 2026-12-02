
$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

$buildArgs = @(
    "--noconfirm"
    "--clean"
    "--onefile"
    "--windowed"
    "--name"
    "AD-Password-Change"
)

if (Test-Path "assets\pf.ico") {
    $buildArgs += @(
        "--icon=assets\pf.ico"
        "--add-data"
        "assets\pf.ico;assets"
    )
}

$buildArgs += "main.py"

python -m PyInstaller @buildArgs

if ($LASTEXITCODE -ne 0) {
    throw "Build failed."
}

Write-Host "Build completed successfully."
