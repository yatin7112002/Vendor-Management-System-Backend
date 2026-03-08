from flask import Flask
from flask_cors import CORS
from config import get_config
from models import db
from api.routes import api_bp
from api.error_handlers import register_error_handlers

def create_app():
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(get_config())
    
    # Initialize Flask-SQLAlchemy
    db.init_app(app)
    
    # Initialize CORS
    CORS(app, resources=app.config.get('CORS_RESOURCES', {}))
    
    # Register blueprints
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Register error handlers
    register_error_handlers(app)
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
