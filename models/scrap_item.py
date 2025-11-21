from models import db
from datetime import datetime

class ScrapItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    category = db.Column(db.String(50))
    weight_kg = db.Column(db.Float)
    price_per_kg = db.Column(db.Float)
    seller = db.Column(db.String(100))
    buyer = db.Column(db.String(100), nullable=True)
    status = db.Column(db.String(20), default='available')
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)