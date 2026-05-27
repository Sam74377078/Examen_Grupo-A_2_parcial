from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config

db = SQLAlchemy()
migrate = Migrate()

def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    from app.models.medico import Medico
    from app.models.paciente import Paciente
    from app.models.cita import Cita

    from app.bp_medicos.routes import bp_medicos
    from app.bp_pacientes.routes import bp_pacientes
    from app.bp_citas.routes import bp_citas

    app.register_blueprint(bp_medicos, url_prefix='/medicos')
    app.register_blueprint(bp_pacientes, url_prefix='/pacientes')
    app.register_blueprint(bp_citas, url_prefix='/citas')

    @app.route('/')
    def home():
        return """
        <h1 style='text-align:center; margin-top:50px;'>
        Sistema de Gestión Médica
        </h1>

        <h3 style='text-align:center;'>
        Proyecto Segundo Parcial
        </h3>

        <p style='text-align:center;'>
        Universidad Pública de El Alto
        </p>
        """

    return app