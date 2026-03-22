from flask import Blueprint, render_template, request, redirect, url_for, flash, session
import psycopg2.extras
from database import query, requiere_login, get_db

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin/dashboard')
def admin_dashboard():
    err = requiere_login('admin')
    if err: return err
    return render_template('admin/dashboard.html')

@admin_bp.route('/admin/pacientes')
def admin_pacientes():
    err = requiere_login('admin')
    if err: return err
    lista = query("SELECT * FROM paciente ORDER BY apellidos;", fetchall=True) or []
    return render_template('admin/pacientes.html', pacientes=lista)

@admin_bp.route('/admin/pacientes/eliminar/<int:id_paciente>', methods=['POST'])
def admin_eliminar_paciente(id_paciente):
    err = requiere_login('admin')
    if err: return err

    con = get_db()
    cur = con.cursor(cursor_factory=psycopg2.extras.DictCursor)
    try:
        cur.execute("SELECT ok, msg FROM sp_eliminar_paciente(%s);", (id_paciente,))
        parametros_out = cur.fetchone()
        con.commit()
        if parametros_out['ok'] == 1: flash(parametros_out['msg'], "exito")
        else: flash(parametros_out['msg'], "error")
    except Exception as e:
        con.rollback()
        flash(f"Error al intentar eliminar: {e}", "error")
    finally:
        cur.close()
        con.close()

    # Redirige usando admin.
    return redirect(url_for('admin.admin_pacientes'))

@admin_bp.route('/admin/alertas')
def admin_alertas():
    err = requiere_login('admin')
    if err: return err
    # Si tenías consultas SQL para las alertas, van aquí. Si no, solo carga la vista:
    return render_template('admin/alertas.html')

@admin_bp.route('/admin/usuarios')
def admin_usuarios():
    err = requiere_login('admin')
    if err: return err
    # Asumiendo que tienes un HTML para esto, si no, puedes poner una vista temporal
    return render_template('admin/usuarios.html')

@admin_bp.route('/admin/iot')
def admin_iot():
    err = requiere_login('admin')
    if err: return err
    return render_template('admin/iot.html')

@admin_bp.route('/admin/reportes')
def admin_reportes():
    err = requiere_login('admin')
    if err: return err
    return render_template('admin/reportes.html')

@admin_bp.route('/admin/auditoria')
def admin_auditoria():
    err = requiere_login('admin')
    if err: return err
    return render_template('admin/auditoria.html')