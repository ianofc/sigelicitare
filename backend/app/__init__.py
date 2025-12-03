from flask import Flask
from .extensions import db, migrate

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='dev',
        SQLALCHEMY_DATABASE_URI='sqlite:///instance/sigelicitare.db',
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )

    db.init_app(app)
    migrate.init_app(app, db)

    # Register blueprints (minimal placeholders)
    from .blueprints import auth, editor, processos, admin
    app.register_blueprint(auth.bp)
    app.register_blueprint(editor.bp)
    app.register_blueprint(processos.bp)
    app.register_blueprint(admin.bp)

    return app