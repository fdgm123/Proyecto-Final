from models import db
from models.usuario import Usuario

class UsuarioDAO:
    def crear(self, usuario: Usuario):
        db.session.add(usuario)
        db.session.commit()
        return usuario

    def obtener_por_username(self, username: str):
        return Usuario.query.filter_by(username=username).first()