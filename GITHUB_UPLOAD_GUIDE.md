# GitHub Upload Guide

## ⚠️ IMPORTANT: Before You Upload

### 1. Verify API Key is NOT in Code
Your API key is safely stored in `.env` files which are ignored by Git. Let's verify:

```bash
# Check that .env files are ignored
git status --ignored | grep ".env"

# Make sure no API keys are in tracked files
grep -r "AIzaSy" . --exclude-dir=node_modules --exclude-dir=.git --exclude=".env*"
```

If you see any API keys in tracked files, STOP and remove them first!

### 2. Clean Up Before Upload

```bash
cd /Users/jay-mac/Documents/End\ to\ End\ ML\ Projects/fill_blank_app

# Stop Docker containers
docker-compose down

# Remove build artifacts
rm -rf frontend/node_modules
rm -rf frontend/.next
rm -rf backend/__pycache__
rm -rf backend/app/__pycache__
rm -rf src/__pycache__

# Remove any cache files
find . -name "*.pyc" -delete
find . -name "__pycache__" -type d -exec rm -r {} +
```

## 📦 Step-by-Step GitHub Upload

### Step 1: Initialize Git Repository

```bash
cd /Users/jay-mac/Documents/End\ to\ End\ ML\ Projects/fill_blank_app

# Initialize git (if not already done)
git init

# Add all files (except those in .gitignore)
git add .

# Check what will be committed
git status
```

**⚠️ VERIFY**: Make sure you DON'T see:
- ❌ `backend/.env`
- ❌ `frontend/.env`
- ❌ `node_modules/`
- ❌ `__pycache__/`
- ❌ `.streamlit/secrets.toml`

### Step 2: Create First Commit

```bash
# Create initial commit
git commit -m "Initial commit: Fill-in-the-blank quiz app with Next.js and FastAPI

- Next.js 14 frontend with TypeScript and Tailwind CSS
- FastAPI backend with PostgreSQL and Redis
- Gemini AI for question generation
- BERT model for answer validation
- Docker Compose setup for easy deployment"
```

### Step 3: Create GitHub Repository

1. Go to https://github.com/new
2. Fill in:
   - **Repository name**: `fill-blank-quiz-app` (or your choice)
   - **Description**: "AI-powered fill-in-the-blank quiz app - compete against BERT's language understanding"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README (we already have one)
3. Click "Create repository"

### Step 4: Push to GitHub

GitHub will show you commands. Use these:

```bash
# Add remote repository (replace with YOUR GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/fill-blank-quiz-app.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

**Alternative using SSH** (if you have SSH keys set up):
```bash
git remote add origin git@github.com:YOUR_USERNAME/fill-blank-quiz-app.git
git branch -M main
git push -u origin main
```

## 🔐 Security Checklist

Before pushing, verify these files are in `.gitignore`:

✅ Checked items:
- [x] `backend/.env` - Contains API keys
- [x] `frontend/.env` - Contains environment variables
- [x] `.streamlit/secrets.toml` - Contains Streamlit secrets
- [x] `node_modules/` - Large dependencies
- [x] `__pycache__/` - Python cache
- [x] `.next/` - Next.js build cache
- [x] `*.log` - Log files
- [x] `.DS_Store` - Mac OS files

### Double Check for Secrets

```bash
# Search for potential API keys in tracked files
git ls-files | xargs grep -l "AIzaSy" 2>/dev/null
git ls-files | xargs grep -l "GEMINI_API_KEY.*=" 2>/dev/null

# If anything shows up, remove it before pushing!
```

## 📝 Update README on GitHub

After uploading, add these badges to your README.md on GitHub:

```markdown
# Fill-in-the-Blank Quiz App

[![Next.js](https://img.shields.io/badge/Next.js-14-black)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://www.python.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.7-blue)](https://www.typescriptlang.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
```

## 🚀 For Others to Use Your Project

### Add to README.md:

People cloning your repo will need to:

1. **Clone the repository**:
```bash
git clone https://github.com/YOUR_USERNAME/fill-blank-quiz-app.git
cd fill-blank-quiz-app
```

2. **Set up environment variables**:
```bash
# Backend
cp backend/.env.example backend/.env
# Edit backend/.env and add GEMINI_API_KEY

# Frontend
cp frontend/.env.example frontend/.env
```

3. **Get Gemini API Key**:
   - Visit https://ai.google.dev/
   - Create a free API key
   - Add to `backend/.env`

4. **Run with Docker**:
```bash
docker-compose up -d
docker-compose exec backend alembic upgrade head
```

5. **Access the app**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000/docs

## 🔄 Future Updates

When you make changes:

```bash
# Check changes
git status

# Add changes
git add .

# Commit with meaningful message
git commit -m "Add feature: user authentication"

# Push to GitHub
git push origin main
```

## 🆘 Troubleshooting

### If you accidentally committed .env file:

```bash
# Remove from Git but keep local file
git rm --cached backend/.env
git commit -m "Remove .env file from Git"

# Then add to .gitignore and commit
echo "backend/.env" >> .gitignore
git add .gitignore
git commit -m "Add .env to gitignore"
git push origin main
```

### If API key was exposed:

1. **Immediately revoke** the API key at https://ai.google.dev/
2. **Generate a new** API key
3. **Update** your local `.env` file
4. **Never** commit the `.env` file

## 📊 Recommended GitHub Settings

After uploading:

1. **Add topics** to your repo:
   - `nextjs`, `fastapi`, `machine-learning`, `bert`, `gemini-api`, `quiz-app`, `typescript`, `python`

2. **Add a description**:
   - "AI-powered quiz app where users compete against BERT's language understanding. Built with Next.js, FastAPI, and Google Gemini."

3. **Enable Issues** if you want feedback

4. **Add a LICENSE** (MIT recommended)

## ✅ Final Verification

Before sharing your GitHub repo:

1. Visit your repo on GitHub
2. Check that `.env` files are NOT visible
3. Verify README displays correctly
4. Test clone and setup instructions in a new directory
5. Make sure API docs are clear

---

**Your project is now ready to share! 🎉**

Remember: NEVER commit `.env` files or API keys to GitHub!
