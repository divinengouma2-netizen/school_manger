#Données temporaires: elles viendront de la base de données plus tard
students= [
    {"id": 1, "first_name": "Hawa", "last_name": "Diallo", "classe": "L1", "activate": True},
    {"id": 2, "first_name": "Moussa", "last_name": "Ndiaye", "classe": "L2", "activate": True},
    {"id": 3, "first_name": "Fatou", "last_name": "Diop", "classe": "L1", "activate": False},
    {"id": 4, "first_name": "Mouhamed", "last_name": "Diallo", "classe": "L3", "activate": True},
]

from django.shortcuts import render
from django.http import HttpResponse
from django.http import Http404

# Create your views here.

def student_list(request):
    context = {"students": students}
    return render(request, "students/student_list.html", context)
def student_detail(request, id):
    for student in students:
        if student["id"] == id:
            context = {"student": student}
            return render(request, "students/student_detail.html", context)
    raise Http404("Etudiant introuvable")
def students_by_class(request, classe):
    selection = []
    for student in students:
        if student["classe"] == classe:
            selection.append(student)
    context = {"students": selection}
    return render(request, "students/student_list.html", context)
