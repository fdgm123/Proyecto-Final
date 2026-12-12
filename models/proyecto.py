from models import db
from datetime import date

class Proyecto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), nullable=False)
    descripcion = db.Column(db.String(250))
    fecha_inicio = db.Column(db.Date, default=date.today)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)

    tareas = db.relationship('Tarea', backref='proyecto', lazy=True, cascade="all, delete-orphan")