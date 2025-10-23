#!/bin/bash

# Music Generator - Setup Script for macOS/Linux

echo ""
echo "================================"
echo "  Music Generator - Setup"
echo "================================"
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Check Python installation
echo -e "${YELLOW}Checking Python installation...${NC}"
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✓ $PYTHON_VERSION${NC}"
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_VERSION=$(python --version)
    echo -e "${GREEN}✓ $PYTHON_VERSION${NC}"
    PYTHON_CMD="python"
else
    echo -e "${RED}✗ Python not found. Please install Python 3.8+${NC}"
    exit 1
fi

# Check Git installation
echo ""
echo -e "${YELLOW}Checking Git installation...${NC}"
if command -v git &> /dev/null; then
    GIT_VERSION=$(git --version)
    echo -e "${GREEN}✓ $GIT_VERSION${NC}"
else
    echo -e "${YELLOW}⚠ Git not found (optional)${NC}"
fi

# Install dependencies
echo ""
echo -e "${YELLOW}Installing dependencies...${NC}"
echo -e "${CYAN}This may take a few minutes...${NC}"
echo ""

$PYTHON_CMD -m pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo -e "${GREEN}✓ Dependencies installed successfully!${NC}"
else
    echo ""
    echo -e "${RED}✗ Failed to install dependencies${NC}"
    exit 1
fi

# Verify installation
echo ""
echo -e "${YELLOW}Verifying installation...${NC}"
$PYTHON_CMD -c "import tensorflow; import music21; print('✓ All packages working correctly!')"

if [ $? -eq 0 ]; then
    echo ""
    echo "================================"
    echo "  Setup Complete! 🎉"
    echo "================================"
    echo ""
    
    echo -e "${YELLOW}Next steps:${NC}"
    echo -e "  1. Run demo:       ${GREEN}$PYTHON_CMD demo.py${NC}"
    echo -e "  2. Train model:    ${GREEN}$PYTHON_CMD train.py${NC}"
    echo -e "  3. Generate music: ${GREEN}$PYTHON_CMD generate.py${NC}"
    echo ""
    
    echo -e "${YELLOW}Documentation:${NC}"
    echo "  • README.md       - Full documentation"
    echo "  • QUICKSTART.md   - Quick start guide"
    echo "  • CONTRIBUTING.md - How to contribute"
    echo ""
    
    echo -e "${GREEN}Happy music making! 🎵🎹${NC}"
    echo ""
else
    echo ""
    echo -e "${RED}✗ Verification failed${NC}"
    exit 1
fi
