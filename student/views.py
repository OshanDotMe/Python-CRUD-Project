from django.shortcuts import render, redirect
from .models import student

def add_student(request):
  if request.method == 'POST':
    name = request.POST.get('name')
    age = request.POST.get('age')
    email = request.POST.get('email')

    student.objects.create(
      name=name,
      age=age,
      email=email
    )
    return redirect('add_student')
  
  return render(request, 'student/add_student.html')

def view_students(request):
  students = student.objects.all()

  return render(request, 'student/student_list.html', {
    'students': students
  })

def edit_students(request, id):
  students = student.objects.get(id=id)

  if request.method == 'POST':
    students.name = request.POST.get('name')
    students.age = request.POST.get('age')
    students.email = request.POST.get('email')

    students.save()
    return redirect('view_students')
  return render(request, 'student/edit_student.html',{
    'students':students
  })

def delete_student(request, id):
  students = student.objects.get(id=id)
  students.delete()
  return redirect('view_students')
