from flask import Flask
from config import Config
from models import db
from routes import usuario_bp, proyecto_bp, tarea_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
with app.app_context():
    db.create_all()
    db.session.commit()

app.register_blueprint(usuario_bp)
app.register_blueprint(proyecto_bp)
app.register_blueprint(tarea_bp)

if __name__ == "__main__":
    app.run(debug=True)