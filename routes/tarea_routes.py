from flask import Blueprint, request, redirect, url_for, flash, session
from services.tarea_service import TareaService
from services.proyecto_service import ProyectoService

tarea_bp = Blueprint("tarea", __name__)
tarea_service = TareaService()
proyecto_service = ProyectoService()

@tarea_bp.route("/proyecto/<int:proyecto_id>/tarea/nueva", methods=["POST"])
def nueva(proyecto_id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))
    
    proyecto = proyecto_service.obtener(proyecto_id)
    if not proyecto or proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))

    titulo = request.form.get("titulo")
    try:
        tarea_service.crear(proyecto_id, titulo)
        flash("Tarea agregada.", "success")
    except ValueError as e:
        flash(str(e), "danger")

    return redirect(url_for("proyecto.detalle", id=proyecto_id))

@tarea_bp.route("/tarea/<int:tarea_id>/completar", methods=["POST"])
def completar(tarea_id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))
    
    try:
        tarea = tarea_service.alternar_estado(tarea_id)
        if tarea.proyecto.usuario_id == session["usuario_id"]:
            return redirect(url_for("proyecto.detalle", id=tarea.proyecto_id))
    except ValueError:
        pass
    
    flash("Acceso denegado.", "danger")
    return redirect(url_for("proyecto.index"))

@tarea_bp.route("/tarea/<int:tarea_id>/eliminar", methods=["POST"])
def eliminar(tarea_id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    tarea = tarea_service.obtener(tarea_id)
    if not tarea or tarea.proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))

    tarea_service.eliminar(tarea_id)
    flash("Tarea eliminada.", "info")
    return redirect(url_for("proyecto.detalle", id=tarea.proyecto_id))

@tarea_bp.route("/tarea/<int:tarea_id>/editar", methods=["POST"])
def editar(tarea_id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    tarea = tarea_service.obtener(tarea_id)
    if not tarea or tarea.proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))

    nuevo_titulo = request.form.get("titulo")
    try:
        tarea_service.editar(tarea_id, nuevo_titulo)
        flash("Tarea actualizada.", "success")
    except ValueError as e:
        flash(str(e), "danger")

    return redirect(url_for("proyecto.detalle", id=tarea.proyecto_id))