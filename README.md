# Multi-Modal Prompt Refinement System

A full-stack application that refines prompts from text, documents (PDF/DOCX), and images using AI-powered extraction and analysis.

## Features

- 📝 Text input processing
- 📄 Document extraction (PDF, DOCX)
- 🖼️ Image OCR (PNG, JPG, JPEG)
- 🤖 AI-powered prompt refinement using Groq LLM
- ⚡ Real-time validation and feedback

## Prerequisites

### Required Software

1. **Python 3.12+** - [Download Python](https://www.python.org/downloads/)
2. **Node.js 18+** - [Download Node.js](https://nodejs.org/)
3. **Tesseract OCR** - [Download Tesseract](https://github.com/UB-Mannheim/tesseract/wiki)
   - Windows: Download installer from the link above
   - After installation, note the installation path (e.g., `C:\Program Files\Tesseract-OCR\tesseract.exe`)

### API Key

- **Groq API Key** - Get free API key from [Groq Console](https://console.groq.com/)

## Quick Start

### 1. Clone/Download Project

```bash
cd prompt_refiner_project
```

### 2. Setup Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY="your_groq_api_key_here"
TESSERACT_PATH="C:/Program Files/Tesseract-OCR/tesseract.exe"
```

**Note:** Update `TESSERACT_PATH` with your actual Tesseract installation path.

### 3. Setup Backend

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows PowerShell:
venv\Scripts\Activate.ps1
# Windows CMD:
venv\Scripts\activate.bat

# Install dependencies
cd backend
pip install -r requirements.txt
```

### 4. Setup Frontend

```bash
# Open new terminal
cd frontend
npm install
```

### 5. Run the Application

#### Terminal 1 - Backend Server:
```bash
cd backend
python -m uvicorn main:app --reload
```
Backend will run on: `http://127.0.0.1:8000`

#### Terminal 2 - Frontend Server:
```bash
cd frontend
npm run dev
```
Frontend will run on: `http://localhost:5173`

### 6. Open Application

Open your browser and navigate to: **http://localhost:5173**

## Usage

1. **Text Input**: Enter your prompt or requirements in the text area
2. **File Upload**: Upload a PDF, DOCX, or image file (optional)
3. **Submit**: Click "Refine" to process
4. **View Results**: See the refined prompt with structured information

## Project Structure

```
prompt_refiner_project/
├── backend/              # FastAPI backend
│   ├── main.py          # API endpoints
│   ├── core/            # Configuration
│   ├── extractors/      # Text/Image/Document extractors
│   ├── models/          # API models
│   ├── refiner/         # Prompt refinement logic
│   ├── schema/          # Data schemas
│   ├── services/        # LLM services
│   ├── utils/           # Utility functions
│   ├── validator/       # Validation logic
│   └── requirements.txt # Python dependencies
├── frontend/            # React frontend
│   ├── src/
│   │   ├── api/        # API client
│   │   ├── components/ # React components
│   │   └── App.jsx     # Main app component
│   └── package.json    # Node dependencies
└── .env                # Environment variables
```

## API Endpoints

### Health Check
```
GET /
Response: {"status": "running"}
```

### Refine Prompt
```
POST /refine
Content-Type: multipart/form-data

Parameters:
- text (optional): Text input
- file (optional): File upload (PDF, DOCX, PNG, JPG, JPEG)

Response:
{
  "status": "success",
  "data": {
    "meta": {...},
    "intent": {...},
    "requirements": {...},
    "constraints": {...},
    "expected_output": {...},
    "open_questions": [...]
  }
}
```

## Troubleshooting

### Backend Issues

**ModuleNotFoundError**: Make sure virtual environment is activated and dependencies are installed
```bash
venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
```

**GROQ_API_KEY not found**: Check `.env` file exists in project root with valid API key

**Tesseract not found**: Update `TESSERACT_PATH` in `.env` with correct path

### Frontend Issues

**npm command not found**: Install Node.js from [nodejs.org](https://nodejs.org/)

**CORS errors**: Make sure backend is running on port 8000

**Connection refused**: Ensure both backend and frontend servers are running

## Tech Stack

**Backend:**
- FastAPI - Web framework
- Groq - LLM API
- pdfplumber - PDF extraction
- python-docx - DOCX extraction
- pytesseract - OCR for images
- Pydantic - Data validation

**Frontend:**
- React 19
- Vite - Build tool
- Native fetch API

## License

MIT License
