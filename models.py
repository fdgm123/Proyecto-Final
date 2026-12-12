from flask_sqlalchemy import SQLAlchemy
from datetime import date

db = SQLAlchemy()


class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    proyectos = db.relationship('Proyecto', backref='usuario', lazy=True, cascade="all, delete-orphan")


class Proyecto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), nullable=False)
    descripcion = db.Column(db.String(250))
    fecha_inicio = db.Column(db.Date, default=date.today)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)

    tareas = db.relationship('Tarea', backref='proyecto', lazy=True, cascade="all, delete-orphan")


class Tarea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    completada = db.Column(db.Boolean, default=False)
    proyecto_id = db.Column(db.Integer, db.ForeignKey('proyecto.id'), nullable=False)