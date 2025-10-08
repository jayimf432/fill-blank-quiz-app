# Fill-in-the-Blank Quiz Application

A production-ready web application for AI-powered fill-in-the-blank quizzes, featuring a modern TypeScript frontend and a robust Python backend with ML capabilities.

## 🏗️ Architecture

### Tech Stack

**Frontend:**
- Next.js 14 with TypeScript
- Tailwind CSS + shadcn/ui components
- React Query for data fetching
- NextAuth.js for authentication (coming soon)

**Backend:**
- FastAPI (Python)
- PostgreSQL database
- Redis caching
- SQLAlchemy ORM with Alembic migrations
- Google Gemini API for question generation
- BERT model for answer validation

**Infrastructure:**
- Docker & Docker Compose
- Async/await throughout
- Type-safe APIs with Pydantic

### Project Structure

```
fill_blank_app/
├── frontend/                 # Next.js application
│   ├── src/
│   │   ├── app/             # App router pages
│   │   ├── components/      # React components
│   │   │   ├── ui/          # shadcn/ui components
│   │   │   └── quiz/        # Quiz-specific components
│   │   ├── lib/             # Utilities and API client
│   │   └── types/           # TypeScript types
│   ├── package.json
│   └── tsconfig.json
│
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── core/           # Config, database, Redis
│   │   ├── models/         # SQLAlchemy models
│   │   ├── schemas/        # Pydantic schemas
│   │   └── services/       # Business logic & ML
│   ├── alembic/            # Database migrations
│   └── requirements.txt
│
├── src/                     # Legacy ML code (being migrated)
│   ├── generator.py        # Gemini question generation
│   └── inference.py        # BERT inference
│
└── docker-compose.yml      # Full stack orchestration
```

## 🚀 Quick Start

### Option 1: Docker (Recommended)

1. **Clone and setup:**
   ```bash
   cd fill_blank_app
   ```

2. **Configure environment:**
   ```bash
   # Backend
   cp backend/.env.example backend/.env
   # Edit backend/.env and add your GEMINI_API_KEY

   # Frontend
   cp frontend/.env.example frontend/.env
   ```

3. **Start all services:**
   ```bash
   docker-compose up -d
   ```

4. **Run database migrations:**
   ```bash
   docker-compose exec backend alembic upgrade head
   ```

5. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Option 2: Local Development

#### Backend Setup

1. **Create virtual environment:**
   ```bash
   conda create -n quiz-app python=3.10 -y
   conda activate quiz-app
   ```

2. **Install dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Setup PostgreSQL and Redis:**
   ```bash
   # Using Docker for databases only
   docker run -d --name quiz_postgres \
     -e POSTGRES_PASSWORD=postgres \
     -e POSTGRES_DB=quiz_db \
     -p 5432:5432 \
     postgres:15-alpine

   docker run -d --name quiz_redis \
     -p 6379:6379 \
     redis:7-alpine
   ```

4. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env and add your GEMINI_API_KEY
   ```

5. **Run migrations:**
   ```bash
   alembic upgrade head
   ```

6. **Start backend:**
   ```bash
   cd backend
   uvicorn app.main:app --reload --port 8000
   ```

#### Frontend Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```

4. **Access:**
   - Frontend: http://localhost:3000

## 📋 API Endpoints

### Quiz Endpoints

- `POST /api/quiz/generate` - Generate quiz questions
  ```json
  {
    "difficulty": "medium",
    "numQuestions": 5,
    "topic": "Science"
  }
  ```

- `POST /api/quiz/validate` - Validate user answer
  ```json
  {
    "question": "The capital of France is [MASK]",
    "userAnswer": "Paris"
  }
  ```

- `POST /api/quiz/save` - Save quiz attempt
- `GET /api/quiz/history` - Get quiz history

### Health Check

- `GET /health` - Service health status

## 🗄️ Database Schema

### Users Table
```sql
- id (UUID, PK)
- email (String, unique)
- hashed_password (String)
- name (String, nullable)
- created_at (DateTime)
- updated_at (DateTime)
```

### Quiz Attempts Table
```sql
- id (UUID, PK)
- user_id (FK -> users.id)
- difficulty (String)
- topic (String, nullable)
- score (Integer)
- total_questions (Integer)
- time_taken (Integer)
- answers (JSON)
- created_at (DateTime)
```

