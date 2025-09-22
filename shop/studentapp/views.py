from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Read
def home(request):
    students = Student.objects.all()
    return render(request, "home.html", {"students": students})

# Create
def add_student(request):
    if request.method == "POST":
        roll_no = request.POST.get("roll_no")
        name = request.POST.get("name")
        course = request.POST.get("course")
        email = request.POST.get("email")
        Student.objects.create(roll_no=roll_no, name=name, course=course, email=email)
        return redirect('home')
    return render(request, "add_student.html")

# Update
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.roll_no = request.POST.get("roll_no")
        student.name = request.POST.get("name")
        student.course = request.POST.get("course")
        student.email = request.POST.get("email")
        student.save()
        return redirect('home')
    return render(request, "edit_student.html", {"student": student})

# Delete
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('home')
