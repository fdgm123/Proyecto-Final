from models import db

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    proyectos = db.relationship('Proyecto', backref='usuario', lazy=True, cascade="all, delete-orphan")