## 🔧 Development Commands

### Frontend
```bash
cd frontend
npm run dev          # Start dev server
npm run build        # Build for production
npm run start        # Start production server
npm run lint         # Run ESLint
npm run type-check   # TypeScript type checking
```

### Backend
```bash
cd backend
uvicorn app.main:app --reload              # Start dev server
alembic revision --autogenerate -m "msg"   # Create migration
alembic upgrade head                       # Run migrations
alembic downgrade -1                       # Rollback one migration
pytest tests/                              # Run tests (when added)
```

### Docker
```bash
docker-compose up -d              # Start all services
docker-compose down               # Stop all services
docker-compose logs -f backend    # View backend logs
docker-compose exec backend bash  # Shell into backend
docker-compose exec postgres psql -U postgres -d quiz_db  # Database shell
```

## 🎯 Features

### Current Features
- ✅ AI-powered question generation (Gemini)
- ✅ BERT-based answer validation
- ✅ Difficulty levels (easy, medium, hard)
- ✅ Topic customization
- ✅ Real-time scoring
- ✅ Redis caching for performance
- ✅ TypeScript frontend with modern UI
- ✅ Async backend with FastAPI
- ✅ Docker support

### Coming Soon (Authentication Branch)
- 🔄 User authentication (NextAuth.js)
- 🔄 JWT-based API security
- 🔄 User progress tracking
- 🔄 Quiz history & analytics
- 🔄 Leaderboards
- 🔄 Adaptive difficulty

## 🔑 Environment Variables

### Backend (`backend/.env`)
```bash
GEMINI_API_KEY=your_key_here              # Required
DATABASE_URL=postgresql+asyncpg://...     # Database connection
REDIS_URL=redis://localhost:6379/0        # Redis connection
SECRET_KEY=your-secret-key                # JWT secret
```

### Frontend (`frontend/.env`)
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000  # Backend URL
```

## 📊 Monitoring & Debugging

### View Logs
```bash
# Docker logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Database logs
docker-compose logs -f postgres
```

### Database Inspection
```bash
# Connect to PostgreSQL
docker-compose exec postgres psql -U postgres -d quiz_db

# View tables
\dt

# Query quiz attempts
SELECT * FROM quiz_attempts;
```

### Redis Inspection
```bash
# Connect to Redis
docker-compose exec redis redis-cli

# View all keys
KEYS *

# Get cached quiz
GET <cache_key>
```

## 🧪 Testing

```bash
# Backend tests (when implemented)
cd backend
PYTHONPATH=$(pwd) pytest tests/ -v

# Frontend tests (when implemented)
cd frontend
npm test
```

## 🚢 Production Deployment

1. **Build images:**
   ```bash
   docker-compose -f docker-compose.prod.yml build
   ```

2. **Update environment variables:**
   - Set `DEBUG=False`
   - Use strong `SECRET_KEY`
   - Configure production database
   - Set proper CORS origins

3. **Run migrations:**
   ```bash
   docker-compose exec backend alembic upgrade head
   ```

4. **Deploy to your platform:**
   - AWS ECS/Fargate
   - Google Cloud Run
   - DigitalOcean App Platform
   - Kubernetes

## 📝 Migration from Old Structure

The old Streamlit app (`src/ui.py`) is being deprecated. To migrate:

1. The ML models (`src/generator.py`, `src/inference.py`) are now wrapped in `backend/app/services/ml_service.py`
2. Questions are generated via REST API instead of Streamlit forms
3. User data is now persisted in PostgreSQL instead of session state

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details

## 🆘 Troubleshooting

### Frontend won't connect to backend
- Verify backend is running: `curl http://localhost:8000/health`
- Check CORS settings in `backend/app/core/config.py`
- Verify `NEXT_PUBLIC_API_URL` in frontend `.env`

### Database connection errors
- Ensure PostgreSQL is running: `docker ps`
- Check connection string in `backend/.env`
- Run migrations: `alembic upgrade head`

### BERT model download issues
- First run downloads ~500MB BERT model
- Ensure stable internet connection
- Check disk space

### Redis connection errors
- Verify Redis is running: `docker ps | grep redis`
- Test connection: `redis-cli ping`

---

**Get your Gemini API key:** https://ai.google.dev/

**Questions?** Open an issue on GitHub.
