from django import forms
from django.contrib.auth.models import User
from .models import Student, Teacher

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    ROLE_CHOICES = [('student', 'Student'), ('teacher', 'Teacher')]
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.RadioSelect)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name']
from django import forms
from django.contrib.auth.models import User
from .models import Student

from django import forms
from django.contrib.auth.models import User

from django import forms
from django.contrib.auth.models import User

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']  # Removed first_name, last_name

from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'name', 'roll_number', 'branch', 'year',
            'student_phone', 'father_name', 'father_phone', 'mother_name'
        ]
        widgets = {
            'student_phone': forms.TextInput(attrs={'placeholder': 'Enter student phone number'}),
            'father_name': forms.TextInput(attrs={'placeholder': "Father's full name"}),
            'father_phone': forms.TextInput(attrs={'placeholder': "Father's contact number"}),
            'mother_name': forms.TextInput(attrs={'placeholder': "Mother's full name"}),
        }

from django import forms
from .models import Teacher

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['employee_id', 'department', 'designation']
        from django import forms
from .models import Student

class AddMenteeForm(forms.Form):
    roll_number = forms.CharField(label='Mentee Roll Number', max_length=20)

    def clean_roll_number(self):
        roll_number = self.cleaned_data.get('roll_number')
        try:
            student = Student.objects.get(roll_number=roll_number)
        except Student.DoesNotExist:
            raise forms.ValidationError("Student with this roll number does not exist.")
        return student  # Return the student object instead of just roll_number
    from django import forms
from .models import Assignment, SharedFile

class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ['title', 'description', 'file']

class SharedFileForm(forms.ModelForm):
    class Meta:
        model = SharedFile
        fields = ['file', 'description']


