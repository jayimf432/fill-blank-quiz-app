#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "🔍 Checking project before GitHub upload..."
echo ""

# Check 1: .env files should NOT be tracked
echo "1️⃣  Checking if .env files are ignored..."
if git ls-files | grep -q "\.env$"; then
    echo -e "${RED}❌ DANGER: .env files are tracked by git!${NC}"
    echo "   Run: git rm --cached backend/.env frontend/.env"
    exit 1
else
    echo -e "${GREEN}✅ .env files are ignored${NC}"
fi

# Check 2: No API keys in tracked files (excluding documentation)
echo ""
echo "2️⃣  Searching for API keys in tracked files..."
FOUND_KEYS=$(git ls-files | grep -v "GITHUB_UPLOAD_GUIDE.md" | grep -v "check-before-upload.sh" | xargs grep -l "AIzaSy" 2>/dev/null)
if [ ! -z "$FOUND_KEYS" ]; then
    echo -e "${RED}❌ DANGER: Found API key in tracked files!${NC}"
    echo "$FOUND_KEYS"
    echo "   Remove it before uploading!"
    exit 1
else
    echo -e "${GREEN}✅ No API keys found in tracked files${NC}"
fi

# Check 3: node_modules should not be tracked
echo ""
echo "3️⃣  Checking if node_modules is ignored..."
if git ls-files | grep -q "node_modules"; then
    echo -e "${RED}❌ WARNING: node_modules is tracked!${NC}"
    echo "   Run: git rm -r --cached frontend/node_modules"
else
    echo -e "${GREEN}✅ node_modules is ignored${NC}"
fi

# Check 4: __pycache__ should not be tracked
echo ""
echo "4️⃣  Checking if __pycache__ is ignored..."
if git ls-files | grep -q "__pycache__"; then
    echo -e "${YELLOW}⚠️  WARNING: __pycache__ directories found${NC}"
    echo "   Run: git rm -r --cached **/__pycache__"
else
    echo -e "${GREEN}✅ __pycache__ is ignored${NC}"
fi

# Check 5: .next build folder should not be tracked
echo ""
echo "5️⃣  Checking if .next is ignored..."
if git ls-files | grep -q "\.next"; then
    echo -e "${YELLOW}⚠️  WARNING: .next directory is tracked${NC}"
    echo "   Run: git rm -r --cached frontend/.next"
else
    echo -e "${GREEN}✅ .next is ignored${NC}"
fi

# Check 6: Show what will be uploaded
echo ""
echo "6️⃣  Files that will be uploaded to GitHub:"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
git ls-files | head -20
echo "   ... ($(git ls-files | wc -l | xargs) total files)"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

echo ""
echo "✅ ${GREEN}Pre-upload check complete!${NC}"
echo ""
echo "Next steps:"
echo "  1. Review the file list above"
echo "  2. If everything looks good, run:"
echo "     ${YELLOW}git add .${NC}"
echo "     ${YELLOW}git commit -m 'Initial commit: Fill-in-the-blank quiz app'${NC}"
echo "  3. Create repo on GitHub"
echo "  4. Push with:"
echo "     ${YELLOW}git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git${NC}"
echo "     ${YELLOW}git push -u origin main${NC}"
echo ""
