# IdeaForge - Full-Stack AI Platform

AI-powered idea generation, rating, and critique platform with chatbot assistant.

## 🚀 Features

- **AI Idea Generator**: Generate project ideas using Gemini AI
- **Multi-Dimensional Rating**: Evaluate ideas across 5 metrics
- **Tone-Aware Critique**: Get feedback in Soft/Honest/Roast modes
- **AI Chatbot**: Ask questions and get instant help
- **Premium UI**: Clean, minimal design with smooth animations

## 📦 Quick Start

### 1. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Start Backend Server

```bash
cd backend
python main.py
```

Backend will run on `http://localhost:8000`

### 3. Start Frontend

Open a new terminal:

```bash
python -m http.server 3000
```

Frontend will run on `http://localhost:3000`

### 4. Open Browser

Visit: `http://localhost:3000`

## 🎯 Usage

1. **Generate Ideas**: Select domain, difficulty, add constraints
2. **Rate Ideas**: Describe your idea, get AI scores
3. **Get Critique**: Choose tone, get categorized feedback
4. **Chat with AI**: Click the chat button (bottom-right) to ask questions

## 🛠️ Tech Stack

### Backend
- FastAPI (Python web framework)
- Google Gemini AI
- Uvicorn (ASGI server)

### Frontend
- Vanilla HTML/CSS/JavaScript
- DM Sans typography
- Purple accent design (#7c3aed)

## 📁 Project Structure

```
ideaforge/
├── backend/
│   ├── main.py           # FastAPI app
│   ├── routes/           # API endpoints
│   │   ├── ideas.py
│   │   ├── ratings.py
│   │   ├── critiques.py
│   │   └── chatbot.py
│   ├── requirements.txt
│   └── .env             # API keys
├── index.html           # Frontend
├── index.css            # Styles
├── app.js               # App logic
└── api.js               # Backend client
```

## 🔑 Environment Variables

Create `backend/.env`:

```env
GEMINI_API_KEY=your-gemini-api-key-here
PORT=8000
ENVIRONMENT=development
```

## 🧪 API Endpoints

- `POST /api/ideas/generate` - Generate ideas
- `POST /api/ratings/` - Rate an idea
- `POST /api/critiques/` - Get critique
- `POST /api/chat/` - Chat with AI
- `GET /health` - Health check
- `GET /api/docs` - API documentation

## 🎨 Features in Detail

### Idea Generator
- Domain-specific ideas
- Difficulty-based complexity
- Custom constraints
- Tech stack suggestions

### Idea Rater
- Feasibility score
- Innovation score
- Market need score
- Scalability score
- Impact score
- AI-generated verdict

### Critique Engine
- **Soft**: Encouraging feedback
- **Honest**: Balanced assessment
- **Roast**: Brutally honest (with humor)

### Chatbot
- Conversational AI assistant
- Context-aware responses
- Project idea help
- Development questions

## 🔧 Troubleshooting

**Backend won't start:**
- Check Python version (3.8+)
- Verify dependencies installed
- Check Gemini API key in `.env`

**Frontend can't connect:**
- Ensure backend is running on port 8000
- Check browser console for errors
- Verify `api.js` baseURL is correct

**AI features not working:**
- Verify `GEMINI_API_KEY` in backend/.env
- Check API key has quota
- Review backend logs for errors

## 📝 For Teammates

### Running the Project

1. Clone the repo
2. Install backend: `cd backend && pip install -r requirements.txt`
3. Add API key to `backend/.env`
4. Start backend: `python backend/main.py`
5. Start frontend: `python -m http.server 3000`
6. Open `http://localhost:3000`

### Making Changes

- **Frontend**: Edit `index.html`, `index.css`, `app.js`
- **Backend**: Edit files in `backend/routes/`
- **Styles**: Modify CSS variables in `index.css` (lines 4-66)

## 🚀 Deployment

### Backend (Railway/Render)
1. Push to GitHub
2. Connect to Railway/Render
3. Add `GEMINI_API_KEY` environment variable
4. Deploy

### Frontend (Vercel/Netlify)
1. Push to GitHub
2. Connect to Vercel/Netlify
3. Update `api.js` with backend URL
4. Deploy

## 📄 License

MIT License - Free to use for learning and building!

## 🙏 Acknowledgments

- Google Gemini AI
- FastAPI framework
- DM Sans font

---

**Built for students and builders** 🚀
