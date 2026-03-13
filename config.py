# import os
# from dotenv import load_dotenv

# load_dotenv()

# class Config:
#     """Base configuration"""
#     SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
#     SQLALCHEMY_TRACK_MODIFICATIONS = False
    
#     # Database Configuration
#     DB_HOST = os.getenv('DB_HOST', 'localhost')
#     DB_PORT = os.getenv('DB_PORT', '3306')
#     DB_USER = os.getenv('DB_USER', 'root')
#     DB_PASSWORD = os.getenv('DB_PASSWORD', '')
#     DB_NAME = os.getenv('DB_NAME', 'vendor_management_db')
    
#     # Build database URI
#     SQLALCHEMY_DATABASE_URI = (
#         f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4'
#     )
    
#     # CORS Configuration
#     CORS_RESOURCES = {
#         r"/api/*": {
#             "origins": ["http://localhost:5173", "http://localhost:3000"],
#             "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
#             "allow_headers": ["Content-Type"]
#         }
#     }

# class DevelopmentConfig(Config):
#     """Development configuration"""
#     DEBUG = True
#     TESTING = False

# class ProductionConfig(Config):
#     """Production configuration"""
#     DEBUG = False
#     TESTING = False

# class TestingConfig(Config):
#     """Testing configuration"""
#     TESTING = True
#     SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'

# def get_config():
#     """Get the appropriate config based on environment"""
#     env = os.getenv('FLASK_ENV', 'development')
#     if env == 'production':
#         return ProductionConfig
#     elif env == 'testing':
#         return TestingConfig
#     return DevelopmentConfig

SERVER_NAME = 'RAJESHDATAHUB'
YOUR_DATABASE = 'RApolloDWH'