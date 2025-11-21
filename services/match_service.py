from models.buyer_interest import BuyerInterest
from models.scrap_item import ScrapItem
from models import db

class MatchService:
    @staticmethod
    def register_interest(data):
        interest = BuyerInterest(**data)
        db.session.add(interest)
        db.session.commit()
        return interest

    @staticmethod
    def find_matches(category, min_weight, max_price):
        return ScrapItem.query.filter(
            ScrapItem.status == 'available',
            ScrapItem.category == category,
            ScrapItem.weight_kg >= min_weight,
            ScrapItem.price_per_kg <= max_price
        ).all()