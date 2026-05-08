# Gestor de Tareas - Escuela

## Descripcion
Aplicacion web en Django para registrar, listar, editar y eliminar tareas escolares. Permite organizar actividades por titulo, materia, descripcion y fecha de entrega.

## Tecnologias utilizadas
- Python 3
- Django 6.0.1
- MySQL
- Bootstrap 5 (CDN)

## Funcionalidades
- Registrar nuevas tareas
- Consultar lista de tareas
- Editar tareas existentes
- Eliminar tareas

## Instrucciones para ejecutar el proyecto
1. Clona el repositorio.
2. Crea y activa un entorno virtual.

```bash
python -m venv .venv
source .venv/bin/activate
```
3. Instala dependencias:

```bash
pip install -r requirements.txt
```

4. Configura la base de datos MySQL en el archivo `escuela/settings.py`.
5. Crea la base de datos antes de ejecutar las migraciones (ejemplo en MySQL):

```sql
CREATE DATABASE tareas;
```

6. Ejecuta migraciones:

```bash
python manage.py migrate
```

7. Inicia el servidor:

```bash
python manage.py runserver
```

8. Abre la aplicacion en `http://127.0.0.1:8000/`.

## Evidencias o capturas de pantalla

### Lista de tareas
![Lista](docs/imagenes/lista.png)

### Crear tarea
![Crear](docs/imagenes/crear.png)

### Editar tarea
![Editar](docs/imagenes/editar.png)

### Eliminar tarea
![Eliminar](docs/imagenes/eliminar.png)


## Uso de IA
Si. Se utilizo IA para asistir en la generacion de formularios, vistas y plantillas HTML/CSS, asi como en la redaccion del README.
