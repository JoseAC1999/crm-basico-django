# CRM Basico con Django

Proyecto individual basado en la propuesta `CRM Basico` del documento de actividades de Django.

## Funcionalidades incluidas

- Registro, login y logout de usuarios.
- CRUD completo de empresas.
- CRUD completo de clientes.
- CRUD completo de interacciones comerciales.
- Relacion entre comerciales y clientes mediante asignacion de usuarios.
- Buscador por nombre, email o empresa.
- Dashboard con metricas basicas.
- Panel de administracion de Django.

## Modelos principales

- `User` de Django para comerciales.
- `Company`
- `Client`
- `Interaction`

## Puesta en marcha local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Credenciales y despliegue

- La app queda preparada para `DATABASE_URL`, `SECRET_KEY`, `DJANGO_DEBUG`, `ENABLE_HTTPS_REDIRECT` y `ALLOWED_HOSTS`.
- Incluye `Procfile` y `build.sh` para despliegues sencillos en hosting Python compatible.

## Pruebas

```bash
python manage.py test
```
