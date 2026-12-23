from django import forms
from .models import Evento


class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ['nome', 'local', 'data_evento', 'horario']
        labels = {
            'nome': 'Nome do evento',
            'local': 'Local',
            'data_evento': 'Data',
            'horario': 'Horário',
        }
        widgets = {
            'nome': forms.TextInput(
                attrs={
                    'class': 'form-input',
                    'id': 'nome',
                    'placeholder': 'Ex: Summit de Engenharia de Dados',
                    'required': True,
                }
            ),
            'local': forms.TextInput(
                attrs={
                    'class': 'form-input',
                    'id': 'local',
                    'placeholder': 'Ex: Auditório Principal ou Link Online',
                    'required': True,
                }
            ),
            'data_evento': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'type': 'date',
                    'class': 'form-input',
                    'id': 'data_evento',
                    'required': True,
                }
            ),
            'horario': forms.TimeInput(
                format='%H:%M',
                attrs={
                    'type': 'time',
                    'class': 'form-input',
                    'id': 'horario',
                    'required': True,
                }
            ),
        }