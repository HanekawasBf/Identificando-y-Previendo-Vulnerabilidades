# Identificando y Previendo Vulnerabilidades

Catálogo de libros con búsqueda por título que demuestra tres medidas de seguridad:

- **Validación de entradas** en el backend (`catalogo/forms.py`)
- **Consultas parametrizadas** contra inyección SQL (`catalogo/views.py`)
- **Escapado de datos en HTML** contra XSS (`catalogo/templates/catalogo/buscar.html`)


## Requisitos

- Python 3.10 o superior
- Django

## Instalación y uso

```bash
pip install django
python manage.py migrate
python manage.py loaddata libros.json
python manage.py runserver
```

Abre http://127.0.0.1:8000/ y busca un título, por ejemplo `Rayuela`.

## Pruebas

```bash
python manage.py test
```

Cubren entrada válida e inválida, búsqueda con y sin coincidencias, intento de inyección SQL y escapado de HTML.

## Estructura

```
seguridad_web/
├── config/          # configuración del proyecto
└── catalogo/
    ├── forms.py     # validación
    ├── views.py     # consulta parametrizada
    ├── templates/   # escapado
    ├── fixtures/    # datos ficticios
    └── tests.py     # pruebas
```