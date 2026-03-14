from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib.auth import logout
from django.db.models.functions import Lower


@login_required
def home(request):
    search_query = request.GET.get('search', '')

    students = Student.objects.all()

    if search_query:
        students = students.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query)
        )

    students = students.order_by(Lower('name'))

    return render(request, 'home.html', {
        'students': students,
        'search_query': search_query
    })

@login_required
def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        email = request.POST['email']
        Student.objects.create(name=name, age=age, email=email)
        return redirect('/')
    return render(request, 'add.html')

@login_required
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.email = request.POST['email']
        student.save()
        return redirect('/')
    return render(request, 'edit.html', {'student': student})

@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('/')




@login_required
def home(request):
    search_query = request.GET.get('search', '')
    
    students = Student.objects.all()

    if search_query:
        students = students.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query)
        )

    context = {
        'students': students,
        'search_query': search_query
    }

    return render(request, 'home.html', context)

def user_logout(request):
    logout(request)
    return redirect('/')