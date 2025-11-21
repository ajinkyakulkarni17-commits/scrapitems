from models import db
from datetime import datetime

class BuyerInterest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    buyer = db.Column(db.String(100))
    category = db.Column(db.String(50))
    min_weight = db.Column(db.Float)
    max_price = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)