from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings


# Create your models here.
from django.db import models
from django.contrib.auth.models import User


# Extend profile for teachers
class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher_profile')
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)

    def __str__(self):
        return f"Prof. {self.user.get_full_name()} ({self.employee_id})"


# Extend profile for students
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    name = models.CharField(max_length=100, default='')
    roll_number = models.CharField(max_length=20, unique=True)
    branch = models.CharField(max_length=50)
    year = models.PositiveIntegerField()
    mentor = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='direct_students')

    student_phone = models.CharField(max_length=15, default='')
    father_name = models.CharField(max_length=100, default='')
    father_phone = models.CharField(max_length=15, default='')
    mother_name = models.CharField(max_length=100, default='')

    def __str__(self):
        return f"{self.name} ({self.roll_number})"


# Relationship table for mentorship (many-to-many style)
class Mentorship(models.Model):
    mentor = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='mentorship_records')
    mentee = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='mentorship_records')
    assigned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('mentor', 'mentee')

    def __str__(self):
        return f"{self.mentor.user.get_full_name()} → {self.mentee.user.get_full_name()}"


# For live chat/messages
class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender.username}: {self.message[:20]}"
    from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Mentor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='mentor_profile')
    # Other fields for the mentor

class Mentee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='mentee_profile')
    mentor = models.ForeignKey(Mentor, on_delete=models.SET_NULL, null=True, related_name='mentees')
    # Other fields for mentee

class Assignment(models.Model):
    mentee = models.ForeignKey(Mentee, on_delete=models.CASCADE, related_name='assignments')
    title = models.CharField(max_length=200)
    description = models.TextField()
    file = models.FileField(upload_to='assignments/')
    submitted_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.title} by {self.mentee.user.username}"

class SharedFile(models.Model):
    mentor = models.ForeignKey(Mentor, on_delete=models.CASCADE, related_name='shared_files')
    file = models.FileField(upload_to='shared_files/')
    description = models.TextField(blank=True, null=True)
    uploaded_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"File shared by {self.mentor.user.username}"
    from django.db import models
from django.utils import timezone

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField(default=timezone.now)
    status = models.CharField(max_length=10, choices=[
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
    ])
    remarks = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('student', 'date')  # Prevent duplicate entries per day

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"
    


