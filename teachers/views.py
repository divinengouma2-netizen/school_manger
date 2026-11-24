from django.shortcuts import render

# Create your views here.
teachers = [
    {"first_name": "Mamadou", "last_name": "Ba", "Subject": "Mathématiques"},
    {"first_name": "Aissatou", "last_name": "Sy", "Subject": "Informatique"},
    {"first_name": "Cheikh", "last_name": "Diallo", "Subject": "Anglais"},
]

def teacher_list(request):
    context = {"teachers": teachers}
    return render(request, "teachers/teacher_list.html", context)