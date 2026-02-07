from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from config import Config

db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    jwt.init_app(app)

    from app.models import User

    # Register blueprints AFTER models are imported
    from app.routes.auth import auth_bp
    from app.routes.tasks import tasks_bp
    from app.routes.journal import journal_bp
    from app.routes.progress import progress_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(tasks_bp, url_prefix='/api/tasks')
    app.register_blueprint(journal_bp, url_prefix='/api/journal')
    app.register_blueprint(progress_bp, url_prefix='/api/progress')

    @app.route('/health')
    def health():
        return {'status': 'ok'}, 200
    
    return app