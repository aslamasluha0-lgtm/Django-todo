from django.shortcuts import render,redirect
from todo.models import Task
def home(request):
    task =Task.objects.filter(completed=False)
    completed=Task.objects.filter(completed=True)
    context={
        "task":task,
        "completed":completed
    }
    return render(request,'home.html',context)