#!/usr/bin/env powershell
<#
.SYNOPSIS
Quick start script for VidyāMitra development environment

.DESCRIPTION
This script starts both FastAPI backend and Angular frontend servers

.EXAMPLE
.\start-development.ps1 -Backend -Frontend
.\start-development.ps1 -Backend  # Only backend
.\start-development.ps1 -Frontend # Only frontend
#>

param(
    [switch]$Backend = $false,
    [switch]$Frontend = $false,
    [switch]$All = $true
)

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path

# If neither specified, start both
if (!$Backend -and !$Frontend) {
    $Backend = $true
    $Frontend = $true
}

Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║     VidyāMitra Development Server Starter                  ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan

# Backend
if ($Backend) {
    Write-Host "`n[1/2] Starting FastAPI Backend Server..." -ForegroundColor Green
    Write-Host "     Location: $ProjectRoot\backend" -ForegroundColor Gray
    Write-Host "     URL: http://localhost:8000" -ForegroundColor Gray
    Write-Host "     API Docs: http://localhost:8000/docs" -ForegroundColor Gray
    
    $BackendPath = Join-Path $ProjectRoot "backend"
    Set-Location $BackendPath
    
    # Activate venv and start server
    & ".\venv\Scripts\activate.ps1"
    Write-Host "     Starting uvicorn..." -ForegroundColor Yellow
    uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
}

# Frontend
if ($Frontend) {
    Write-Host "`n[2/2] Starting Angular Development Server..." -ForegroundColor Green
    Write-Host "     Location: $ProjectRoot\frontend" -ForegroundColor Gray
    Write-Host "     URL: http://localhost:4200" -ForegroundColor Gray
    
    $FrontendPath = Join-Path $ProjectRoot "frontend"
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$FrontendPath'; npm start"
    Write-Host "     Angular server started in new window..." -ForegroundColor Yellow
}

Write-Host "`n✅ All servers started successfully!" -ForegroundColor Green
Write-Host "`n📝 Important URLs:" -ForegroundColor Cyan
Write-Host "   Frontend:     http://localhost:4200" -ForegroundColor White
Write-Host "   Backend:      http://localhost:8000" -ForegroundColor White
Write-Host "   API Docs:     http://localhost:8000/docs" -ForegroundColor White
Write-Host "   ReDoc:        http://localhost:8000/redoc" -ForegroundColor White

Write-Host "`n💡 Tips:" -ForegroundColor Cyan
Write-Host "   - Frontend auto-reloads on file changes" -ForegroundColor Gray
Write-Host "   - Backend auto-reloads with --reload flag" -ForegroundColor Gray
Write-Host "   - Press Ctrl+C in terminal to stop server" -ForegroundColor Gray
Write-Host "   - Check QUICKSTART.md for detailed instructions" -ForegroundColor Gray
