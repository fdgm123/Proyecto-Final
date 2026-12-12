from DAOs.proyecto_dao import ProyectoDAO
from models.proyecto import Proyecto

class ProyectoService:
    def listar(self, usuario_id: int, filtro: str = ""):
        return ProyectoDAO().listar_por_usuario(usuario_id, filtro.strip() if filtro else "")

    def obtener(self, proyecto_id: int):
        return ProyectoDAO().obtener(proyecto_id)

    def crear(self, usuario_id: int, nombre: str, descripcion: str):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del proyecto es obligatorio.")
        
        proyecto = Proyecto(
            nombre=nombre.strip(),
            descripcion=descripcion.strip() if descripcion else "",
            usuario_id=usuario_id
        )
        return ProyectoDAO().crear(proyecto)

    def editar(self, proyecto_id: int, nombre: str, descripcion: str):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del proyecto es obligatorio.")
        
        dao = ProyectoDAO()
        proyecto = dao.obtener(proyecto_id)
        if not proyecto:
            raise ValueError("Proyecto no encontrado.")
        
        proyecto.nombre = nombre.strip()
        proyecto.descripcion = descripcion.strip() if descripcion else ""
        return dao.editar(proyecto)

    def eliminar(self, proyecto_id: int):
        dao = ProyectoDAO()
        proyecto = dao.obtener(proyecto_id)
        if proyecto:
            dao.eliminar(proyecto)