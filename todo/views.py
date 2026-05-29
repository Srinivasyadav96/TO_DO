from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Task


# Create your views here.
def addtask(request):
    tasks=request.POST['task']
    Task.objects.create(task=tasks)
    return redirect('home')
    