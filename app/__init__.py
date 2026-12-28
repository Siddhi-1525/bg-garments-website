import os
from pathlib import Path
from flask import Flask
from .db import init_db


def create_app():
    root_static = Path(__file__).resolve().parent.parent / "static"
    app = Flask(__name__, instance_relative_config=True, static_folder=str(root_static))
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")
    app.config["DATABASE_PATH"] = os.getenv("DATABASE_PATH", "instance/bg_garments.db")

    init_db(app)

    from .routes import main_bp
    from .bgcreation_routes import bg_bp
    from .admin_routes import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(bg_bp)
    app.register_blueprint(admin_bp)

    return app


app = create_app()
