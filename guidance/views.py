from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

import json
import PyPDF2

from .resume_ai import analyze_resume
from .forms import RegisterForm, StudentProfileForm, AssessmentForm, ContactForm
from .models import StudentProfile, Assessment, Recommendation, ChatHistory, Contact
from .ai_engine import career_recommendation, chatbot_response




def home(request):

    return render(request, 'home.html')



def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            StudentProfile.objects.create(
                user=user,
                mobile='',
                age=18,
                gender='Male',
                education='',
                college='',
                branch='',
                skills=''
            )

            messages.success(
                request,
                'Registration Successful.'
            )

            return redirect('login')

    else:

        form = RegisterForm()


    return render(
        request,
        'register.html',
        {'form': form}
    )


def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')

        password = request.POST.get('password')


        user = authenticate(
            username=username,
            password=password
        )


        if user is not None:

            login(request, user)

            messages.success(
                request,
                "Login Successful!"
            )

            return redirect('dashboard')


        else:

            messages.error(
                request,
                "Invalid Username or Password"
            )


    return render(
        request,
        'login.html'
    )



@login_required
def dashboard(request):

    profile = StudentProfile.objects.get(
        user=request.user
    )

    return render(
        request,
        'dashboard.html',
        {'profile': profile}
    )


# ==========================
# Profile
# ==========================

@login_required
def profile(request):

    profile = StudentProfile.objects.get(
        user=request.user
    )

    return render(
        request,
        'profile.html',
        {'profile': profile}
    )



@login_required
def edit_profile(request):

    profile = StudentProfile.objects.get(
        user=request.user
    )


    if request.method == 'POST':

        form = StudentProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )


        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Profile Updated Successfully."
            )

            return redirect('profile')


    else:

        form = StudentProfileForm(
            instance=profile
        )


    return render(
        request,
        'edit_profile.html',
        {'form': form}
    )


@login_required
def assessment(request):

    if request.method == 'POST':

        form = AssessmentForm(request.POST)


        if form.is_valid():

            assessment = form.save(commit=False)

            assessment.user = request.user

            assessment.save()


            messages.success(
                request,
                "Assessment Submitted Successfully."
            )


            return redirect('recommendation')


    else:

        form = AssessmentForm()


    return render(
        request,
        'assessment.html',
        {'form': form}
    )


@login_required
def recommendation(request):

    try:

        assessment = Assessment.objects.filter(
            user=request.user
        ).latest('created_at')


    except Assessment.DoesNotExist:

        messages.error(
            request,
            "Please complete the assessment first."
        )

        return redirect('assessment')


    result = career_recommendation(

        assessment.programming,
        assessment.communication,
        assessment.logical,
        assessment.creativity,
        assessment.leadership,
        assessment.problem_solving,
        assessment.teamwork,
        assessment.analytical,
        assessment.technical,
        assessment.confidence,
        assessment.learning,
        assessment.interest

    )


    Recommendation.objects.create(

        user=request.user,

        career=result['career'],

        required_skills=", ".join(result['skills']),

        recommended_courses=", ".join(result['courses']),

        roadmap="\n".join(result['roadmap'])

    )


    context = {

        'career': result['career'],

        'skills': result['skills'],

        'courses': result['courses'],

        'roadmap': result['roadmap']

    }


    return render(
        request,
        'recommendation.html',
        context
    )


@login_required
def chatbot(request):

    answer = None


    if request.method == 'POST':

        question = request.POST.get('question')


        answer = chatbot_response(question)


        ChatHistory.objects.create(

            user=request.user,

            question=question,

            answer=answer

        )


    chats = ChatHistory.objects.filter(
        user=request.user
    ).order_by('-created_at')


    return render(
        request,
        'chatbot.html',
        {
            'answer': answer,
            'chats': chats
        }
    )

@login_required
def resume_builder(request):

    if request.method == "POST":

        context = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "phone": request.POST.get("phone"),
            "location": request.POST.get("location"),
            "objective": request.POST.get("objective"),
            "education": request.POST.get("education"),
            "skills": request.POST.get("skills"),
            "projects": request.POST.get("projects"),
            "experience": request.POST.get("experience"),
            "certifications": request.POST.get("certifications"),
            "languages": request.POST.get("languages"),
        }

        return render(request, "resume_preview.html", context)

    return render(request, "resume_builder.html")


