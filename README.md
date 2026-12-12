# Gestor de Proyectos y Tareas

## Configuración de la Base de Datos

- Nombre de la Base de Datos en phpMyAdmin: `proyecto_db`
- Archivo variables.env: DATABASE_URL=mysql+pymysql://`USUARIO`:`CONTRASEÑA`@localhost/`proyecto_db`

## Descripción del problema

Cuando uno trabaja con varios proyectos a la vez (estudios, trabajo, emprendimientos) necesita un lugar donde registrar qué proyectos tiene, en qué estado están y qué tareas le quedan pendientes de cada uno. Este sistema resuelve esa necesidad con una aplicación web multiusuario: cada persona crea su cuenta, administra únicamente sus propios proyectos y hace seguimiento de las tareas de cada proyecto, sin poder ver ni modificar la información de los demás.

## Objetivos del sistema

Desarrollar una aplicación web que permita a los usuarios registrarse, iniciar sesión de forma segura (mediante encriptación de contraseñas) y administrar múltiples proyectos con sus respectivas tareas a través de operaciones CRUD.

## Funcionalidades

- Registro e inicio de sesión de usuarios con contraseñas almacenadas mediante mecanismos de hash (Werkzeug).
- Gestión completa (CRUD) de los proyectos de cada usuario.
- Gestión completa (CRUD) de tareas dentro de cada proyecto: agregar, editar el título mediante ventanas modales, marcar como completadas y eliminar.
- Interfaz web responsive e interactiva.

## Modelo de datos y relaciones

**Usuario**

| Campo    | Tipo        | Restricciones       |
| -------- | ----------- | ------------------- |
| id       | Integer     | PK, autoincremental |
| username | String(80)  | único, obligatorio |
| password | String(255) | obligatorio (hash)  |

**Proyecto**

| Campo        | Tipo        | Restricciones                     |
| ------------ | ----------- | --------------------------------- |
| id           | Integer     | PK, autoincremental               |
| nombre       | String(150) | obligatorio                       |
| descripcion  | String(250) | opcional                          |
| fecha_inicio | Date        | por defecto, fecha actual         |
| usuario_id   | Integer     | FK → `usuario.id`, obligatorio |

**Tarea**

| Campo       | Tipo        | Restricciones                      |
| ----------- | ----------- | ---------------------------------- |
| id          | Integer     | PK, autoincremental                |
| titulo      | String(150) | obligatorio                        |
| completada  | Boolean     | por defecto `False`              |
| proyecto_id | Integer     | FK → `proyecto.id`, obligatorio |

**Relaciones**

- Un **Usuario** tiene muchos **Proyectos** (1:M).
- Un **Proyecto** tiene muchas **Tareas** (1:M).
- Ambas relaciones usan `cascade="all, delete-orphan"`, al borrar el padre se borran los hijos.

## Tecnologías y herramientas

| Herramienta                       | Uso                           |
| --------------------------------- | ----------------------------- |
| Python 3.12                       | Lenguaje de programación     |
| Flask 3                           | Framework web y Blueprints    |
| Jinja2                            | Plantillas HTML con herencia  |
| Bootstrap 5.3                     | Estilos de la interfaz        |
| SQLAlchemy 2.0 / Flask-SQLAlchemy | ORM y mapeo objeto-relacional |
| MySQL (PyMySQL)                   | Motor de base de datos        |
| Werkzeug Security                 | Hash de contraseñas          |
| python-dotenv                     | Variables de entorno          |
| Git y GitHub                      | Control de versiones          |

## Fuentes y material de referencia

Los materiales utilizados como referencia:

* Codigos desarrollados en las clases, como ORM con SQLAlchemy 2.x (Clases como el 5, 6 y 7), configuración de Flask, uso de Blueprints y plantillas con Jinja2 (Clases como el 16 y 17) y el patrón de autenticación y modelos relacionales con Flask-SQLAlchemy (Clase 18).
* Documentación oficial de Flask para la implementación de los mecanismos de configuración y la clave secreta (`SECRET_KEY`) para la firma segura de cookies de sesión:	[flask.palletsprojects.com/en/stable/config](https://flask.palletsprojects.com/en/stable/config/)
* Documentación oficial de Werkzeug para la implementación de los mecanismos de seguridad para el hashing de contraseñas y su posterior verificación (`Password Hash`): [werkzeug.palletsprojects.com/en/stable/utils](https://werkzeug.palletsprojects.com/en/stable/utils/)

## Control de Versiones

[Repositorio: github.com/fdgm123/Proyecto-Final.git](https://github.com/fdgm123/Proyecto-Final.git)

* **v1.0**: Estructura inicial del proyecto, modelos relacionales, login básico sin seguridad y CRUD de proyectos y tareas.
* **v2.0:** CRUD completo de tareas (se agregó la funcionalidad para editar las tareas existentes).

- **v3.0**: Implementación de hash para el almacenamiento seguro de contraseñas.
- **v4.0**: Implementacion de sesiones y proyectos asociados a cada usuario
- **v5.0**: Reestructuración de la arquitectura por capas (DAOs, Services, Routes, Models) e implementacion del buscador de proyectos
