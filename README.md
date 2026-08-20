# Hola Mundo — Flask + MySQL + Docker

Aplicación web mínima en Python (Flask) que se conecta a una base de datos
MySQL, cuenta las visitas en una tabla y responde en JSON. Todo corre con
Docker Compose (contenedor de la app + contenedor de MySQL).

## Estructura

```
helloapp/
├── app.py              # Aplicación Flask
├── requirements.txt    # Dependencias Python
├── Dockerfile           # Imagen de la app
├── docker-compose.yml   # Orquesta app + mysql
├── .env.example          # Variables de entorno de ejemplo
├── .gitignore
└── .dockerignore
```

## 1. Ejecutar en local

```bash
cd helloapp
cp .env.example .env      # y edita las contraseñas si quieres
docker compose up --build
```

Luego visita:

- http://localhost:5000/        → { "message": "Hola Mundo desde Flask + MySQL", "total_visits": N }
- http://localhost:5000/health  → { "status": "ok" }

Cada vez que recargas la página, `total_visits` sube, confirmando que la
app está leyendo y escribiendo en MySQL.

Para apagar y borrar los datos:

```bash
docker compose down -v
```

## 2. Subir el código fuente a GitHub

```bash
cd helloapp
git init
git add .
git commit -m "Hola mundo Flask + MySQL con Docker"
git branch -M main

# Crea el repo vacío en GitHub primero (desde la web o con gh cli):
gh repo create TU_USUARIO/hello-flask-mysql --public --source=. --remote=origin

# Si no usas gh cli, crea el repo manualmente en github.com y luego:
git remote add origin https://github.com/TU_USUARIO/hello-flask-mysql.git
git push -u origin main
```

> El `.env` real con contraseñas NO se sube (está en `.gitignore`). Solo se
> sube `.env.example` como plantilla.

## 3. Subir la imagen a Docker Hub

```bash
# Inicia sesión (te pedirá usuario y contraseña/token de Docker Hub)
docker login

# Construye la imagen con tu usuario de Docker Hub en el nombre
docker build -t TU_USUARIO_DOCKERHUB/hello-flask-mysql:latest .

# Súbela
docker push TU_USUARIO_DOCKERHUB/hello-flask-mysql:latest
```

Recuerda reemplazar `TU_USUARIO_DOCKERHUB` también dentro de
`docker-compose.yml` (campo `image:`) para que quede coherente con el
repositorio que subiste.

Alguien más podrá entonces levantar solo la app (sin tu código fuente)
así:

```bash
docker pull TU_USUARIO_DOCKERHUB/hello-flask-mysql:latest
docker run -p 5000:5000 \
  -e DB_HOST=<host_mysql> \
  -e DB_USER=<usuario> \
  -e DB_PASSWORD=<password> \
  -e DB_NAME=<db> \
  TU_USUARIO_DOCKERHUB/hello-flask-mysql:latest
```

## Notas técnicas

- `app.py` reintenta la conexión a MySQL varias veces al iniciar, porque
  el contenedor de MySQL puede tardar unos segundos más que el de la app
  en estar listo.
- El `healthcheck` en `docker-compose.yml` hace que el contenedor `web`
  espere a que MySQL esté realmente disponible (`depends_on: condition:
  service_healthy`) antes de arrancar.
- Todas las credenciales se pasan por variables de entorno, nunca
  hardcodeadas en el código.
