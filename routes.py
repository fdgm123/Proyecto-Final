from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, Usuario, Proyecto, Tarea

usuario_bp = Blueprint("usuario", __name__)
proyecto_bp = Blueprint("proyecto", __name__)
tarea_bp = Blueprint("tarea", __name__)


@usuario_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        usuario = Usuario.query.filter_by(username=username).first()
        if usuario and check_password_hash(usuario.password, password):
            session["usuario_id"] = usuario.id
            session["username"] = usuario.username
            return redirect(url_for("proyecto.index"))
        else:
            flash("Usuario o contraseña incorrectos.", "danger")

    return render_template("login.html")


@usuario_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username or not username.strip():
            flash("El nombre de usuario es obligatorio.", "danger")
            return render_template("register.html")
        if not password or not password.strip():
            flash("La contraseña es obligatoria.", "danger")
            return render_template("register.html")

        username_limpio = username.strip()
        if Usuario.query.filter_by(username=username_limpio).first():
            flash("El nombre de usuario ya existe.", "danger")
            return render_template("register.html")

        usuario = Usuario(
            username=username_limpio,
            password=generate_password_hash(password)
        )
        db.session.add(usuario)
        db.session.commit()
        flash("Usuario registrado exitosamente. Inicie sesión.", "success")
        return redirect(url_for("usuario.login"))

    return render_template("register.html")


@usuario_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("usuario.login"))


@proyecto_bp.route("/")
def index():
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))
    proyectos = Proyecto.query.filter_by(usuario_id=session["usuario_id"]).all()
    return render_template("index.html", proyectos=proyectos)


@proyecto_bp.route("/proyecto/nuevo", methods=["GET", "POST"])
def nuevo():
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    if request.method == "POST":
        nombre = request.form.get("nombre")
        descripcion = request.form.get("descripcion")

        if not nombre or not nombre.strip():
            flash("El nombre del proyecto es obligatorio.", "danger")
            return render_template("proyecto_form.html", proyecto=None)

        proyecto = Proyecto(
            nombre=nombre.strip(),
            descripcion=descripcion.strip() if descripcion else "",
            usuario_id=session["usuario_id"]
        )
        db.session.add(proyecto)
        db.session.commit()
        flash("Proyecto creado correctamente.", "success")
        return redirect(url_for("proyecto.index"))

    return render_template("proyecto_form.html", proyecto=None)


@proyecto_bp.route("/proyecto/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    proyecto = db.session.get(Proyecto, id)
    if not proyecto or proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))

    if request.method == "POST":
        nombre = request.form.get("nombre")
        descripcion = request.form.get("descripcion")

        if not nombre or not nombre.strip():
            flash("El nombre del proyecto es obligatorio.", "danger")
            return render_template("proyecto_form.html", proyecto=proyecto)

        proyecto.nombre = nombre.strip()
        proyecto.descripcion = descripcion.strip() if descripcion else ""
        db.session.commit()
        flash("Proyecto actualizado.", "success")
        return redirect(url_for("proyecto.index"))

    return render_template("proyecto_form.html", proyecto=proyecto)


@proyecto_bp.route("/proyecto/<int:id>/eliminar", methods=["POST"])
def eliminar(id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    proyecto = db.session.get(Proyecto, id)
    if proyecto and proyecto.usuario_id == session["usuario_id"]:
        db.session.delete(proyecto)
        db.session.commit()
        flash("Proyecto eliminado.", "info")
    else:
        flash("Acceso denegado.", "danger")
    return redirect(url_for("proyecto.index"))


@proyecto_bp.route("/proyecto/<int:id>")
def detalle(id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    proyecto = db.session.get(Proyecto, id)
    if not proyecto or proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))
    return render_template("proyecto_detalle.html", proyecto=proyecto)


@tarea_bp.route("/proyecto/<int:proyecto_id>/tarea/nueva", methods=["POST"])
def nueva(proyecto_id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    proyecto = db.session.get(Proyecto, proyecto_id)
    if not proyecto or proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))

    titulo = request.form.get("titulo")
    if not titulo or not titulo.strip():
        flash("El título de la tarea es obligatorio.", "danger")
        return redirect(url_for("proyecto.detalle", id=proyecto_id))

    tarea = Tarea(titulo=titulo.strip(), proyecto_id=proyecto_id)
    db.session.add(tarea)
    db.session.commit()
    flash("Tarea agregada.", "success")
    return redirect(url_for("proyecto.detalle", id=proyecto_id))


@tarea_bp.route("/tarea/<int:tarea_id>/completar", methods=["POST"])
def completar(tarea_id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    tarea = db.session.get(Tarea, tarea_id)
    if not tarea or tarea.proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))

    tarea.completada = not tarea.completada
    db.session.commit()
    return redirect(url_for("proyecto.detalle", id=tarea.proyecto_id))


@tarea_bp.route("/tarea/<int:tarea_id>/eliminar", methods=["POST"])
def eliminar(tarea_id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    tarea = db.session.get(Tarea, tarea_id)
    if not tarea or tarea.proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))

    proyecto_id = tarea.proyecto_id
    db.session.delete(tarea)
    db.session.commit()
    flash("Tarea eliminada.", "info")
    return redirect(url_for("proyecto.detalle", id=proyecto_id))


@tarea_bp.route("/tarea/<int:tarea_id>/editar", methods=["POST"])
def editar(tarea_id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    tarea = db.session.get(Tarea, tarea_id)
    if not tarea or tarea.proyecto.usuario_id != session["usuario_id"]:
        flash("Acceso denegado.", "danger")
        return redirect(url_for("proyecto.index"))

    nuevo_titulo = request.form.get("titulo")
    if not nuevo_titulo or not nuevo_titulo.strip():
        flash("El título de la tarea es obligatorio.", "danger")
        return redirect(url_for("proyecto.detalle", id=tarea.proyecto_id))

    tarea.titulo = nuevo_titulo.strip()
    db.session.commit()
    flash("Tarea actualizada.", "success")
    return redirect(url_for("proyecto.detalle", id=tarea.proyecto_id))