from django.urls import path

from . import views

app_name = "tareas"

urlpatterns = [
    path("", views.lista_tareas, name="lista"),
    path("crear/", views.crear_tarea, name="crear"),
    path("<int:tarea_id>/editar/", views.editar_tarea, name="editar"),
    path("<int:tarea_id>/eliminar/", views.eliminar_tarea, name="eliminar"),
]
