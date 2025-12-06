# IdeaForge - Full-Stack Project Idea Platform

Transform ideas into reality with AI-powered generation, rating, and critique.

## 🚀 Features

### Core Functionality
- **AI-Powered Idea Generation**: Generate project ideas using Google Gemini/OpenAI
- **Multi-Dimensional Rating**: Evaluate ideas across 5 key metrics
- **Tone-Aware Critique**: Get feedback in Soft, Honest, or Roast mode
- **User Authentication**: Secure JWT-based authentication
- **Idea Management**: Save, version, and track your ideas
- **Dashboard**: View and manage all your ideas in one place

### Technical Features
- **Full-Stack Architecture**: FastAPI backend + Vanilla JS frontend
- **ML Integration**: Google Gemini API with OpenAI fallback
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Caching**: Redis for rate limiting and sessions
- **Containerization**: Docker Compose for easy deployment
- **Rate Limiting**: Protect ML endpoints from abuse
- **Structured Logging**: JSON logs with request tracking

## 🏗️ Architecture

```
IdeaForge/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── database.py             # Database configuration
│   ├── models.py               # SQLAlchemy models
│   ├── schemas.py              # Pydantic schemas
│   ├── auth.py                 # Authentication utilities
│   ├── routes/                 # API endpoints
│   │   ├── auth.py
│   │   ├── ideas.py
│   │   ├── ratings.py
│   │   └── critiques.py
│   ├── services/ml/            # ML services
│   │   ├── idea_generator.py
│   │   ├── idea_rater.py
│   │   └── critique_engine.py
│   ├── middleware/             # Middleware
│   │   ├── rate_limiter.py
│   │   └── logging.py
│   ├── requirements.txt
│   └── Dockerfile
├── nginx/
│   └── nginx.conf              # Reverse proxy config
├── index.html                  # Frontend
├── index.css                   # Styles
├── app.js                      # Main application logic
├── api.js                      # API client
├── docker-compose.yml          # Multi-container setup
└── .env.example                # Environment variables template
```

## 🛠️ Setup

### Prerequisites
- Docker & Docker Compose
- Google Gemini API key (or OpenAI API key)

### Quick Start

1. **Clone and navigate to the project**
   ```bash
   cd "c:/Users/BANU/OneDrive/Desktop/BANU/My Projects/mini/nosu.io"
   ```

2. **Create environment file**
   ```bash
   cp .env.example .env
   ```

3. **Edit `.env` and add your API keys**
   ```env
   GEMINI_API_KEY=your-gemini-api-key-here
   JWT_SECRET_KEY=your-secret-key-here
   POSTGRES_PASSWORD=secure-password-here
   ```

4. **Start the application**
   ```bash
   docker-compose up -d
   ```

5. **Access the application**
   - Frontend: http://localhost
   - API Docs: http://localhost:8000/api/docs
   - Health Check: http://localhost:8000/health

### Manual Setup (Without Docker)

1. **Set up PostgreSQL**
   ```bash
   # Install PostgreSQL 15+
   # Create database
   createdb ideaforge
   ```

2. **Set up Redis**
   ```bash
   # Install Redis
   # Start Redis server
   redis-server
   ```

3. **Install Python dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run the backend**
   ```bash
   python main.py
   ```

6. **Serve the frontend**
   ```bash
   # Use any static file server
   python -m http.server 3000
   ```

## 📡 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get JWT token
- `GET /api/auth/me` - Get current user profile
- `PUT /api/auth/profile` - Update profile
- `POST /api/auth/logout` - Logout

### Ideas
- `POST /api/ideas/generate` - Generate ideas with ML
- `GET /api/ideas/` - List user's ideas
- `POST /api/ideas/` - Create idea manually
- `GET /api/ideas/{id}` - Get specific idea
- `PUT /api/ideas/{id}` - Update idea
- `DELETE /api/ideas/{id}` - Delete idea
- `GET /api/ideas/{id}/versions` - Get version history

### Ratings
- `POST /api/ratings/` - Rate an idea
- `GET /api/ratings/{idea_id}` - Get rating for idea

### Critiques
- `POST /api/critiques/` - Get AI critique
- `GET /api/critiques/{idea_id}` - Get critique for idea

## 🎨 Design System

### Color Palette
- **Base**: Muted tones (#fafafa, #1a1a1a)
- **Accent**: Vibrant purple (#7c3aed)
- **Semantic**: Success, warning, error colors

### Typography
- **Font**: DM Sans (geometric sans-serif)
- **Scale**: 0.75rem → 2.25rem

### Components
- Cards with hover effects and gradient overlays
- Smooth animations (250ms cubic-bezier)
- Soft shadows for depth
- Responsive grid layouts

## 🔒 Security

- JWT authentication with httpOnly cookies
- Password hashing with bcrypt
- Rate limiting on all endpoints
- CORS configuration
- SQL injection protection via ORM
- Input validation with Pydantic

## 📊 ML Models

### Idea Generator
- Uses structured prompts for domain-specific ideas
- Adjusts complexity based on difficulty level
- Handles constraints and requirements
- Returns title, description, tech stack, features

### Idea Rater
- Multi-dimensional scoring (5 categories)
- Confidence scoring
- Contextual verdicts
- Weighted overall score

### Critique Engine
- Tone adaptation (Soft/Honest/Roast)
- Categorized feedback
- Market analysis
- Competitor insights

## 🚦 Rate Limits

- Standard endpoints: 60 requests/minute
- ML endpoints: 10 requests/minute
- Auth endpoints: 5 requests/minute

## 📝 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | - |
| `REDIS_URL` | Redis connection string | - |
| `JWT_SECRET_KEY` | Secret for JWT signing | - |
| `GEMINI_API_KEY` | Google Gemini API key | - |
| `OPENAI_API_KEY` | OpenAI API key (optional) | - |
| `CORS_ORIGINS` | Allowed CORS origins | localhost |
| `ENVIRONMENT` | development/production | development |

## 🧪 Testing

```bash
# Backend tests (when implemented)
cd backend
pytest tests/ -v

# API testing with curl
curl http://localhost:8000/health
```

## 📦 Deployment

### Docker Compose (Recommended)
```bash
docker-compose up -d
```

### Manual Deployment
1. Set up PostgreSQL and Redis
2. Configure environment variables
3. Run database migrations
4. Start backend with Uvicorn
5. Serve frontend with Nginx

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

MIT License - feel free to use this project for learning and building!

## 🙏 Acknowledgments

- **FastAPI**: Modern Python web framework
- **Google Gemini**: AI-powered idea generation
- **PostgreSQL**: Robust relational database
- **Redis**: High-performance caching
- **DM Sans**: Beautiful typography

## 📞 Support

For issues or questions:
- Check the API documentation at `/api/docs`
- Review the implementation plan
- Check Docker logs: `docker-compose logs`

---

Built with ❤️ for students and builders transforming ideas into reality.
