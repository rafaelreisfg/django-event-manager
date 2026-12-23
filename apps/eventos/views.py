from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST
from .forms import EventoForm
from .models import Evento


@login_required
def home(request):
    hoje = timezone.localdate()
    eventos = list(Evento.objects.all().order_by('data_evento', 'horario'))

    proximos_count = 0
    realizados_count = 0
    proximo_evento = None

    for evento in eventos:
        if evento.data_evento == hoje:
            evento.status_key = 'today'
            evento.status_label = 'Hoje'
            evento.filtro_grupo = 'upcoming'
            proximos_count += 1
            if proximo_evento is None:
                proximo_evento = evento
        elif evento.data_evento > hoje:
            evento.status_key = 'upcoming'
            evento.status_label = 'Próximo'
            evento.filtro_grupo = 'upcoming'
            proximos_count += 1
            if proximo_evento is None:
                proximo_evento = evento
        else:
            evento.status_key = 'past'
            evento.status_label = 'Realizado'
            evento.filtro_grupo = 'past'
            realizados_count += 1

    return render(request, 'home.html', {
        'eventos': eventos,
        'total_eventos': len(eventos),
        'proximos_count': proximos_count,
        'realizados_count': realizados_count,
        'proximo_evento': proximo_evento,
    })


@login_required
def novo_evento(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            evento = form.save()
            messages.success(request, f'Evento "{evento.nome}" cadastrado com sucesso.')
            return redirect('home')
    else:
        form = EventoForm()
    return render(request, 'novo_evento.html', {'form': form})


@login_required
def novo_evento_sucesso(request):
    return render(request, 'novo_evento_sucesso.html')


@login_required
def alterar_evento(request, codigo_evento):
    evento = get_object_or_404(Evento, codigo_evento=codigo_evento)
    if request.method == 'POST':
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            evento = form.save()
            messages.success(request, f'Evento "{evento.nome}" atualizado com sucesso.')
            return redirect('home')
    else:
        form = EventoForm(instance=evento)
    return render(request, 'alterar_evento.html', {
        'form': form,
        'evento': evento,
    })


@login_required
def alterar_evento_sucesso(request):
    return render(request, 'alterar_evento_sucesso.html')


@login_required
@require_POST
def excluir_evento(request, codigo_evento):
    evento = get_object_or_404(Evento, codigo_evento=codigo_evento)
    nome = evento.nome
    evento.delete()
    messages.success(request, f'Evento "{nome}" excluído com sucesso.')
    return redirect('home')