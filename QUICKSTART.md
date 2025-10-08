# Quick Start Guide

## Fastest Way to Run (Docker - 5 minutes)

1. **Setup environment files:**
   ```bash
   # Backend
   cp backend/.env.example backend/.env
   # Open backend/.env and add your GEMINI_API_KEY

   # Frontend
   cp frontend/.env.example frontend/.env
   ```

2. **Start everything:**
   ```bash
   docker-compose up -d
   ```

3. **Run migrations:**
   ```bash
   docker-compose exec backend alembic upgrade head
   ```

4. **Open app:**
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8000/docs

## Local Development (No Docker)

### Prerequisites
- Python 3.10+
- Node.js 20+
- PostgreSQL 15+
- Redis 7+

### Backend (5 minutes)

```bash
# 1. Create environment
conda create -n quiz-app python=3.10 -y
conda activate quiz-app

# 2. Install dependencies
cd backend
pip install -r requirements.txt

# 3. Start databases (Docker)
docker run -d --name quiz_postgres -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=quiz_db -p 5432:5432 postgres:15-alpine
docker run -d --name quiz_redis -p 6379:6379 redis:7-alpine

# 4. Setup environment
cp .env.example .env
# Edit .env and add GEMINI_API_KEY

# 5. Run migrations
alembic upgrade head

# 6. Start server
uvicorn app.main:app --reload --port 8000
```

### Frontend (3 minutes)

```bash
# 1. Install dependencies
cd frontend
npm install

# 2. Setup environment
cp .env.example .env

# 3. Start dev server
npm run dev
```

## What You Get

- **Modern UI** - Next.js 14 with Tailwind CSS
- **AI Quiz Generation** - Powered by Google Gemini
- **Smart Validation** - BERT model checks answers
- **Real-time Feedback** - Instant scoring and suggestions
- **Database Persistence** - PostgreSQL stores quiz history
- **Caching** - Redis improves performance

## Next Steps

1. Take a quiz at http://localhost:3000
2. Check API docs at http://localhost:8000/docs
3. View database: `docker-compose exec postgres psql -U postgres -d quiz_db`
4. Read full documentation in README.md

## Troubleshooting

**Backend won't start:**
```bash
# Check if databases are running
docker ps

# View backend logs
docker-compose logs backend
```

**Frontend build errors:**
```bash
# Clear cache and reinstall
rm -rf node_modules .next
npm install
```

**Database errors:**
```bash
# Reset database
docker-compose down -v
docker-compose up -d
docker-compose exec backend alembic upgrade head
```

## Get Your Gemini API Key

Visit: https://ai.google.dev/
