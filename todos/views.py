from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# READ + CREATE
def index(request):
    tasks = Task.objects.order_by('-created')
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        notes = request.POST.get('notes', '').strip()
        if title:
            Task.objects.create(title=title, notes=notes)
        return redirect('index')
    return render(request, 'todos/index.html', {'tasks': tasks})

# UPDATE (edit title/notes)
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.title = request.POST.get('title', '').strip()
        task.notes = request.POST.get('notes', '').strip()
        task.save()
        return redirect('index')
    return render(request, 'todos/edit.html', {'task': task})

# DELETE
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('index')

# COMPLETION toggle
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.complete = not task.complete
    task.save()
    return redirect('index')
