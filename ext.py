from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from app import app

db = SQLAlchemy()
Login_manager = LoginManager(app)
db.init_app(app)
