from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login
from .forms import UserForm, StudentForm, TeacherForm, AddMenteeForm
from .models import User, Student, Teacher, Message, Mentorship
from django.shortcuts import render, redirect, get_object_or_404



def file(request):
    return render(request, 'ementoring/file.html')

from django.shortcuts import render

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Student,Teacher

def login_view(request):
    if request.method == 'POST':
        roll_number = request.POST['roll_number']
        password = request.POST['password']

        # Use roll number as the username
        try:
            user = User.objects.get(username=roll_number)
        except User.DoesNotExist:
            messages.error(request, 'Invalid roll number or password.')
            return render(request, 'ementoring/login.html')

        user = authenticate(request, username=roll_number, password=password)

        if user is not None:
            login(request, user)
            try:
                student = user.student_profile
                return redirect('student_dashboard')  # route to student dashboard
            except Student.DoesNotExist:
                messages.error(request, 'You are not registered as a student.')
        else:
            messages.error(request, 'Invalid roll number or password.')

    return render(request, 'ementoring/login.html')


from django.shortcuts import render, redirect
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import UserForm, StudentForm

def register_student(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST)
        student_form = StudentForm(request.POST)

        if user_form.is_valid() and student_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()

            student = student_form.save(commit=False)
            student.user = user
            student.save()

            login(request, user)
            return redirect('login')  # Change this to your actual redirect

    else:
        user_form = UserForm()
        student_form = StudentForm()

    return render(request, 'ementoring/register_student.html', {
        'user_form': user_form,
        'student_form': student_form
    })
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from .forms import UserForm, TeacherForm

def register_teacher(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST)
        teacher_form = TeacherForm(request.POST)

        if user_form.is_valid() and teacher_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()

            teacher = teacher_form.save(commit=False)
            teacher.user = user
            teacher.save()

            login(request, user)  # Log in the teacher after registration
            return redirect('file')  # Change 'file' to your actual success view name

    else:
        user_form = UserForm()
        teacher_form = TeacherForm()

    return render(request, 'ementoring/register_teacher.html', {
        'user_form': user_form,
        'teacher_form': teacher_form
    })

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import TeacherForm
from .models import Teacher
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import UserForm, TeacherForm
from .models import Teacher

def register_teacher(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST)
        teacher_form = TeacherForm(request.POST)

        if user_form.is_valid() and teacher_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()

            teacher = teacher_form.save(commit=False)
            teacher.user = user
            teacher.save()

            login(request, user)
            return redirect('file')  # Change to your actual redirect URL

    else:
        user_form = UserForm()
        teacher_form = TeacherForm()

    return render(request, 'ementoring/register_teacher.html', {
        'user_form': user_form,
        'teacher_form': teacher_form
    })
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Student

@login_required
def student_dashboard(request):
    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        student = None

    return render(request, 'ementoring/student_dashboard.html', {'student': student})

from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect('login')  # or wherever you want to redirect after logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Teacher

@login_required
def teacher_dashboard(request):
    try:
        teacher = request.user.teacher_profile  # Access teacher's extended profile
    except Teacher.DoesNotExist:
        teacher = None

    context = {
        'teacher': teacher
    }
    return render(request, 'ementoring/teacher_dashboard.html', context)
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Teacher
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import Teacher

def teacher_login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            try:
                # Confirm the user has a Teacher profile
                user.teacher_profile
                login(request, user)
                return redirect('teacher_dashboard')
            except Teacher.DoesNotExist:
                messages.error(request, 'You are not registered as a teacher.')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'ementoring/teacher_login.html')
from django.shortcuts import render
from .models import Teacher

def mentorlist(request):
    teachers = Teacher.objects.select_related('user').all()
    return render(request, 'ementoring/mentorlist.html', {'teachers': teachers})
# views.py
from django.shortcuts import render
from .models import Student

def mentees(request):
    students = Student.objects.select_related('user', 'mentor__user').all()
    return render(request, 'ementoring/mentees.html', {'students': students})
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Teacher, Mentorship, Student
from .forms import AddMenteeForm
from django.contrib import messages

@login_required
def add_mentees(request):
    try:
        mentor = request.user.teacher_profile
    except Teacher.DoesNotExist:
        messages.error(request, "You are not registered as a teacher.")
        return redirect('teacher_dashboard')  # Or another appropriate view

    if request.method == 'POST':
        form = AddMenteeForm(request.POST)
        if form.is_valid():
            student = form.cleaned_data['roll_number']
            # Prevent duplicate mentorships
            if Mentorship.objects.filter(mentor=mentor, mentee=student).exists():
                messages.warning(request, "This mentee is already assigned to you.")
            else:
                Mentorship.objects.create(mentor=mentor, mentee=student)
                messages.success(request, f"{student.user.get_full_name()} has been added as your mentee.")
                return redirect('add_mentees')
    else:
        form = AddMenteeForm()

    # Show current mentees
    current_mentees = Mentorship.objects.filter(mentor=mentor).select_related('mentee__user')

    return render(request, 'ementoring/add_mentees.html', {
        'form': form,
        'current_mentees': current_mentees,
    })
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Message, User,models
import json

