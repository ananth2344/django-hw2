from django.shortcuts import render

def student_list(request):
    students = [
        {'name': 'Arjun', 'grade': 90, 'passed': True},
        {'name': 'Meera', 'grade': 50, 'passed': False},
        {'name': 'Ravi', 'grade': 72, 'passed': True},
    ]

    return render(request, 'students.html', {'students': students})
