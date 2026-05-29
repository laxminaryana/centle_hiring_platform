from re import search

from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q


# =========================
# HOME PAGE
# =========================
def home(request):

    return render(request, 'portal_app/index.html')


# =========================
# REGISTER STUDENT
# =========================
def register_student(request):

    if request.method == 'POST':

        form = StudentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('dashboard')

    else:

        form = StudentForm()

    return render(
        request,
        'portal_app/register.html',
        {
            'form': form
        }
    )


# =========================
# DASHBOARD PAGE
# =========================

def dashboard(request):

    search = request.GET.get('search')

    students = Student.objects.all()

    if search:
        students = students.filter(
        Q(name__icontains=search) |
        Q(skills__icontains=search) |
        Q(role__icontains=search)
    )

    total_students = students.count()

    frontend_count = students.filter(role='Frontend').count()

    backend_count = students.filter(role='Backend').count()

    data_count = students.filter(role='Data Analyst').count()

    context = {

        'students': students,

        'total_students': total_students,

        'frontend_count': frontend_count,

        'backend_count': backend_count,

        'data_count': data_count,
    }

    return render(
        request,
        'portal_app/dashboard.html',
        context
    )


# =========================
# DELETE STUDENT
# =========================
@login_required
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    student.delete()

    return redirect('dashboard')


# =========================
# UPDATE STUDENT
# =========================
@login_required
def update_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():

            form.save()

            return redirect('dashboard')

    else:

        form = StudentForm(instance=student)

    return render(
        request,
        'portal_app/register.html',
        {
            'form': form,
            'edit_mode': True
        }
    )


# =========================
# LOGIN PAGE
# =========================
def login_user(request):

    if request.method == 'POST':

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            return render(
                request,
                'portal_app/login.html',
                {
                    'error': 'Invalid Username or Password'
                }
            )

    return render(request, 'portal_app/login.html')


# =========================
# LOGOUT
# =========================
def logout_user(request):

    logout(request)

    return redirect('login')