from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def home(request):
    return render(request,"students/home.html")
def student_list(request):
    return HttpResponse("Liste des étudiants")
def student_detail(request, id):
    return HttpResponse(f"Détail de l'étudiant {id}")
def teachers(request):
    return HttpResponse("""
    <h1>Liste des enseignants</h1>
    <p>Professeur de Python</p>
    <p>Professeur de Wordpress</p>
    <p>Professeur de Django</p>
    """)
def about(request):
    return HttpResponse("""
        <h1>A propos de notre école</h1>
        <p>Bienvenue à School Manager.</p>
        <p>Notre école accompagne les étudiants dans leur formation.</p>
        """)
