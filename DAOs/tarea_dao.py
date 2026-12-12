from models import db
from models.tarea import Tarea

class TareaDAO:
    def crear(self, tarea: Tarea):
        db.session.add(tarea)
        db.session.commit()
        return tarea

    def obtener(self, id):
        return db.session.get(Tarea, id)
    
    def editar(self, tarea: Tarea):
        db.session.commit()
        return tarea

    def eliminar(self, tarea: Tarea):
        db.session.delete(tarea)
        db.session.commit()