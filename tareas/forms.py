from django import forms

from .models import Tarea


class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ["titulo", "descripcion", "materia", "fecha_entrega"]
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control"}),
            "descripcion": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "materia": forms.TextInput(attrs={"class": "form-control"}),
            "fecha_entrega": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
        }
