# AI Resume Analyzer 🚀

An AI-powered Resume Analyzer that evaluates resumes, generates ATS scores, identifies skills, highlights strengths and weaknesses, and provides actionable suggestions to improve resume quality.

## 🌟 Features

- Resume Upload (PDF, DOC, DOCX)
- AI-powered Resume Analysis using Google Gemini
- ATS Compatibility Score
- Skills Extraction
- Strengths and Weaknesses Identification
- Resume Improvement Suggestions
- Analysis History
- MongoDB Database Integration

## 🛠️ Tech Stack

### Frontend
- React.js
- Vite
- JavaScript
- CSS

### Backend
- Python
- FastAPI
- Uvicorn
- PyMuPDF
- Python-docx

### AI & Database
- Google Gemini API
- MongoDB
- PyMongo

## 📁 Project Structure

```text
AI-Resume-Analyzer/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── requirements.txt
│   ├── routes/
│   ├── models/
│   └── utils/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Resume-Analyzer
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend folder:

```env
MONGO_URL=your_mongodb_connection_string
DATABASE_NAME=ai_resume_analyzer
GEMINI_API_KEY=your_gemini_api_key
```

Start FastAPI:

```bash
python -m uvicorn main:app --reload
```

Backend documentation:

http://127.0.0.1:8000/docs

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open:

http://localhost:5173

## 🔐 Environment Variables

The following environment variables are required:

| Variable | Description |
|---|---|
| MONGO_URL | MongoDB connection string |
| DATABASE_NAME | MongoDB database name |
| GEMINI_API_KEY | Google Gemini API key |

Never upload your `.env` file or API keys to GitHub.

## 🚀 Future Improvements

- Job Description Matching
- Resume Ranking
- Advanced ATS Optimization
- PDF Analysis Report Download
- User Dashboard
- Resume Improvement Recommendations

## 👨‍💻 Author

Your Name

GitHub: YOUR_GITHUB_PROFILE_URL
