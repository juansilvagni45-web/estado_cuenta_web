import os
from pathlib import Path
import pymysql
from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory, abort, flash
from werkzeug.security import check_password_hash

DB_HOST = os.environ.get('DB_HOST', '127.0.0.1')
DB_PORT = int(os.environ.get('DB_PORT', '3306'))
DB_USER = os.environ.get('DB_USER', 'root')
DB_PASS = os.environ.get('DB_PASS', '')
DB_NAME = os.environ.get('DB_NAME', 'estado_cuenta_db')
SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-change-this')

BASE_DIR = Path(__file__).resolve().parent
PDF_DIR = BASE_DIR / 'pdfs'

def get_conn():
    return pymysql.connect(host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASS,
                           database=DB_NAME, cursorclass=pymysql.cursors.DictCursor, autocommit=True)

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = SECRET_KEY

    @app.context_processor
    def inject_globals():
        return {'app_name': 'Consulta de Estado de Cuenta (MariaDB)'}

    @app.get('/')
    def index():
        if 'user_id' in session:
            return redirect(url_for('dashboard'))
        return redirect(url_for('login'))

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            identificador = (request.form.get('identificador') or '').strip()
            pin = (request.form.get('pin') or '').strip()

            if not identificador or not pin:
                flash('Ingresá tu identificador y PIN.', 'error')
                return render_template('login.html')

            with get_conn() as conn, conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT id, ci, nombre, nic, codigo_usuario, pin_hash
                    FROM users
                    WHERE LOWER(ci)=LOWER(%s)
                       OR LOWER(nombre)=LOWER(%s)
                       OR LOWER(nic)=LOWER(%s)
                       OR LOWER(codigo_usuario)=LOWER(%s)
                    LIMIT 1
                    """,
                    (identificador, identificador, identificador, identificador)
                )
                user = cur.fetchone()

            if not user or not check_password_hash(user['pin_hash'], pin):
                flash('Datos inválidos. Verificá el identificador y PIN.', 'error')
                return render_template('login.html')

            session['user_id'] = user['id']
            session['nombre'] = user['nombre']
            return redirect(url_for('dashboard'))
        return render_template('login.html')

    @app.get('/logout')
    def logout():
        session.clear()
        return redirect(url_for('login'))

    @app.get('/dashboard')
    def dashboard():
        if 'user_id' not in session:
            return redirect(url_for('login'))
        uid = session['user_id']
        with get_conn() as conn, conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, periodo, saldo_actual, vencimiento, archivo_pdf
                FROM estados
                WHERE user_id = %s
                ORDER BY periodo DESC
                """,
                (uid,)
            )
            estados = cur.fetchall()
        return render_template('dashboard.html', estados=estados)

    @app.get('/download/<int:estado_id>')
    def download(estado_id):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        uid = session['user_id']
        with get_conn() as conn, conn.cursor() as cur:
            cur.execute('SELECT archivo_pdf FROM estados WHERE id=%s AND user_id=%s LIMIT 1', (estado_id, uid))
            row = cur.fetchone()
        if not row:
            abort(404)
        filename = row['archivo_pdf']
        file_path = PDF_DIR / filename
        if not file_path.exists():
            abort(404)
        return send_from_directory(PDF_DIR, filename, as_attachment=True, download_name=filename)

    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)
