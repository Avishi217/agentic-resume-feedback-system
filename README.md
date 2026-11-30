# Agentic AI Resume Feedback & Career Guidance System (GHKPJF)

[![Watch Demo Video](https://img.shields.io/badge/Demo%20Video-Google%20Drive-blue?style=for-the-badge&logo=googledrive)](https://drive.google.com/file/d/1qvNpL57KP8meW-mN73nCG7kGYp95Uj8w/view?usp=drivesdk)

**[Watch the Full Walkthrough & Demo Video on Google Drive](https://drive.google.com/file/d/1qvNpL57KP8meW-mN73nCG7kGYp95Uj8w/view?usp=drivesdk)**

An end-to-end **multi-agent AI career guidance web application** built with Python, Flask, MySQL, and Google Gemini. The system parses candidate resumes (PDF/DOCX, including OCR fallback), evaluates ATS compatibility across weighted dimensions, identifies target-role skill gaps, recommends curated upskilling courses, generates tailored technical interview questions, and exports structured PDF analysis reports.

---

## Key Features

- **Multi-Format Resume Parsing (`resume_parser_service.py`)**: Extracts contact details, technical skills, education, and project experience from `.pdf` and `.docx` files using `pdfplumber`, `python-docx`, `PyMuPDF`, and `pytesseract` OCR fallback.
- **ATS Scoring Agent (`agents/ats_agent.py`)**: Scores resumes out of 100 across contact completeness, technical skills density, content quality, section structure, role alignment, and writing clarity.
- **Skill-Gap & Role Matching Agent (`agents/skill_gap_agent.py`)**: Compares extracted resume competencies against target job role benchmarks to calculate match percentages and highlight missing skills.
- **Actionable Feedback Agent (`agents/feedback_agent.py`)**: Synthesizes ATS diagnostics and missing skills into concrete resume improvement and interview focus recommendations.
- **Dynamic Interview Preparation Agent (`agents/interview_agent.py` & `services/gemini_question_service.py`)**: Generates role-specific, difficulty-calibrated (`Easy`, `Medium`, `Hard`) interview questions powered by Google Gemini with deterministic rule-based fallback.
- **Course Recommendations & PDF Reporting (`services/course_service.py` & `services/report_service.py`)**: Maps missing skills to curated Coursera learning tracks and exports downloadable ReportLab PDF evaluation summaries.
- **History & Resume Comparison**: Tracks past evaluations per user in MySQL and lets candidates compare progress across resume iterations.

---

## Project Structure

```text
agentic_resume_feedback_system/
├── agents/
│   ├── ats_agent.py              # Weighted ATS scoring & diagnostic remarks
│   ├── feedback_agent.py         # Personalized resume & career feedback generator
│   ├── interview_agent.py        # Fallback difficulty-calibrated question generator
│   └── skill_gap_agent.py        # Target role skill matching & gap detection
├── database/
│   ├── db.py                     # MySQL connection configuration
│   └── schema.sql                # Database & table definitions
├── services/
│   ├── auth_service.py           # User registration & authentication
│   ├── course_service.py         # Skill-to-course recommendation engine
│   ├── gemini_question_service.py# Gemini-powered interview question generation
│   ├── history_service.py        # User analysis history persistence
│   ├── question_service.py       # Question generation orchestrator
│   ├── report_service.py         # Downloadable PDF report generator
│   └── resume_parser_service.py  # PDF/DOCX/OCR resume parser
├── static/                       # CSS, JS, icons, and UI illustrations
├── templates/                    # Jinja2 HTML views (dashboard, upload, results, compare, history)
├── app.py                        # Flask application entry point & routes
├── config.py                     # Environment-based API key configuration
├── requirements.txt              # Python dependencies
├── .env.example                  # Sample environment variables
└── README.md                     # Project documentation & demo link
```

---

## Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/Avishi217/agentic-resume-feedback-system.git
cd agentic-resume-feedback-system
```

### 2. Install Dependencies
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Database & Environment Variables
1. Run `database/schema.sql` in your MySQL server to create `agentic_resume_db`.
2. Copy `.env.example` to `.env` and fill in your credentials:
```bash
cp .env.example .env
```
```env
GEMINI_API_KEY=your_gemini_api_key_here
FLASK_SECRET_KEY=your_secret_key_here
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password_here
DB_NAME=agentic_resume_db
```

### 4. Run the Application
```bash
python app.py
```
Open `http://127.0.0.1:5000` in your browser.
