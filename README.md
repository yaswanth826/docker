# Django Docker starter
Start Docker Desktop and open this folder in VS Code.

```sh
docker build -t django-app .
docker run --rm -v django-data:/app/data django-app python manage.py migrate
docker run -d -p 8000:8000 -v django-data:/app/data --name django-container django-app
```
Open http://localhost:8000.
For deployment, set a real secret key and appropriate allowed hosts via environment variables. This is a local starter, not a complete production deployment.
