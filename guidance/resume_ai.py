import json
import requests
from django.conf import settings

API_KEY = settings.GEMINI_API_KEY

URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"


def analyze_resume(resume_text):

    prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze the following resume.

Resume:
{resume_text}

Return ONLY valid JSON in exactly this format.

{{
  "Resume Score": 88,
  "ATS Compatibility Score": 91,
  "Strengths": [
    "Strong Python skills",
    "Good project descriptions",
    "Clear education section"
  ],
  "Weaknesses": [
    "No internships",
    "No certifications"
  ],
  "Missing_Technical_Skills": [
    "Docker",
    "AWS",
    "CI/CD"
  ],
  "Grammar_Improvements": [
    "Use action verbs",
    "Avoid repeated words"
  ],
  "Personalized_Suggestions": [
    "Add GitHub link",
    "Include measurable achievements",
    "Add technical summary"
  ],
  "Best_Career_Match": "Backend Python Developer",
  "Recommended_Certifications": [
    "AWS Cloud Practitioner",
    "Google Associate Cloud Engineer"
  ],
  "Final_Verdict": "Excellent resume with a strong technical foundation."
}}

Return ONLY JSON.
"""

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }

    headers = {
        "Content-Type": "application/json"
    }

    try:

        response = requests.post(
            URL,
            headers=headers,
            json=payload,
            timeout=60
        )

        data = response.json()

        text = data["candidates"][0]["content"]["parts"][0]["text"]

        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        return json.loads(text)

    except Exception as e:

        return {
            "Resume Score": 0,
            "ATS Compatibility Score": 0,
            "Strengths": [],
            "Weaknesses": [str(e)],
            "Missing_Technical_Skills": [],
            "Grammar_Improvements": [],
            "Personalized_Suggestions": [],
            "Best_Career_Match": "Unknown",
            "Recommended_Certifications": [],
            "Final_Verdict": "Unable to analyze resume."
        }