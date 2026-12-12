from models import db
from models.proyecto import Proyecto

class ProyectoDAO:
    def crear(self, proyecto: Proyecto):
        db.session.add(proyecto)
        db.session.commit()
        return proyecto

    def listar_por_usuario(self, usuario_id: int, filtro: str = ""):
        query = Proyecto.query.filter_by(usuario_id=usuario_id)
        if filtro:
            query = query.filter(Proyecto.nombre.ilike(f"%{filtro}%"))
        return query.all()

    def obtener(self, id):
        return db.session.get(Proyecto, id)

    def editar(self, proyecto: Proyecto):
        db.session.commit()
        return proyecto

    def eliminar(self, proyecto: Proyecto):
        db.session.delete(proyecto)
        db.session.commit()