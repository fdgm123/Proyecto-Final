from DAOs.tarea_dao import TareaDAO
from models.tarea import Tarea

class TareaService:
    def crear(self, proyecto_id: int, titulo: str):
        if not titulo or not titulo.strip():
            raise ValueError("El título de la tarea es obligatorio.")
        
        tarea = Tarea(
            titulo=titulo.strip(),
            proyecto_id=proyecto_id
        )
        return TareaDAO().crear(tarea)

    def editar(self, tarea_id: int, nuevo_titulo: str):
        if not nuevo_titulo or not nuevo_titulo.strip():
            raise ValueError("El título de la tarea es obligatorio.")
        
        dao = TareaDAO()
        tarea = dao.obtener(tarea_id)
        if tarea:
            tarea.titulo = nuevo_titulo.strip()
            return dao.editar(tarea)

    def alternar_estado(self, tarea_id: int):
        dao = TareaDAO()
        tarea = dao.obtener(tarea_id)
        if not tarea:
            raise ValueError("Tarea no encontrada.")
        tarea.completada = not tarea.completada
        return dao.editar(tarea)

    def obtener(self, tarea_id: int):
        return TareaDAO().obtener(tarea_id)

    def eliminar(self, tarea_id: int):
        dao = TareaDAO()
        tarea = dao.obtener(tarea_id)
        if tarea:
            dao.eliminar(tarea)