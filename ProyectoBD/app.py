import os
os.environ['PGCLIENTENCODING'] = 'UTF8'
from flask import Flask, render_template, request, redirect, url_for, flash, session

# Importamos los Blueprints que crearemos abajo
from routes.medico_routes import medico_bp
from routes.admin_routes import admin_bp

app = Flask(__name__)
app.secret_key = 'eldercare_secret_key_2026'

# Registramos los módulos
app.register_blueprint(medico_bp)
app.register_blueprint(admin_bp)

USUARIOS = {
    'jramirez': {'password':'1234','id_profesional':1,'nombre':'Juan Ramirez Soto','especialidad':'Psicólogo Clínico','rol':'medico'},
    'ltorres':  {'password':'1234','id_profesional':2,'nombre':'Laura Torres Vega', 'especialidad':'Geriatra',           'rol':'medico'},
    'admin':    {'password':'admin','id_profesional':3,'nombre':'Carlos Medina Ortiz','especialidad':'Administrador',    'rol':'admin'},
}

@app.route('/', methods=['GET'])
def landing():
    return render_template('index.html')

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def hacer_login():
    usuario  = request.form.get('usuario',  '').strip()
    password = request.form.get('password', '').strip()
    u = USUARIOS.get(usuario)
    if u and u['password'] == password:
        session.update({'id_profesional':u['id_profesional'],'nombre':u['nombre'],
                        'especialidad':u['especialidad'],'rol':u['rol']})
        # ¡AQUÍ ESTÁ LA CORRECCIÓN CLAVE!
        if u['rol'] == 'admin':
            return redirect(url_for('admin.admin_dashboard'))
        else:
            return redirect(url_for('medico.dashboard'))
    
    flash('Usuario o contraseña incorrectos.', 'error')
    return redirect(url_for('login'))

@app.route('/logout', methods=['POST', 'GET'])
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)