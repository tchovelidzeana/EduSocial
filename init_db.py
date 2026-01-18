from app import app
from ext import db
from models import Post, User

with app.app_context():
    db.drop_all()
    db.create_all()

    admin = User(email = "Admin@gmail.com", username ="Admin Giorgadze", password = "Admin123", role = "Admin")
    db.session.add(admin)
    db.session.commit()

    University = User(email = "University@gmail.com", username = "University@edusocial", password = "Uni12345", role = "University")
    db.session.add(University)
    db.session.commit()