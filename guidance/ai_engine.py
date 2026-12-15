

def career_recommendation(programming, communication, logical, creativity, leadership, problem_solving, teamwork, analytical, technical, confidence, learning, interest):
    """
    AI Career Recommendation Engine
    Compatible with Python 3.7.0
    """

   
    if interest == "AI":
        career = "Artificial Intelligence Engineer"

        skills = [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "TensorFlow",
            "Data Structures",
            "Statistics"
        ]

        courses = [
            "Python Programming",
            "Machine Learning",
            "Deep Learning",
            "Data Science"
        ]

        roadmap = [
            "Learn Python",
            "Learn Data Structures",
            "Study Machine Learning",
            "Study Deep Learning",
            "Build AI Projects",
            "Apply for AI Jobs"
        ]

  
    elif interest == "Web Development":

        career = "Full Stack Web Developer"

        skills = [
            "Python",
            "Django",
            "HTML",
            "CSS",
            "JavaScript",
            "Bootstrap"
        ]

        courses = [
            "HTML & CSS",
            "JavaScript",
            "Python",
            "Django"
        ]

        roadmap = [
            "Learn HTML",
            "Learn CSS",
            "Learn JavaScript",
            "Learn Python",
            "Learn Django",
            "Build Projects"
        ]

  
    elif interest == "Data Science":

        career = "Data Scientist"

        skills = [
            "Python",
            "Pandas",
            "NumPy",
            "SQL",
            "Machine Learning",
            "Statistics"
        ]

        courses = [
            "Python",
            "Data Analysis",
            "Machine Learning"
        ]

        roadmap = [
            "Learn Python",
            "Learn SQL",
            "Learn Pandas",
            "Learn Machine Learning",
            "Build Data Science Projects"
        ]


    elif interest == "Cyber Security":

        career = "Cyber Security Analyst"

        skills = [
            "Networking",
            "Linux",
            "Ethical Hacking",
            "Python",
            "Security"
        ]

        courses = [
            "Networking",
            "Linux",
            "Ethical Hacking"
        ]

        roadmap = [
            "Learn Networking",
            "Learn Linux",
            "Learn Ethical Hacking",
            "Practice Labs",
            "Get Security Certifications"
        ]

    # Cloud Computing
    elif interest == "Cloud Computing":

        career = "Cloud Engineer"

        skills = [
            "AWS",
            "Azure",
            "Docker",
            "Kubernetes",
            "Linux"
        ]

        courses = [
            "AWS",
            "Docker",
            "Linux"
        ]

        roadmap = [
            "Learn Linux",
            "Learn AWS",
            "Learn Docker",
            "Learn Kubernetes",
            "Deploy Cloud Projects"
        ]

    # Networking
    elif interest == "Networking":

        career = "Network Engineer"

        skills = [
            "CCNA",
            "Routing",
            "Switching",
            "Network Security"
        ]

        courses = [
            "CCNA",
            "Networking"
        ]

        roadmap = [
            "Learn Networking Basics",
            "CCNA",
            "Practice Configuration",
            "Network Security"
        ]

    # Software Testing
    elif interest == "Software Testing":

        career = "Software Test Engineer"

        skills = [
            "Manual Testing",
            "Selenium",
            "Automation",
            "Python"
        ]

        courses = [
            "Manual Testing",
            "Automation Testing",
            "Selenium"
        ]

        roadmap = [
            "Manual Testing",
            "Automation",
            "Selenium",
            "Framework Development"
        ]

    # UI/UX
    else:

        career = "UI/UX Designer"

        skills = [
            "Figma",
            "Adobe XD",
            "Wireframing",
            "Prototyping"
        ]

        courses = [
            "Figma",
            "UI Design",
            "UX Design"
        ]

        roadmap = [
            "Learn Design Basics",
            "Learn Figma",
            "Create Portfolio",
            "Apply for UI Jobs"
        ]

    return {

        "career": career,

        "skills": skills,

        "courses": courses,

        "roadmap": roadmap

    }


