from django.shortcuts import render
from django.http import HttpResponse
from .models import Aluno

def hello_aluno(request):
    return HttpResponse("Olá, aluno")

def aluno(request):
    alunos = Aluno.objects.all()
    return render(request, 'aluno.html', {"alunos": alunos})
# Create your views here.
