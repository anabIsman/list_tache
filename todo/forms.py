from django import forms
from .models import Task


class Formtask(forms.ModelForm):
    tache = forms.CharField(max_length=150, widget=forms.TextInput(attrs={
        'placeholder': 'Entrez votre tâche', 
        'class': 'form-control '
        }))

    class Meta:
        model = Task
        fields = [
            'tache',
        ]