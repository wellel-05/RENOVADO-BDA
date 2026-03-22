from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import query, requiere_login

medico_bp = Blueprint('medico', __name__)

@medico_bp.route('/medico/dashboard')
def dashboard():
    err = requiere_login('medico')
    if err: return err
    # (Si tienes consultas SQL aquí para tus tarjetas, ponlas, si no, se va directo al HTML)
    return render_template('medico/dashboard.html')


@medico_bp.route('/medico/pacientes')
def pacientes():
    err = requiere_login('medico')
    if err: return err
    # Consulta corregida para incluir edad y nombre del cuidador
    lista = query("""
        SELECT p.*, DATE_PART('year', AGE(p.fecha_nacimiento))::int AS edad,
               c.nombre AS nombre_cuidador 
        FROM paciente p 
        LEFT JOIN cuidador c ON p.id_cuidador = c.id_cuidador 
        ORDER BY p.apellidos;
    """, fetchall=True) or []
    return render_template('medico/pacientes.html', pacientes=lista)

@medico_bp.route('/medico/paciente/<int:id_paciente>')
def ver_expediente(id_paciente):
    err = requiere_login('medico')
    if err: return err
    paciente = query("""
        SELECT p.*, DATE_PART('year', AGE(p.fecha_nacimiento))::int AS edad,
               c.nombre AS nombre_cuidador, c.telefono AS tel_cuidador
        FROM paciente p LEFT JOIN cuidador c ON c.id_cuidador = p.id_cuidador
        WHERE p.id_paciente = %s;
    """, (id_paciente,), fetchone=True)
    
    sesiones = query("SELECT * FROM sesion_psicologica WHERE id_paciente = %s ORDER BY fecha_sesion DESC;", (id_paciente,), fetchall=True) or []
    return render_template('medico/expediente.html', paciente=paciente, sesiones=sesiones)

@medico_bp.route('/medico/sesiones')
def sesiones():
    err = requiere_login('medico')
    if err: return err
    lista = query("""
        SELECT s.*, p.nombre, p.apellidos 
        FROM sesion_psicologica s JOIN paciente p ON p.id_paciente=s.id_paciente 
        WHERE s.id_profesional=%s ORDER BY s.fecha_sesion DESC;
    """, (session['id_profesional'],), fetchall=True) or []
    return render_template('medico/sesiones.html', sesiones=lista)

@medico_bp.route('/medico/sesiones/nueva', methods=['GET', 'POST'])
def nueva_sesion():
    err = requiere_login('medico')
    if err: return err
    
    if request.method == 'GET':
        paciente_pre = request.args.get('paciente_pre', type=int) 
        pacientes = query("SELECT id_paciente, nombre, apellidos FROM paciente ORDER BY apellidos;", fetchall=True) or []
        return render_template('medico/nueva_sesion.html', pacientes=pacientes, paciente_pre=paciente_pre)
    
    # Si es POST (Guardar sesión)
    id_paciente = request.form.get('id_paciente')
    duracion = request.form.get('duracion_min')
    notas = request.form.get('notas_clinicas')
    # Guardamos en base de datos...
    query("""
        INSERT INTO sesion_psicologica (id_paciente, id_profesional, fecha_sesion, tipo_sesion, duracion_min, notas_clinicas)
        VALUES (%s, %s, NOW(), 'Individual', %s, %s);
    """, (id_paciente, session['id_profesional'], duracion, notas), commit=True)
    
    flash("Sesión registrada exitosamente", "exito")
    # Redirige usando medico.
    return redirect(url_for('medico.sesiones'))

@medico_bp.route('/medico/sesiones/eliminar/<int:id_sesion>', methods=['POST'])
def eliminar_sesion(id_sesion):
    err = requiere_login('medico')
    if err: return err
    
    try:
        query("DELETE FROM sesion_psicologica WHERE id_sesion = %s;", (id_sesion,), commit=True)
        flash("Sesión eliminada correctamente.", "exito")
    except Exception as e:
        flash(f"Error al eliminar la sesión: {e}", "error")
        
    return redirect(url_for('medico.sesiones'))