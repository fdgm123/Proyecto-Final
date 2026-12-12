@tarea_bp.route("/tarea/<int:tarea_id>/editar", methods=["POST"])
def editar(tarea_id):
    if "usuario_id" not in session:
        return redirect(url_for("usuario.login"))

    tarea = db.session.get(Tarea, tarea_id)
    if not tarea:
        flash("Tarea no encontrada.", "danger")
        return redirect(url_for("proyecto.index"))

    nuevo_titulo = request.form.get("titulo")
    if not nuevo_titulo or not nuevo_titulo.strip():
        flash("El título de la tarea es obligatorio.", "danger")
        return redirect(url_for("proyecto.detalle", id=tarea.proyecto_id))

    tarea.titulo = nuevo_titulo.strip()
    db.session.commit()
    flash("Tarea actualizada.", "success")
    return redirect(url_for("proyecto.detalle", id=tarea.proyecto_id))