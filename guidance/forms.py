from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import StudentProfile
from .models import Assessment
from .models import Contact



class RegisterForm(UserCreationForm):

    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    email = forms.EmailField()

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2'
        ]

    def __init__(self, *args, **kwargs):
        super(RegisterForm, self).__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'



class StudentProfileForm(forms.ModelForm):

    class Meta:

        model = StudentProfile

        fields = [
            'mobile',
            'age',
            'gender',
            'education',
            'college',
            'branch',
            'skills',
            'profile_pic',
            'resume'
        ]

        widgets = {

            'mobile': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'age': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'gender': forms.Select(
                choices=[
                    ('Male', 'Male'),
                    ('Female', 'Female'),
                    ('Other', 'Other')
                ],
                attrs={
                    'class': 'form-control'
                }
            ),

            'education': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'college': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'branch': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'skills': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),

        }



class AssessmentForm(forms.ModelForm):

    class Meta:

        model = Assessment

        exclude = ['user', 'created_at']

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs.update({
                'class': 'form-control'
            })


class ResumeUploadForm(forms.Form):

    resume = forms.FileField(
        label="Upload Resume (PDF/DOCX)",
        widget=forms.ClearableFileInput(
            attrs={
                'class': 'form-control',
                'accept': '.pdf,.doc,.docx'
            }
        )
    )


class ContactForm(forms.ModelForm):

    class Meta:

        model = Contact

        fields = [

            'name',
            'email',
            'subject',
            'message'

        ]

        widgets = {

            'name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),

            'subject': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5
            })

        }