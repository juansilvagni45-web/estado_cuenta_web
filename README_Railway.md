# Despliegue en Railway (Flask + MariaDB)

## 1) Subí este folder al GitHub
Archivos: `app_mariadb.py`, `requirements.txt`, `Procfile`, `templates/`, `static/`, `pdfs/`, `railway_init_seed.sql`.

## 2) En Railway
- New Project → **Provision MySQL** (guardá host/usuario/password/DB).
- New → **Deploy from GitHub repo**.
- Variables (servicio web): `DB_HOST`, `DB_PORT=3306`, `DB_USER`, `DB_PASS`, `DB_NAME`, `SECRET_KEY`.

## 3) Crear tablas + demo
Conectate a la DB MySQL de Railway (TablePlus/DBeaver/MySQL Shell) y ejecutá `railway_init_seed.sql`.
PIN demo = 1234.

## 4) Probar
Abrí el dominio → login con `1234567` / `Juan Silvagni` / `NIC001` / `USR-001` y PIN `1234`.
