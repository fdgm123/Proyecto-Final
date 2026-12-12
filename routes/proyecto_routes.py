from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from services.proyecto_service import ProyectoService
from functools import wraps

proyecto_bp = Blueprint("proyecto", __name__)
service = ProyectoService()

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "usuario_id" not in session:
            return redirect(url_for("usuario.login"))
        return f(*args, **kwargs)
    return decorated_function

@proyecto_bp.route("/")
@login_required
def index():
    filtro = request.args.get("buscar", "")
    proyectos = service.listar(session["usuario_id"], filtro)
    return render_template("index.html", proyectos=proyectos, filtro=filtro)

@proyecto_bp.route("/proyecto/nuevo", methods=["GET", "POST"])
@login_required
def nuevo():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        descripcion = request.form.get("descripcion")
        try:
            service.crear(session["usuario_id"], nombre, descripcion)
            flash("Proyecto creado correctamente.", "success")
            return redirect(url_for("proyecto.index"))
        except ValueError as e:
            flash(str(e), "danger")
            
    return render_template("proyecto_form.html", proyecto=None)

@proyecto_bp.route("/proyecto/<int:id>/editar", methods=["GET", "POST"])
@login_required
def editar(id):
    proyecto = service.obtener(id)
    if not proyecto or proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))

    if request.method == "POST":
        nombre = request.form.get("nombre")
        descripcion = request.form.get("descripcion")
        try:
            service.editar(id, nombre, descripcion)
            flash("Proyecto actualizado.", "success")
            return redirect(url_for("proyecto.index"))
        except ValueError as e:
            flash(str(e), "danger")

    return render_template("proyecto_form.html", proyecto=proyecto)

@proyecto_bp.route("/proyecto/<int:id>/eliminar", methods=["POST"])
@login_required
def eliminar(id):
    proyecto = service.obtener(id)
    if proyecto and proyecto.usuario_id == session["usuario_id"]:
        service.eliminar(id)
        flash("Proyecto eliminado.", "info")
    else:
        flash("Acceso denegado.", "danger")
    return redirect(url_for("proyecto.index"))

@proyecto_bp.route("/proyecto/<int:id>")
@login_required
def detalle(id):
    proyecto = service.obtener(id)
    if not proyecto or proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))
    return render_template("proyecto_detalle.html", proyecto=proyecto)