def chatbot_response(question):

    question = question.lower().strip()


    if "python" in question:
        return """Python is one of the most popular programming languages.
It is widely used in AI, Machine Learning, Data Science, Web Development,
Automation, Cyber Security and Cloud Computing."""

    elif "java" in question:
        return """Java is mainly used for Enterprise Applications,
Android Development, Backend Systems and Banking Software."""

    elif "c++" in question:
        return """C++ is used in Game Development, Competitive Programming,
Embedded Systems and High Performance Applications."""

    elif "javascript" in question:
        return """JavaScript is the language of the web.
Learn HTML, CSS, JavaScript and React to become a Frontend or Full Stack Developer."""


    elif "django" in question:
        return """Django is a Python Web Framework used for building
secure and scalable websites quickly."""

    elif "react" in question:
        return """React.js is a JavaScript library used to create modern,
interactive user interfaces."""

    elif "web development" in question:
        return """Roadmap:
1. HTML
2. CSS
3. JavaScript
4. Bootstrap
5. React
6. Python
7. Django
8. MySQL
9. Build Projects"""

   

    elif "artificial intelligence" in question or "ai" in question:
        return """Artificial Intelligence is the simulation of human intelligence.
Learn Python, Mathematics, Machine Learning, Deep Learning,
TensorFlow/PyTorch and build AI projects."""

    elif "machine learning" in question:
        return """Machine Learning enables computers to learn from data.
Important topics include Regression, Classification, Clustering,
Neural Networks and Model Evaluation."""

    elif "deep learning" in question:
        return """Deep Learning is a subset of Machine Learning using Neural Networks.
Learn TensorFlow, Keras or PyTorch."""

    elif "data science" in question:
        return """Data Science combines Statistics, Python,
Machine Learning and Data Visualization.
Learn Python, Pandas, NumPy, SQL and Power BI."""



    elif "cyber security" in question:
        return """Cyber Security professionals protect computer systems.
Learn Networking, Linux, Python, Ethical Hacking,
Cryptography and Security Tools."""

    elif "ethical hacking" in question:
        return """Ethical Hackers identify vulnerabilities legally.
Popular certifications include CEH and Security+."""


    elif "cloud" in question:
        return """Cloud Engineers work on AWS, Azure and Google Cloud.
Learn Linux, Docker, Kubernetes and Cloud Services."""

    elif "aws" in question:
        return """AWS is the world's leading cloud platform.
Start with AWS Cloud Practitioner certification."""

    elif "docker" in question:
        return """Docker is used to package applications into containers
that run consistently across environments."""

    elif "kubernetes" in question:
        return """Kubernetes manages Docker containers at scale
for production deployments."""


    elif "career" in question:
        return """Complete the Career Assessment.
Based on your skills and interests, I will recommend
the best career path for you."""

    elif "roadmap" in question:
        return """Career Roadmaps are available for:
• AI Engineer
• Data Scientist
• Web Developer
• Cloud Engineer
• Cyber Security Analyst
• App Developer
• Full Stack Developer"""

    elif "software engineer" in question:
        return """Software Engineers design and develop applications.
Strong programming, problem solving and DSA skills are required."""

    elif "backend developer" in question:
        return """Backend Developers build APIs and databases.
Recommended skills:
Python
Django
REST API
SQL
Git
Docker"""

    elif "frontend developer" in question:
        return """Frontend Developers create website interfaces.
Learn HTML, CSS, JavaScript, Bootstrap and React."""

    elif "full stack" in question:
        return """Full Stack Developers know both frontend and backend.
Learn HTML, CSS, JavaScript, React, Python, Django and MySQL."""

    # -----------------------------
    # Resume
    # -----------------------------

    elif "resume" in question:
        return """A good resume should include:
• Contact Information
• Skills
• Education
• Projects
• Certifications
• Achievements
• Internship Experience
• GitHub and LinkedIn Profile"""

    elif "ats" in question:
        return """ATS stands for Applicant Tracking System.
Use keywords from the job description,
simple formatting and avoid tables for better ATS scores."""

    # -----------------------------
    # Interview
    # -----------------------------

    elif "interview" in question:
        return """Prepare for interviews by practicing:
• DSA
• Aptitude
• HR Questions
• Technical Questions
• Communication Skills
• Mock Interviews"""

    elif "hr interview" in question:
        return """Common HR Questions:
• Tell me about yourself.
• Why should we hire you?
• What are your strengths?
• What are your career goals?"""

    elif "technical interview" in question:
        return """Technical interviews focus on:
Programming
Projects
Database
Operating System
Networking
Problem Solving"""

    # -----------------------------
    # Internship & Jobs
    # -----------------------------

    elif "internship" in question:
        return """Internships help you gain practical experience.
Apply through Internshala, LinkedIn and company career portals."""

    elif "job" in question:
        return """To get a software job:
1. Build Projects
2. Improve DSA
3. Prepare Resume
4. Practice Interviews
5. Apply Regularly"""

    elif "salary" in question:
        return """Software salaries depend on skills,
experience, company and location.
Improving projects and certifications can increase opportunities."""

    # -----------------------------
    # Skills
    # -----------------------------

    elif "skills" in question:
        return """Most demanded skills:
Python
Java
SQL
JavaScript
React
Django
AWS
Docker
Git
Machine Learning
Communication
Problem Solving"""

    elif "communication" in question:
        return """Good communication improves interview performance,
team collaboration and leadership opportunities."""

    elif "project" in question:
        return """Strong projects include:
• AI Chatbot
• Resume Analyzer
• Career Guidance Platform
• Hospital Management System
• E-Commerce Website
• Face Recognition System"""

    elif "certification" in question:
        return """Recommended Certifications:
• AWS Cloud Practitioner
• Google Data Analytics
• Microsoft Azure Fundamentals
• Cisco CCNA
• CEH
• TensorFlow Developer"""

    # -----------------------------
    # Greetings
    # -----------------------------

    elif question in ["hi", "hello", "hey"]:
        return """Hello! 👋
I am your AI Career Assistant.
Ask me about careers, resumes, interviews,
programming, AI, jobs or internships."""

    elif "thank" in question:
        return "You're welcome! 😊 Happy learning. Best of luck with your career."

    # -----------------------------
    # Default
    # -----------------------------

    else:
        return """I can help you with:
• Career Guidance
• AI & Machine Learning
• Web Development
• Python
• Django
• Resume Building
• Resume Analysis
• Career Roadmap
• Interview Preparation
• Jobs & Internships
• Certifications
• Skill Development

Please ask a career-related question."""
