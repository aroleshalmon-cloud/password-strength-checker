from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class History(db.Model):  # metadata only, never the password
    id = db.Column(db.Integer, primary_key=True)
    rating = db.Column(db.String(10), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    length = db.Column(db.Integer, nullable=False)
    created = db.Column(db.DateTime, default=datetime.now)

class Setting(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    save_history = db.Column(db.Boolean, default=True)
