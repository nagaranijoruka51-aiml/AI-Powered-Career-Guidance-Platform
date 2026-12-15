from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    mobile = models.CharField(max_length=15)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)

    education = models.CharField(max_length=100)
    college = models.CharField(max_length=150)
    branch = models.CharField(max_length=100)

    skills = models.TextField()

    profile_pic = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)

    def __str__(self):
        return self.user.username

class Assessment(models.Model):

    INTEREST_CHOICES = [

        ('AI', 'Artificial Intelligence'),
        ('DS', 'Data Science'),
        ('WD', 'Web Development'),
        ('APP', 'App Development'),
        ('CYBER', 'Cyber Security'),
        ('CLOUD', 'Cloud Computing'),
        ('ML', 'Machine Learning')

    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    interest = models.CharField(
        max_length=20,
        choices=INTEREST_CHOICES
    )

    programming = models.IntegerField()

    communication = models.IntegerField()

    logical = models.IntegerField()

    creativity = models.IntegerField()

    leadership = models.IntegerField()

    problem_solving = models.IntegerField()

    teamwork = models.IntegerField()

    analytical = models.IntegerField(default=5)

    technical = models.IntegerField(default=5)

    confidence = models.IntegerField(default=5)

    learning = models.IntegerField(default=5)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.user.username


class Recommendation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    career = models.CharField(max_length=100)

    required_skills = models.TextField()

    recommended_courses = models.TextField()

    roadmap = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username

class ChatHistory(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    question = models.TextField()

    answer = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username

class Resume(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    career_objective = models.TextField()

    education = models.TextField()

    skills = models.TextField()

    projects = models.TextField(blank=True)

    certifications = models.TextField(blank=True)

    experience = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

class ResumeAnalysis(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    resume = models.FileField(upload_to='resume_analysis/')

    score = models.IntegerField(default=0)

    feedback = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username

class CareerRoadmap(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    career = models.CharField(max_length=100)

    roadmap = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.career}"

class InterviewQuestion(models.Model):

    CATEGORY_CHOICES = [
        ('HR', 'HR'),
        ('TECH', 'Technical'),
        ('APT', 'Aptitude'),
    ]

    category = models.CharField(
        max_length=10,
        choices=CATEGORY_CHOICES
    )

    question = models.TextField()

    answer = models.TextField()

    def __str__(self):
        return self.question[:50]

class Job(models.Model):

    JOB_TYPE = [
        ('Job', 'Job'),
        ('Internship', 'Internship'),
    ]

    title = models.CharField(max_length=150)

    company = models.CharField(max_length=150)

    location = models.CharField(max_length=100)

    salary = models.CharField(max_length=100)

    job_type = models.CharField(
        max_length=20,
        choices=JOB_TYPE
    )

    description = models.TextField()

    apply_link = models.URLField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Contact(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    subject = models.CharField(max_length=200)

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

