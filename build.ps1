# build.ps1 - Script de build automatizado para Modly Shield Pro
# Uso: .\build.ps1

param(
    [switch]$Clean
)

$ErrorActionPreference = "Stop"
$projectDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $projectDir

Write-Host "=== Modly Shield Pro - Build Script ===" -ForegroundColor Cyan
Write-Host ""

if ($Clean) {
    Write-Host "[1/3] Limpando builds anteriores..." -ForegroundColor Yellow
    if (Test-Path "dist") { Remove-Item "dist" -Recurse -Force }
    if (Test-Path "build") { Remove-Item "build" -Recurse -Force }
    if (Test-Path "ModlyShieldPro.spec") { Remove-Item "ModlyShieldPro.spec" -Force }
    Write-Host "      Limpeza concluida." -ForegroundColor Green
    Write-Host ""
}

Write-Host "[2/3] Verificando dependencias..." -ForegroundColor Yellow
$missing = @()
$packages = @("customtkinter", "pyinstaller")

foreach ($pkg in $packages) {
    $result = python -c "import $pkg" 2>&1
    if ($LASTEXITCODE -ne 0) {
        $missing += $pkg
    }
}

if ($missing.Count -gt 0) {
    Write-Host "      Instalando dependencias faltando: $($missing -join ', ')" -ForegroundColor Yellow
    pip install $missing
    if ($LASTEXITCODE -ne 0) {
        Write-Host "      ERRO ao instalar dependencias!" -ForegroundColor Red
        exit 1
    }
}
Write-Host "      Dependencias OK." -ForegroundColor Green
Write-Host ""

Write-Host "[3/3] Executando PyInstaller..." -ForegroundColor Yellow
pyinstaller --noconfirm --onefile --windowed `
  --name "ModlyShieldPro" `
  --icon "icon.ico" `
  --collect-all "customtkinter" `
  --hidden-import "darkdetect" `
  --exclude-module "numpy" `
  --exclude-module "pandas" `
  --exclude-module "matplotlib" `
  --exclude-module "scipy" `
  --exclude-module "Pillow" `
  --exclude-module "psutil" `
  --exclude-module "tornado" `
  --exclude-module "jupyter" `
  --exclude-module "IPython" `
  app.py

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "ERRO no build! Verifique as mensagens acima." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "=== Build concluido com sucesso! ===" -ForegroundColor Green
Write-Host "Executavel: $(Join-Path $projectDir 'dist\ModlyShieldPro.exe')" -ForegroundColor Cyan
Write-Host ""
Write-Host "Dica: coloque o .exe dentro da pasta 'Modly' (onde estao Documents, extensions, models, workflows, workspace)" -ForegroundColor Gray
