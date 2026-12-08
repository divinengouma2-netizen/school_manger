from django.contrib import messages 
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import permission_required
from django.shortcuts import redirect, render, get_object_or_404

from .form import TeacherForm 
from .models import Teacher

# Create your views here.

@login_required
@permission_required("teachers.view_teacher", raise_exception=True) 
def teacher_list(request):
    context = {"teachers": Teacher.objects.all()}
    return render(request, "teachers/teacher_list.html", context)
@login_required
@permission_required("teachers.view_teacher", raise_exception=True)
def teacher_detail(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)
    context = {"teacher": teacher}
    return render(request, "teachers/teacher_detail.html", context)
def teacher_create(request):     
    if request.method == "POST":         
        form = TeacherForm(request.POST)         
        if form.is_valid():             
            teacher = form.save()             
            messages.success(request, f"{teacher} a été ajouté(e).")             
            return redirect("teachers:list")     
    else:         
        form = TeacherForm()     
    context = {"form": form, "title": "Ajouter un enseignant"}     
    return render(request, "teachers/teacher_form.html", context)

@login_required
@permission_required("teachers.change_teacher", raise_exception=True)
def teacher_update(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)

    if request.method == "POST":
        form = TeacherForm(request.POST, instance=teacher)

        if form.is_valid():
            teacher = form.save()
            messages.success(request, f"Les informations de {teacher} ont été modifiées.")
            return redirect("teachers:detail", teacher_id=teacher.id)

    else:
        form = TeacherForm(instance=teacher)

    context = {
        "form": form,
        "title": "Modifier un enseignant",
        "teacher": teacher,
    }

    return render(request, "teachers/teacher_form.html", context)

@login_required
@permission_required("teachers.delete_teacher", raise_exception=True)
def teacher_delete(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)

    if request.method == "POST":
        teacher_name = str(teacher)
        teacher.delete()
        messages.success(request, f"{teacher_name} a été supprimé(e).")
        return redirect("teachers:list")

    context = {"teacher": teacher}
    return render(request, "teachers/teacher_confirm_delete.html", context)

