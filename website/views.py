from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Funcionario
from .forms import FormularioDeCriacao

def lista_funcionarios(request):
    funcionarios = Funcionario.objects.all()
    return render(request, 'website/funcionarios.html', {'funcionarios': funcionarios})

def cria_funcionario(request):
    if request.method == 'POST':
        form = FormularioDeCriacao(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('website:lista_funcionarios'))
    else:
        form = FormularioDeCriacao()
    return render(request, 'website/form.html', {'form': form})

def index(request):
    return render(request, 'website/funcionarios.html', {'funcionarios': Funcionario.objects.all()})

from django.shortcuts import render, redirect
from .forms import FormularioDeCriacao

def cria_funcionario(request):
    if request.method == 'POST':
        form = FormularioDeCriacao(request.POST)
        if form.is_valid():
            form.save()
            return redirect('website:lista_funcionarios')
    else:
        form = FormularioDeCriacao()

    return render(request, 'website/cadastra-funcionario.html', {'form': form})