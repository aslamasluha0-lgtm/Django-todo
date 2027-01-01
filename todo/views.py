from django.shortcuts import render,get_object_or_404,redirect
from .models import Task

def mark_done(request,id):
    task = get_object_or_404(Task,id=id)
    task.completed=True
    task.save()
    return redirect('home')

def add_task(request):
    newtask = request.POST['task']
    Task.objects.create(task=newtask)
    return redirect('home')

def delete_task(request,id):
    task=get_object_or_404(Task,id=id)
    task.delete()
    return redirect('home')

def edit_task(request,id):
    task= get_object_or_404(Task,id=id)
    if request.POST:
        newtask = request.POST['task']
        task.task=newtask
        task.save()
        return redirect('home')
       
    else:
        context={
            "task":task
        }
    return render(request,'edit.html',context)

def mark_undone(request,id):
    task = get_object_or_404(Task,id=id)
    task.completed=False
    task.save()
    return redirect('home')



    

