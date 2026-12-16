from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Evento
from .forms import EventoForm

# Create your views here.
@login_required
def home(request):
    eventos = Evento.objects.all()
    return render(request,'home.html',{'eventos':eventos})

@login_required
def novo_evento(request):
    if request.method == "POST":
        form = EventoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("novo_evento_sucesso")
    else:
        form = EventoForm()
    return render(request,'novo_evento.html',{'form': form})

@login_required
def novo_evento_sucesso(request):
    return render(request,"novo_evento_sucesso.html")

@login_required
def alterar_evento(request, codigo_evento):
    evento = Evento.objects.get(codigo_evento=codigo_evento)
    if request.method == "POST":
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            return redirect("alterar_evento_sucesso")
    else:
        form = EventoForm(instance=evento)
    return render(request,'alterar_evento.html',{
        'form': form,
        'evento': evento,
    })

@login_required
def alterar_evento_sucesso(request):
    return render(request, "alterar_evento_sucesso.html")

@login_required
def excluir_evento(request, codigo_evento):
    evento = Evento.objects.get(codigo_evento=codigo_evento)
    evento.delete()
    return redirect('home')