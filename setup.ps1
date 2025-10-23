# 🚀 Quick Setup Script for Music Generator

Write-Host "`n================================" -ForegroundColor Cyan
Write-Host "  Music Generator - Setup" -ForegroundColor Cyan
Write-Host "================================`n" -ForegroundColor Cyan

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found. Please install Python 3.8+" -ForegroundColor Red
    exit 1
}

# Check Git installation
Write-Host "`nChecking Git installation..." -ForegroundColor Yellow
try {
    $gitVersion = git --version 2>&1
    Write-Host "✓ $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "⚠ Git not found (optional)" -ForegroundColor Yellow
}

# Install dependencies
Write-Host "`nInstalling dependencies..." -ForegroundColor Yellow
Write-Host "This may take a few minutes...`n" -ForegroundColor Gray

pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✓ Dependencies installed successfully!" -ForegroundColor Green
} else {
    Write-Host "`n✗ Failed to install dependencies" -ForegroundColor Red
    exit 1
}

# Verify installation
Write-Host "`nVerifying installation..." -ForegroundColor Yellow
python -c "import tensorflow; import music21; print('✓ All packages working correctly!')"

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n================================" -ForegroundColor Cyan
    Write-Host "  Setup Complete! 🎉" -ForegroundColor Cyan
    Write-Host "================================`n" -ForegroundColor Cyan
    
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "  1. Run demo:       python demo.py" -ForegroundColor White
    Write-Host "  2. Train model:    python train.py" -ForegroundColor White
    Write-Host "  3. Generate music: python generate.py`n" -ForegroundColor White
    
    Write-Host "Documentation:" -ForegroundColor Yellow
    Write-Host "  • README.md       - Full documentation" -ForegroundColor White
    Write-Host "  • QUICKSTART.md   - Quick start guide" -ForegroundColor White
    Write-Host "  • CONTRIBUTING.md - How to contribute`n" -ForegroundColor White
    
    Write-Host "Happy music making! 🎵🎹`n" -ForegroundColor Green
} else {
    Write-Host "`n✗ Verification failed" -ForegroundColor Red
    exit 1
}
