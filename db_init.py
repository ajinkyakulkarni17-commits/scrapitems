from app import app, db
from models.scrap_item import ScrapItem
from models.buyer_interest import BuyerInterest
from models.user import User

with app.app_context():
    db.create_all()
    print("Tables created in SQL Server.")