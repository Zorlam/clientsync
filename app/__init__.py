from flask import Flask
from .config import Config
from .extensions import db, login_manager, migrate, scheduler
#Create app function 
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    scheduler.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."

    from .routes.auth import auth_bp
    from .routes.dashboard import dashboard_bp
    from .routes.api import api_bp
    from .routes.logs import logs_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(logs_bp)

    with app.app_context():
        from .models import User, Customer, SyncLog
        db.create_all()

    scheduler.start()

    return app
