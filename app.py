from flask import Flask
from flask_cors import CORS
# from models import db
from api.routes import api_bp
from api.error_handlers import register_error_handlers

def create_app():
    """Application factory"""
    app = Flask(__name__)
    
    # # Initialize Flask-SQLAlchemy
    # db.init_app(app)
    
    # Initialize CORS
    CORS(app)
    
    # Register blueprints
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Register error handlers
    register_error_handlers(app)
    
    # Create database tables
    # with app.app_context():
    #     db.create_all()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
