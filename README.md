# AI-Powered Career Guidance Platform

A Django web application that provides students and job seekers with personalized career recommendations, skill-based career roadmaps, an AI-powered ATS resume analyzer, a resume builder, interview preparation resources, job listings, and a career guidance chatbot.

## Features

- **User Authentication & Student Profiles**: Register, log in, and manage academic details, skills, profile pictures, and uploaded resumes (`StudentProfile`).
- **Career Assessment & Recommendations**: Evaluate skills and ratings across programming, communication, logical reasoning, creativity, leadership, problem solving, teamwork, analytical thinking, technical skills, confidence, and learning ability (`Assessment`) to receive tailored career recommendations, required skills, suggested courses, and step-by-step roadmaps (`Recommendation`).
- **AI Resume Analyzer (Gemini API)**: Upload a PDF or text resume to extract text (via `PyPDF2`) and analyze it with Google's Gemini API (`gemini-1.5-flash`) for an overall resume score, ATS compatibility score, strengths, weaknesses, missing technical skills, grammar improvements, personalized suggestions, best career match, and recommended certifications.
- **Resume Builder & Preview**: Create and preview formatted resumes with education, skills, projects, experience, certifications, and languages.
- **Career Roadmap**: View the recommended career path, required skills, courses, and learning steps.
- **AI Career Chatbot**: Ask career, programming, resume, interview, certification, and job-related questions and browse saved `ChatHistory`.
- **Interview Preparation & Jobs**: Browse technical and HR interview questions and curated job/internship opportunities.
- **Contact & Admin Panel**: Submit inquiries via the contact form and manage records through Django Admin (`/admin/`).

## Tech Stack

- **Backend**: Python, Django (`Django>=4.2,<5.0`)
- **Database**: SQLite (`db.sqlite3`)
- **AI Integration**: Google Gemini REST API (`gemini-1.5-flash` via `requests`)
- **PDF Parsing**: `PyPDF2`
- **Image Handling**: `Pillow`
- **Frontend**: Django Templates, HTML, CSS, JavaScript, Bootstrap 5.3.3, Font Awesome 6.5.1

## Project Structure

```text
career_guidance/
├── manage.py
├── requirements.txt
├── career_guidance/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── guidance/
    ├── admin.py
    ├── ai_engine.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── resume_ai.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    ├── static/
    └── templates/
```

## Setup & Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/nagaranijoruka51-aiml/AI-Powered-Career-Guidance-Platform.git
   cd AI-Powered-Career-Guidance-Platform
   ```

2. **Create and activate a virtual environment**

   On Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS / Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the Gemini API Key**

   Open `career_guidance/settings.py` and set `GEMINI_API_KEY` to your Google Gemini API key (required for the AI Resume Analyzer):

   ```python
   GEMINI_API_KEY = "your-gemini-api-key"
   ```

   > **Note:** Keep real API keys and production `SECRET_KEY` values out of version control.

5. **Apply database migrations**

   ```bash
   python manage.py migrate
   ```

6. **(Optional) Create a superuser for Django Admin**

   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**

   ```bash
   python manage.py runserver
   ```

   Open `http://127.0.0.1:8000/` in your browser (and `http://127.0.0.1:8000/admin/` for the admin panel).

## Main Routes

| Route | Description |
| --- | --- |
| `/` | Home page |
| `/register/` | User registration |
| `/login/` | User login |
| `/logout/` | User logout |
| `/dashboard/` | Student dashboard |
| `/profile/` | View student profile |
| `/edit-profile/` | Edit student profile |
| `/assessment/` | Career skills & interest assessment |
| `/recommendation/` | Career recommendation results |
| `/career-roadmap/` | Personalized career roadmap |
| `/chatbot/` | Career guidance chatbot |
| `/resume-builder/` | Resume builder form |
| `/resume-preview/` | Resume preview |
| `/resume-analyzer/` | AI ATS resume analyzer |
| `/interview-preparation/` | Technical & HR interview questions |
| `/jobs/` | Jobs & internships listing |
| `/contact/` | Contact form |
| `/admin/` | Django admin interface |
