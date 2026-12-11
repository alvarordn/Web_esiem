# Despliegue en el servidor (Docker)

Procedimiento para poner en marcha y actualizar ESIEM en el servidor de la ETSi (`prisma`).
El usuario `esiem` no tiene root: todo va en contenedores con `docker compose`.

## Cómo está montado

`docker-compose.yml` (proyecto `esiem`) levanta tres contenedores:

| Servicio | Qué hace |
|---|---|
| `db` | PostgreSQL 18. Datos en el volumen `pgdata`. No publica ningún puerto. |
| `web` | Django con gunicorn (`Dockerfile`). Al arrancar ejecuta `migrate` y `collectstatic` (`docker/entrypoint.sh`). |
| `nginx` | Sirve `/static/` y `/media/` y pasa el resto a `web` (`docker/nginx.conf`). Es el único con puerto publicado. |

Los archivos subidos por las empresas van en el volumen `media`, y los estáticos en `static`.
Los volúmenes sobreviven a reconstruir o recrear los contenedores.

El proxy inverso de la ETSi (`esiem.etsi.us.es`) termina el HTTPS y reenvía en HTTP al puerto de nginx.

## Primera instalación

### 1. Clonar el repositorio

```sh
cd ~
git clone https://github.com/alvarordn/Web_esiem.git
cd Web_esiem
```

### 2. Crear el `.env`

```sh
cp .env.example .env
```

Generar dos claves aleatorias. El servidor no tiene Python; usar `openssl` o `/dev/urandom`:

```sh
openssl rand -base64 48        # DJANGO_SECRET_KEY
openssl rand -hex 24           # ESIEM_DB_PASSWORD
# alternativa sin openssl:
tr -dc 'A-Za-z0-9' < /dev/urandom | head -c 64; echo
tr -dc 'A-Za-z0-9' < /dev/urandom | head -c 32; echo
```

Por qué aleatorias:

- **`DJANGO_SECRET_KEY`**: Django firma con ella las sesiones, los tokens CSRF y los enlaces de restablecer contraseña. Quien la conozca puede fabricar una sesión de organizador. Nunca va en el repositorio.
- **`ESIEM_DB_PASSWORD`**: la base de datos no está expuesta, pero el servidor es compartido.

Guardar una copia de ambas en un gestor de contraseñas.

Editar con `nano .env` (guardar con `Ctrl+O`, `Enter`; salir con `Ctrl+X`) y dejar como mínimo:

```
ESIEM_DB_PASSWORD=<clave aleatoria>
DJANGO_SECRET_KEY=<clave aleatoria>
DJANGO_DEBUG=false
ESIEM_EMAIL_AUTOMATIC=false
ESIEM_BEHIND_HTTPS_PROXY=false
ESIEM_HTTP_BIND=127.0.0.1
ESIEM_HTTP_PORT=8080
```

Notas:

- `ESIEM_DB_HOST` y `ESIEM_DB_PORT` dan igual: `docker-compose.yml` los fija a `db:5432`.
- La contraseña de la base de datos se fija la **primera vez** que arranca `db`. Cambiarla después en el `.env` no cambia la de PostgreSQL (habría que hacer `ALTER USER` dentro del contenedor).
- **Correo:** sin SMTP los correos salen por los logs. Con `ESIEM_EMAIL_AUTOMATIC=false`, el CRM abre Outlook y registra el envío. Los avisos de «Contacto» usan `ESIEM_NOTIFY_SMTP_USER` / `ESIEM_NOTIFY_SMTP_PASSWORD`, con una contraseña de aplicación de Gmail. Si no hay cuenta, borrar esas líneas.
- **Puerto:** elegir uno libre (ver los ocupados con `docker ps`). Con `ESIEM_HTTP_BIND=127.0.0.1` solo se accede desde el propio servidor. Docker publica saltándose el firewall, así que conviene no abrir más de lo necesario.

Proteger el archivo:

```sh
chmod 600 .env
```

### 3. Arrancar

```sh
docker compose up -d --build
docker compose ps
docker compose logs -f web        # Ctrl+C para salir
curl -I http://127.0.0.1:8080
```

### 4. Crear el superusuario

```sh
docker compose exec web python manage.py createsuperuser
```

En `/admin/` se configuran la fecha del evento, la clave de invitación, el programa, la cuota y los plazos.

### 5. Conectar con el proxy de la ETSi

Cuando los administradores indiquen la IP y el puerto a los que reenvía el proxy, ajustar el `.env`:

- `ESIEM_HTTP_BIND`: la IP interna del servidor si el proxy llega por la red interna, o la pública si llega por ahí.
- `ESIEM_HTTP_PORT`: el puerto acordado.
- `ESIEM_BEHIND_HTTPS_PROXY=true`: solo si el proxy envía la cabecera `X-Forwarded-Proto: https`.

Después aplicar los cambios con `docker compose up -d`.

## Actualizar tras cambios en el repositorio

```sh
cd ~/Web_esiem
git pull
docker compose up -d --build
```

Solo con `git pull` no basta: el código va copiado dentro de la imagen.
`up -d --build` reconstruye la imagen `web` (reutiliza la caché; las dependencias solo se reinstalan si cambia `requirements.txt`).
Después recrea el contenedor, que aplica migraciones y estáticos al arrancar.
La web se corta unos segundos. Los datos no se tocan.

| Si cambia… | Qué hacer |
|---|---|
| Código, plantillas, CSS/JS, migraciones, `requirements.txt` | `git pull` + `docker compose up -d --build` |
| `docker/nginx.conf` | Lo anterior + `docker compose restart nginx` |
| `.env` | `docker compose up -d` |

Limpiar de vez en cuando las imágenes antiguas con `docker image prune -f`.
**Nunca** usar `docker system prune` ni tocar contenedores que no sean del proyecto `esiem`: el servidor es compartido.

## Comandos útiles

```sh
docker compose ps                              # estado
docker compose logs --tail 100 web             # errores de Django / gunicorn
docker compose restart web                     # reiniciar la app
docker compose exec web python manage.py shell # consola de Django
docker compose down                            # parar (los volúmenes se conservan)
```

Copia de seguridad de la base de datos y de los archivos subidos:

```sh
docker compose exec -T db sh -c 'pg_dump -U "$POSTGRES_USER" "$POSTGRES_DB"' > esiem-$(date +%F).sql
docker compose exec -T web tar czf - media > media-$(date +%F).tar.gz
```
