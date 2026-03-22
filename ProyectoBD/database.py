import psycopg2
import psycopg2.extras
from flask import session, redirect, url_for, flash
# ─── BD ───────────────────────────────────────────────────────
def get_db():
    con = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='saludmental',
        user='postgres',
        password='BDA2305'
    )
    return con

def query(sql, params=None, fetchone=False, fetchall=False, commit=False):
    try:
        con = get_db()
        cur = con.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        cur.execute(sql, params or ())
        result = None
        if fetchone:  result = cur.fetchone()
        elif fetchall: result = cur.fetchall()
        if commit: con.commit()
        cur.close(); con.close()
        return result
    except Exception as e:
        print(f"DB ERROR: {e}")
        return None

# ─── USUARIOS DE PRUEBA ───────────────────────────────────────
USUARIOS = {
    'jramirez': {'password':'1234','id_profesional':1,'nombre':'Juan Ramirez Soto','especialidad':'Psicologo Clinico','rol':'medico'},
    'ltorres':  {'password':'1234','id_profesional':2,'nombre':'Laura Torres Vega', 'especialidad':'Geriatra',           'rol':'medico'},
    'admin':    {'password':'admin','id_profesional':3,'nombre':'Carlos Medina Ortiz','especialidad':'Administrador',    'rol':'admin'},
}

def requiere_login(rol=None):
    if 'id_profesional' not in session:
        return redirect(url_for('login'))
    if rol and session.get('rol') != rol:
        return redirect(url_for('login'))
    return None