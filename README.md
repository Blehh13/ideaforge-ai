# IdeaForge - AI-Powered Idea Generation Platform

A sophisticated web application for students and builders to generate, rate, and critique project ideas with a premium, minimal design.

![IdeaForge](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-blue)

## ✨ Features

- **AI Idea Generation**: Generate project ideas based on domain, difficulty, and constraints
- **Multi-Dimensional Rating**: Evaluate ideas across 5 key metrics (Feasibility, Innovation, Market, Scalability, Impact)
- **Tone-Aware Critique**: Get feedback in Soft, Honest, or Roast mode
- **Premium UI**: Clean, minimal design with smooth animations and purple accent color
- **No Setup Required**: Works entirely in the browser with mock data

## 🚀 Quick Start

### Prerequisites
- A modern web browser (Chrome, Firefox, Safari, Edge)
- Python 3.x (for local server) OR any static file server

### Running Locally

1. **Clone or download this repository**
   ```bash
   git clone https://github.com/Blehh13/ideaforge.git
   cd ideaforge
   ```

2. **Start a local server**

   **Option A: Python (Recommended)**
   ```bash
   python -m http.server 8000
   ```

   **Option B: Node.js**
   ```bash
   npx serve
   ```

   **Option C: VS Code Live Server**
   - Install "Live Server" extension
   - Right-click `index.html` → "Open with Live Server"

3. **Open in browser**
   ```
   http://localhost:8000
   ```

## 📁 Project Structure

```
ideaforge/
├── index.html          # Main HTML structure
├── index.css           # Design system and styles
├── app.js              # Application logic (mock data)
├── README.md           # This file
└── backend/            # (Optional) Backend API (not required for basic usage)
```

## 🎨 Design System

### Color Palette
- **Base**: Muted tones (#fafafa, #1a1a1a)
- **Accent**: Vibrant purple (#7c3aed)
- **Semantic**: Success, warning, error colors

### Typography
- **Font**: DM Sans (geometric sans-serif)
- **Scale**: 0.75rem → 2.25rem

### Components
- Hover effects with gradient overlays
- Smooth 250ms cubic-bezier animations
- Soft shadows for depth
- Responsive grid layouts

## 🎯 Usage

### 1. Generate Ideas
1. Select a domain (Web, Mobile, AI/ML, etc.)
2. Choose difficulty level (Beginner to Expert)
3. Add optional constraints
4. Click "Generate Ideas ✨"
5. Get 3 AI-generated project ideas with tech stacks

### 2. Rate Your Idea
1. Describe your project idea in detail
2. Click "Rate My Idea 📊"
3. Get scores across 5 dimensions
4. See overall score with animated visualization
5. Read AI-generated verdict

### 3. Get Critique
1. Select feedback tone (Soft/Honest/Roast)
2. Describe your idea
3. Click "Get Feedback 💡"
4. Receive categorized feedback:
   - ✅ Strengths
   - ⚠️ Weaknesses
   - 🚨 Risks
   - 🎯 Improvements

## 🛠️ Customization

### Change Accent Color
Edit `index.css` line 3:
```css
--color-accent: #7c3aed; /* Change to your color */
```

### Modify Mock Data
Edit `app.js` functions:
- `generateMockIdeas()` - Customize idea templates
- `generateMockRating()` - Adjust rating logic
- `generateMockCritique()` - Modify critique responses

### Add New Domains
Edit `index.html` line 88-98 to add more domain options.

## 📝 Features Explained

### Mock Data Mode
Currently, the app uses **mock data** for all features:
- Ideas are generated from predefined templates
- Ratings use randomized scores with realistic ranges
- Critiques provide tone-specific feedback templates

### Future Enhancements (Optional)
The `backend/` folder contains a FastAPI backend with:
- Real AI integration (Google Gemini API)
- PostgreSQL database
- User authentication
- Idea versioning
- Collaborative workspaces

*Note: Backend is optional and not required for basic functionality.*

## 🤝 For Teammates

### Making Changes

1. **Edit HTML** (`index.html`)
   - Modify structure, add new pages
   - Update form fields

2. **Edit Styles** (`index.css`)
   - Change colors, fonts, spacing
   - Add new components

3. **Edit Logic** (`app.js`)
   - Modify mock data
   - Add new features
   - Change animations

### Testing Changes

1. Save your files
2. Refresh browser (Ctrl+R or Cmd+R)
3. Check browser console for errors (F12)

### Common Issues

**Page doesn't load:**
- Make sure server is running
- Check console for errors
- Verify file paths are correct

**Styles not applying:**
- Hard refresh (Ctrl+Shift+R)
- Check CSS syntax
- Verify class names match

**JavaScript not working:**
- Open browser console (F12)
- Look for error messages
- Check function names

## 📄 License

MIT License - feel free to use for learning and building!

## 🙏 Acknowledgments

- **Design Inspiration**: Figma, Notion, Linear
- **Font**: DM Sans by Google Fonts
- **Icons**: Unicode emoji

## 📞 Support

For questions or issues:
1. Check browser console for errors
2. Verify all files are in the correct location
3. Make sure you're using a modern browser

---

**Built with ❤️ for students and builders**

*Transform your ideas into reality*
