from django.shortcuts import get_object_or_404, redirect, render

from .forms import TareaForm
from .models import Tarea


def lista_tareas(request):
	tareas = Tarea.objects.order_by("fecha_entrega")
	return render(request, "tareas/listar.html", {"tareas": tareas})


def crear_tarea(request):
	if request.method == "POST":
		form = TareaForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect("tareas:lista")
	else:
		form = TareaForm()

	return render(request, "tareas/crear.html", {"form": form})


def editar_tarea(request, tarea_id):
	tarea = get_object_or_404(Tarea, pk=tarea_id)

	if request.method == "POST":
		form = TareaForm(request.POST, instance=tarea)
		if form.is_valid():
			form.save()
			return redirect("tareas:lista")
	else:
		form = TareaForm(instance=tarea)

	return render(request, "tareas/editar.html", {"form": form, "tarea": tarea})


def eliminar_tarea(request, tarea_id):
	tarea = get_object_or_404(Tarea, pk=tarea_id)

	if request.method == "POST":
		tarea.delete()
		return redirect("tareas:lista")

	return render(request, "tareas/eliminar.html", {"tarea": tarea})
