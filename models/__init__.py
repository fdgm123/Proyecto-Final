from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from models.usuario import Usuario
from models.proyecto import Proyecto
from models.tarea import Tarea