@login_required
@csrf_exempt
def send_message(request):
    if request.method == "POST":
        data = json.loads(request.body)
        receiver_id = data['receiver_id']
        content = data['content']

        receiver = User.objects.get(id=receiver_id)
        message = Message.objects.create(sender=request.user, receiver=receiver, content=content)

        return JsonResponse({
            'status': 'success',
            'message': {
                'sender': request.user.username,
                'content': message.content,
                'timestamp': message.timestamp.strftime("%Y-%m-%d %H:%M:%S")
            }
        })
@login_required
def fetch_messages(request, user_id):
    messages = Message.objects.filter(
        (models.Q(sender=request.user, receiver__id=user_id) | 
         models.Q(sender__id=user_id, receiver=request.user))
    ).order_by('timestamp')

    return JsonResponse([{
        'sender': msg.sender.username,
        'content': msg.content,
        'timestamp': msg.timestamp.strftime("%Y-%m-%d %H:%M:%S")
    } for msg in messages], safe=False)
# ementoring/views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Message
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
import json
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.timezone import now
from django.shortcuts import render
from django.contrib.auth.models import User

from .models import Message, Teacher, Student, Mentorship

@login_required
def chat(request, user_id):
    other_user = User.objects.get(id=user_id)
    return render(request, 'ementoring/chat.html', {'other_user': other_user})
@csrf_exempt
@login_required
@csrf_exempt
@login_required


@login_required
def fetch_group_messages(request):
    messages = Message.objects.order_by('timestamp')
    data = {
        'messages': [
            {
                'sender': msg.sender.username,
                'message': msg.message,
                'is_me': msg.sender == request.user
            }
            for msg in messages
        ]
    }
    return JsonResponse(data)

@csrf_exempt  # Only keep this if you're using AJAX with manual CSRF setup
def send_group_message(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        message = data.get('message')
        if message:
            Message.objects.create(sender=request.user, message=message)
            return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'})

@csrf_exempt
@login_required
def send_message(request, user_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        message = data.get('message')
        receiver = User.objects.get(id=user_id)
        Message.objects.create(sender=request.user, receiver=receiver, message=message)
        return JsonResponse({'status': 'ok'})

from django.shortcuts import redirect
import uuid

def start_live_session(request, teacher_id):
    # Create a unique room name using UUID or use teacher id
    room_name = f"mentoring-session-{teacher_id}-{uuid.uuid4().hex[:6]}"
    
    # Redirect to a Jitsi Meet room
    return redirect(f"https://meet.jit.si/{room_name}")
from django.shortcuts import get_object_or_404, redirect
from .models import Student
from django.shortcuts import render, redirect
def live_session(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    
    # Assuming each student has a mentor relationship
    mentor = student.mentor  # or `student.teacher` depending on your model

    if mentor:
        room_name = f"mentoring-session-{mentor.id}"  # Same room used by mentor
        return redirect(f"https://meet.jit.si/{room_name}")
    
    return render(request, 'ementoring/live_session.html')
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Assignment, SharedFile, Mentee, Mentor
from .forms import AssignmentForm, SharedFileForm

@login_required
def submit_assignment(request):
    if request.method == 'POST':
        form = AssignmentForm(request.POST, request.FILES)
        if form.is_valid():
            mentee = Mentee.objects.get(user=request.user)
            form.instance.mentee = mentee
            form.save()
            return redirect('assignment_success.html')  # Redirect to a success page
    else:
        form = AssignmentForm()
    return render(request, 'submit_assignment.html', {'form': form})

@login_required
def mentor_shared_files(request):
    if request.method == 'POST':
        form = SharedFileForm(request.POST, request.FILES)
        if form.is_valid():
            mentor = Mentor.objects.get(user=request.user)
            form.instance.mentor = mentor
            form.save()
            return redirect('shared_assignment.html')  # Redirect to success page
    else:
        form = SharedFileForm()
    return render(request, 'ementoring/mentor_shared_files.html', {'form': form})
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def shared_assignment(request):
    # Handle logic for sharing assignments
    return render(request, 'ementoring/shared_assignment.html')
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Student  # assuming you have a Student model

@login_required
def live_session_view(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    session_id = f"session_{student.id}_{student.year}"
    return render(request, 'ementoring/live_session.html', {'session_id': session_id})



