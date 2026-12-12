from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from services.usuario_service import UsuarioService

usuario_bp = Blueprint("usuario", __name__)
service = UsuarioService()

@usuario_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        usuario = service.verificar_usuario(username, password)
        
        if usuario:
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
        try:
            service.crear_usuario(username, password)
            flash("Usuario registrado exitosamente. Inicie sesión.", "success")
            return redirect(url_for("usuario.login"))
        except ValueError as e:
            flash(str(e), "danger")
            
    return render_template("register.html")

@usuario_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("usuario.login"))