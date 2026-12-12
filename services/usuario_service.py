from werkzeug.security import generate_password_hash, check_password_hash
from DAOs.usuario_dao import UsuarioDAO
from models.usuario import Usuario

class UsuarioService:
    def crear_usuario(self, username: str, password: str):
        if not username or not username.strip():
            raise ValueError("El nombre de usuario es obligatorio.")
        if not password or not password.strip():
            raise ValueError("La contraseña es obligatoria.")
        
        username_limpio = username.strip()
        
        dao = UsuarioDAO()
        if dao.obtener_por_username(username_limpio):
            raise ValueError("El nombre de usuario ya existe.")
        
        usuario = Usuario(
            username=username_limpio,
            password=generate_password_hash(password)
        )
        return dao.crear(usuario)

    def verificar_usuario(self, username: str, password: str):
        if not username or not password:
            return None
        dao = UsuarioDAO()
        usuario = dao.obtener_por_username(username.strip())
        if usuario and check_password_hash(usuario.password, password):
            return usuario
        return None