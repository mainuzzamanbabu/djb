from django.shortcuts import render, get_object_or_404, redirect
from .models import Student

def student_list(request):
    students = Student.objects.all()
    print(type(students))
    return render(request, 'students/list.html', {'students': students})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/detail.html', {'student': student})

def student_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        score = request.POST.get('score')
        if name and score:
            Student.objects.create(name=name, score=score)
            return redirect('student_list')
    return render(request, 'students/form.html', {'action': 'Create'})

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        name = request.POST.get('name')
        score = request.POST.get('score')
        if name and score:
            student.name = name
            student.score = score
            student.save()
            return redirect('student_list')
    return render(request, 'students/form.html', {'student': student, 'action': 'Update'})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students/delete.html', {'student': student})