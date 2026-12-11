from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Evento
from .forms import EventoForm


# Create your views here.
@login_required
def home(request):
    return render(request,'home.html')

@login_required
def novo_evento(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("novo_evento_sucesso") # redirecionamento
    else:
        form = EventoForm()
    return render(request,'novo_evento.html',{'form':form})

@login_required
def novo_evento_sucesso(request):
    return render(request,'novo_evento_sucesso.html') # arquivo