@login_required
def resume_preview(request):
    return render(request, "resume_preview.html")
                     # ==========================
# AI Resume Analyzer
# ==========================
@login_required
def resume_analyzer(request):

    result = None

    if request.method == "POST":

        uploaded_file = request.FILES.get("resume")

        if uploaded_file:

            try:

                text = ""

                if uploaded_file.name.endswith(".pdf"):

                    reader = PyPDF2.PdfReader(uploaded_file)

                    for page in reader.pages:

                        page_text = page.extract_text()

                        if page_text:
                            text += page_text

                else:

                    text = uploaded_file.read().decode(
                        "utf-8",
                        errors="ignore"
                    )

                result = analyze_resume(text)

            except Exception as e:

                result = {
                    "Resume Score": 0,
                    "ATS Compatibility Score": 0,
                    "Strengths": [],
                    "Weaknesses": [str(e)],
                    "Missing_Technical_Skills": [],
                    "Grammar_Improvements": [],
                    "Personalized_Suggestions": [],
                    "Best_Career_Match": "Unknown",
                    "Recommended_Certifications": [],
                    "Final_Verdict": "Resume analysis failed."
                }

    return render(
        request,
        "resume_analyzer.html",
        {"result": result}
    )


@login_required
def career_roadmap(request):

    recommendation = Recommendation.objects.filter(
        user=request.user
    ).last()

    if recommendation:

        context = {
            "career": recommendation.career,
            "skills": recommendation.required_skills.split(", "),
            "courses": recommendation.recommended_courses.split(", "),
            "roadmap": recommendation.roadmap.split("\n")
        }

    else:

        context = {
            "career": "No Recommendation Found",
            "skills": [],
            "courses": [],
            "roadmap": []
        }

    return render(request, "career_roadmap.html", context)


@login_required
def interview_preparation(request):

    recommendation = Recommendation.objects.filter(
        user=request.user
    ).last()

    career = recommendation.career if recommendation else "Software Engineer"

    technical_questions = [

        "Explain your final year project.",
        "What is Python?",
        "Explain Object Oriented Programming.",
        "Difference between List and Tuple.",
        "Explain Django MVC Architecture.",
        "What is Machine Learning?",
        "Difference between AI and ML?",
        "Explain SQL JOIN.",
        "Difference between GET and POST.",
        "What are APIs?"

    ]

    hr_questions = [

        "Tell me about yourself.",
        "Why should we hire you?",
        "What are your strengths?",
        "What are your weaknesses?",
        "Where do you see yourself in five years?",
        "Why do you want to join our company?",
        "Describe a challenging situation.",
        "Why should we select you?"

    ]

    return render(request,
                  "interview_preparation.html",
                  {
                      "career": career,
                      "technical_questions": technical_questions,
                      "hr_questions": hr_questions
                  })

@login_required
def jobs(request):

    recommendation = Recommendation.objects.filter(
        user=request.user
    ).last()

    career = recommendation.career if recommendation else "Software Engineer"

    jobs = [

        {
            "title": "Python Developer",
            "company": "TCS",
            "location": "Hyderabad",
            "experience": "0-2 Years",
            "salary": "₹4-6 LPA",
            "description": "Python and Django Developer.",
            "link": "https://www.tcs.com/careers"
        },

        {
            "title": "AI Engineer",
            "company": "Infosys",
            "location": "Bengaluru",
            "experience": "0-2 Years",
            "salary": "₹6-10 LPA",
            "description": "Artificial Intelligence Engineer.",
            "link": "https://www.infosys.com/careers"
        },

        {
            "title": "Data Analyst",
            "company": "Accenture",
            "location": "Chennai",
            "experience": "Freshers",
            "salary": "₹5-8 LPA",
            "description": "Analyze business data and prepare reports.",
            "link": "https://www.accenture.com/in-en/careers"
        }

    ]

    return render(request,
                  "jobs.html",
                  {
                      "career": career,
                      "jobs": jobs
                  })



def contact(request):

    if request.method == "POST":

        form = ContactForm(request.POST)


        if form.is_valid():

            form.save()


            messages.success(
                request,
                "Message sent successfully."
            )


            return redirect('contact')


    else:

        form = ContactForm()


    return render(
        request,
        "contact.html",
        {'form': form}
    )



@login_required
def user_logout(request):

    logout(request)

    return redirect('home')
